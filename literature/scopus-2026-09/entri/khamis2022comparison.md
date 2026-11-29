# Comparison of Palm Oil Fresh Fruit Bunches (FFB) Ripeness Classification Technique using Deep Learning Method

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `khamis2022comparison` |
| Judul asli | Comparison of Palm Oil Fresh Fruit Bunches (FFB) Ripeness Classification Technique using Deep Learning Method |
| Penulis | Khamis, Nurulaqilla; Selamat, Hazlina; Ghazalli, ShuwaibatulAslamiah; Saleh, Nurul Izrin Md; Yusoff, Nooraini |
| Tahun | 2022 |
| Venue | Ascc 2022 2022 13th Asian Control Conference Proceedings |
| Kode | C3 (Pencitraan TBS kelapa sawit) |
| Tanaman | oil palm |

## Tautan Akses
- PDF: [khamis2022comparison.pdf](../pdf/khamis2022comparison.pdf)
- DOI resmi: https://doi.org/10.23919/ascc56756.2022.9828345

## Gambaran Umum

Kajian ini (ASCC 2022) membandingkan dua cara menilai kematangan tandan buah segar (TBS) kelapa sawit dari citra: klasifikasi citra utuh dengan ResNet50 dan deteksi objek dengan YOLOv3. Dugaan penulis, deteksi lebih baik karena hanya wilayah tandan yang dipakai untuk pelatihan, sehingga latar belakang tidak ikut dipelajari.

Data berupa 299 citra TBS berukuran 757x568 piksel dari kebun sawit: 100 matang, 100 terlalu matang, dan 99 kurang matang. Pengacakan dilakukan sebelum pembagian menjadi set latih, validasi, dan uji. Untuk YOLOv3 tiap tandan diberi kotak pembatas dengan alat anotasi ClassifAI. ResNet50 dilatih 50 siklus pada citra 224x224, YOLOv3 dilatih 200 siklus pada citra 416x416, keduanya dengan laju belajar 0,00001.

Pada 29 citra uji, ResNet50 mencapai akurasi 0,76, dengan F1 0,90 untuk terlalu matang, 0,53 untuk matang, dan 0,78 untuk kurang matang. YOLOv3 mencapai mAP terbaik 0,84 (0,92, 0,73, dan 0,89 untuk ketiga kelas), pada siklus ke-126. Kelas matang paling sulit untuk kedua model. Pengukuran kedua model memakai metrik berbeda (akurasi atau F1 untuk ResNet50, mAP untuk YOLOv3), sehingga selisihnya bukan perbandingan pada metrik yang sama.

Setiap citra dinilai sendiri. Tidak ada pencacahan, penggabungan pandang, atau video.
