"""Mereproduksi semua tabel dan gambar dari data/raw/.

    python run_all.py
"""

import argparse
import json
import platform
import random
from pathlib import Path

import numpy as np
import pandas as pd
import torch

from inpainting import konfigurasi as k
from inpainting import survei, visual
from inpainting.data import baca_citra, daftar_foto, simpan_citra
from inpainting.mask import mask_persegi, terapkan_mask
from inpainting.metode import isi, isi_dan_ukur
from inpainting.metrik import NAMA, ukur


def argumen():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    p.add_argument("--raw", type=Path, default=k.AKAR / "data" / "raw", help="folder foto asli")
    p.add_argument("--daftar", type=Path, default=k.AKAR / "data" / "foto.csv",
                   help="kategori dan pusat mask tiap foto")
    p.add_argument("--suara", type=Path, default=k.AKAR / "data" / "survei" / "suara.csv",
                   help="jawaban responden")
    p.add_argument("--hasil", type=Path, default=k.AKAR / "results", help="folder keluaran")
    p.add_argument("--sisi", type=int, default=k.SISI_PANJANG, help="sisi terpanjang citra kerja")
    p.add_argument("--metode", nargs="+", choices=k.METODE, default=k.METODE)
    return p.parse_args()


def siapkan_lama():
    from scripts.unduh_bobot import unduh

    unduh()
    # Pemanggilan pertama memuat model dan menyiapkan GPU, jadi tidak ikut diukur.
    contoh = np.zeros((64, 64, 3), np.uint8)
    for _ in range(2):
        isi("lama", contoh, mask_persegi(contoh.shape, 0.25))


def catat_perangkat(args):
    gpu = torch.cuda.get_device_name(0) if torch.cuda.is_available() else None
    info = {
        "cpu": platform.processor(),
        "gpu": gpu,
        "perangkat_metode": {"telea": "CPU", "patch_ssd": "CPU", "lama": gpu or "CPU"},
        "python": platform.python_version(),
        "torch": torch.__version__,
        "seed": k.SEED,
        "sisi_panjang": args.sisi,
        "radius_telea": k.RADIUS_TELEA,
        "ukuran_patch": k.UKURAN_PATCH,
        "langkah_kandidat": k.LANGKAH_KANDIDAT,
    }
    (args.hasil / "perangkat.json").write_text(json.dumps(info, indent=2), encoding="utf-8")


def eksperimen_utama(foto, citra, args):
    """Semua foto x rasio x metode. Mengembalikan tabel metrik dan kunci survei."""
    catatan, kunci = [], {}
    for f in foto:
        asli, baris_grid = citra[f.nama], []
        for rasio in k.RASIO_MASK:
            mask = mask_persegi(asli.shape, rasio, f.pusat)
            rusak, hasil = terapkan_mask(asli, mask), {}
            for metode in args.metode:
                hasil[metode], detik = isi_dan_ukur(metode, rusak, mask)
                catatan.append({"foto": f.nama, "kategori": f.kategori, "rasio": rasio,
                                "rasio_aktual": (mask > 0).mean(), "metode": metode,
                                **ukur(asli, hasil[metode], mask), "detik": detik})
                simpan_citra(args.hasil / "keluaran" / f.nama / f"{rasio:.0%}_{metode}.png",
                             hasil[metode])
            panel = [("Masukan", rusak), *((k.LABEL[m], h) for m, h in hasil.items()),
                     ("Asli", asli)]
            baris_grid.append((f"mask {rasio:.0%}", mask, panel))
            if rasio == k.RASIO_SURVEI:
                kunci[f.nama] = survei.buat_lembar(
                    f.nama, rusak, hasil, args.hasil / "survei" / f"{f.nama}.png")
        visual.grid(baris_grid, args.hasil / "figures" / f"grid_{f.nama}.png", f.nama)
        print(f"  {f.nama} selesai")
    return pd.DataFrame(catatan), kunci


def jalankan_ablation(foto, citra, args):
    for parameter, aturan in k.ABLATION.items():
        if aturan["metode"] not in args.metode:
            continue
        catatan = []
        for f in foto:
            asli = citra[f.nama]
            mask = mask_persegi(asli.shape, k.RASIO_ABLATION, f.pusat)
            rusak = terapkan_mask(asli, mask)
            for nilai in aturan["nilai"]:
                hasil, detik = isi_dan_ukur(aturan["metode"], rusak, mask, **{parameter: nilai})
                catatan.append({"foto": f.nama, "kategori": f.kategori, "nilai": nilai,
                                **ukur(asli, hasil, mask), "detik": detik})
        tabel = pd.DataFrame(catatan)
        tabel.to_csv(args.hasil / f"ablation_{parameter}.csv", index=False, float_format="%.4f")
        visual.grafik_ablation(tabel, parameter, args.hasil / "figures" / f"ablation_{parameter}.png")
        print(f"  ablation {parameter} selesai")


def rangkum(metrik, kolom_kelompok):
    ringkas = metrik.groupby(kolom_kelompok, sort=False)[[*NAMA, "detik"]].agg(["mean", "std"])
    ringkas.columns = [f"{nama}_{statistik}" for nama, statistik in ringkas.columns]
    return ringkas.reset_index()


def kandidat_gagal(metrik, jumlah=3):
    """Hasil dengan LPIPS di mask terburuk per metode. Penyebabnya tetap dianalisis manual."""
    urut = metrik.sort_values("lpips_mask", ascending=False)
    return urut.groupby("metode", sort=False).head(jumlah).sort_values(
        ["metode", "lpips_mask"], ascending=[True, False])


def main():
    args = argumen()
    random.seed(k.SEED)
    np.random.seed(k.SEED)
    torch.manual_seed(k.SEED)

    foto = daftar_foto(args.raw, args.daftar)
    if not foto:
        raise SystemExit(f"Belum ada foto di {args.raw}. Baca data/README.md.")
    args.hasil.mkdir(parents=True, exist_ok=True)
    if "lama" in args.metode:
        siapkan_lama()
    catat_perangkat(args)
    citra = {f.nama: baca_citra(f.path, args.sisi) for f in foto}

    print(f"[1/4] Eksperimen utama: {len(foto)} foto, {len(k.RASIO_MASK)} rasio mask")
    metrik, kunci = eksperimen_utama(foto, citra, args)

    print("[2/4] Tabel dan grafik")
    simpan = {"index": False, "float_format": "%.4f"}
    metrik.to_csv(args.hasil / "metrik.csv", **simpan)
    rangkum(metrik, ["rasio", "metode"]).to_csv(args.hasil / "ringkasan_rasio.csv", **simpan)
    rangkum(metrik, ["kategori", "metode"]).to_csv(args.hasil / "ringkasan_kategori.csv", **simpan)
    kandidat_gagal(metrik).to_csv(args.hasil / "kandidat_gagal.csv", **simpan)
    visual.grafik_rasio(metrik, args.hasil / "figures" / "metrik_vs_rasio.png")

    print("[3/4] Ablation")
    jalankan_ablation(foto, citra, args)

    print("[4/4] Survei")
    (args.hasil / "survei" / "kunci.json").write_text(json.dumps(kunci, indent=2), encoding="utf-8")
    rekap = survei.rekap_suara(args.suara, kunci)
    if rekap is None:
        print(f"  Belum ada suara di {args.suara}, rekap dilewati")
    else:
        rekap.to_csv(args.hasil / "survei" / "rekap.csv", index=False)
    print(f"Selesai. Semua keluaran ada di {args.hasil}")


if __name__ == "__main__":
    main()
