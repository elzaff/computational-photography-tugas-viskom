# Image Inpainting: Telea vs LaMa vs Patch SSD

Repository tugas CPMK 4 (Computational Photography) mata kuliah EA234503 Visi Komputer, Institut Teknologi Sepuluh Nopember. Tiga metode inpainting dibandingkan pada foto yang dipotret sendiri, dengan square mask seluas 10%, 25%, dan 40% image.

> Status: hipotesis sudah ditulis sebelum eksperimen. Sepuluh pasang foto dan frame NRP sudah dicocokkan dan disimpan lokal. Eksperimen memakai bobot asli LaMa dan LPIPS belum selesai.

| Nama | Fazle Mawla Wahyuhanda |
| --- | --- |
| NRP | `5054241020` |
| Kelas | RKA |
| Notebook | [5054241020_ImageInpainting.ipynb](5054241020_ImageInpainting.ipynb) |
| Video demo | `[isi link]` |

## 1. Penugasan NRP

| Digit | Nilai | Aturan | Penugasan |
| --- | ---: | --- | --- |
| D1 | 0 | genap | Track I: Inpainting, dengan Telea dan LaMa sebagai baseline |
| D2 | 2 | 2 mod 3 = 2 | Metode ketiga: patch-based inpainting buatan sendiri (SSD search, fill dari tepi ke dalam) |
| D3 | 0 | 0 mod 3 = 0 | Square mask 10%, 25%, dan 40% |

## 2. Cara menjalankan

### Kaggle

Upload notebook ke Kaggle, ikuti persiapan di bagian A1, lalu Run All.

### Laptop

Diuji dengan Python 3.12. Tanpa GPU, LaMa berjalan di CPU.

```
git clone https://github.com/elzaff/computational-photography-tugas-viskom.git
cd computational-photography-tugas-viskom
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python run_all.py
```

Semua kode ada di notebook. `run_all.py` hanya mengeksekusi notebook itu dari awal sampai akhir, sesuai ketentuan soal bahwa satu perintah mereproduksi semua tabel dan figure.

Pretrained weights LaMa (sekitar 200 MB) dan AlexNet untuk LPIPS diunduh otomatis saat pertama kali dipakai. Untuk memakai GPU NVIDIA, pasang PyTorch versi CUDA sesuai [petunjuk resminya](https://pytorch.org/get-started/locally/).

### Image baru

Jalankan cell bagian A, lalu panggil `demo()` di bagian B:

```python
demo("image.jpg", "mask.png")
demo("image.jpg", "mask.png", methods=("patch_ssd",), patch_size=15)
```

## 3. Dataset

Sepuluh foto dipotret pada 14–15 Desember 2026 dengan Galaxy S24 FE. Tiap foto dipasangkan dengan satu frame pendamping. JPEG asli menyimpan GPS, jadi tidak ikut commit ini. Letakkan foto dan frame di `data/raw/`; notebook menghasilkan ringkasan EXIF tanpa koordinat di `data/exif.csv`. Nama berkas dan lokasi pusat mask mengikuti [data/README.md](data/README.md) dan [`data/photos.csv`](data/photos.csv).

Pernyataan izin: `[isi salah satu: "Tidak ada orang lain yang dapat dikenali di foto", atau nama foto beserta pernyataan izin dari orang yang terlihat]`

`[isi gambar results/figures/photo_collage.png]`

## 4. Metode

| Metode | Cara kerja | Sumber isi |
| --- | --- | --- |
| Telea | Fast Marching Method, pixel dari tepi ke dalam diisi weighted average neighbor | pixel di sekitar hole boundary |
| LaMa | Fast Fourier Convolution yang dilatih pada Places | pattern dari training data dan context seluruh image |
| Patch SSD | menyalin patch dengan SSD terkecil, dari tepi ke dalam | known region di image yang sama |

Persamaan, kode, dan penjelasan tiap tahap ada di bagian A5 sampai A7 notebook.

## 5. Hasil

### Quantitative result

`[isi dari results/summary_ratio.csv]`

| Ratio | Metode | PSNR mask | SSIM mask | LPIPS mask | PSNR full | SSIM full | LPIPS full | Runtime (s) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 10% | Telea | | | | | | | |
| 10% | LaMa | | | | | | | |
| 10% | Patch SSD | | | | | | | |
| 25% | Telea | | | | | | | |
| 25% | LaMa | | | | | | | |
| 25% | Patch SSD | | | | | | | |
| 40% | Telea | | | | | | | |
| 40% | LaMa | | | | | | | |
| 40% | Patch SSD | | | | | | | |

`[isi results/figures/metrics_vs_ratio.png dan interpretasinya]`

### Qualitative result

`[isi 2 sampai 3 grid dari results/figures/grid_*.png]`

### Survey

`[isi dari results/survey/votes_summary.csv: jumlah responden dan vote per metode]`

### Ablation

`[isi results/figures/ablation_patch_size.png, ablation_telea_radius.png, dan interpretasinya]`

### Hipotesis vs hasil

`[isi ringkasan dari HIPOTESIS.md]`

## 6. Failure case

Kandidatnya ada di `results/failure_candidates.csv`, yaitu tiga LPIPS terburuk untuk tiap metode.

| Case | Foto, ratio, metode | Yang terlihat | Penyebab menurut teori | Usulan perbaikan |
| --- | --- | --- | --- | --- |
| 1 | `[isi]` | `[isi]` | `[isi]` | `[isi]` |
| 2 | `[isi]` | `[isi]` | `[isi]` | `[isi]` |
| 3 | `[isi]` | `[isi]` | `[isi]` | `[isi]` |

## 7. Etika

`[isi: inpainting bisa menghapus orang atau barang bukti dari foto; jelaskan batas pemakaian dan perlunya memberi tahu bahwa foto sudah diubah]`

## 8. Struktur repository

```
5054241020_ImageInpainting.ipynb   semua kode, penjelasan, dan hasil
run_all.py                         menjalankan notebook dengan satu perintah
requirements.txt
data/
  raw/                             foto asli dan frame NRP
  photos.csv                       category dan mask center tiap foto
  survey/votes.csv                 jawaban responden
results/                           tabel dan figure dari notebook
weights/                           pretrained weights, tidak di-commit
docs/                              panduan live demo dan kerangka presentasi
```

Dokumen proses: [HIPOTESIS.md](HIPOTESIS.md), [LOGBOOK.md](LOGBOOK.md), [AI_DECLARATION.md](AI_DECLARATION.md). Daftar referensi ada di akhir notebook.
