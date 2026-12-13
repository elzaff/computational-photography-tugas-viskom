# Kerangka presentasi dan video

## Presentasi

Pakai template `IF_PPT_Template_1`, lalu kumpulkan `.pptx` dan `.pdf`. Susunan slide mengikuti soal.

| Slide | Layout | Isi | Sumber |
| --- | --- | --- | --- |
| 1 | Judul Presentasi | Judul topik, subjudul "Track I: Inpainting", nama, NRP, Visi Komputer | |
| 2 | Judul dan Konten | D1 = 0, D2 = 2, D3 = 0 dan metode wajib | README bagian 1 |
| 3 | Gambar dan Konten | Kolase 10 foto dan frame NRP | `data/raw/` |
| 4 | Judul dan Konten | Hipotesis dan tanggal commit | `HIPOTESIS.md` |
| 5 | Judul dan Konten | Teori dan persamaan ketiga metode | README bagian 4 |
| 6 | Gambar | Pipeline: foto, mask, tiga metode, evaluasi | |
| 7 | Perbandingan | Tabel metrik dan waktu | `results/ringkasan_rasio.csv` |
| 8 | Gambar | Grid, zoom, dan hasil survei | `results/figures/`, `results/survei/rekap.csv` |
| 9 | Judul dan Konten | Grafik ablation dan interpretasi | `results/figures/ablation_*.png` |
| 10 | Perbandingan Tekstual | Hipotesis dan hasil, benar atau salah, mengapa | `HIPOTESIS.md` |
| 11 dan 12 | Gambar dan Konten | Minimal 3 kasus gagal: gambar, penyebab, perbaikan | README bagian 7 |
| 13 | Judul dan Konten | Deklarasi AI | `AI_DECLARATION.md` |
| 14 | Penutup | Kesimpulan, etika, referensi | README bagian 8 dan 10 |

## Video (maksimal 8 menit)

Wajah dan suara harus tampil. Pembagian waktu berikut hanya usulan.

| Menit | Isi |
| --- | --- |
| 0.00 sampai 0.45 | Perkenalan dan penugasan NRP |
| 0.45 sampai 1.30 | Foto, frame NRP, dan mask |
| 1.30 sampai 3.30 | Rekaman layar `demo.py`: masukan, proses, keluaran |
| 3.30 sampai 5.30 | `isi_patch_ssd` baris per baris |
| 5.30 sampai 7.00 | Hasil, ablation, dan satu kasus gagal |
| 7.00 sampai 7.45 | Kesimpulan |
