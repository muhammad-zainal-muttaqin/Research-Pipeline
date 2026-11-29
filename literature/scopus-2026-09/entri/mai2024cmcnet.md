# CMCNet: Colorization-Aware Mix-Uncertainty-Adaptive Consistency Network for Semi-Supervised Fruit Counting

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `mai2024cmcnet` |
| Judul asli | CMCNet: Colorization-Aware Mix-Uncertainty-Adaptive Consistency Network for Semi-Supervised Fruit Counting |
| Penulis | Mai, Xiaochun; Zhu, Meilu; Yuan, Yixuan |
| Tahun | 2024 |
| Venue | IEEE Transactions on Automation Science and Engineering |
| Kode | C2 (Pencacahan satu pandang) |

## Tautan Akses
- PDF: [mai2024cmcnet.pdf](../pdf/mai2024cmcnet.pdf)
- DOI resmi: https://doi.org/10.1109/tase.2023.3318008

## Gambaran Umum

Kajian ini (IEEE Transactions on Automation Science and Engineering 21, 2024) mencacah buah jeruk dengan *semi-supervised learning*, yaitu melatih dengan sedikit citra berlabel dan banyak citra tanpa label. Jaringan guru-siswa (CMCNet) memprediksi peta kepadatan, dan hitungan buah adalah jumlah nilai peta itu. Konsistensi antara guru dan siswa pada citra tanpa label diberi bobot oleh ketidakpastian. Ketidakpastian dihitung dari peta kepadatan dan dari tugas bantu pewarnaan citra abu-abu, lalu piksel yang sulit dipakai lebih dahulu.

Data adalah dua video kebun jeruk dari drone: Clustered-Fruit (2017) dan Fruit-2019. Bingkai diambil dari video, dipotong menjadi citra 480×270, dan dibagi 3.000 latih, 1.230 validasi, 1.216 uji untuk Clustered-Fruit (13.502 buah), serta 11.854, 3.888, 3.888 untuk Fruit-2019 (23.999 buah). Pada metode semi-terawasi, set latih dibagi berlabel dan tanpa label dengan rasio 2:3.

Pada Clustered-Fruit, MAE 1,76 dan MSE 2,63 per citra potongan, sama dengan MAE metode terawasi terbaik (BL, 1,76) dan lebih rendah daripada Mean-Teacher (1,93; 2,87). Pada Fruit-2019, MAE 0,87 dan MSE 2,02. Acuannya adalah anotasi titik pada citra. Pada Fruit-2019 hanya buah pada barisan terdekat yang dianotasi.

Batas: setiap potongan citra dicacah sendiri tanpa penautan antarpandang. Cara memisahkan bingkai latih dan uji dari video yang sama tidak dinyatakan.
