# Evaluating YOLOv8-Pose Model Variants for Accurate Pose Estimation in Oil Palm Ripe Fresh Fruit Bunches (FFB) Detection

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `nor2025evaluating` |
| Judul asli | Evaluating YOLOv8-Pose Model Variants for Accurate Pose Estimation in Oil Palm Ripe Fresh Fruit Bunches (FFB) Detection |
| Penulis | Nor, Rozilawati Mohd; Wan Hasan, Wan Zuha; Ramli, Hafiz Rashidi; Kassim, Muhamad Saufi Mohd; Mat Nawi, Nazmi bin; Norsahperi, Nor Mohd Haziq |
| Tahun | 2025 |
| Venue | 2025 IEEE International Circuit and System Symposium Icsys 2025 |
| Kode | C3 (Pencitraan TBS kelapa sawit) |
| Tanaman | oil palm |

## Tautan Akses
- PDF: [nor2025evaluating.pdf](../pdf/nor2025evaluating.pdf)
- DOI resmi: https://doi.org/10.1109/icsys65149.2025.11379914

## Gambaran Umum

Makalah ini membandingkan tiga ukuran model YOLOv8-pose (nano, kecil, dan menengah) untuk mendeteksi tandan buah segar (TBS) kelapa sawit matang pada pohon dan memperkirakan posturnya. Postur diperoleh dari lima titik kunci anatomi tandan, yaitu ujung apikal, tengah kiri, tengah kanan, pangkal basal, dan tangkai sebagai titik potong. Tujuannya mendukung pemanenan otomatis yang memerlukan arah tandan dan titik potong.

Data berupa 336 citra mentah TBS matang pada pohon yang diperbanyak dengan perubahan kecerahan, pembalikan horizontal, dan rotasi ±10° menjadi 1.470 citra berukuran 640 × 640. Penulis menyebut pelepah perlu dipangkas lebih dahulu agar tandan terlihat jelas. Anotasi kotak dan titik kunci dibuat dengan CVAT, dan pembagian latih, validasi, dan uji adalah 70%, 20%, dan 10%. Hanya satu kelas, TBS matang.

Hasil pada Tabel I: mAP50 deteksi 0,8798 (n), 0,9001 (s), dan 0,8980 (m); mAP50-95 0,7406, 0,7624, dan 0,7598. Pada Tabel II, mAP50 postur 0,8743, 0,8920, dan 0,8911, sedangkan mAP50-95 postur 0,4826, 0,4910, dan 0,4516. Model n berkecepatan sekitar 30 bingkai per detik dan model s 13 bingkai per detik.

Batas yang dapat diperiksa: tidak ada pencacahan, dan tidak ada kelas kematangan lain. Augmentasi dilakukan sebelum pembagian, sehingga varian dari citra mentah yang sama dapat jatuh pada subset berbeda. Pembagian tidak dinyatakan per pohon.
