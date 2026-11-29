# Improving Object Detection Performance on Low-Quality Images Using Histogram Matching and Model Stacking

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `nuwara2025improving` |
| Judul asli | Improving Object Detection Performance on Low-Quality Images Using Histogram Matching and Model Stacking |
| Penulis | Nuwara, Yohanes; Trinh, Quoc-Huy |
| Tahun | 2025 |
| Venue | Lecture Notes in Computer Science Including Subseries Lecture Notes in Artificial Intelligence and Lecture Notes in Bioinformatics |
| Kode | C3 (Pencitraan TBS kelapa sawit) |

## Tautan Akses
- PDF: [nuwara2025improving.pdf](../pdf/nuwara2025improving.pdf)
- DOI resmi: https://doi.org/10.1007/978-3-031-80507-3_15

## Gambaran Umum

Kajian ini (S+SSPR 2024) mengatasi penurunan akurasi detektor pada citra berkualitas rendah, yaitu citra dengan warna kekuningan, terlalu terang, atau gelap karena bayangan. Gagasannya memakai *histogram matching* (HM), yaitu memetakan sebaran intensitas citra bermasalah ke sebaran citra acuan yang pencahayaannya baik, lalu menumpuk keluaran dua model (*model stacking*).

Dua model dilatih pada set data yang sama: M1 pada citra asli dan M2 pada citra hasil HM. Kotak dari keduanya digabung dan disaring dengan *non-maximum suppression* (NMS) yang dimodifikasi agar kelas diambil dari M2. Arsitektur yang diuji adalah Mask R-CNN, YOLOv5, dan YOLOv8.

Data berupa 4.000 foto tandan sawit yang sudah dipanen dari kebun di Indonesia, dengan enam kelas menurut panduan pemeringkatan sebuah pabrik (abnormal, mentah, kurang matang, lewat matang, kosong, rusak). Sebanyak 30% foto bermasalah kualitas. Satu set data pembanding, Roboflow100 *Underwater Objects*, juga dipakai. Pembagian latih dan uji pada data sawit tidak dinyatakan.

Dengan YOLOv8 pada data sawit, F1 rerata 0,571 untuk M1, 0,651 untuk M2, dan 0,811 untuk model gabungan; mAP@50-90 0,503, 0,612, dan 0,798. Contoh kualitatif menampilkan beberapa tandan per foto.

Batasnya: tidak ada pencacahan, setiap foto diproses sendiri, dan acuan serta cara hitung F1 tidak dijelaskan. Kelas kematangan dievaluasi per kotak, tetapi tanpa matriks per kelas. Nilai M2 YOLOv5 sama persis dengan M2 Mask R-CNN (0,623 dan 0,544) tanpa penjelasan.
