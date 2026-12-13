"""Uji cepat tanpa bobot pretrained: python -m pytest"""

import numpy as np
import pandas as pd
import pytest
import torch
from PIL import Image

from inpainting import konfigurasi as k
from inpainting.data import baca_citra, baca_mask, daftar_foto
from inpainting.mask import kotak_mask, mask_persegi, terapkan_mask
from inpainting.metode import isi, muat_lama
from inpainting.metrik import peta_ssim, psnr
from inpainting.patch_ssd import hitung_ssd, isi_patch_ssd, kumpulkan_patch
from inpainting.survei import rekap_suara, urutan_acak


def garis(tinggi=96, lebar=128, periode=8):
    """Garis vertikal hitam putih yang berulang tiap `periode` piksel."""
    pola = (np.arange(lebar) % periode < periode // 2) * 200 + 20
    return np.repeat(np.tile(pola, (tinggi, 1))[..., None], 3, axis=2).astype(np.uint8)


@pytest.mark.parametrize("rasio", k.RASIO_MASK)
@pytest.mark.parametrize("pusat", [(0.5, 0.5), (0.0, 0.0), (1.0, 1.0)])
def test_luas_mask_sesuai_rasio(rasio, pusat):
    mask = mask_persegi((384, 512), rasio, pusat)
    x0, y0, x1, y1 = kotak_mask(mask)
    assert (mask > 0).mean() == pytest.approx(rasio, abs=0.002)
    assert x1 - x0 == y1 - y0


def test_mask_yang_tidak_muat_ditolak():
    with pytest.raises(ValueError):
        mask_persegi((100, 400), 0.4)


def test_ssd_sama_dengan_definisi():
    acak = np.random.default_rng(0)
    sumber = acak.integers(0, 256, (6, 5, 5, 3)).astype(np.float32)
    target = acak.integers(0, 256, (5, 5, 3)).astype(np.float32)
    ada = acak.random((5, 5)) > 0.5
    harapan = [sum(((s[y, x] - target[y, x]) ** 2).sum() for y, x in zip(*np.nonzero(ada)))
               for s in sumber]
    datar = sumber.reshape(6, -1)
    kuadrat = (sumber**2).sum(axis=3).reshape(6, -1)
    assert hitung_ssd(datar, kuadrat, target, ada) == pytest.approx(harapan, rel=1e-4)


def test_patch_sumber_tidak_menyentuh_lubang():
    citra = np.zeros((40, 40, 3), np.uint8)
    mask = mask_persegi(citra.shape, 0.1)
    citra[mask > 0] = 255
    assert kumpulkan_patch(citra, mask == 0, 5, 1).max() == 0


def test_patch_ssd_memulihkan_pola_berulang():
    asli = garis()
    mask = mask_persegi(asli.shape, 0.25)
    assert np.array_equal(isi_patch_ssd(terapkan_mask(asli, mask), mask, 9, 1), asli)


@pytest.mark.parametrize("pusat", [(0.0, 0.0), (1.0, 1.0)])
@pytest.mark.parametrize("metode", ["telea", "patch_ssd"])
def test_piksel_di_luar_mask_tidak_berubah(metode, pusat):
    asli = np.random.default_rng(1).integers(0, 200, (64, 80, 3), np.uint8)
    mask = mask_persegi(asli.shape, 0.25, pusat)
    rusak = terapkan_mask(asli, mask)
    salinan = rusak.copy()
    hasil = isi(metode, rusak, mask)
    assert np.array_equal(rusak, salinan)
    assert np.array_equal(hasil[mask == 0], asli[mask == 0])
    assert hasil[mask > 0].max() < 255  # warna putih penanda lubang tidak tersisa


def test_parameter_patch_yang_salah_ditolak():
    asli = garis()
    mask = mask_persegi(asli.shape, 0.1)
    with pytest.raises(ValueError):
        isi_patch_ssd(asli, mask, ukuran_patch=8)
    with pytest.raises(ValueError):
        isi_patch_ssd(asli, np.full(mask.shape, 255, np.uint8))


def test_psnr_dan_ssim():
    a = np.full((32, 32, 3), 100, np.uint8)
    b = a + 10
    assert psnr(a, b) == pytest.approx(10 * np.log10(255**2 / 100))
    assert psnr(a, a) == float("inf")
    assert peta_ssim(a, a).mean() == pytest.approx(1)


def test_orientasi_exif_dan_mask(tmp_path):
    exif = Image.Exif()
    exif[0x0112] = 6  # diputar 90 derajat
    Image.new("RGB", (400, 300)).save(tmp_path / "a.jpg", exif=exif)
    citra = baca_citra(tmp_path / "a.jpg", 200)
    assert citra.shape == (200, 150, 3)
    Image.new("L", (300, 400), 255).save(tmp_path / "m.png")
    assert (baca_mask(tmp_path / "m.png", citra.shape) == 255).all()
    Image.new("L", (400, 300)).save(tmp_path / "miring.png")
    with pytest.raises(ValueError):
        baca_mask(tmp_path / "miring.png", citra.shape)


def test_daftar_foto_melewati_frame_nrp_dan_ext(tmp_path):
    for nama in ("01_rumput", "01_rumput_nrp", "ext_places", "02_bata"):
        Image.new("RGB", (8, 8)).save(tmp_path / f"{nama}.jpg")
    (tmp_path / "foto.csv").write_text(
        "nama,kategori,pusat_x,pusat_y\n01_rumput,tekstur,0.3,0.7\n", encoding="utf-8")
    foto = daftar_foto(tmp_path, tmp_path / "foto.csv")
    assert [f.nama for f in foto] == ["01_rumput", "02_bata"]
    assert foto[0].kategori == "tekstur" and foto[0].pusat == (0.3, 0.7)


def test_rekap_survei(tmp_path):
    kunci = {"a": urutan_acak("a", k.METODE), "b": urutan_acak("b", k.METODE)}
    assert kunci["a"] == urutan_acak("a", k.METODE)
    huruf = {f: {m: h for h, m in isi_kunci.items()} for f, isi_kunci in kunci.items()}
    suara = [("R1", "a", huruf["a"]["lama"]), ("R1", "b", huruf["b"]["lama"]),
             ("R2", "a", huruf["a"]["telea"])]
    pd.DataFrame(suara, columns=["responden", "foto", "pilihan"]).to_csv(
        tmp_path / "suara.csv", index=False)
    rekap = rekap_suara(tmp_path / "suara.csv", kunci).set_index("metode")["suara"]
    assert rekap.to_dict() == {"lama": 2, "patch_ssd": 0, "telea": 1}


class LamaTiruan(torch.nn.Module):
    """Mengembalikan abu-abu dan menolak ukuran yang bukan kelipatan 8, seperti encoder LaMa."""

    def forward(self, citra, mask):
        assert citra.shape[-1] % 8 == 0 and citra.shape[-2] % 8 == 0
        assert mask.shape[1] == 1 and citra.max() <= 1
        return torch.full_like(citra, 0.5)


def test_pembungkus_lama(tmp_path, monkeypatch):
    torch.jit.script(LamaTiruan()).save(str(tmp_path / "lama.pt"))
    monkeypatch.setattr(k, "BOBOT_LAMA", tmp_path / "lama.pt")
    muat_lama.cache_clear()
    asli = garis(61, 83)
    mask = mask_persegi(asli.shape, 0.25)
    hasil = isi("lama", terapkan_mask(asli, mask), mask)
    muat_lama.cache_clear()
    assert np.array_equal(hasil[mask == 0], asli[mask == 0])
    assert set(np.unique(hasil[mask > 0])) == {128}
