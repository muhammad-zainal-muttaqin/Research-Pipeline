# Effect of Pre-processing Dataset on Classification Performance of Deep Learning Model for Detection of Oil Palm Fruit Ripe

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `suharjito2022effect` |
| Judul asli | Effect of Pre-processing Dataset on Classification Performance of Deep Learning Model for Detection of Oil Palm Fruit Ripe |
| Penulis | Suharjito; Wonohardjo, Eduard Pangestu; Pratama, Devriady; Sahroni Industrial, Taufik Roni; August Computer, Ryan Alpha; Marimin |
| Tahun | 2022 |
| Venue | 9th International Conference on ICT for Smart Society Recover Together Recover Stronger and Smarter Smartization Governance and Collaboration Iciss 2022 Proceeding |
| Kode | C3 (Pencitraan TBS kelapa sawit) |
| Tanaman | oil palm |

## Tautan Akses
- PDF: [suharjito2022effect.pdf](../pdf/suharjito2022effect.pdf)
- DOI resmi: https://doi.org/10.1109/iciss55894.2022.9915269

## Gambaran Umum

Kajian ini (konferensi ICISS, 2022) menguji apakah praproses citra mengubah akurasi klasifikasi kematangan tandan buah segar (TBS) kelapa sawit. Praproses yang dipakai adalah penghapusan latar dengan layanan *remove.bg* dan augmentasi rotasi. Tugasnya klasifikasi satu citra satu tandan ke enam kelas: mentah, kurang matang, matang, terlalu matang, abnormal, dan tandan kosong.

Data berupa 677 citra tandan dari bagian penyortiran industri sawit, dibagi 70% latih, 10% validasi, dan 20% uji (474, 64, dan 139 citra). Rotasi dilakukan 8 kali pada 45 derajat atau 12 kali pada 30 derajat memakai alat daring. Tiga jaringan dilatih: AlexNet, MobileNetV1, dan MobileNetV2.

Pada rotasi 45 derajat, akurasi AlexNet 0,5 serta MobileNetV1 dan V2 masing-masing 0,73. Pada rotasi 30 derajat, akurasi AlexNet 0,66, MobileNetV1 0,8, dan MobileNetV2 0,76. Angka berasal dari matriks konfusi satu kali pelatihan per konfigurasi, tanpa ulangan.

Makalah tidak melatih model tanpa praproses, sehingga klaim bahwa praproses menaikkan kinerja tidak diuji terhadap pembanding. Tahap augmentasi tidak dinyatakan terjadi sebelum atau sesudah pembagian data, sehingga kebocoran antar-himpunan tidak dapat dikesampingkan. Tidak ada pencacahan, pandang jamak, atau pelacakan; setiap citra diklasifikasi sendiri.
