# Classification of maturity levels of palm fresh fruit bunches using the linear discriminant analysis algorithm

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `borman2023classification` |
| Judul asli | Classification of maturity levels of palm fresh fruit bunches using the linear discriminant analysis algorithm |
| Penulis | Borman, Rohmat Indra; Kurniawan, Dwi Ely; Styawati; Ahmad, Imam; Alita, Debby |
| Tahun | 2023 |
| Venue | Aip Conference Proceedings |
| Kode | C3 (Pencitraan TBS kelapa sawit) |
| Tanaman | oil palm |

## Tautan Akses
- PDF: [borman2023classification.pdf](../pdf/borman2023classification.pdf)
- DOI resmi: https://doi.org/10.1063/5.0126513

## Gambaran Umum

Kajian ini (AIP Conf. Proc. 2665, 2023) mengklasifikasikan kematangan tandan buah segar (TBS) kelapa sawit menjadi dua kelas, matang dan mentah, dari citra berwarna. Gagasannya memakai fitur warna sederhana dan pengklasifikasi linear, bukan jaringan saraf.

Metodenya berurutan. Citra RGB diubah ke ruang warna L*a*b, disegmentasi dengan *thresholding* menjadi citra biner, lalu fitur warna HSV (rerata, simpangan baku, dan kemencengan) diekstraksi. *Linear Discriminant Analysis* (LDA), metode yang mencari proyeksi linear yang memisahkan kelas, memutuskan kelas dari fitur hue dan saturasi. Aplikasi dibuat dengan antarmuka Matlab.

Data berupa 30 citra latih (15 matang dan 15 mentah) dan 20 citra uji (10 matang dan 10 mentah) yang diambil pada tingkat pencahayaan yang sama. Lokasi pengambilan dan posisi tandan (pohon atau setelah panen) tidak dinyatakan.

Akurasi pada data uji 90% untuk kelas matang, 80% untuk kelas mentah, dan 85% secara rerata. Hasil ini didasarkan pada satu citra per tandan, dengan satu label kematangan per citra. Batas yang disebut penulis ialah dua variabel, data latih sedikit, dan hanya akurasi yang dilaporkan.

Kajian tidak menghitung tandan, tidak mendeteksi tandan dalam adegan, dan tidak memakai beberapa pandang.
