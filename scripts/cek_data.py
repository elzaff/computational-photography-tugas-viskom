"""Memeriksa data/raw/ terhadap ketentuan tugas dan menulis data/exif.csv.

    python scripts/cek_data.py
"""

import csv
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from inpainting import konfigurasi as k
from inpainting.data import AKHIRAN_NRP, berkas_foto, daftar_foto

TAG_IFD_EXIF, TAG_IFD_GPS = 0x8769, 0x8825
TAG_MERK, TAG_MODEL, TAG_WAKTU = 0x010F, 0x0110, 0x9003


def baca_exif(path):
    with Image.open(path) as citra:
        exif = citra.getexif()
        lebar, tinggi = citra.size
    return {
        "berkas": path.name,
        "merk": str(exif.get(TAG_MERK, "")).strip("\x00 "),
        "model": str(exif.get(TAG_MODEL, "")).strip("\x00 "),
        "waktu": exif.get_ifd(TAG_IFD_EXIF).get(TAG_WAKTU, ""),
        "lebar": lebar,
        "tinggi": tinggi,
        "ada_gps": "ya" if exif.get_ifd(TAG_IFD_GPS) else "tidak",
    }


def periksa(folder_raw, path_csv):
    """Mengembalikan (daftar EXIF, masalah yang melanggar ketentuan, peringatan)."""
    foto = daftar_foto(folder_raw, path_csv)
    berkas = [p for p in berkas_foto(folder_raw) if not p.stem.startswith("ext_")]
    nama = {p.stem for p in berkas}
    exif = [baca_exif(p) for p in berkas]
    masalah, peringatan = [], []

    if len(foto) < 10:
        masalah.append(f"Baru ada {len(foto)} foto, minimal 10.")
    for f in foto:
        if f.nama + AKHIRAN_NRP not in nama:
            masalah.append(f"{f.nama}: frame NRP ({f.nama}{AKHIRAN_NRP}) belum ada.")
        if f.kategori == "belum_diisi":
            peringatan.append(f"{f.nama}: belum terdaftar di data/foto.csv.")
    for n in sorted(nama):
        if n.endswith(AKHIRAN_NRP) and n.removesuffix(AKHIRAN_NRP) not in nama:
            masalah.append(f"{n}: frame NRP tanpa foto utama.")
    for e in exif:
        if not (e["waktu"] and e["model"]):
            masalah.append(f"{e['berkas']}: EXIF waktu atau model kamera kosong. Pakai file asli.")
        if e["ada_gps"] == "ya":
            peringatan.append(f"{e['berkas']}: menyimpan koordinat GPS, terbaca siapa pun di repo publik.")

    kategori = [f.kategori for f in foto]
    if kategori.count("tekstur") < 2:
        masalah.append("Minimal 2 foto berkategori 'tekstur' (rumput, bata, kain bermotif).")
    if kategori.count("struktur") < 1:
        masalah.append("Minimal 1 foto berkategori 'struktur' (garis atau tepi bangunan terpotong mask).")
    return exif, masalah, peringatan


def main():
    exif, masalah, peringatan = periksa(k.AKAR / "data" / "raw", k.AKAR / "data" / "foto.csv")
    if exif:
        with open(k.AKAR / "data" / "exif.csv", "w", encoding="utf-8", newline="") as berkas:
            tulis = csv.DictWriter(berkas, exif[0].keys())
            tulis.writeheader()
            tulis.writerows(exif)
    for teks in peringatan:
        print("PERINGATAN ", teks)
    for teks in masalah:
        print("BELUM      ", teks)
    if masalah:
        raise SystemExit(1)
    print("Data memenuhi ketentuan.")


if __name__ == "__main__":
    main()
