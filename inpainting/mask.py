"""Pembuatan mask. Konvensi: 255 = area hilang, 0 = area yang diketahui."""

import math

import numpy as np


def mask_persegi(bentuk, rasio, pusat=(0.5, 0.5)):
    """Mask persegi yang luasnya `rasio` dari luas citra.

    Titik pusat yang sama dipakai untuk semua rasio supaya yang berubah hanya luas mask.
    Persegi digeser ke dalam bila menyentuh tepi citra.
    """
    tinggi, lebar = bentuk[:2]
    if not 0 < rasio < 1:
        raise ValueError(f"Rasio mask harus di antara 0 dan 1, bukan {rasio}.")
    sisi = round(math.sqrt(rasio * tinggi * lebar))
    if sisi >= min(tinggi, lebar):
        raise ValueError(f"Persegi {rasio:.0%} tidak muat di citra {lebar}x{tinggi}.")
    x0 = min(max(round(pusat[0] * lebar - sisi / 2), 0), lebar - sisi)
    y0 = min(max(round(pusat[1] * tinggi - sisi / 2), 0), tinggi - sisi)
    mask = np.zeros((tinggi, lebar), np.uint8)
    mask[y0 : y0 + sisi, x0 : x0 + sisi] = 255
    return mask


def terapkan_mask(citra, mask, isi=255):
    """Citra masukan: area hilang ditimpa warna polos, jadi isi aslinya tidak bocor ke metode."""
    rusak = citra.copy()
    rusak[mask > 0] = isi
    return rusak


def kotak_mask(mask):
    """Kotak pembatas area hilang: (x0, y0, x1, y1), x1 dan y1 eksklusif."""
    y, x = np.nonzero(mask)
    return int(x.min()), int(y.min()), int(x.max()) + 1, int(y.max()) + 1
