# Logbook

- Nama: Fazle Mawla Wahyuhanda
- NRP: 5054241020
- Kelas: RKA

| No | Tanggal | Yang dicoba | Hasil singkat | Keputusan berikutnya | Bukti |
| --- | --- | --- | --- | --- | --- |
| 1 | 13/12/2026 | Membaca soal CPMK 4, menghitung penugasan NRP, lalu menyiapkan repository dan kode tiga metode. | D1 = 0, D2 = 2, D3 = 0: Telea, LaMa, dan Patch SSD pada square mask 10/25/40%. SSD search versi awal tidak selesai dalam 10 menit. Setelah diubah menjadi matrix multiplication, satu image 512x384 selesai dalam 1,5 sampai 10,5 detik. | Memakai `stride = 1` karena `stride = 2` merusak repeating pattern pada stripe test. | commit `204df01` |
| 2 | 13/12/2026 | Menggabungkan semua kode ke satu notebook dan menjalankannya dengan sample image. | Semua cell berjalan. LaMa dan LPIPS masih memakai model tiruan tanpa pretrained weights. | Memotret 10 lokasi beserta frame NRP, menulis hipotesis, lalu menjalankan notebook di Kaggle. | commit `dd77421` |
| 3 | 13/12/2026 | Memeriksa brief `Tugas_CPMK4_Visi_Komputer_16.pdf` dan pipeline di `5054241020_ImageInpainting.ipynb`, lalu menulis hipotesis awal di `HIPOTESIS.md` sebelum pengambilan foto. | Lima bagian hipotesis selesai diisi dan baris status pengingat dihapus agar pengecekan notebook siap berjalan. Kendala: 10 foto pribadi bersama frame NRP belum dipotret sehingga `data/raw/` masih kosong, posisi mask di `data/photos.csv` masih default `0.5`, serta eksperimen penuh memakai `big-lama.pt` dan AlexNet LPIPS belum dijalankan. | Besok memotret 10 lokasi sesuai `data/photos.csv` bersama frame NRP dengan location tag kamera dimatikan, mengisi `center_x` dan `center_y` sebelum melihat hasil, menjalankan eksperimen penuh di Kaggle atau laptop, lalu mengumpulkan minimal 5 responden survey. | commit `2f520c1` |
| 4 | `[isi]` | `[isi]` | `[isi]` | `[isi]` | `[isi]` |
