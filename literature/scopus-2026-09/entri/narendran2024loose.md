# Loose fruit detection for autonomous loose fruit collector

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `narendran2024loose` |
| Judul asli | Loose fruit detection for autonomous loose fruit collector |
| Penulis | Narendran, R.; Thiruchelvam, V.; Saeed, U.; Krishna, R.; Ying, Y. Y. X. Sio; Sivanesan, S. K. |
| Tahun | 2024 |
| Venue | Aip Conference Proceedings |
| Kode | C3 (Pencitraan TBS kelapa sawit) |
| Tanaman | oil palm |

## Tautan Akses
- PDF: [narendran2024loose.pdf](../pdf/narendran2024loose.pdf)
- DOI resmi: https://doi.org/10.1063/5.0229191

## Gambaran Umum

Kajian ini (AIP Conf. Proc. 3161, 2024) membangun pendeteksi brondolan kelapa sawit (buah lepas dari tandan) untuk kendaraan pemungut brondolan otonom. Detektor harus berjalan pada mikrokontroler berdaya rendah, sehingga dipilih FOMO (*Faster Objects, More Objects*), arsitektur deteksi ringan dari platform Edge Impulse yang berbasis MobileNetV2 dan memprediksi pusat objek pada sel grid.

Data berupa 437 citra brondolan yang diambil di kebun sawit dan dianotasi dengan satu kelas, "LF", dengan 1.186 objek berlabel (satu sampai sepuluh brondolan per citra). Citra diperkecil menjadi 96x96 piksel. Data dibagi menjadi set latih, validasi, dan uji, tetapi jumlah citra tiap set tidak dinyatakan. Model dilatih 60 siklus dengan laju belajar 0,001 dan dipasang pada ESP32-CAM yang mengirim hasil ke Arduino Mega lewat UART.

Skor F1 model akhir 81,7%. Setelah kuantisasi int8, penggunaan RAM puncak 244,1 K dan memori flash 74,7 K. Pada uji dengan ponsel, FOMO mendeteksi tiga dari empat brondolan yang bertumpuk, karena sel grid hanya memilih satu skor tertinggi untuk objek yang berdekatan.

Kajian tidak mengevaluasi pencacahan terhadap hitungan tangan dan tidak memakai beberapa pandang atau video berpelacakan. Penentuan kelas matang tidak dilakukan, dan jarak deteksi dinyatakan 9 cm sampai 21 cm.
