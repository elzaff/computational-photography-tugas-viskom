"""PSNR, SSIM, dan LPIPS pada seluruh citra dan khusus di wilayah mask."""

from functools import lru_cache

import lpips
import numpy as np
import torch
from skimage.metrics import structural_similarity

from .metode import perangkat

NAMA = ("psnr_mask", "ssim_mask", "lpips_mask", "psnr_citra", "ssim_citra", "lpips_citra")


def psnr(acuan, hasil, wilayah=None):
    """PSNR dalam dB. Jika wilayah diberikan, MSE dihitung hanya dari piksel wilayah itu."""
    galat = (acuan.astype(np.float64) - hasil.astype(np.float64)) ** 2
    mse = galat.mean() if wilayah is None else galat[wilayah].mean()
    return float("inf") if mse == 0 else float(10 * np.log10(255**2 / mse))


def peta_ssim(acuan, hasil):
    """SSIM per piksel, dirata-ratakan antarkanal."""
    _, peta = structural_similarity(acuan, hasil, channel_axis=2, data_range=255, full=True)
    return peta.mean(axis=2)


@lru_cache(maxsize=1)
def _model_lpips():
    return lpips.LPIPS(net="alex", verbose=False).to(perangkat()).eval()


def _tensor(citra):
    x = torch.from_numpy(citra).permute(2, 0, 1)[None].float()
    return (x / 127.5 - 1).to(perangkat())


@torch.inference_mode()
def jarak_lpips(acuan, hasil, wilayah):
    """(LPIPS seluruh citra, LPIPS rata-rata di wilayah). Makin kecil makin mirip."""
    model, a, b = _model_lpips(), _tensor(acuan), _tensor(hasil)
    model.spatial = False
    citra = model(a, b).item()
    model.spatial = True
    peta = model(a, b)[0, 0].cpu().numpy()
    return citra, float(peta[wilayah].mean())


def ukur(acuan, hasil, mask):
    """Enam metrik untuk satu hasil. Mask wajib berisi area hilang."""
    wilayah = mask > 0
    ssim = peta_ssim(acuan, hasil)
    lpips_citra, lpips_mask = jarak_lpips(acuan, hasil, wilayah)
    return {
        "psnr_mask": psnr(acuan, hasil, wilayah),
        "ssim_mask": float(ssim[wilayah].mean()),
        "lpips_mask": lpips_mask,
        "psnr_citra": psnr(acuan, hasil),
        "ssim_citra": float(ssim.mean()),
        "lpips_citra": lpips_citra,
    }
