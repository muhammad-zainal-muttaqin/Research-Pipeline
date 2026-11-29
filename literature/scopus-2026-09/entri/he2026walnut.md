# Walnut-YOLO: a lightweight and occlusion-robust object detection model for UAV-based walnut image-level counting

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `he2026walnut` |
| Judul asli | Walnut-YOLO: a lightweight and occlusion-robust object detection model for UAV-based walnut image-level counting |
| Penulis | He, Le; Yin, Lifeng |
| Tahun | 2026 |
| Venue | Measurement Science and Technology |
| Kode | C2 (Pencacahan satu pandang) |
| Tanaman | nut crops |

## Tautan Akses
- PDF: [he2026walnut.pdf](../pdf/he2026walnut.pdf)
- DOI resmi: https://doi.org/10.1088/1361-6501/ae7e1b

## Gambaran Umum

Kajian ini mengusulkan Walnut-YOLO, detektor ringan untuk kenari hijau pada citra *UAV* (pesawat nirawak) yang rapat dan sering tertutup ranting serta daun. Model berangkat dari YOLO26n, lalu menambahkan modul Mamba (*state space model*, penangkap konteks global), *BiFPN* (piramida fitur dua arah), dan fungsi kerugian WIoU yang memberi bobot lebih pada sampel sulit.

Data berasal dari WalnutData, kumpulan citra udara kebun yang dipotong menjadi petak 1024 × 1024 piksel. Penulis menganotasi ulang objek menjadi dua kelas, *valid* (tidak tertutup) dan *complex* (tertutup), sehingga terkumpul 4.546 citra: 3.179 untuk latih, 910 untuk validasi, dan 457 untuk uji, dengan pembagian menurut zona terbang yang tidak saling tumpang tindih. Jumlah objek sekitar 49.755 kelas *complex* dan 24.776 kelas *valid*.

Hasilnya, mAP@0,5 mencapai 0,787 dengan 2,86 juta parameter dan 5,7 GFLOPs, lebih tinggi 2,4 poin persentase daripada YOLO26n. Laju luput pada kelas *complex* turun menjadi 17%. Pencacahan dievaluasi sebagai regresi jumlah prediksi terhadap jumlah anotasi per citra pada himpunan validasi: R² naik dari 0,858 menjadi 0,882 dan RMSE turun dari 8,19 menjadi 7,49.

Batasnya: setiap petak dicacah sendiri tanpa penggabungan antarpetak atau antarsudut pandang. Penulis menyatakan bahwa hitungan per citra belum setara dengan estimasi hasil kebun karena belum ada transformasi 3D, model kompensasi oklusi, dan perambatan galat tingkat kebun. Acuan hitung adalah anotasi citra, bukan hitung lapangan.
