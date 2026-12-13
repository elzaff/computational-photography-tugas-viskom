"""Semua parameter eksperimen. Ubah di sini, lalu jalankan ulang run_all.py."""

from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent

SEED = 42
SISI_PANJANG = 512  # sisi terpanjang citra kerja (piksel); foto asli 12 MP terlalu lambat untuk patch SSD

# Ketentuan NRP 5054241020: D3 = 0, jadi mask persegi dengan tiga rasio luas.
RASIO_MASK = (0.10, 0.25, 0.40)

# D1 = 0 (Track I) mewajibkan Telea dan LaMa. D2 = 2 mewajibkan patch SSD buatan sendiri.
METODE = ("telea", "lama", "patch_ssd")
LABEL = {"telea": "Telea", "lama": "LaMa", "patch_ssd": "Patch SSD"}
WARNA = {"telea": "#0072B2", "lama": "#D55E00", "patch_ssd": "#009E73"}

RADIUS_TELEA = 5
UKURAN_PATCH = 9
LANGKAH_KANDIDAT = 1  # 2 lebih cepat, tetapi fase pola berulang bisa meleset satu piksel

# Ablation: satu parameter berubah, sisanya tetap, rasio mask tetap.
RASIO_ABLATION = 0.25
ABLATION = {
    "ukuran_patch": {"metode": "patch_ssd", "nilai": (5, 9, 15, 21)},
    "radius_telea": {"metode": "telea", "nilai": (1, 5, 15, 30)},
}

RASIO_SURVEI = 0.25

BOBOT_LAMA = AKAR / "weights" / "big-lama.pt"
URL_LAMA = "https://github.com/Sanster/models/releases/download/add_big_lama/big-lama.pt"
MD5_LAMA = "e3aa4aaa15225a33ec84f9f4bc47e500"
