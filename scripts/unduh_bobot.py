"""Mengunduh bobot LaMa (big-lama, sekitar 200 MB) ke weights/ dan memeriksa MD5-nya."""

import hashlib
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from inpainting import konfigurasi as k


def md5(path):
    with open(path, "rb") as berkas:
        return hashlib.file_digest(berkas, "md5").hexdigest()


def unduh():
    if k.BOBOT_LAMA.exists():
        return
    k.BOBOT_LAMA.parent.mkdir(parents=True, exist_ok=True)
    sementara = k.BOBOT_LAMA.with_suffix(".part")
    print(f"Mengunduh {k.URL_LAMA}")
    urllib.request.urlretrieve(k.URL_LAMA, sementara)
    if md5(sementara) != k.MD5_LAMA:
        sementara.unlink()
        raise SystemExit("MD5 bobot LaMa tidak cocok. Unduhan dibuang, coba lagi.")
    sementara.replace(k.BOBOT_LAMA)


if __name__ == "__main__":
    unduh()
    print(f"Bobot siap: {k.BOBOT_LAMA}")
