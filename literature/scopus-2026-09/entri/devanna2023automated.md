# Automated detection and counting of grape bunches using a farmer robot

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `devanna2023automated` |
| Judul asli | Automated detection and counting of grape bunches using a farmer robot |
| Penulis | Devanna, Rosa Pia; Reina, Giulio; Milella, Annalisa |
| Tahun | 2023 |
| Venue | Proceedings of SPIE the International Society for Optical Engineering |
| Kode | C1 (Gabungan beberapa pengamatan) |
| Tanaman | grape |

## Tautan Akses
- PDF: [devanna2023automated.pdf](../pdf/devanna2023automated.pdf)
- DOI resmi: https://doi.org/10.1117/12.2673962

## Gambaran Umum

Kajian ini (Proc. SPIE 12621, 2023) mendeteksi dan mencacah tandan anggur di kebun dari citra RGB dan kedalaman (*depth*) yang diambil robot pertanian. Gagasannya memisahkan tandan yang saling berdekatan memakai gradien kedalaman, bukan jaringan deteksi instans yang butuh banyak label.

Citra RGB disegmentasi dengan DeepLabV3+ berpunggung ResNet50 menjadi buah dan bukan buah. Jaringan disetel pada 315 citra berlabel. Topeng buah diproyeksikan ke citra kedalaman, kedalaman yang rusak diinterpolasi, lalu gradien kedalaman dibatasi ambang untuk memisahkan klaster tandan.

Data diambil dengan kamera Intel RealSense D435 pada robot Polibot, 6 Hz, jarak sekitar 1,5 m, di kebun anggur Italia selatan pada September 2021. Lima belas tanaman dipilih; tiga citra berurutan per tanaman dijahit menjadi satu citra panorama sebelum dicacah. Acuan ada dua: hitung manual setelah panen (GT) dan hitung visual pada panorama (VGT).

Galat mutlak rerata terhadap VGT 1,87 tandan (simpangan baku 1,55; R2 0,671), sedangkan terhadap GT 5,93 (simpangan baku 3,63; R2 0,157). Penulis menyebut selisih itu berasal dari tandan yang tertutup atau di luar bidang pandang. Tidak ada pelacakan antarbingkai maupun peta 3D; penggabungan hanya penjahitan tiga citra per tanaman.
