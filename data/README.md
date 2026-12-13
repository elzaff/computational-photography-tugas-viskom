# Data foto

## Yang dipotret

Tiap lokasi dipotret dua kali:

1. Foto bersih untuk eksperimen, misalnya `01_rumput.jpg`.
2. Frame pendamping di lokasi yang sama, berisi kertas bertuliskan NRP `5054241020` dan tanggal hari itu, misalnya `01_rumput_nrp.jpg`.

Semua berkas masuk ke `data/raw/`. Salin lewat kabel USB atau unggah file asli ke Drive. WhatsApp menghapus EXIF.

Foto tidak perlu dirusak atau diedit. `run_all.py` membuat mask persegi 10%, 25%, dan 40% dari foto yang utuh, dan foto asli menjadi acuan metrik.

| Nama berkas | Kategori | Yang diuji |
| --- | --- | --- |
| `01_rumput` | tekstur | tekstur acak |
| `02_bata` | tekstur | pola berulang |
| `03_kain` | tekstur | motif rumit |
| `04_gedung` | struktur | deretan jendela terpotong mask |
| `05_tangga` | struktur | garis berulang |
| `06_koridor` | struktur | garis perspektif |
| `07_langit_atap` | polos | area mulus dan satu tepi tegas |
| `08_dinding_pintu` | polos | area mulus dan tepi lurus |
| `09_meja` | campuran | banyak objek |
| `10_papan_tulisan` | campuran | tulisan |

Daftar ini boleh diganti. Dua syarat dari soal: minimal 2 foto `tekstur` dan minimal 1 foto `struktur`.

## Mengisi `foto.csv`

`pusat_x` dan `pusat_y` mengatur titik pusat mask, dengan nilai 0 (kiri atau atas) sampai 1 (kanan atau bawah). Geser titik ini bila objek penting tidak berada di tengah. Tentukan posisinya sebelum melihat hasil karena memilih posisi setelah melihat hasil membuat perbandingan tidak adil.

## Memeriksa kelengkapan

```
python scripts/cek_data.py
```

Skrip memeriksa jumlah foto, pasangan frame NRP, EXIF, dan kategori, lalu menulis `data/exif.csv`. Skrip juga memberi peringatan bila foto menyimpan koordinat GPS. Matikan tag lokasi di kamera sebelum memotret di kos karena repositori ini bisa dibaca orang lain.

## Data eksternal

Gambar dari internet, dataset, atau AI hanya boleh menjadi pembanding dan namanya wajib diawali `ext_`. `run_all.py` melewati berkas tersebut.

## Survei responden

`run_all.py` membuat satu lembar per foto di `results/survei/`. Hasil tiap metode diberi huruf A, B, dan C dengan urutan acak yang tetap. Tunjukkan lembar itu kepada minimal 5 responden, minta mereka memilih hasil yang paling realistis, lalu catat di `data/survei/suara.csv`:

```
responden,foto,pilihan
R1,01_rumput,B
```

Pakai kode responden, bukan nama asli. Jalankan `run_all.py` sekali lagi untuk membuat `results/survei/rekap.csv`. Jangan perlihatkan `kunci.json` kepada responden.
