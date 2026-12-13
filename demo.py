"""Inpainting satu citra baru, untuk live demo.

    python demo.py foto.jpg mask.png
    python demo.py foto.jpg mask.png --metode patch_ssd --patch 15
    python demo.py foto.jpg --persegi 0.25
"""

import argparse
from pathlib import Path

import cv2
import numpy as np

from inpainting import konfigurasi as k
from inpainting import visual
from inpainting.data import baca_citra, baca_mask, simpan_citra
from inpainting.mask import mask_persegi, terapkan_mask
from inpainting.metode import isi, isi_dan_ukur


def argumen():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    p.add_argument("citra", type=Path)
    p.add_argument("mask", type=Path, nargs="?", help="putih = area yang diisi")
    p.add_argument("--persegi", type=float, metavar="RASIO", help="buat mask persegi, misalnya 0.25")
    p.add_argument("--balik-mask", action="store_true", help="pakai bila area hilang berwarna hitam")
    p.add_argument("--dilasi", type=int, default=0, metavar="PX", help="lebarkan mask sekian piksel")
    p.add_argument("--acuan", type=Path, help="citra asli; bila ada, metrik ikut dihitung")
    p.add_argument("--metode", nargs="+", choices=k.METODE, default=k.METODE)
    p.add_argument("--radius", type=int, default=k.RADIUS_TELEA, help="radius Telea")
    p.add_argument("--patch", type=int, default=k.UKURAN_PATCH, help="ukuran patch SSD, ganjil")
    p.add_argument("--langkah", type=int, default=k.LANGKAH_KANDIDAT, help="jarak antarpatch sumber")
    p.add_argument("--sisi", type=int, default=k.SISI_PANJANG, help="sisi terpanjang; 0 = resolusi asli")
    p.add_argument("--keluar", type=Path, default=Path("results/demo"))
    args = p.parse_args()
    if (args.mask is None) == (args.persegi is None):
        p.error("berikan path mask atau --persegi, salah satu saja")
    return args


def main():
    args = argumen()
    citra = baca_citra(args.citra, args.sisi)
    if args.mask:
        mask = baca_mask(args.mask, citra.shape, args.balik_mask)
    else:
        mask = mask_persegi(citra.shape, args.persegi)
    if args.dilasi > 0:
        mask = cv2.dilate(mask, np.ones((2 * args.dilasi + 1,) * 2, np.uint8))

    luas = (mask > 0).mean()
    print(f"Citra {citra.shape[1]}x{citra.shape[0]}, area hilang {luas:.1%}")
    if luas in (0, 1):
        raise SystemExit("Mask kosong atau menutup seluruh citra. Coba --balik-mask.")
    if luas > 0.6:
        print("Area hilang lebih dari 60%. Bila mask terbalik, tambahkan --balik-mask.")

    acuan = baca_citra(args.acuan, args.sisi) if args.acuan else None
    if args.persegi:
        acuan = citra
    if acuan is not None and acuan.shape != citra.shape:
        raise SystemExit("Ukuran citra acuan berbeda dengan citra masukan.")

    rusak = terapkan_mask(citra, mask)
    if "lama" in args.metode:
        isi("lama", rusak, mask)  # pemanasan, supaya waktu muat model tidak ikut terhitung
    panel = [("Masukan", rusak)]
    for metode in args.metode:
        hasil, detik = isi_dan_ukur(metode, rusak, mask, radius_telea=args.radius,
                                    ukuran_patch=args.patch, langkah=args.langkah)
        simpan_citra(args.keluar / f"{args.citra.stem}_{metode}.png", hasil)
        panel.append((k.LABEL[metode], hasil))
        baris = f"{k.LABEL[metode]:<10} {detik:8.3f} detik"
        if acuan is not None:
            from inpainting.metrik import ukur

            m = ukur(acuan, hasil, mask)
            baris += (f"   PSNR {m['psnr_mask']:.2f} dB   SSIM {m['ssim_mask']:.3f}"
                      f"   LPIPS {m['lpips_mask']:.3f}   (di wilayah mask)")
        print(baris)
    if acuan is not None:
        panel.append(("Asli", acuan))
    tujuan = args.keluar / f"{args.citra.stem}_grid.png"
    visual.grid([(f"mask {luas:.0%}", mask, panel)], tujuan)
    print(f"Grid: {tujuan}")


if __name__ == "__main__":
    main()
