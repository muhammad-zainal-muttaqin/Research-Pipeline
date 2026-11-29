# Deep Learning-Based Unripe Grape Bunch Detection and Counting: A Case Study of Vitis vinifera cv. Cabernet Sauvignon in South Africa

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `pobleteecheverria2026deep` |
| Judul asli | Deep Learning-Based Unripe Grape Bunch Detection and Counting: A Case Study of Vitis vinifera cv. Cabernet Sauvignon in South Africa |
| Penulis | Poblete-Echeverria, Carlos; Conradie, Mell; Liebenberg, Talitha; Trombetta, Nicola Gerardo; Brizzolara, Stefano; Tonutti, Pietro; Nepi, Pietro Emilio |
| Tahun | 2026 |
| Venue | Proceedings 2026 IEEE 5th International Conference on Intelligent Reality Icir 2026 |
| Kode | C2 (Pencacahan satu pandang) |
| Tanaman | grape |

## Tautan Akses
- PDF: [pobleteecheverria2026deep.pdf](../pdf/pobleteecheverria2026deep.pdf)
- DOI resmi: https://doi.org/10.1109/icir70631.2026.11628290

## Gambaran Umum

Kajian kasus ini (konferensi IEEE ICIR 2026) mendeteksi dan mencacah tandan anggur Cabernet Sauvignon setelah penutupan tandan memakai YOLO26n pada citra RGB. Tujuannya menyediakan alat perkiraan hasil per tanaman anggur yang mudah dipakai petani.

Data diambil di kebun percobaan Welgevallen, Stellenbosch, Afrika Selatan, musim 2024-2025. Foto kanopi per tanaman diambil dari jarak 1,5 m dengan kamera 20 megapiksel, lalu dipangkas pada penanda batas tanaman. Ada 480 citra beranotasi dari 120 tanaman, dengan semua tandan terlihat, termasuk yang tertutup sebagian, diberi satu kelas. Pembagian 80% latih dan 20% validasi; augmentasi hanya pada data latih. Model dimulai dari bobot pralatih dan di-*fine-tune*.

Pada validasi (96 citra, 436 tandan), presisi 0,867, recall 0,821, F1 0,843, mAP@0,5 0,872 dan mAP@0,5:0,95 0,440. Hitungan per citra dibandingkan dengan hitungan acuan: R2 0,767 dengan kemiringan 0,88, yaitu cenderung meremehkan pada kerapatan tinggi. Kegagalan terutama pada daun lebat dan tandan yang saling menutup. Latensi CPU sekitar 25,1 ms per citra.

Setiap citra dicacah sendiri; penulis menyebut akuisisi multipandang hanya sebagai pekerjaan lanjutan. Tidak ada set uji terpisah dari validasi yang dipakai memantau pelatihan, dan tidak jelas apakah pembagian dilakukan per tanaman. Abstrak melaporkan 6.000 citra, mAP sampai 90%, F1 0,85, dan RMSE 2,5 tandan, tetapi RMSE tidak muncul di badan teks.
