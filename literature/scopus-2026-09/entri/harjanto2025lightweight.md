# Lightweight YOLOv8n Segmentation and ShuffleNetV2 Transfer Learning Integration for Oil Palm Fruit Ripeness Classification

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `harjanto2025lightweight` |
| Judul asli | Lightweight YOLOv8n Segmentation and ShuffleNetV2 Transfer Learning Integration for Oil Palm Fruit Ripeness Classification |
| Penulis | Harjanto, Nicholas Farandi; Pradnya Dewi, Ni Putu Ayu Sekar; Iswanto, Irene Anindaputri |
| Tahun | 2025 |
| Venue | International Conference on Information and Communications Technology Icoiact |
| Kode | C3 (Pencitraan TBS kelapa sawit) |
| Tanaman | oil palm |

## Tautan Akses
- PDF: [harjanto2025lightweight.pdf](../pdf/harjanto2025lightweight.pdf)
- DOI resmi: https://doi.org/10.1109/icoiact67584.2025.11344923

## Gambaran Umum

Kajian ini (ICOIACT 2025) mengklasifikasikan kematangan tandan sawit dalam empat kelas, yaitu mentah, setengah matang, matang penuh, dan lewat matang, dengan model ringan yang cocok untuk perangkat tanpa sambungan internet. Gagasannya memakai segmentasi YOLOv8n-Seg untuk memotong tandan dari latar, lalu mengklasifikasikan potongan itu dengan ShuffleNetV2 yang dilatih lanjut dari bobot praterlatih (*transfer learning*).

Data diambil dari set data publik Mendeley untuk kematangan sawit dengan lima kelas, dengan 4.728 citra. Kelas busuk dibuang, dan sekitar 600 citra per kelas dipilih acak, sehingga 2.400 citra menghasilkan 2.601 potongan tandan (628 mentah, 656 setengah matang, 682 matang penuh, 635 lewat matang). Citra dengan beberapa kelas dikeluarkan secara manual. Segmentor dilatih dengan satu kelas pada pembagian 80:20 dan memperoleh mAP50 0,96 serta mAP50-95 0,80. Klasifikator dilatih 20 *epoch* pada pembagian 70:20:10.

ShuffleNetV2 pada potongan hasil segmentasi mencapai akurasi 98,07% dan F1 berbobot 98,08%. Tanpa segmentasi, ShuffleNetV2 mencapai 91,49%, selisih 6,58 poin; EfficientNetB0 dan MobileNetV3-Small naik dari 92,29% dan 91,51% menjadi 94,71% dan 94,02%. Kesalahan utama terjadi antara kelas setengah matang, lewat matang, dan matang penuh.

Batasnya: tidak ada pencacahan, setiap potongan diklasifikasi sendiri, dan tanaman asal citra tidak dinyatakan. Pembagian dilakukan pada potongan, bukan pada pohon atau citra, sehingga kebocoran data tidak dapat dikesampingkan. Kesimpulan menyebut akurasi 95,49%, berbeda dari 98,07% di abstrak.
