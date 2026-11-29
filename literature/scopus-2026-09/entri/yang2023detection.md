# Detection of multi-size peach in orchard using RGB-D camera combined with an improved DEtection Transformer model

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `yang2023detection` |
| Judul asli | Detection of multi-size peach in orchard using RGB-D camera combined with an improved DEtection Transformer model |
| Penulis | Yang, Yu; Wang, Xin; Liu, Zhenfang; Huang, Min; Sun, Shangpeng; Zhu, Qibing |
| Tahun | 2023 |
| Venue | Intelligent Data Analysis |
| Kode | C5 (Depth, 3D, dan non-RGB) |
| Tanaman | peach/nectarine |

## Tautan Akses
- PDF: [yang2023detection.pdf](../pdf/yang2023detection.pdf)
- DOI resmi: https://doi.org/10.3233/ida-220449

## Gambaran Umum

Kajian ini (*Intelligent Data Analysis*, 2023) mendeteksi persik berbagai ukuran pada pohon di kebun terbuka memakai kamera RGB-D Kinect v2 dan model R2N-DETR. Model ini adalah DETR (*DEtection TRansformer*, detektor berbasis transformer) dengan punggung Res2Net-50 yang menggabungkan fitur beberapa skala.

Citra kedalaman hanya dipakai untuk menutup latar: piksel di luar ambang jarak 1200 dibuang, lalu citra RGB berlatar terhapus dipotong menjadi 768 x 512 piksel. Masukan model tetap tiga kanal, sehingga kedalaman tidak menjadi kanal fitur.

Data berjumlah 1.101 citra dari dua kebun di Wuxi pada empat sesi (2018, 2019, dan dua sesi 2021) dengan 6.801 persik, dibagi acak 770 latih dan 331 uji. Augmentasi (balik, rotasi, skala, geser, derau) mengembangkan data latih menjadi 13.090 citra.

Pada data uji, AP R2N-DETR 0,944, dibanding DETR 0,915, Faster R-CNN 0,911, dan YOLO-V4 0,867, dengan 53 ms per citra. Pada persik kecil (area di bawah 32 x 32 piksel), presisi 0,852 dan recall 0,948 (Tabel 4).

Batasnya: tidak ada pencacahan per pohon atau pembanding hitung lapangan; metrik hanya AP, presisi, dan recall per citra. Pembagian acak per citra dari sesi yang sama dapat membuat citra latih dan uji memuat pohon yang sama. Teks menulis recall persik kecil 0,909, berbeda dari Tabel 4 (0,948).
