"""Membaca foto, mask, dan daftar foto."""

import csv
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

EKSTENSI = {".jpg", ".jpeg", ".png"}
AKHIRAN_NRP = "_nrp"


@dataclass(frozen=True)
class Foto:
    nama: str
    path: Path
    kategori: str = "belum_diisi"
    pusat: tuple[float, float] = (0.5, 0.5)  # (x, y) relatif terhadap lebar dan tinggi


def ukuran_kerja(lebar, tinggi, sisi_panjang):
    """Ukuran baru dengan rasio aspek tetap. Citra kecil tidak diperbesar."""
    if not sisi_panjang or max(lebar, tinggi) <= sisi_panjang:
        return lebar, tinggi
    skala = sisi_panjang / max(lebar, tinggi)
    return max(1, round(lebar * skala)), max(1, round(tinggi * skala))


def baca_citra(path, sisi_panjang=None):
    """Citra RGB uint8 (H, W, 3). Orientasi EXIF diterapkan lebih dulu."""
    with Image.open(path) as berkas:
        citra = ImageOps.exif_transpose(berkas).convert("RGB")
    ukuran = ukuran_kerja(*citra.size, sisi_panjang)
    if ukuran != citra.size:
        citra = citra.resize(ukuran, Image.Resampling.LANCZOS)
    return np.asarray(citra).copy()


def baca_mask(path, bentuk, balik=False):
    """Mask uint8 (H, W): 255 = area hilang (putih), 0 = area yang diketahui."""
    tinggi, lebar = bentuk[:2]
    with Image.open(path) as berkas:
        mask = ImageOps.exif_transpose(berkas).convert("L")
    if abs(mask.width / mask.height - lebar / tinggi) > 0.02:
        raise ValueError(
            f"Rasio aspek mask {mask.width}x{mask.height} tidak cocok dengan citra {lebar}x{tinggi}."
        )
    # NEAREST menjaga mask tetap biner; interpolasi halus membuat tepi abu-abu.
    mask = np.asarray(mask.resize((lebar, tinggi), Image.Resampling.NEAREST)) > 127
    if balik:
        mask = ~mask
    return mask.astype(np.uint8) * 255


def simpan_citra(path, citra):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(citra).save(path)


def berkas_foto(folder):
    return sorted(p for p in Path(folder).iterdir() if p.suffix.lower() in EKSTENSI)


def daftar_foto(folder_raw, path_csv):
    """Foto eksperimen di folder_raw, tanpa frame NRP dan tanpa data eksternal (ext_)."""
    info = {}
    if Path(path_csv).exists():
        with open(path_csv, encoding="utf-8-sig", newline="") as berkas:
            info = {baris["nama"]: baris for baris in csv.DictReader(berkas)}
    hasil = []
    for path in berkas_foto(folder_raw):
        if path.stem.endswith(AKHIRAN_NRP) or path.stem.startswith("ext_"):
            continue
        baris = info.get(path.stem, {})
        pusat = (float(baris.get("pusat_x") or 0.5), float(baris.get("pusat_y") or 0.5))
        hasil.append(Foto(path.stem, path, baris.get("kategori") or "belum_diisi", pusat))
    return hasil
