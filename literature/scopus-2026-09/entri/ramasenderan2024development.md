# Development of a YOLOv5-based system for real-time detection and classification of ripe and unripe oil palm fruits

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `ramasenderan2024development` |
| Judul asli | Development of a YOLOv5-based system for real-time detection and classification of ripe and unripe oil palm fruits |
| Penulis | Ramasenderan, N.; Thiruchelvam, V.; Sivathasan, R.; Ravinchandra, K.; Zaid, A.; Sivanesan, S.; Selvaperumal, S. K. |
| Tahun | 2024 |
| Venue | Aip Conference Proceedings |
| Kode | C3 (Pencitraan TBS kelapa sawit) |
| Tanaman | oil palm |

## Tautan Akses
- PDF: [ramasenderan2024development.pdf](../pdf/ramasenderan2024development.pdf)
- DOI resmi: https://doi.org/10.1063/5.0229279

## Gambaran Umum

Kajian ini (AIP Conf. Proc. 3161, 2024) membangun sistem deteksi waktu nyata untuk membedakan buah sawit matang dan mentah dengan YOLOv5n, yang dijalankan pada aliran video kamera dan mengirim notifikasi lewat platform Blynk dan surel bila buah matang terdeteksi. Penentuan kelas bertumpu pada warna: matang jingga-merah, mentah hitam-merah.

Data berupa 120 citra, seimbang antara dua kelas, dari kunjungan kebun dan internet, diubah menjadi 416×416 piksel dan dianotasi dengan Roboflow. Teks menyebut 78 sampel untuk latih dan 24 untuk uji, sehingga 18 citra tidak dijelaskan. Pelatihan dilakukan di Google Colab. Teks menyebut 149 *epoch* di satu tempat dan 56 di tempat lain.

Pada pelatihan, presisi, *recall*, dan mAP dilaporkan 98%. Uji waktu nyata dilakukan dengan menampilkan gambar di depan kamera. Akurasi per jarak berbeda antara teks dan tabel: teks menyebut 70% pada 0,5 m, 51% pada 0,8 m, dan 40% pada 1 m, sedangkan Tabel 3 dan simpulan menyebut 84%, 72%, dan 66%. Cara menghitung akurasi dijelaskan sebagai rerata nilai *confidence*, bukan perbandingan dengan label.

Batasnya: tidak ada pencacahan, tidak ada evaluasi mAP pada data uji terpisah, dan pengujian memakai gambar pada layar, bukan tandan di pohon. Setiap bingkai diproses sendiri tanpa pelacakan antarbingkai.
