"""Grid perbandingan, potongan zoom, dan grafik."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from . import konfigurasi as k
from .mask import kotak_mask


def kotak_zoom(mask, sisi=96):
    """Kotak zoom berpusat di sudut kiri atas mask, tempat dua batas mask bertemu."""
    tinggi, lebar = mask.shape
    sisi = min(sisi, tinggi, lebar)
    x0, y0, _, _ = kotak_mask(mask)
    x = min(max(x0 - sisi // 3, 0), lebar - sisi)
    y = min(max(y0 - sisi // 3, 0), tinggi - sisi)
    return x, y, sisi


def simpan(gambar, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    gambar.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(gambar)


def grid(baris, path, judul=None):
    """Grid berdampingan. `baris` berisi (label, mask, [(nama kolom, citra), ...]).

    Tiap baris dicetak dua kali: citra penuh, lalu potongan zoom di batas mask.
    """
    kolom = len(baris[0][2])
    tinggi, lebar = baris[0][1].shape
    gambar, sumbu = plt.subplots(
        2 * len(baris), kolom, squeeze=False,
        figsize=(2.6 * kolom, 2.6 * len(baris) * (tinggi / lebar + 1)),
        gridspec_kw={"height_ratios": [tinggi / lebar, 1] * len(baris)},
    )
    for i, (label, mask, panel) in enumerate(baris):
        x, y, sisi = kotak_zoom(mask)
        for j, (nama, citra) in enumerate(panel):
            penuh, dekat = sumbu[2 * i, j], sumbu[2 * i + 1, j]
            penuh.imshow(citra)
            penuh.add_patch(plt.Rectangle((x, y), sisi, sisi, fill=False, edgecolor="red", lw=1.2))
            penuh.set_title(nama, fontsize=10)
            dekat.imshow(citra[y : y + sisi, x : x + sisi], interpolation="nearest")
            for s in (penuh, dekat):
                s.set_xticks([])
                s.set_yticks([])
        sumbu[2 * i, 0].set_ylabel(label, fontsize=10)
        sumbu[2 * i + 1, 0].set_ylabel("zoom", fontsize=9)
    if judul:
        gambar.suptitle(judul, fontsize=12)
    gambar.tight_layout()
    simpan(gambar, path)


SUMBU_METRIK = (
    ("psnr_mask", "PSNR di mask (dB), tinggi lebih baik"),
    ("ssim_mask", "SSIM di mask, tinggi lebih baik"),
    ("lpips_mask", "LPIPS di mask, rendah lebih baik"),
    ("detik", "Waktu per citra (detik)"),
)


def grafik_rasio(metrik, path):
    """Rata-rata tiap metrik terhadap rasio mask, satu garis per metode."""
    gambar, sumbu = plt.subplots(1, 4, figsize=(17, 3.8))
    for s, (kolom, judul) in zip(sumbu, SUMBU_METRIK):
        for metode, kelompok in metrik.groupby("metode", sort=False):
            rata = kelompok.groupby("rasio")[kolom].mean()
            s.plot(rata.index * 100, rata, "o-", color=k.WARNA[metode], label=k.LABEL[metode])
        s.set_title(judul, fontsize=10)
        s.set_xlabel("Luas mask (%)")
        s.grid(alpha=0.25)
    sumbu[3].set_yscale("log")
    sumbu[0].legend(frameon=False)
    gambar.tight_layout()
    simpan(gambar, path)


def grafik_ablation(tabel, parameter, path):
    """Rata-rata dan simpangan baku antarfoto untuk tiap nilai parameter."""
    gambar, sumbu = plt.subplots(1, 4, figsize=(17, 3.8))
    warna = k.WARNA[k.ABLATION[parameter]["metode"]]
    for s, (kolom, judul) in zip(sumbu, SUMBU_METRIK):
        statistik = tabel.groupby("nilai")[kolom].agg(["mean", "std"]).fillna(0)
        s.errorbar(statistik.index, statistik["mean"], statistik["std"], fmt="o-", color=warna,
                   capsize=3)
        s.set_title(judul, fontsize=10)
        s.set_xlabel(parameter)
        s.set_xticks(statistik.index)
        s.grid(alpha=0.25)
    gambar.tight_layout()
    simpan(gambar, path)
