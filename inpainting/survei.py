"""Penilaian subjektif: lembar pilihan berurutan acak dan rekap suara responden."""

import random

import matplotlib.pyplot as plt
import pandas as pd

from . import konfigurasi as k
from .visual import simpan

HURUF = "ABC"


def urutan_acak(nama_foto, metode):
    """Urutan metode untuk satu foto. Seed memuat nama foto, jadi urutannya tetap saat diulang."""
    acak = list(metode)
    random.Random(f"{k.SEED}-{nama_foto}").shuffle(acak)
    return dict(zip(HURUF, acak))


def buat_lembar(nama_foto, rusak, hasil, path):
    """Satu gambar berisi masukan dan hasil berlabel huruf. Mengembalikan kunci huruf ke metode."""
    kunci = urutan_acak(nama_foto, hasil)
    panel = [("Masukan", rusak)] + [(huruf, hasil[m]) for huruf, m in kunci.items()]
    gambar, sumbu = plt.subplots(1, len(panel), figsize=(4 * len(panel), 4), squeeze=False)
    for s, (judul, citra) in zip(sumbu[0], panel):
        s.imshow(citra)
        s.set_title(judul, fontsize=16)
        s.axis("off")
    gambar.tight_layout()
    simpan(gambar, path)
    return kunci


def rekap_suara(path_suara, kunci):
    """Jumlah suara per metode dari CSV (responden, foto, pilihan). None bila belum ada suara."""
    if not path_suara.exists():
        return None
    suara = pd.read_csv(path_suara, dtype=str).dropna(how="all")
    if suara.empty:
        return None
    suara = suara.apply(lambda kolom: kolom.str.strip())
    suara["pilihan"] = suara["pilihan"].str.upper()
    if suara.duplicated(["responden", "foto"]).any():
        raise ValueError(f"Ada responden yang memilih dua kali untuk foto yang sama di {path_suara}.")
    try:
        suara["metode"] = [kunci[f][p] for f, p in zip(suara["foto"], suara["pilihan"])]
    except KeyError as galat:
        raise ValueError(f"Nama foto atau pilihan tidak dikenal di {path_suara}: {galat}") from None
    metode = list(next(iter(kunci.values())).values())
    rekap = suara["metode"].value_counts().reindex(sorted(metode), fill_value=0)
    rekap = rekap.rename_axis("metode").reset_index(name="suara")
    rekap["persen"] = (100 * rekap["suara"] / rekap["suara"].sum()).round(1)
    rekap["jumlah_responden"] = suara["responden"].nunique()
    return rekap
