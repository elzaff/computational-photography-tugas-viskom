# Hipotesis

- Nama: Fazle Mawla Wahyuhanda
- NRP: 5054241020
- Tanggal ditulis: 13/12/2026

## 1. Metode yang unggul

Urutan dugaan untuk tiap mask ratio, dilihat dari LPIPS di masked region.

| Mask ratio | Terbaik | Kedua | Terburuk | Alasan |
| --- | --- | --- | --- | --- |
| 10% | LaMa | Patch SSD | Telea | Pada ukuran maksimal 512x384, square mask 10% sudah selebar sekitar 140 px. LaMa menjaga garis dan tekstur tetap wajar berkat receptive field global. Patch SSD menyalin pixel asli dari known region yang masih menyisakan 90% kandidat patch sehingga teksturnya tajam meski sesekali bergeser di tepi objek. Telea memburamkan bagian tengah karena hanya memakai weighted average di sekitar boundary. |
| 25% | LaMa | Patch SSD | Telea | Lebar hole naik menjadi sekitar 220 px. LaMa masih membaca konteks dari 75% area sisa lewat Fast Fourier Convolution, sedangkan Patch SSD mulai menumpuk salah pilih ke tengah akibat pengisian onion-peel dari tepi (error propagation). Sapuan buram Telea makin meluas. |
| 40% | LaMa | Patch SSD | Telea | Saat 40% image atau sekitar 280 px hilang, LaMa tetap paling stabil karena ditopang prior dari training data dan spectral branch global. Kandidat source patch Patch SSD berkurang, dan jarak dari tepi ke tengah makin jauh sehingga kesalahan merambat lebih panjang, tetapi LPIPS-nya masih berpeluang mengalahkan Telea yang menyisakan area buram selebar hampir separuh frame. |

## 2. Kapan urutannya berubah

| Category | Metode yang diduga unggul | Alasan dari cara kerja metode |
| --- | --- | --- |
| texture | Patch SSD | Patch SSD menyalin potongan pixel langsung dari bagian lain foto yang sama, jadi butiran rumput dan motif kain tetap tajam tanpa buram atau perubahan corak warna. Untuk pola berulang teratur seperti susunan bata, LaMa juga bisa menyaingi lewat spectral branch Fast Fourier Convolution. |
| structure | LaMa | Spectral branch Fast Fourier Convolution membaca konteks seluruh image untuk melanjutkan garis perspektif dan tepi jendela secara lurus. Patch SSD hanya mencocokkan nilai RGB lokal dari tepi ke dalam tanpa mengenal geometri sehingga garis mudah bergeser atau patah. Telea mengaburkan batas struktur karena sekadar merata-ratakan neighbor. |
| smooth | Telea | Pada bidang polos dengan gradasi landai seperti langit atau dinding, weighted average neighbor di Telea menghasilkan transisi mulus tanpa batas kotak seperti tambalan Patch SSD. Jika mask ikut memotong batas tegas seperti atap atau pintu, LaMa berpeluang menyalip karena lebih rapi memisahkan objek. |
| mixed | LaMa | Campuran benda, tulisan, dan latar berbeda menuntut pemahaman konteks global serta prior semantik dari training data. Telea mencampurkan warna sekitar tepi hingga kabur, sedangkan Patch SSD menyalin potongan benda secara acak tanpa memahami isi foto. |

## 3. Metrics yang bertentangan

Apakah metode dengan PSNR tertinggi juga akan menang di LPIPS dan survey?

LaMa akan memegang peringkat teratas pada PSNR tertinggi, LPIPS terbaik, dan pilihan terbanyak responden survey. Perbedaan muncul pada posisi kedua dan ketiga antara Telea dan Patch SSD.

Pada foto bertekstur, Telea berpeluang mencatat PSNR di atas Patch SSD karena rata-rata warna lokal menghasilkan MSE lebih kecil daripada tekstur tajam yang bergeser satu atau dua pixel. Sebaliknya, LPIPS AlexNet dan responden pada mask 25% lebih menyukai detail tajam Patch SSD daripada sapuan buram Telea sehingga posisi keduanya bertukar.

## 4. Ablation

| Parameter | Nilai | Dugaan bentuk kurva | Alasan |
| --- | --- | --- | --- |
| `patch_size` | 5, 9, 15, 21 | Membaik dari 5 ke 9 lalu memburuk menuju 21, terbaik di 9 | Ukuran 5 kekurangan konteks di sekitar tepi hole sehingga banyak patch keliru ikut terpilih dan memicu error propagation ke tengah. Ukuran 9 memberi konteks tepi yang cukup sambil menjaga jumlah kandidat source patch yang cocok. Pada ukuran 15 dan 21, source patch utuh yang persis cocok makin jarang ditemukan dan potongan besar yang salah langsung meninggalkan seam yang jelas. |
| `telea_radius` | 1, 5, 15, 30 | Membaik tajam ke 5 lalu melandai dan memburuk di 30, terbaik di 5 | Radius 1 hanya mengambil neighbor paling dekat di sekitar tepi hole sehingga derau batas terbawa sebagai garis kasar. Radius 5 memberi cukup banyak neighbor untuk menghaluskan gradien tanpa menarik warna terlalu jauh. Memperbesar radius ke 15 dan 30 membuat rata-rata neighbor melintasi batas objek sehingga color bleeding meluas dan runtime bertambah lama. |

## 5. Failure case yang diduga muncul

1. Foto `02_bata` pada mask 40%, metode Telea: bagian tengah hole berubah menjadi bidang warna buram tanpa pola susunan bata maupun garis nat, disertai color bleeding di batas bata yang kontras. Telea hanya menyebarkan weighted average dari pixel di sekitar boundary sehingga detail frekuensi tinggi hilang sebelum mencapai pusat hole.
2. Foto `06_koridor` pada mask 25% atau 40%, metode Patch SSD: garis perspektif lantai dan dinding patah atau miring dengan potongan berulang yang tidak selaras, memunculkan ghosting dan seam. Urutan pengisian onion-peel dari distance transform tidak memprioritaskan arah garis, sedangkan pencarian SSD hanya mencocokkan nilai RGB lokal tanpa mengenal geometri sehingga satu kesalahan di tepi merambat ke tengah sebagai error propagation.
3. Foto `10_papan_tulisan` pada mask 25% atau 40%, metode LaMa: teks yang tertutup mask berubah menjadi goresan acak menyerupai huruf atau hilang menyatu dengan permukaan papan. LaMa mengandalkan pola umum dari training data Places yang tidak menyimpan informasi kata spesifik di balik mask, jadi model hanya menghasilkan tekstur papan yang tampak wajar bagi discriminator.

## Hipotesis vs hasil

Diisi setelah eksperimen. Bagian 1 sampai 5 tidak diubah lagi setelah di-commit.

| Hipotesis | Hasil (angka dari `results/`) | Benar atau salah | Mengapa |
| --- | --- | --- | --- |
| 1 | Rata-rata LPIPS mask: LaMa, Patch SSD, Telea pada ketiga rasio. | Sesuai | Urutan rata-rata tidak berlaku pada setiap foto. |
| 2 | LaMa unggul secara rata-rata di LPIPS mask pada keempat kategori. | Sebagian sesuai | Prediksi struktur dan campuran cocok; prediksi kemenangan Patch SSD pada tekstur dan Telea pada area halus tidak cocok pada rata-rata LPIPS. |
| 3 | LaMa unggul pada PSNR rata-rata per rasio dan survei wajib (139/180); Patch SSD 39/180, Telea 2/180. | Sebagian sesuai | Pada tekstur, rata-rata PSNR Telea lebih tinggi, tetapi LPIPS-nya lebih buruk. Pada rumput 25%, Patch SSD lebih sering dipilih meski LaMa memperoleh LPIPS lebih rendah. |
| 4 | Patch 21 dan radius Telea 1 memberi LPIPS mask terendah pada ablation 25%. | Tidak sesuai untuk LPIPS | Prediksi awal memilih ukuran 9 dan radius 5; hasil bergantung pada metrik. |
| 5 | Telea mengaburkan paving, Patch SSD memutus garis koridor, dan LaMa mengganti tulisan dengan bidang biru. | Sesuai secara visual | Zoom memperlihatkan hilangnya tekstur, sambungan struktur yang salah, dan tulisan yang tidak pulih. |
