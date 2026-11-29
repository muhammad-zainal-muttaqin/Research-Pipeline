# YOLO-blueberry detection and classification: A multi-module optimized network for blueberry detection, maturity classification, and yield estimation

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `yang2026yolo` |
| Judul asli | YOLO-blueberry detection and classification: A multi-module optimized network for blueberry detection, maturity classification, and yield estimation |
| Penulis | Yang, Runbiao; Li, Qing; Yin, Wenxin; Lang, Qilong; Yang, Haichao |
| Tahun | 2026 |
| Venue | Agronomy Journal |
| Kode | C1 (Gabungan beberapa pengamatan) |
| Tanaman | blueberry |

## Tautan Akses
- PDF: [yang2026yolo.pdf](../pdf/yang2026yolo.pdf)
- DOI resmi: https://doi.org/10.1002/agj2.70343

## Gambaran Umum

Kajian ini (*Agronomy Journal* 118, 2026) mendeteksi buah blueberry per kelas kematangan (belum matang, setengah matang, matang) dan memperkirakan hasil panen dari hitungan buah matang. Masalah yang disasar adalah buah kecil, rapat, tertutup daun, dan warna setengah matang yang sulit dibedakan.

Detektornya, YOLO-BDC, adalah YOLOv8s yang ditambah lapisan deteksi 160×160 untuk objek kecil, modul SPPELAN (penggabung fitur multiskala dari YOLOv9), perhatian kanal ECA, dan pralatih pada Fruits-360 (90.483 citra). Hitungan matang dihubungkan ke massa lewat regresi linear, regresi pangkat, dan jaringan BP-Net (perseptron berlapis) dengan dua masukan: jumlah buah matang dan luas kotak.

Data: 2.000 citra ponsel dari tiga lokasi (kebun terbuka, rumah kaca, kebun kampus), 35.868 buah berlabel (27.649 belum matang, 2.953 setengah matang, 5.266 matang), dibagi 1.600/200/200 citra. Data hasil: 267 catatan (201 tajuk, 66 tanaman tunggal).

Pada 200 citra uji, mAP50 0,872 dan recall 0,817 (YOLOv8s 0,837 dan 0,761). Hitungan per citra terhadap hitung tangan: R² 0,97, MAE 0,44, RMSE 1,13. Hasil tajuk: R² 0,93 (MAPE 17,6%). Tanaman tunggal dari pandang depan: R² 0,93; pandang atas 0,84; BP-Net 0,77 pada uji.

Pada 66 tanaman tunggal, foto depan dan atas dideteksi terpisah, lalu hitungannya dijumlahkan atau dirata-ratakan tanpa penautan buah antarpandang. Galat mutlak rerata regresi terhadap hasil panen 10,25 g dari depan, 16,45 g dari atas, dan 10,76 g dari jumlah keduanya (R² 0,93, 0,84, dan 0,93), sehingga pandang kedua tidak memperbaiki taksiran.
