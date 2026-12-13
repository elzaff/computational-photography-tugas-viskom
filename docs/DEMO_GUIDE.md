# Panduan live demo

Live demo bernilai 50%. Dosen memberi image dan mask baru, meminta satu parameter diubah, lalu bertanya tentang kode.

## Sebelum maju

Eksperimen boleh dijalankan di Kaggle, tetapi demo lebih aman di laptop karena dosen memberi file di tempat.

1. Di rumah, jalankan bagian A dan B notebook di laptop dengan internet menyala. Pretrained weights LaMa dan AlexNet akan tersimpan.
2. Matikan internet, restart kernel, lalu jalankan bagian A dan B sekali lagi. Kalau berhasil, demo aman tanpa jaringan.
3. Sebelum giliran demo, jalankan bagian A lebih dulu supaya tinggal memanggil `demo()`.

## Saat demo

```python
demo("image_dosen.jpg", "mask_dosen.png")
```

| Keadaan | Yang dilakukan |
| --- | --- |
| Hole berwarna hitam di mask | `invert_mask=True` |
| Sisa objek masih terlihat di tepi mask | `dilate=5` |
| Dosen hanya memberi image | `square=0.25` tanpa mask path |
| Dosen memberi image utuh | `reference="original.jpg"` untuk menghitung metrics |
| Patch SSD terlalu lama | `stride=2` atau `max_side=384` |
| Aspect ratio mask ditolak | pastikan mask dibuat dari image yang sama |

## Parameter yang mungkin diminta

Dugaan di tabel ini berasal dari cara kerja metode. Cocokkan dengan hasil ablation sebelum dipakai menjawab.

| Parameter | Bila diperbesar | Alasan |
| --- | --- | --- |
| `patch_size` | structure besar lebih utuh, detail kecil bisa salah tempat | context lebih luas, tetapi source patch yang benar-benar cocok makin jarang |
| `stride` | lebih cepat, repeating pattern bisa bergeser | source patch lebih sedikit. Pada stripe test, stride 1 memulihkan semua pixel, sedangkan stride 2 salah di 275 dari 3.025 pixel |
| `telea_radius` | output Telea lebih smooth dan lebih lambat | lebih banyak neighbor ikut dirata-ratakan |
| `dilate` | area yang diisi melebar | sisa edge objek hilang, tetapi informasi asli ikut terbuang |
| `max_side` | detail lebih banyak, Patch SSD jauh lebih lambat | jumlah hole pixel dan source patch sama-sama bertambah |

## Pertanyaan yang perlu bisa dijawab

Jawab dengan kalimat sendiri sambil menunjuk baris kodenya.

1. Mengapa padding di `inpaint_patch_ssd` tidak dihitung dalam SSD?
   Petunjuk: lihat `known` dan `inside`.
2. Apa yang terjadi bila fill order acak, bukan dari tepi?
   Petunjuk: lihat jumlah known pixel (`target_known`) untuk patch di tengah hole.
3. Mengapa SSD dijabarkan menjadi tiga suku?
   Petunjuk: lihat `compute_ssd`.
4. Apakah suku $\sum T^2$ perlu untuk memilih patch terbaik?
   Petunjuk: nilainya sama untuk semua source patch.
5. Mengapa kesalahan di tepi bisa merambat ke tengah?
   Petunjuk: patch berikutnya dicocokkan dengan pixel yang baru diisi.
6. Mengapa Telea blur pada mask ratio 40%?
   Petunjuk: lihat persamaan di bagian A5.
7. Mengapa LaMa sanggup meneruskan repeating pattern pada hole besar?
   Petunjuk: spectral branch pada Fast Fourier Convolution.
8. Mengapa L2 loss saja menghasilkan output blur?
   Petunjuk: rata-rata dari beberapa isi yang sama-sama mungkin.
9. Mengapa PSNR bisa tinggi sementara LPIPS buruk?
   Petunjuk: bandingkan output blur dengan texture tajam yang bergeser.
10. Mengapa metrics di full image selalu terlihat lebih bagus?
    Petunjuk: hitung bagian image yang tidak disentuh pada mask ratio 10%.
11. Mengapa runtime LaMa tidak bisa dibandingkan langsung dengan dua metode lain?
    Petunjuk: lihat `results/environment.json`.

## Function yang dijelaskan baris per baris di video

`inpaint_patch_ssd` di bagian A7 notebook. Ini metode wajib dari D2.
