# Kerangka presentasi dan video

## Presentasi

Pakai template `IF_PPT_Template_1`, lalu kumpulkan `.pptx` dan `.pdf`. Susunan slide mengikuti soal.

| Slide | Layout | Isi | Sumber |
| --- | --- | --- | --- |
| 1 | Judul Presentasi | Judul topik, subjudul "Track I: Inpainting", nama, NRP, Visi Komputer | |
| 2 | Judul dan Konten | D1 = 0, D2 = 2, D3 = 0 dan metode wajib | README bagian 1 |
| 3 | Gambar dan Konten | Collage 10 foto dan frame NRP | `results/figures/photo_collage.png` |
| 4 | Judul dan Konten | Hipotesis dan tanggal commit | `HIPOTESIS.md` |
| 5 | Judul dan Konten | Teori dan persamaan ketiga metode | Notebook A5 sampai A7 |
| 6 | Gambar | Pipeline: foto, mask, tiga metode, evaluation | |
| 7 | Perbandingan | Tabel metrics dan runtime | `results/summary_ratio.csv` |
| 8 | Gambar | Grid, zoom, dan hasil survey | `results/figures/`, `results/survey/votes_summary.csv` |
| 9 | Judul dan Konten | Grafik ablation dan interpretasi | `results/figures/ablation_*.png` |
| 10 | Perbandingan Tekstual | Hipotesis vs hasil, benar atau salah, mengapa | `HIPOTESIS.md` |
| 11 dan 12 | Gambar dan Konten | Minimal 3 failure case: gambar, penyebab, perbaikan | `results/figures/failure_*.png` |
| 13 | Judul dan Konten | AI Usage Declaration | `AI_DECLARATION.md` |
| 14 | Penutup | Kesimpulan, etika, referensi | Notebook C9 dan Referensi |

## Video (maksimal 8 menit)

Wajah dan suara harus tampil. Pembagian waktu berikut hanya usulan.

| Menit | Isi |
| --- | --- |
| 0.00 sampai 0.45 | Perkenalan dan penugasan NRP |
| 0.45 sampai 1.30 | Foto, frame NRP, dan mask |
| 1.30 sampai 3.30 | Screen recording `demo()`: input, proses, output |
| 3.30 sampai 5.30 | `inpaint_patch_ssd` baris per baris |
| 5.30 sampai 7.00 | Hasil, ablation, dan satu failure case |
| 7.00 sampai 7.45 | Kesimpulan |
