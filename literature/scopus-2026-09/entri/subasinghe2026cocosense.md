# CocoSense: AI-Powered Drone-Based System for Comprehensive Coconut Tree Health Monitoring and Yield Prediction

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `subasinghe2026cocosense` |
| Judul asli | CocoSense: AI-Powered Drone-Based System for Comprehensive Coconut Tree Health Monitoring and Yield Prediction |
| Penulis | Subasinghe, Minol; Panditharathne, Ranugi; Pasanjith, Ravindu; Nadun, Tharindu; Samarakoon, Uthpala; Tissera, Wishalya |
| Tahun | 2026 |
| Venue | 2026 6th International Conference on Computer Communication and Artificial Intelligence Ccai 2026 |
| Kode | C1 (Gabungan beberapa pengamatan) |
| Tanaman | coconut |

## Tautan Akses
- PDF: [subasinghe2026cocosense.pdf](../pdf/subasinghe2026cocosense.pdf)
- DOI resmi: https://doi.org/10.1109/ccai69603.2026.11641885

## Gambaran Umum

Kajian ini (CCAI 2026, IEEE) memaparkan CocoSense, aplikasi seluler untuk pemantauan kesehatan pohon kelapa di Sri Lanka dari citra drone. Sistem terdiri atas empat modul: deteksi hama, deteksi penyakit daun, penilaian kesehatan daun dan pelepah, serta estimasi hasil. Hanya modul terakhir yang relevan dengan pencacahan buah.

Modul hasil memakai YOLOv8 yang dilatih pada 2.500 citra drone dengan kotak pembatas di sekitar buah kelapa yang terlihat. Untuk menghindari hitung ganda, pengguna mengambil dua citra dari dua sisi pohon yang berlawanan (selisih 180 derajat) dan aplikasi memandu agar bidang pandang tidak tumpang tindih. Jumlah buah dihitung sebagai N = N sisi A + N sisi B, lalu hasil dihitung dari N, bobot rerata kelapa menurut varietas, dan faktor koreksi 1,1 untuk buah yang tertutup sepenuhnya.

Hasil yang dilaporkan: akurasi 87,86% dan F1 85,67% untuk modul hasil pada masukan 960 x 960 piksel, serta korelasi r = 0,89 dengan hitungan buah sebenarnya. Modul deteksi tandan memperoleh akurasi 88,96% dan F1 86,51% pada masukan 640 x 640 piksel.

Batas yang dapat diperiksa: arti "akurasi" untuk pendeteksian objek tidak didefinisikan, jumlah pohon uji, pembagian latih dan uji untuk modul hasil, serta cara memperoleh acuan hitung tidak dinyatakan. Penggabungan dua sisi hanya berupa penjumlahan tanpa pencocokan buah. Keterbatasan yang dinyatakan penulis: data hanya dari perkebunan Sri Lanka dan bobot rerata dipakai tanpa memperhitungkan varietas.
