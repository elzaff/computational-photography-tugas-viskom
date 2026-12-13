# Dataset

## Yang dipotret

Tiap lokasi dipotret dua kali:

1. Foto bersih untuk eksperimen, misalnya `01_rumput.jpg`.
2. Frame NRP di lokasi yang sama, berisi kertas bertuliskan `5054241020` dan tanggal hari itu, misalnya `01_rumput_nrp.jpg`.

Semua file masuk ke `data/raw/`. Salin lewat kabel USB atau upload file asli ke Drive. WhatsApp menghapus EXIF.

Foto tidak perlu dirusak atau diedit. Notebook membuat square mask 10%, 25%, dan 40% dari foto yang utuh, dan foto asli menjadi ground truth.

| File name | Category | Yang diuji |
| --- | --- | --- |
| `01_rumput` | texture | random texture |
| `02_bata` | texture | repeating pattern |
| `03_kain` | texture | motif rumit |
| `04_gedung` | structure | deretan jendela terpotong mask |
| `05_tangga` | structure | garis berulang |
| `06_koridor` | structure | garis perspective |
| `07_langit_atap` | smooth | area polos dan satu edge tegas |
| `08_dinding_pintu` | smooth | area polos dan edge lurus |
| `09_meja` | mixed | banyak objek |
| `10_papan_tulisan` | mixed | teks |

Daftar ini boleh diganti. Dua syarat dari soal: minimal 2 foto `texture` dan minimal 1 foto `structure`.

## Mengisi `photos.csv`

`center_x` dan `center_y` mengatur mask center, dari 0 (kiri atau atas) sampai 1 (kanan atau bawah). Geser titik ini bila objek penting tidak berada di tengah. Tentukan posisinya sebelum melihat hasil. Posisi yang dipilih setelah melihat hasil membuat perbandingan tidak adil.

## Pemeriksaan

Bagian C1 di notebook memeriksa jumlah foto, pasangan frame NRP, EXIF, dan category, lalu menulis `data/exif.csv`. Eksperimen berhenti bila ada syarat yang belum terpenuhi.

Matikan location tag di kamera sebelum memotret di kos. Koordinat GPS di EXIF bisa dibaca siapa pun setelah repository menjadi public.

## External data

Image dari internet, dataset publik, atau AI hanya boleh menjadi pembanding dan namanya wajib diawali `ext_`. Notebook melewati file tersebut.

## Survey responden

Notebook membuat satu sheet per foto di `results/survey/`. Output tiap metode diberi label A, B, dan C dalam urutan acak. Minta minimal 5 responden memilih output yang paling realistis, lalu catat di `data/survey/votes.csv`:

```
respondent,photo,choice
R1,01_rumput,B
```

Pakai kode responden, bukan nama asli. Jangan perlihatkan `key.json` kepada responden.
