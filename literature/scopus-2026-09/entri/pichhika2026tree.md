# On Tree Mango Fruit Yield Estimation Using Graph Cuts and Depth First Search

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `pichhika2026tree` |
| Judul asli | On Tree Mango Fruit Yield Estimation Using Graph Cuts and Depth First Search |
| Penulis | Pichhika, Hari Chandana; Subudhi, Priyambada; Dinesh, Nookada; Yerra, Raja Vara Prasad |
| Tahun | 2026 |
| Venue | Communications in Computer and Information Science |
| Kode | C2 (Pencacahan satu pandang) |
| Tanaman | mango |

## Tautan Akses
- PDF: [pichhika2026tree.pdf](../pdf/pichhika2026tree.pdf)
- DOI resmi: https://doi.org/10.1007/978-3-031-93697-5_3

## Gambaran Umum

Kajian ini (CVIP 2024, CCIS 2476) mencacah mangga pada pohon dari satu citra RGB tanpa pembelajaran mesin. Gagasannya memakai *graph cut* (segmentasi dengan memotong graf piksel pada energi minimum) yang benih latar depan dan latar belakangnya ditentukan otomatis dari rentang warna mangga, bukan dari masukan pengguna.

Citra 4000 x 3000 piksel dipecah menjadi tambalan 200 x 200 piksel dan *graph cut* hanya dijalankan pada tambalan yang batas latarnya tidak jelas. Hasil segmentasi diproses dengan deteksi kontur, penyaringan kotak yang lebih kecil daripada luas rerata, dan erosi morfologi untuk memisahkan buah yang bertumpuk. Pencacahan dilakukan dengan penelusuran *depth-first search* (DFS) pada piksel yang terhubung.

Data berasal dari set data MangoNet semantic (4.545 citra kebun terbuka siang hari). Penulis hanya menguji 44 citra. Pembanding adalah lima metode pengolahan citra klasik pada platform MATLAB yang sama. Untuk deteksi, model usulan memperoleh presisi 97,8%, *recall* 89,3%, mAP 94,1%, dan F1 93,3%, sedangkan metode terbaik berikutnya memiliki F1 74,3%.

Hitungan per citra dievaluasi pada empat citra uji dengan hitungan tangan sebagai acuan: 12, 14, 15, dan 17 buah terdeteksi dari 16, 20, 18, dan 21 buah. Akurasi 77,3% sama dengan 58 dari 75 buah. Penulis menyatakan sebagian buah benar hilang pada pascaproses.

Setiap citra dicacah sendiri dan tidak ada penggabungan antarcitra atau antarsisi pohon. Metode tidak dilatih sehingga tidak ada pembagian latih dan uji. Tabel deteksi tidak menyebut citra dan jumlah buah yang dipakai, dan mAP 94,1% lebih tinggi daripada *recall* 89,3% pada tabel yang sama.
