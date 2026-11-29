# Deep learning based object detection and counting in tomato field

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `priyanka2024deep` |
| Judul asli | Deep learning based object detection and counting in tomato field |
| Penulis | Priyanka, V.; Sandhya, P.; Vani, V. |
| Tahun | 2024 |
| Venue | Aip Conference Proceedings |
| Kode | C4 (Atribut kelas dan pencacahan) |
| Tanaman | tomato |

## Tautan Akses
- PDF: [priyanka2024deep.pdf](../pdf/priyanka2024deep.pdf)
- DOI resmi: https://doi.org/10.1063/5.0182358

## Gambaran Umum

Kajian ini memakai YOLOv4 untuk mendeteksi dan mencacah tomat di lahan pada dua tingkat kematangan, matang (*ripe*) dan mentah (*raw*), lalu membandingkannya dengan YOLOv4-tiny, YOLOv3, dan YOLOv3-tiny. Tomat mentah berwarna hijau serupa dengan latar sehingga sulit dipisahkan.

Data berjumlah 320 citra yang dikumpulkan dari Kaggle, situs daring, dan sebuah kebun organik, mencakup cahaya redup, malam hari, terik, dan oklusi. Sebanyak 5.468 tomat dianotasi dengan LabelImg (3.259 matang dan 2.209 mentah, rata-rata 19,2 per citra). Citra diubah menjadi 416 × 416 piksel dan dibalik horizontal, sehingga pembagian akhir menjadi 505 citra latih, 85 validasi, dan 40 uji.

Pencacahan dievaluasi dengan membandingkan hitungan tangan dengan hitungan model pada 16 citra uji. "Akurasi pencacahan" rata-rata 97,57% untuk tomat matang dan 91,19% untuk tomat mentah. Pada deteksi, YOLOv4 memperoleh mAP 74,21%, di atas YOLOv3 (71,78%), YOLOv4-tiny (64,77%), dan YOLOv3-tiny (63,13%).

Batasnya: setiap citra dicacah sendiri tanpa penggabungan antarcitra. Angka akurasi hitung tidak sejalan dengan Tabel 2, yang melaporkan recall tomat matang 59,7% (353 TP, 238 FN) untuk YOLOv4, dan penulis tidak menjelaskan selisihnya. Citra berasal dari sumber campuran, dan pembagian setelah pembalikan citra dapat membuat salinan citra yang sama berada di himpunan latih dan uji.
