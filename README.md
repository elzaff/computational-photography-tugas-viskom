# Image Inpainting: Telea, LaMa, dan Patch SSD

Repositori tugas CPMK 4 (Computational Photography) mata kuliah EA234503 Visi Komputer, Institut Teknologi Sepuluh Nopember. Tiga metode inpainting dibandingkan pada foto yang dipotret sendiri, dengan area hilang berbentuk persegi seluas 10%, 25%, dan 40% citra.

> Status: kode siap dan lolos tes tanpa bobot pretrained. LaMa dan LPIPS dengan bobot asli belum dijalankan. Foto, hipotesis, dan hasil eksperimen belum ada. Bagian bertanda `[isi]` dilengkapi setelah eksperimen.

| Nama | Fazle Mawla Wahyuhanda |
| --- | --- |
| NRP | `5054241020` |
| Kelas | RKA |
| Video demo | `[isi tautan]` |

## 1. Penugasan NRP

| Digit | Nilai | Aturan | Penugasan |
| --- | ---: | --- | --- |
| D1 | 0 | genap | Track I: Inpainting, dengan Telea dan LaMa sebagai baseline |
| D2 | 2 | 2 mod 3 = 2 | Metode ketiga: patch-based buatan sendiri (SSD, dari tepi ke dalam) |
| D3 | 0 | 0 mod 3 = 0 | Mask persegi 10%, 25%, dan 40% |

## 2. Cara menjalankan

Diuji dengan Python 3.12. Tanpa GPU kode tetap berjalan, dan LaMa memakai CPU.

```
git clone https://github.com/elzaff/computational-photography-tugas-viskom.git
cd computational-photography-tugas-viskom
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python run_all.py
```

`run_all.py` membaca `data/raw/`, mengunduh bobot LaMa bila belum ada (sekitar 200 MB), lalu menulis semua tabel dan gambar ke `results/`. LPIPS juga mengunduh bobot AlexNet saat pertama kali dipakai. Untuk memakai GPU NVIDIA, pasang PyTorch versi CUDA sesuai [petunjuk resminya](https://pytorch.org/get-started/locally/).

Untuk menjalankan di Kaggle, unggah [notebooks/run_kaggle.ipynb](notebooks/run_kaggle.ipynb) dan ikuti persiapan di sel pertamanya.

Satu citra baru dengan mask dari luar:

```
python demo.py foto.jpg mask.png
python demo.py foto.jpg mask.png --metode patch_ssd --patch 15
python demo.py foto.jpg --persegi 0.25
```

Putih pada mask berarti area yang diisi. Pilihan lain ada di `python demo.py --help`.

Tes cepat:

```
python -m pytest
```

## 3. Data

Foto dipotret sendiri di `[isi lokasi]` memakai `[isi kamera]`. Tiap foto punya frame pendamping berisi NRP dan tanggal. Metadata EXIF dirangkum di `data/exif.csv`, sedangkan ketentuan lengkap dan cara memberi nama berkas ada di [data/README.md](data/README.md).

Pernyataan izin: `[isi salah satu: "Tidak ada orang lain yang dapat dikenali di foto", atau nama foto beserta pernyataan izin dari orang yang terlihat]`

## 4. Metode

Citra diperkecil sampai sisi terpanjangnya 512 piksel. Area hilang ditimpa putih sebelum masuk ke metode sehingga isi aslinya tidak ikut terbaca. Ketiga metode menerima citra dan mask yang sama.

| Metode | Cara kerja | Sumber isi | Kode |
| --- | --- | --- | --- |
| Telea | Fast Marching Method: piksel dari tepi ke dalam diisi rata-rata berbobot tetangganya | piksel di sekitar tepi lubang | `isi_telea` di [metode.py](inpainting/metode.py) |
| LaMa | Jaringan konvolusi Fourier yang dilatih pada Places | pola yang dipelajari saat pelatihan, ditambah konteks seluruh citra | `isi_lama` di [metode.py](inpainting/metode.py) |
| Patch SSD | Menyalin patch paling mirip, dari tepi ke dalam | bagian lain dari citra yang sama | [patch_ssd.py](inpainting/patch_ssd.py) |

### Telea

Piksel $p$ di tepi lubang dihitung dari tetangga $q$ yang sudah diketahui dalam radius $\varepsilon$:

$$I(p) = \frac{\sum_{q \in B_\varepsilon(p)} w(p,q)\,[I(q) + \nabla I(q)\cdot(p-q)]}{\sum_{q \in B_\varepsilon(p)} w(p,q)}$$

Bobot $w$ membesar untuk tetangga yang dekat, searah garis normal tepi, dan berada pada kontur jarak yang sama. Rata-rata ini tidak mengenal tekstur sehingga lubang besar cenderung menjadi kabur.

### LaMa

LaMa memakai Fast Fourier Convolution. Satu cabangnya mengolah spektrum frekuensi citra, jadi setiap lapisan melihat seluruh citra sejak awal. Loss pelatihannya menggabungkan adversarial loss, feature matching pada diskriminator, high receptive field perceptual loss, dan gradient penalty.

Context Encoder (Pathak dkk., 2016) memberi pembanding tentang peran loss. Loss rekonstruksi L2 dipadukan dengan adversarial loss:

$$\mathcal{L} = \lambda_{rec}\,\mathcal{L}_{L2} + \lambda_{adv}\,\mathcal{L}_{adv}$$

Saat beberapa isi sama-sama masuk akal, L2 paling kecil dicapai oleh rata-ratanya, dan rata-rata itu terlihat buram. Adversarial loss menekan hasil buram tersebut karena diskriminator mudah mengenalinya. LaMa tidak memakai L2 di dalam area mask dan mengandalkan perceptual loss.

### Patch SSD

Untuk patch target $T$ dengan himpunan piksel yang sudah diketahui $K$, patch sumber terbaik adalah

$$S^* = \arg\min_{S} \sum_{i \in K} \lVert S_i - T_i \rVert^2$$

1. Transformasi jarak memberi urutan pengisian dari lapisan terluar ke pusat lubang.
2. Di tiap langkah, SSD dihitung terhadap semua patch sumber yang tidak menyentuh lubang.
3. Piksel kosong pada target diisi dari $S^*$, lalu ditandai sebagai diketahui.

SSD dijabarkan menjadi $\sum S^2 - 2\sum ST + \sum T^2$ supaya bisa dihitung dengan perkalian matriks. Parameter bawaan: patch 9x9 dan jarak antarpatch sumber 1 piksel.

## 5. Evaluasi

Metrik dihitung terhadap foto asli, di wilayah mask dan di seluruh citra. Nilai seluruh citra ikut terangkat oleh piksel yang memang tidak disentuh, jadi perbandingan metode di laporan ini bertumpu pada nilai di wilayah mask.

| Metrik | Arah | Yang diukur |
| --- | --- | --- |
| PSNR | tinggi lebih baik | selisih kuadrat per piksel |
| SSIM | tinggi lebih baik | kemiripan struktur lokal |
| LPIPS (AlexNet) | rendah lebih baik | jarak fitur jaringan, lebih dekat ke penilaian manusia |
| Waktu | rendah lebih baik | detik per citra, tanpa waktu memuat model |

Telea dan patch SSD berjalan di CPU, sedangkan LaMa memakai GPU bila tersedia. Perangkatnya tercatat di `results/perangkat.json`.

## 6. Hasil

### Tabel kuantitatif

`[isi dari results/ringkasan_rasio.csv]`

| Rasio | Metode | PSNR mask | SSIM mask | LPIPS mask | PSNR citra | SSIM citra | LPIPS citra | Detik |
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

`[isi grafik results/figures/metrik_vs_rasio.png dan interpretasinya]`

### Perbandingan visual

`[isi 2 sampai 3 grid dari results/figures/grid_*.png]`

### Survei responden

`[isi dari results/survei/rekap.csv: jumlah responden dan suara per metode]`

### Ablation

`[isi results/figures/ablation_ukuran_patch.png, ablation_radius_telea.png, dan interpretasinya]`

### Hipotesis dan hasil

`[isi ringkasan dari HIPOTESIS.md]`

## 7. Kasus gagal

Kandidat diambil dari `results/kandidat_gagal.csv`, yaitu tiga nilai LPIPS terburuk untuk tiap metode.

| Kasus | Foto, rasio, metode | Yang terlihat | Penyebab menurut teori | Usulan perbaikan |
| --- | --- | --- | --- | --- |
| 1 | `[isi]` | `[isi]` | `[isi]` | `[isi]` |
| 2 | `[isi]` | `[isi]` | `[isi]` | `[isi]` |
| 3 | `[isi]` | `[isi]` | `[isi]` | `[isi]` |

## 8. Etika

`[isi: inpainting dapat menghapus orang atau barang bukti dari foto; jelaskan batas pemakaian dan perlunya memberi tahu bahwa foto sudah diubah]`

## 9. Struktur repositori

```
run_all.py               semua eksperimen dalam satu perintah
demo.py                  satu citra dan mask baru, untuk live demo
inpainting/
  konfigurasi.py         semua parameter
  data.py                membaca foto, mask, dan foto.csv
  mask.py                mask persegi
  metode.py              Telea, LaMa, dan pengukur waktu
  patch_ssd.py           patch-based buatan sendiri
  metrik.py              PSNR, SSIM, LPIPS
  visual.py              grid, zoom, dan grafik
  survei.py              lembar survei dan rekap suara
scripts/
  cek_data.py            memeriksa kelengkapan foto
  unduh_bobot.py         mengunduh bobot LaMa
notebooks/
  run_kaggle.ipynb       menjalankan run_all.py di Kaggle
tests/                   tes tanpa bobot pretrained
data/                    foto asli, foto.csv, dan jawaban survei
results/                 keluaran run_all.py
docs/                    panduan demo dan kerangka presentasi
```

Catatan proses: [HIPOTESIS.md](HIPOTESIS.md), [LOGBOOK.md](LOGBOOK.md), [AI_DECLARATION.md](AI_DECLARATION.md).

## 10. Referensi

1. A. Telea, "An Image Inpainting Technique Based on the Fast Marching Method," *Journal of Graphics Tools*, 2004.
2. R. Suvorov dkk., "Resolution-robust Large Mask Inpainting with Fourier Convolutions," *WACV*, 2022. <https://arxiv.org/abs/2109.07161>
3. A. Criminisi, P. Pérez, dan K. Toyama, "Region Filling and Object Removal by Exemplar-Based Image Inpainting," *IEEE Transactions on Image Processing*, 2004.
4. D. Pathak dkk., "Context Encoders: Feature Learning by Inpainting," *CVPR*, 2016. <https://arxiv.org/abs/1604.07379>
5. R. Zhang dkk., "The Unreasonable Effectiveness of Deep Features as a Perceptual Metric," *CVPR*, 2018. <https://arxiv.org/abs/1801.03924>
