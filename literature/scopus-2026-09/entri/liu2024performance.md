# Performance evaluation of newly released cameras for fruit detection and localization in complex kiwifruit orchard environments

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `liu2024performance` |
| Judul asli | Performance evaluation of newly released cameras for fruit detection and localization in complex kiwifruit orchard environments |
| Penulis | Liu, Xiaojuan; Jing, Xudong; Jiang, Hanhui; Younas, Shoaib; Wei, Ruiyang; Dang, Haojie; Wu, Zhenchao; Fu, Longsheng |
| Tahun | 2024 |
| Venue | Journal of Field Robotics |
| Kode | C5 (Depth, 3D, dan non-RGB) |
| Tanaman | kiwifruit |

## Tautan Akses
- PDF: [liu2024performance.pdf](../pdf/liu2024performance.pdf)
- DOI resmi: https://doi.org/10.1002/rob.22297

## Gambaran Umum

Kajian ini (*Journal of Field Robotics* 2024) membandingkan tiga kamera kedalaman baru, yaitu Azure Kinect, RealSense D435 (RGB-D, kamera warna dengan peta kedalaman), dan ZED 2i (stereo binokular), untuk mendeteksi dan melokalisasi buah kiwi di kebun yang kompleks. Titik lokalisasi yang dipilih adalah titik tengah kaliks (sisa kelopak di ujung buah) tiap buah.

Ketiga kamera dipasang pada satu penyangga dan memotret kanopi dari bawah secara vertikal. YOLOv5x mendeteksi kelas "Kiwi" dan "Calyx". Strategi pemartisian citra tumpang tindih (potongan 640 x 640 piksel, tumpang tindih 20%) dipakai untuk kaliks yang kecil. Koordinat 3D dihitung dari kalibrasi, parameter ekstrinsik, dan peta kedalaman dengan pencarian tetangga sampai 15 piksel.

Data diambil di kebun Meixian pada akhir Oktober 2021 dan 2022 (kultivar Hayward): 3.496 citra, dengan 160 citra RGB-D dan 40 pasang citra binokular awal dibagi latih dan uji 4:1, lalu diaugmentasi menjadi 1.152 citra latih per kamera. Acuan lokalisasi adalah pengukur jarak laser pada 89 buah di 10 area.

mAP sebelum pemartisian 93,2%, 91,3%, dan 95,8% (Kinect, D435, ZED 2i). AP kaliks naik 13,00, 16,30, dan 7,70 poin setelah pemartisian. RealSense D435 memberi simpangan absolut rerata terendah pada sumbu X dan Z serta waktu lokalisasi tercepat. Kajian ini tidak mencacah buah dan tidak menggabungkan citra antarsisi.
