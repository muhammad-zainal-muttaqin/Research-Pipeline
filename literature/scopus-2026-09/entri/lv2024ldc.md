# LDC-PP-YOLOE: a lightweight model for detecting and counting citrus fruit

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `lv2024ldc` |
| Judul asli | LDC-PP-YOLOE: a lightweight model for detecting and counting citrus fruit |
| Penulis | Lv, Yibo; Lu, Shenglian; Liu, Xiaoyu; Bao, Jiangchuan; Liu, Binghao; Chen, Ming; Li, Guo |
| Tahun | 2024 |
| Venue | Pattern Analysis and Applications |
| Kode | C2 (Pencacahan satu pandang) |
| Tanaman | citrus |

## Tautan Akses
- PDF: [lv2024ldc.pdf](../pdf/lv2024ldc.pdf)
- DOI resmi: https://doi.org/10.1007/s10044-024-01329-1

## Gambaran Umum

Kajian ini (Pattern Analysis and Applications 27, 2024) membangun detektor jeruk ringan untuk pencacahan dan estimasi hasil di kebun. Gagasannya adalah menyempurnakan PP-YOLOE-s (detektor satu tahap) dengan modul perhatian CBAM dan *localization knowledge distillation* (siswa kecil meniru sebaran koordinat kotak dari guru PP-YOLOE-x), sehingga akurasi naik tanpa menambah parameter berarti.

Data berupa 1.031 citra jeruk 1280×720 dari kamera RealSense D455 di empat varietas. Sebanyak 750 citra dipakai setelah seleksi mutu, dengan 30.770 anotasi kotak. Pembagian citra 600 latih, 75 validasi, dan 75 uji. Set latih diperbesar menjadi 5.000 citra dengan augmentasi. Empat citra diambil dari empat arah per pohon, tetapi setiap citra diperlakukan terpisah.

Hasilnya, mAP@0,5 mencapai 88,0% (PP-YOLOE-s 85,5%) dan mAP@0,5:0,95 51,3% pada set uji citra jeruk. Hitungan dibandingkan dengan jumlah kotak anotasi pada 112 citra dari gabungan set validasi dan uji: RMSE 8,63 dan galat absolut rerata 5,27 (disebut MSE di makalah), terendah di antara model pembanding. Generalisasi diuji pada apel (168 citra) dan markisa (118 citra) dengan kenaikan mAP@0,5 sekitar 1 poin.

Batas: acuan hitung adalah anotasi kotak pada citra, bukan hitung tangan di pohon. Hitungan tidak digabung antarsisi pohon. Citra yang dihitung sebagian berasal dari set validasi. Satu citra memuat 5 sampai 150 buah.
