# Agriculture Crop Monitoring for Yield Estimation with Zero-Shot Fruit Detection: A Deep Learning Approach

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `aggarwal2025agriculture` |
| Judul asli | Agriculture Crop Monitoring for Yield Estimation with Zero-Shot Fruit Detection: A Deep Learning Approach |
| Penulis | Aggarwal, Deeksha; Shruti Prakhya, Sai; Kumar, Uttam |
| Tahun | 2025 |
| Venue | Remote Sensing of Land Cover and Land Use Changes in South and Southeast Asia Volume 1 Mapping and Monitoring |
| Kode | C2 (Pencacahan satu pandang) |
| Tanaman | tomato |

## Tautan Akses
- PDF: [aggarwal2025agriculture.pdf](../pdf/aggarwal2025agriculture.pdf)
- DOI resmi: https://doi.org/10.1201/9781003396253-5

## Gambaran Umum

Bab buku ini (*Remote Sensing of Land Cover and Land Use Changes*, jilid 1) memperkirakan hasil tomat per tanaman di lapangan dengan dua tahap. Tahap pertama mendeteksi tanaman tomat memakai YOLOv8. Tahap kedua mendeteksi buah pada setiap tanaman dengan Grounding DINO, detektor *zero-shot* yang menerima kata perintah teks "Tomato" tanpa pelatihan ulang dan tanpa anotasi buah.

Data diambil dengan dua kamera ponsel pada 20 Oktober 2023 di kampus ICAR-IIHR, Bangalore, dari tiga sudut (depan, belakang, atas), karena buah tidak terlihat dari satu sudut. Terkumpul 110 foto dan 4 video yang diubah menjadi bingkai 1 per detik, total 118 citra pada dua tahap panen. Pembagiannya 83 latih, 23 validasi, dan 12 uji, tanpa augmentasi, dengan ukuran 800 x 800 piksel. Model tanaman dilatih 25 epoch.

Hasil deteksi tanaman pada data validasi: mAP 85,4% dan *recall* 72%. Untuk buah, hitungan per tanaman dibandingkan dengan hitungan tangan, dan penulis menyebut akurasi keseluruhan 98% tanpa angka per citra atau definisi akurasi.

Penulis menyebut faktor koreksi hitung ganda untuk buah yang terlihat dari beberapa sudut, tetapi nilai dan penerapannya tidak dilaporkan. Setiap citra dicacah sendiri. Evaluasi buah dinyatakan pada data validasi dan juga pada citra uji, sehingga data yang dipakai tidak jelas. Buah dengan tutupan lebih dari 80% tidak dilabeli, dan keterangan gambar jaringan menyebut YOLOv4 padahal teks memakai YOLOv8.
