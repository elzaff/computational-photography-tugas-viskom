# Image Inpainting: Telea vs LaMa vs Patch SSD

Repository tugas CPMK 4 (Computational Photography) mata kuliah EA234503 Visi Komputer, Institut Teknologi Sepuluh Nopember. Tiga metode inpainting dibandingkan pada foto yang dipotret sendiri, dengan square mask seluas 10%, 25%, dan 40% image.

> Status: [eksperimen utama Kaggle versi 2](https://www.kaggle.com/code/elzaff/cpmk-4-inpainting-experiment) selesai dengan bobot pretrained LaMa dan AlexNet LPIPS. Evaluasi mencakup 90 kombinasi foto, rasio mask, dan metode. Survei visual memperoleh 18 respons lengkap per 22 Desember 2026.

| Nama | Fazle Mawla Wahyuhanda |
| --- | --- |
| NRP | `5054241020` |
| Kelas | RKA |
| Notebook | [5054241020_ImageInpainting.ipynb](5054241020_ImageInpainting.ipynb) |
| Video demo | [CPMK 4: Image Inpainting (YouTube)](https://youtu.be/McepSLjh5qY) |

## 1. Penugasan NRP

| Digit | Nilai | Aturan | Penugasan |
| --- | ---: | --- | --- |
| D1 | 0 | genap | Track I: Inpainting, dengan Telea dan LaMa sebagai baseline |
| D2 | 2 | 2 mod 3 = 2 | Metode ketiga: patch-based inpainting buatan sendiri (SSD search, fill dari tepi ke dalam) |
| D3 | 0 | 0 mod 3 = 0 | Square mask 10%, 25%, dan 40% |

## 2. Cara menjalankan

### Kaggle

Run versi 2 memakai salinan notebook yang membaca dataset privat yang sudah diekstrak oleh Kaggle. Tautan run ada di atas. Notebook di repo tetap menjadi sumber kode eksperimen; jalankan versi repo secara lokal dengan `python run_all.py`.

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

Sepuluh foto dipotret pada 14–15 Desember 2026 dengan Galaxy S24 FE. Tiap foto dipasangkan dengan satu frame pendamping. JPEG asli menyimpan GPS, jadi tidak ikut commit ini. Letakkan foto dan frame di `data/raw/`; notebook menghasilkan ringkasan EXIF tanpa koordinat di `data/exif.csv`. Nama berkas mengikuti [`data/photos.csv`](data/photos.csv): misalnya `01_rumput.jpg` dan frame pendamping `01_rumput_nrp.jpg` dengan NRP dan tanggal. Kolom `center_x` dan `center_y` menentukan pusat mask pada skala 0–1; 0 berarti kiri atau atas.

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

### Hasil kuantitatif

Rata-rata 10 foto per baris. PSNR (dB) dan SSIM lebih tinggi lebih baik; LPIPS lebih rendah lebih baik. CSV lengkap dengan simpangan baku (`results/summary_ratio.csv`, lokal) · Grafik per rasio (`results/figures/metrics_vs_ratio.png`, lokal).

| Mask | Metode | PSNR mask | SSIM mask | LPIPS mask | PSNR penuh | SSIM penuh | LPIPS penuh | Waktu (detik) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 10% | Telea | 15.7125 | 0.3242 | 0.7611 | 25.7260 | 0.9315 | 0.1016 | 0.0349 |
| 10% | LaMa | 15.8768 | 0.3537 | 0.3539 | 25.8903 | 0.9345 | 0.0452 | 0.4023 |
| 10% | Patch SSD | 13.0468 | 0.2346 | 0.5223 | 23.0603 | 0.9221 | 0.0683 | 7.8114 |
| 25% | Telea | 14.9817 | 0.3541 | 0.7771 | 20.9906 | 0.8366 | 0.2362 | 0.0820 |
| 25% | LaMa | 15.6330 | 0.3672 | 0.4346 | 21.6419 | 0.8401 | 0.1264 | 0.4493 |
| 25% | Patch SSD | 12.8287 | 0.2553 | 0.5644 | 18.8376 | 0.8111 | 0.1702 | 15.7064 |
| 40% | Telea | 14.8720 | 0.3787 | 0.7847 | 18.8649 | 0.7505 | 0.3594 | 0.1296 |
| 40% | LaMa | 15.4288 | 0.3790 | 0.4991 | 19.4216 | 0.7508 | 0.2189 | 0.2960 |
| 40% | Patch SSD | 13.2168 | 0.2703 | 0.5706 | 17.2097 | 0.7063 | 0.2610 | 18.3327 |

LaMa mencatat rata-rata terbaik pada ketiga metrik di setiap rasio. Keunggulannya terhadap Telea di SSIM mask 40% hanya 0.0003. Pada tingkat foto-mask, LaMa menang di 26 dari 30 perbandingan LPIPS mask; Patch SSD menang di tiga dan Telea satu. Angka ini mendeskripsikan 10 foto yang diuji, bukan jaminan pada foto lain.

Telea paling cepat pada konfigurasi ini. Pada mask 40%, rata-ratanya 0.1296 detik, dibanding 0.2960 detik untuk LaMa dan 18.3327 detik untuk Patch SSD. Telea dan Patch SSD berjalan di CPU, LaMa di Tesla T4, jadi ini perbandingan waktu pada konfigurasi yang dipakai, bukan tolok ukur perangkat yang setara. Lihat konfigurasi eksperimen (`results/environment.json`, lokal).

### Hasil visual

Pada paving (`02_bata`, mask 40%), Telea mengaburkan garis sambungan. LaMa meneruskan sebagian pola tetapi menghilangkan benda putih pada foto asli. Patch SSD mempertahankan sebagian tekstur permukaan, dengan sambungan yang bergeser. Pada koridor (`06_koridor`, mask 40%), Patch SSD menyalin potongan struktur dengan arah yang tidak menyambung. LaMa lebih mengikuti perspektif ubin, tetapi garis atap dan detail di kejauhan tidak pulih persis.

**Skor piksel yang lebih tinggi tidak menjamin tekstur pulih.** Pada rumput dengan mask 25%, Telea unggul atas LaMa di PSNR mask (19.7583 vs 17.9242 dB) dan SSIM mask (0.1366 vs 0.0771), tetapi LPIPS mask Telea jauh lebih buruk (1.1887 vs 0.4025). Pada zoom, warna hijau masih mendekati foto asli, tetapi bilah rumput diganti bidang buram. PSNR mengukur selisih piksel, sedangkan SSIM menilai statistik lokal dan tidak menguji apakah bilah rumput berhasil direkonstruksi. PSNR seluruh gambar Telea mencapai 25.7672 dB karena area di luar mask tetap identik; ukuran itu tidak menggambarkan kualitas isian saja.

### Survei

Sebanyak 18 responden menilai 10 foto dengan mask 25% (180 pilihan) dan empat kasus object removal opsional (72 pilihan). Posisi metode A/B/C diacak per foto. Rekap wajib dan tambahan dipisahkan.

| Metode | Mask persegi 25% | Object removal |
| --- | ---: | ---: |
| LaMa | 139 (77,2%) | 57 (79,2%) |
| Patch SSD | 39 (21,7%) | 15 (20,8%) |
| Telea | 2 (1,1%) | 0 (0%) |

Patch SSD dipilih pada kain dan tangga (masing-masing 12 dari 18) serta rumput (11 dari 18). Pada rumput, LPIPS mask justru lebih rendah untuk LaMa (0.4025 vs 0.4666). Pada uji tambahan, LaMa dipilih semua responden untuk penghapusan tas (18–0); untuk paving, LaMa unggul tipis atas Patch SSD (10–8). Angka ini mendeskripsikan pilihan responden, bukan hasil uji signifikansi. [Suara anonim bagian wajib](data/survey/votes.csv).

### Ablation

Kedua ablation memakai mask 25% pada 10 foto yang sama.

- **Patch SSD:** `patch_size=21` memberi LPIPS mask terendah (0.5469), sedangkan `15` memberi PSNR mask tertinggi (13.0263 dB). `9` menghasilkan LPIPS mask 0.5644. Nilai 21 layak diuji pada foto baru; hasil ini belum menunjukkan keunggulan di rasio lain. Data (`results/ablation_patch_size.csv`, lokal) · Grafik (`results/figures/ablation_patch_size.png`, lokal).
- **Telea:** `radius=1` memberi LPIPS mask terendah (0.7104) dan waktu terpendek (0.0130 detik). `30` memberi PSNR mask tertinggi (15.2603 dB), tetapi LPIPS mask naik ke 0.8100 dan waktu ke 2.6433 detik. Radius terbaik bergantung pada metrik yang diprioritaskan. Data (`results/ablation_telea_radius.csv`, lokal) · Grafik (`results/figures/ablation_telea_radius.png`, lokal).

**Cek eksternal Patch SSD (di luar eksperimen utama).** Uji lokal `patch_size=9` vs `21` pada sampel `ext_brick` dan `ext_camera` dari scikit-image, berukuran 256 × 256 piksel. Kedua ukuran patch memakai mask persegi 25% yang sama per gambar dan `stride=1`. Pada bata, ukuran 21 menghasilkan sambungan yang terlihat lebih teratur dan SSIM mask lebih tinggi (0.3701 vs 0.3388), tetapi PSNR mask sedikit turun (17.8916 vs 18.0228 dB). Pada foto kamera dan tripod, ukuran 9 unggul pada kedua metrik mask, tetapi kedua ukuran gagal memulihkan objek asli. LPIPS tidak diukur dalam cek ini. Dua sampel eksternal ini tidak cukup untuk mengganti nilai bawaan `9`.

### Hipotesis vs hasil

Urutan rata-rata LPIPS mask pada semua rasio sesuai prediksi: LaMa, Patch SSD, lalu Telea. Prediksi per kategori tidak sepenuhnya cocok. Pada kategori tekstur, Telea unggul di PSNR mask (16.9724 dB), tetapi LaMa unggul di LPIPS mask (0.4719 vs 0.5196 untuk Patch SSD dan 0.9752 untuk Telea). LaMa juga memberi rata-rata LPIPS terendah pada kategori struktur, halus, dan campuran. LaMa juga paling banyak dipilih dalam survei wajib, tetapi Patch SSD unggul pada tiga foto.

## 6. Kasus gagal

Bukti visual lokal: `results/figures/failure_zoom.png` (Zoom tiga kasus: rumput buram, kusen terpotong, dan teks yang hilang).

| Foto, mask, metode | LPIPS mask | Artefak dan dugaan penyebab | Perbaikan yang bisa diuji |
| --- | ---: | --- | --- |
| Rumput, 25%, Telea | 1.1887 | Bilah rumput hilang dan warna dari tepi membentuk sapuan; rata-rata lokal tidak menyalin detail tekstur. | Gunakan metode berbasis patch pada tekstur; bandingkan dengan radius Telea yang lebih kecil. |
| Dinding dan pintu, 25%, Patch SSD | 0.6667 | Kusen oranye putus dan fragmen jendela tersalin ke area dinding; SSD warna lokal tidak menjamin kesinambungan struktur. | Bandingkan dengan varian yang memprioritaskan tepi bergradien kuat saat menentukan urutan isi. |
| Tulisan laboratorium, 40%, LaMa | 0.5914 | Huruf di dalam mask diganti dinding biru yang tampak wajar. Konteks tersisa tidak cukup untuk menentukan teks asli. | Jika teks harus sama persis, gunakan foto referensi lain atau transkripsi yang diketahui; jangan menebak isi teks. |

Daftar kandidat kasus gagal (`results/failure_candidates.csv`, lokal).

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
```

Dokumen proses: [HIPOTESIS.md](HIPOTESIS.md), [LOGBOOK.md](LOGBOOK.md), [AI_DECLARATION.md](AI_DECLARATION.md). Daftar referensi ada di akhir notebook.
