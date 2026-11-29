# A Density Map Estimation Model with DropBlock Regularization for Clustered-Fruit Counting

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `mai2019density` |
| Judul asli | A Density Map Estimation Model with DropBlock Regularization for Clustered-Fruit Counting |
| Penulis | Mai, Xiaochun; Jia, Xiao; Deng, Xiaoling; Meng, Max Q.-H. |
| Tahun | 2019 |
| Venue | IEEE International Conference on Intelligent Robots and Systems |
| Kode | C2 (Pencacahan satu pandang) |

## Tautan Akses
- PDF: [mai2019density.pdf](../pdf/mai2019density.pdf)
- DOI resmi: https://doi.org/10.1109/iros40897.2019.8967551

## Gambaran Umum

Kajian ini (IROS 2019) mencacah buah jeruk bergerombol dari citra drone. Metode berbasis deteksi lemah pada buah kecil dan tertutup, sedangkan regresi jumlah langsung kurang tangguh pada gerombol. Karena itu model memprediksi peta kepadatan Gaussian, dan hitungan citra adalah jumlah nilai peta itu. Modelnya MCNN (tiga cabang konvolusi dengan ukuran filter berbeda) yang diberi *DropBlock* (regularisasi yang membuang blok fitur berdekatan) untuk menurunkan varians prediksi.

Data baru, Clustered-Fruit, berasal dari video drone Bebop-2 di kebun jeruk percobaan pada musim panen. Terdapat 217 bingkai 1920×1080 dengan 13.502 buah teranotasi titik pusat oleh dua penganotasi (bagian hasil menulis 15.357 buah). Pembagian 100 latih, 41 validasi, 76 uji. Bingkai dipotong acak 480×270 menjadi 3.000, 1.230, dan 1.216 citra. Bingkai berdekatan dalam video saling tumpang tindih.

Pada 1.216 potongan uji, MCNN dengan DropBlock (peluang buang 0,1, blok 3) mencapai MAE 2,78 dan MSE 3,73, dibandingkan MCNN 3,11 dan 4,29. Pada 76 citra uji ukuran asli, MAE 17,85 dan MSE 23,53, turun sekitar 3,3 dari model pembanding terbaik. Acuannya anotasi titik pada citra.

Batas: setiap citra dicacah sendiri, tanpa penggabungan antarpandang, dan buah yang tertutup penuh tidak dihitung. Makalah ini menyatakan integrasi sudut pandang sebagai pekerjaan lanjutan.
