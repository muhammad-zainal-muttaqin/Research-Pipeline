# Detection of maturity and counting of blueberry fruits based on attention mechanism and bi-directional feature pyramid network

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `zhai2024detection` |
| Judul asli | Detection of maturity and counting of blueberry fruits based on attention mechanism and bi-directional feature pyramid network |
| Penulis | Zhai, Xuetong; Zong, Ziyan; Xuan, Kui; Zhang, Runzhe; Shi, Weiming; Liu, Hang; Han, Zhongzhi; Luan, Tao |
| Tahun | 2024 |
| Venue | Journal of Food Measurement and Characterization |
| Kode | C4 (Atribut kelas dan pencacahan) |
| Tanaman | blueberry |

## Tautan Akses
- PDF: [zhai2024detection.pdf](../pdf/zhai2024detection.pdf)
- DOI resmi: https://doi.org/10.1007/s11694-024-02640-5

## Gambaran Umum

Kajian ini (*Journal of Food Measurement and Characterization* 18, 2024) mendeteksi kematangan blueberry dua kelas (matang dan belum matang) dan menampilkan jumlah buah di setiap citra. Gagasannya menambahkan mekanisme perhatian (CBAM, SE, CA, SimAM) dan jaringan piramida fitur dua arah berbobot (BiFPN) ke YOLOv5s.

Perhatian dipasang di dua tempat, pada lapisan C3 tulang punggung atau sesudah lapisan SPPF, lalu dikombinasikan dengan BiFPN dalam delapan konfigurasi. Makalah menyebut hitungan buah tanpa membedakan kelas, tetapi gambarnya menampilkan jumlah matang dan belum matang di setiap citra.

Data: 192 citra, sebagian dari kebun di Qingdao dan sebagian dari pengerukan web, berisi 2.515 buah (1.612 belum matang, 903 matang), dibagi 8:1:1. Uji terdiri dari sekitar 19 citra.

Hasil: YOLOv5s dasar mAP50 86,4%; dengan CA sesudah SPPF 91,1% (recall 88,2%, presisi 88,8%); SE dengan BiFPN 90,5%. Perhatian di lapisan C3 menurunkan mAP50 (80,6% sampai 85,0%). BiFPN tidak konsisten menambah mutu.

Pencacahan hanya diperagakan pada tiga citra contoh dengan diagram batang buah sebenarnya, terlewat, dan salah deteksi; satu citra salah mendeteksi jari dan buah bertumpuk. Tidak ada galat hitungan (MAE atau RMSE) pada seluruh uji. Setiap citra dicacah sendiri tanpa penautan antarcitra.
