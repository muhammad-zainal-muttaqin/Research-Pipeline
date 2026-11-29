# YOLO Papaya: Towards Identification of Maturity Stages of Papaya on Trees in Natural Environment

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `prabhu2025yolo` |
| Judul asli | YOLO Papaya: Towards Identification of Maturity Stages of Papaya on Trees in Natural Environment |
| Penulis | Prabhu, Akshatha; P, Anjali H; Joshi, Pallavi; Deeksha, R; Sheshadri, S |
| Tahun | 2025 |
| Venue | 2025 6th International Conference for Emerging Technology Incet 2025 |
| Kode | C4 (Atribut kelas dan pencacahan) |
| Tanaman | papaya |

## Tautan Akses
- PDF: [prabhu2025yolo.pdf](../pdf/prabhu2025yolo.pdf)
- DOI resmi: https://doi.org/10.1109/incet64471.2025.11140383

## Gambaran Umum

Makalah ini menguji tiga versi detektor objek YOLO (YOLOv5, YOLOv7, dan YOLOv8) untuk mengenali buah pepaya pada pohon dalam dua kelas kematangan, mentah dan matang. Tujuannya menyediakan dasar otomatisasi penilaian kematangan dan pencacahan buah untuk perkiraan hasil panen.

Data berupa 1.348 citra pohon pepaya kultivar Red Lady dari satu kebun swasta di Mysuru, India, yang diambil dengan kamera Nikon L120 dan telepon Samsung Galaxy M31. Setiap citra diperbesar dengan pembalikan horizontal sehingga menjadi 2.696 citra, ditambah 20 citra dari Google. Pembagian latih dan uji 70:30 menghasilkan 1.887 citra latih dan 809 citra uji.

Hasil utama berupa mAP pada IoU 0,5 (*mean Average Precision*, rerata presisi menurut kelas) sebesar 0,87 untuk YOLOv5, 0,82 untuk YOLOv7, dan 0,95 untuk YOLOv8 pada dua kelas. Nilai F1 tertinggi YOLOv8 adalah 0,93 pada ambang keyakinan 0,617. Acuan penilaiannya adalah anotasi kotak pada citra uji.

Batas yang dapat diperiksa: setiap citra diproses sendiri, tanpa penggabungan pandang atau pelacakan. Makalah menyebut jumlah buah mentah dan matang sebagai keluaran, tetapi hanya menampilkan hasil tersebut pada gambar contoh dan tidak membandingkannya dengan hitungan manual atau hitungan panen. Pembalikan horizontal dilakukan sebelum pembagian latih dan uji, sehingga citra asli dan hasil baliknya dapat jatuh pada sisi yang berbeda. Pembagian tidak dinyatakan per pohon.
