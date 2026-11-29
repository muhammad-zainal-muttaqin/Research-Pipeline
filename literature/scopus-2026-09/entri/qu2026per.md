# Per-tree citrus count regression from single-view images via lightweight deep learning

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `qu2026per` |
| Judul asli | Per-tree citrus count regression from single-view images via lightweight deep learning |
| Penulis | Qu, Hongchun; Zhang, Zhengchuan |
| Tahun | 2026 |
| Venue | Agronomy Journal |
| Kode | C2 (Pencacahan satu pandang) |
| Tanaman | citrus |

## Tautan Akses
- PDF: [qu2026per.pdf](../pdf/qu2026per.pdf)
- DOI resmi: https://doi.org/10.1002/agj2.70400

## Gambaran Umum

Kajian ini (*Agronomy Journal* 2026) memperkirakan jumlah buah jeruk mandarin per pohon dari satu foto dengan regresi jaringan EfficientNet-B0, bukan dengan deteksi buah. Jaringan memetakan citra langsung ke angka. Label diakarkan (akar kuadrat) untuk menekan ekor distribusi dan sampel dengan lebih dari 120 buah diberi bobot 2,0 pada fungsi kerugian Huber.

Data berupa 929 foto dari 85 pohon di satu kebun di Neijiang, Sichuan, diambil dengan telepon genggam dari beberapa arah mengelilingi pohon pada tiga sudut elevasi. Acuan setiap foto adalah jumlah seluruh buah pada pohon, dihitung manual di lapangan. Pohon dipilih dengan 20 sampai 180 buah (rerata 71,02). Validasi silang lima lipatan dikelompokkan per pohon, sekitar 188 citra validasi per lipatan.

Rerata lima lipatan: MAE 20,32 buah, RMSE 26,92, SMAPE 29,23%, R2 0,51 (kemiringan regresi 0,58). ResNet18 mencapai MAE 20,33 dan MobileNetV2 20,96. Pada sampel hasil sedang, MAE 14,8 (tutupan daun rendah) dan 14,1 (sedang) naik menjadi 19,4 pada tingkat oklusi berat, dengan bias meremehkan. Sudut foto berpengaruh kecil.

Setiap foto diprediksi sendiri dan prediksi dari arah berbeda pada pohon yang sama tidak digabung. Tidak ada set uji terpisah dari lipatan yang dipakai memilih resolusi, transformasi label, dan arsitektur.
