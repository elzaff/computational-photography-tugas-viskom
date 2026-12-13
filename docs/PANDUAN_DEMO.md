# Panduan live demo

Live demo bernilai 50%. Dosen memberi citra dan mask baru, meminta satu parameter diubah, lalu bertanya tentang kode.

## Sebelum maju

Eksperimen boleh dijalankan di Kaggle, tetapi demo lebih aman di laptop karena dosen memberi berkas di tempat.

1. Jalankan `python scripts/unduh_bobot.py` di rumah. Jangan bergantung pada Wi-Fi kampus.
2. Jalankan `python demo.py foto.jpg --persegi 0.25` sekali dengan internet menyala, supaya bobot LPIPS ikut tersimpan.
3. Matikan internet dan ulangi perintah yang sama. Kalau berhasil, demo aman tanpa jaringan.

## Perintah saat demo

```
python demo.py citra_dosen.jpg mask_dosen.png
```

Gambar perbandingan tersimpan di `results/demo/`. Bila dosen juga memberi citra utuh, tambahkan `--acuan citra_utuh.jpg` untuk menghitung metrik.

| Keadaan | Yang dilakukan |
| --- | --- |
| Area hilang berwarna hitam di mask | tambahkan `--balik-mask` |
| Sisa objek masih terlihat di tepi mask | tambahkan `--dilasi 5` |
| Dosen hanya memberi citra | pakai `--persegi 0.25` |
| Patch SSD terlalu lama | tambahkan `--langkah 2` atau `--sisi 384` |
| Rasio aspek mask ditolak | pastikan mask dibuat dari citra yang sama |

## Parameter yang mungkin diminta

Kolom dugaan berasal dari cara kerja metode. Cocokkan dengan hasil ablation sebelum dipakai menjawab.

| Parameter | Bila diperbesar | Alasan |
| --- | --- | --- |
| `--patch` | struktur besar lebih utuh, detail kecil bisa salah tempat, jumlah langkah pengisian berkurang | konteks pembanding lebih luas, tetapi patch yang benar-benar cocok makin jarang |
| `--langkah` | lebih cepat, pola berulang bisa bergeser | patch sumber lebih sedikit. Pada tes garis berperiode 8 piksel, langkah 1 memulihkan semua piksel, sedangkan langkah 2 salah di 275 dari 3.025 piksel |
| `--radius` | hasil Telea lebih halus dan lebih lambat | lebih banyak tetangga ikut dirata-ratakan |
| `--dilasi` | area yang diisi melebar | sisa tepi objek hilang, tetapi informasi asli ikut terbuang |
| `--sisi` | detail lebih banyak, patch SSD jauh lebih lambat | jumlah piksel kosong dan jumlah patch sumber sama-sama bertambah |

## Pertanyaan yang perlu bisa dijawab

Jawab dengan kalimat sendiri sambil menunjuk baris kodenya.

1. Mengapa piksel bantalan di `patch_ssd.py` tidak dihitung dalam SSD?
   Petunjuk: lihat `dikenal` dan `dalam_citra`.
2. Apa yang terjadi bila urutan pengisian acak, bukan dari tepi?
   Petunjuk: lihat jumlah piksel yang diketahui (`ada`) untuk patch di tengah lubang.
3. Mengapa SSD dijabarkan menjadi tiga suku?
   Petunjuk: lihat `hitung_ssd`.
4. Apakah suku $\sum T^2$ perlu untuk memilih patch terbaik?
   Petunjuk: nilainya sama untuk semua patch sumber.
5. Mengapa kesalahan di tepi bisa merambat ke tengah?
   Petunjuk: patch berikutnya dicocokkan dengan piksel yang baru diisi.
6. Mengapa Telea buram pada lubang 40%?
   Petunjuk: lihat persamaannya di README.
7. Mengapa LaMa sanggup meneruskan pola berulang pada lubang besar?
   Petunjuk: cabang spektral pada Fast Fourier Convolution.
8. Mengapa loss L2 saja menghasilkan gambar buram?
   Petunjuk: rata-rata dari beberapa isi yang sama-sama mungkin.
9. Mengapa PSNR bisa tinggi sementara LPIPS buruk?
   Petunjuk: bandingkan hasil buram dengan tekstur tajam yang bergeser.
10. Mengapa metrik seluruh citra selalu terlihat lebih bagus?
    Petunjuk: hitung bagian citra yang tidak disentuh pada mask 10%.
11. Mengapa waktu LaMa tidak bisa dibandingkan langsung dengan dua metode lain?
    Petunjuk: lihat `results/perangkat.json`.

## Fungsi yang dijelaskan baris per baris di video

`isi_patch_ssd` di [patch_ssd.py](../inpainting/patch_ssd.py). Ini metode wajib dari D2.
