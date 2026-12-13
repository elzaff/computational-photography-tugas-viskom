"""Inpainting patch-based buatan sendiri (metode wajib D2 = 2).

Area hilang diisi dari tepi ke dalam. Untuk tiap piksel kosong yang paling dekat dengan tepi:
1. ambil patch p x p di sekelilingnya,
2. cari patch sumber dengan SSD terkecil, dihitung hanya pada piksel yang sudah diketahui,
3. salin piksel patch sumber itu ke bagian yang masih kosong.
"""

import cv2
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view


def kumpulkan_patch(citra, dikenal, ukuran, langkah):
    """Semua patch sumber yang utuh, yaitu tidak menyentuh area hilang.

    Satu baris untuk satu patch, bentuk (N, p * p * 3).
    """
    utuh = sliding_window_view(dikenal, (ukuran, ukuran)).all(axis=(-2, -1))
    patch = sliding_window_view(citra, (ukuran, ukuran), axis=(0, 1))
    terpilih = patch[::langkah, ::langkah][utuh[::langkah, ::langkah]]  # (N, 3, p, p)
    return np.moveaxis(terpilih, 1, -1).reshape(len(terpilih), -1).astype(np.float32)


def hitung_ssd(sumber, kuadrat, target, ada):
    """SSD tiap patch sumber terhadap target, hanya pada piksel `ada` yang sudah diketahui.

    sum (s - t)^2 dijabarkan menjadi sum s^2 - 2 sum s t + sum t^2. Suku pertama dan kedua
    menjadi perkalian matriks, jauh lebih cepat daripada mengurangkan patch satu per satu.
    """
    t = np.where(ada[..., None], target, 0)  # piksel kosong dibuat nol supaya tidak ikut terhitung
    return kuadrat @ ada.ravel().astype(np.float32) - 2 * (sumber @ t.ravel()) + (t * t).sum()


def isi_patch_ssd(citra, mask, ukuran_patch=9, langkah=1):
    """Isi area mask > 0 pada citra RGB uint8 dan kembalikan citra baru."""
    if ukuran_patch < 3 or ukuran_patch % 2 == 0:
        raise ValueError("ukuran_patch harus ganjil dan minimal 3.")
    if langkah < 1:
        raise ValueError("langkah minimal 1.")
    lubang = mask > 0
    if not lubang.any():
        return citra.copy()
    if min(lubang.shape) < ukuran_patch:
        raise ValueError("Citra lebih kecil daripada ukuran patch.")

    sumber = kumpulkan_patch(citra, ~lubang, ukuran_patch, langkah)
    if len(sumber) == 0:
        raise ValueError("Tidak ada patch sumber yang utuh. Kecilkan ukuran_patch atau mask.")

    per_piksel = sumber.reshape(len(sumber), -1, 3)
    kuadrat = np.einsum("nkc,nkc->nk", per_piksel, per_piksel)  # s^2 tiap piksel, dihitung sekali

    # Bantalan selebar r membuat patch di tepi citra tetap berukuran penuh.
    # Piksel bantalan tidak pernah ditandai diketahui, jadi tidak ikut dihitung di SSD.
    r = ukuran_patch // 2
    kerja = np.pad(citra.astype(np.float32), ((r, r), (r, r), (0, 0)))
    dikenal = np.pad(~lubang, r)
    dalam_citra = np.pad(np.ones_like(lubang), r)

    # Jarak ke tepi lubang menentukan urutan: lapisan terluar diisi lebih dulu.
    jarak = cv2.distanceTransform(lubang.astype(np.uint8), cv2.DIST_L2, 5)
    baris, kolom = np.nonzero(lubang)
    urutan = np.argsort(jarak[baris, kolom], kind="stable")

    for y, x in zip(baris[urutan] + r, kolom[urutan] + r):
        if dikenal[y, x]:  # sudah terisi oleh patch tetangga
            continue
        jendela = np.s_[y - r : y + r + 1, x - r : x + r + 1]
        target = kerja[jendela]  # view, jadi perubahan langsung masuk ke `kerja`
        ada = dikenal[jendela]
        terbaik = sumber[hitung_ssd(sumber, kuadrat, target, ada).argmin()].reshape(target.shape)
        target[~ada] = terbaik[~ada]
        dikenal[jendela] = dalam_citra[jendela]

    return kerja[r:-r, r:-r].astype(np.uint8)
