"""Antarmuka tunggal untuk ketiga metode: isi(nama, citra, mask, ...) -> citra."""

import time
from functools import lru_cache

import cv2
import numpy as np
import torch
import torch.nn.functional as F

from . import konfigurasi as k
from .patch_ssd import isi_patch_ssd


def isi_telea(citra, mask, radius=k.RADIUS_TELEA):
    """Fast Marching Method (Telea, 2004). Piksel diisi rata-rata berbobot tetangga dalam radius."""
    return cv2.inpaint(citra, mask, radius, cv2.INPAINT_TELEA)


def perangkat():
    return torch.device("cuda" if torch.cuda.is_available() else "cpu")


@lru_cache(maxsize=1)
def muat_lama():
    if not k.BOBOT_LAMA.exists():
        raise FileNotFoundError(
            f"Bobot LaMa belum ada di {k.BOBOT_LAMA}. Jalankan: python scripts/unduh_bobot.py"
        )
    return torch.jit.load(str(k.BOBOT_LAMA), map_location=perangkat()).eval()


@torch.inference_mode()
def isi_lama(citra, mask):
    """LaMa pretrained (Suvorov dkk., 2022). Piksel di luar mask dikembalikan ke nilai asli."""
    model, alat = muat_lama(), perangkat()
    tinggi, lebar = mask.shape
    x = torch.from_numpy(citra).to(alat).permute(2, 0, 1)[None].float() / 255
    m = torch.from_numpy(mask > 0).to(alat)[None, None].float()
    # Encoder menurunkan resolusi 8 kali, jadi tinggi dan lebar dilengkapi ke kelipatan 8.
    bantalan = (0, -lebar % 8, 0, -tinggi % 8)
    x, m = F.pad(x, bantalan, mode="replicate"), F.pad(m, bantalan, mode="replicate")
    y = model(x, m)[0, :, :tinggi, :lebar].permute(1, 2, 0)
    hasil = (y.clamp(0, 1) * 255).round().byte().cpu().numpy()
    return np.where(mask[..., None] > 0, hasil, citra)


def isi(nama, citra, mask, radius_telea=k.RADIUS_TELEA, ukuran_patch=k.UKURAN_PATCH,
        langkah=k.LANGKAH_KANDIDAT):
    if nama == "telea":
        return isi_telea(citra, mask, radius_telea)
    if nama == "lama":
        return isi_lama(citra, mask)
    if nama == "patch_ssd":
        return isi_patch_ssd(citra, mask, ukuran_patch, langkah)
    raise ValueError(f"Metode tidak dikenal: {nama}")


def isi_dan_ukur(nama, citra, mask, **parameter):
    """Hasil inpainting dan waktu prosesnya dalam detik.

    isi_lama memindahkan hasil ke CPU, sehingga waktu GPU sudah selesai saat jam dihentikan.
    """
    mulai = time.perf_counter()
    hasil = isi(nama, citra, mask, **parameter)
    return hasil, time.perf_counter() - mulai
