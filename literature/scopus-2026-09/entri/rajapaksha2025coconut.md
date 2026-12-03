# Coconut Bunch Intelligence System: Image -Based Maturity Classification and Nut Count Prediction

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `rajapaksha2025coconut` |
| Judul asli | Coconut Bunch Intelligence System: Image -Based Maturity Classification and Nut Count Prediction |
| Penulis | Rajapaksha, R. M. P. U.; Adikaram, K. K. L. B.; Palihakkara, I. R. |
| Tahun | 2025 |
| Venue | 4th International Conference on Image Processing and Robotics Iciprob 2026 |
| Kode | C4 (Atribut kelas dan pencacahan) |
| Tanaman | coconut |

## Tautan Akses
- PDF: [rajapaksha2025coconut.pdf](../pdf/rajapaksha2025coconut.pdf)
- DOI resmi: https://doi.org/10.1109/iciprob69625.2026.11497814

## Gambaran Umum

Makalah ini membangun sistem berbasis citra untuk tandan kelapa di Sri Lanka dengan dua keluaran terpisah, yaitu kelas kematangan tandan dan perkiraan jumlah buah per tandan. Gagasannya adalah bekerja pada tingkat tandan, yaitu satuan yang dipanen, dan bukan pada tingkat buah tunggal.

Klasifikasi kematangan memakai dua model, Google Teachable Machine dan jaringan konvolusi MobileNetV2 dengan *transfer learning*, pada 3.000 citra dalam empat kelas (belum matang 1.000, matang 1.000, lewat matang 800, tidak diketahui 200) yang diambil dengan kamera web pada jarak 30 sampai 50 cm. Data dibagi 80% latih dan 20% uji. Pencacahan buah memakai YOLOv8n yang dilatih pada 240 citra tandan beranotasi, satu citra untuk setiap tandan, lalu hitungan mentahnya dikoreksi dengan regresi linear yang berbeda untuk rentang jumlah buah tertentu.

Hasilnya: akurasi klasifikasi 99% untuk kedua model (MobileNetV2 benar pada 596 dari 600 citra uji), mAP@0,5 deteksi buah 91,4%, dan akurasi hitungan setelah koreksi regresi 94,2% terhadap hitungan manual. Contoh pada gambar menunjukkan hitungan mentah 8 buah menjadi 10 setelah koreksi.

Batas yang dapat diperiksa: setiap tandan dicacah dari satu citra, sehingga buah di sisi lain tandan tidak terlihat dan koreksi regresi dipakai untuk menutupnya. Jumlah citra uji pencacahan, definisi akurasi hitungan, dan pembagian latih dan uji untuk 240 citra tidak dinyatakan. Kelas kematangan diberikan per citra tandan, bukan per buah, dan tidak dikaitkan dengan hitungan.
