# Integrated deep and classical machine learning for ripeness classification of oil-palm fresh fruit bunches

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `kusumawardani2024integrated` |
| Judul asli | Integrated deep and classical machine learning for ripeness classification of oil-palm fresh fruit bunches |
| Penulis | Kusumawardani, Rindi; Kurniati, Nani; Kamil, Muhammad Kalif Qisthi |
| Tahun | 2024 |
| Venue | International Journal of Quality Engineering and Technology |
| Kode | C3 (Pencitraan TBS kelapa sawit) |
| Tanaman | oil palm |

## Tautan Akses
- PDF: [kusumawardani2024integrated.pdf](../pdf/kusumawardani2024integrated.pdf)
- DOI resmi: https://doi.org/10.1504/ijqet.2024.147902

## Gambaran Umum

Kajian ini mengklasifikasikan kematangan tandan buah segar (TBS) kelapa sawit di *loading ramp*, yaitu tempat truk membongkar TBS di pabrik kelapa sawit sebelum disortir. Penulis menyatakan bahwa sortasi manual di tempat itu bergantung pada penilaian mata yang tidak konsisten, padahal TBS mentah menurunkan rendemen minyak sawit mentah. Sistem yang diusulkan memakai dua ciri yang juga dipakai penyortir: warna permukaan tandan dan lepasnya buah dari tandan (brondolan).

Data terdiri atas 328 foto ponsel (3.000 × 4.000 piksel) yang diambil dalam satu sore di *loading ramp*. Setiap foto memuat satu tandan dari atas. Sekitar 60% tandan berasal dari kebun sendiri dan 40% dari pemasok luar. Kelas ditetapkan menurut Tabel 1 artikel: mentah (hitam atau merah sangat gelap, tanpa brondolan) 52,4%, matang (merah terang sampai jingga, 1 sampai 5 brondolan) 27,4%, dan lewat matang (jingga berminyak, lebih dari 5 brondolan) 19,5%. Jumlah brondolan dibaca dari bekas kelopak pada permukaan tandan.

Dua model dilatih di MATLAB R2023b. EfficientNet-b0 dengan *transfer learning* mengklasifikasikan warna ke tiga kelas pada citra 224 × 224 piksel. HOG-SVM (*histogram of oriented gradients* dengan *support vector machine* berkernel RBF) mendeteksi bekas brondolan dengan jendela geser multiskala dan *non-maximum suppression*. Kelas akhir diambil dari model yang skor keyakinannya lebih tinggi.

Hasilnya, EfficientNet-b0 mencapai akurasi 86,69% dengan waktu 1,33 detik per citra. HOG-SVM hanya mencapai 62,83% dengan waktu 33,31 detik per citra. Penulis mengaitkan rendahnya akurasi HOG-SVM dengan foto yang hanya diambil dari atas, ragam bentuk bekas brondolan, dan jendela geser serta *non-maximum suppression* yang membuang deteksi yang benar. Gabungan kedua model mencapai akurasi keseluruhan 90%, presisi 83%, dan recall 83% (Tabel 3). Kelas matang paling lemah, dengan presisi 63%. Waktu proses sekitar 30 detik per citra dinilai penulis terlalu lambat untuk sortasi skala pabrik.

Batasnya: 328 foto diperbanyak menjadi 3.230 citra dengan augmentasi sebelum dibagi, sehingga data uji memuat turunan foto yang juga dipakai melatih. Proporsi uji ditulis 10% di Seksi 4.2.1 dan 20% di Seksi 4.3.1. Pencacahan tandan, hitung ganda, dan penggabungan beberapa pandang tidak dibahas, karena setiap foto memuat satu tandan.
