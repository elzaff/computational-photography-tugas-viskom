# Logbook

- Nama: Fazle Mawla Wahyuhanda
- NRP: 5054241020
- Kelas: RKA

| No | Tanggal | Yang dicoba | Hasil singkat | Keputusan berikutnya | Bukti |
| --- | --- | --- | --- | --- | --- |
| 1 | 13/12/2026 | Membaca soal CPMK 4, menghitung penugasan NRP, lalu menyiapkan repository dan kode tiga metode. | D1 = 0, D2 = 2, D3 = 0: Telea, LaMa, dan Patch SSD pada square mask 10/25/40%. SSD search versi awal tidak selesai dalam 10 menit. Setelah diubah menjadi matrix multiplication, satu image 512x384 selesai dalam 1,5 sampai 10,5 detik. | Memakai `stride = 1` karena `stride = 2` merusak repeating pattern pada stripe test. | commit `204df01` |
| 2 | 13/12/2026 | Menggabungkan semua kode ke satu notebook dan menjalankannya dengan sample image. | Semua cell berjalan. LaMa dan LPIPS masih memakai model tiruan tanpa pretrained weights. | Memotret 10 lokasi beserta frame NRP, menulis hipotesis, lalu menjalankan notebook di Kaggle. | commit `dd77421` |
| 3 | 13/12/2026 | Memeriksa brief `Tugas_CPMK4_Visi_Komputer_16.pdf` dan pipeline di `5054241020_ImageInpainting.ipynb`, lalu menulis hipotesis awal di `HIPOTESIS.md` sebelum pengambilan foto. | Lima bagian hipotesis selesai diisi dan baris status pengingat dihapus agar pengecekan notebook siap berjalan. Kendala: 10 foto pribadi bersama frame NRP belum dipotret sehingga `data/raw/` masih kosong, posisi mask di `data/photos.csv` masih default `0.5`, serta eksperimen penuh memakai `big-lama.pt` dan AlexNet LPIPS belum dijalankan. | Besok memotret 10 lokasi sesuai `data/photos.csv` bersama frame NRP dengan location tag kamera dimatikan, mengisi `center_x` dan `center_y` sebelum melihat hasil, menjalankan eksperimen penuh di Kaggle atau laptop, lalu mengumpulkan minimal 5 responden survey. | commit `2f520c1` |
| 4 | 14/12/2026, 15.11–15.32 WIB | Memotret delapan adegan beserta frame NRP masing-masing. | Foto rumput, paving, gedung, langit, dinding dan pintu, koridor, tangga, dan meja tersedia. | Lengkapi adegan tulisan dan kain bermotif. | EXIF `DateTimeOriginal`: 15:11:20–15:32:28. |
| 5 | 15/12/2026, 15.05–23.28 WIB | Melengkapi foto tulisan laboratorium dan kain bermotif beserta frame NRP. | Data wajib lengkap: 10 foto dan 10 frame pendamping. | Cocokkan pasangan dan tentukan pusat mask sebelum eksperimen. | EXIF `DateTimeOriginal`: 15:05:18–23:28:14; dua sesi terpisah. |
| 6 | 16/12/2026 | Mengunduh dan mencocokkan 20 JPEG dengan frame pendamping; memeriksa EXIF dan akun Kaggle `elzaff`. | Semua JPEG memiliki waktu pemotretan dan model kamera Galaxy S24 FE. Semua menyimpan GPS; foto asli disimpan lokal. | Siapkan eksperimen Kaggle privat dengan bobot LaMa dan AlexNet LPIPS asli. Run belum dimulai saat entri ini ditulis. | `data/photos.csv`; pasangan lokal di `data/raw/`. |
