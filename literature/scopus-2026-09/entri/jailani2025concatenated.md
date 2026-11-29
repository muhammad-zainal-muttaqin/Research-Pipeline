# Concatenated Image Technique Approach to Optimize AI Detection Inference Time and Resource Utilization

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `jailani2025concatenated` |
| Judul asli | Concatenated Image Technique Approach to Optimize AI Detection Inference Time and Resource Utilization |
| Penulis | Jailani, Bayhaqi Mohd; Mustafa, Muhammad Farhan; Hamzah, Amirullah; Hasan, Hasmarina; Kadim, Zulaikha |
| Tahun | 2025 |
| Venue | Proceedings 2025 7th International Conference on Intelligent Autonomous Systems Icoias 2025 |
| Kode | C3 (Pencitraan TBS kelapa sawit) |
| Tanaman | oil palm |

## Tautan Akses
- PDF: [jailani2025concatenated.pdf](../pdf/jailani2025concatenated.pdf)
- DOI resmi: https://doi.org/10.1109/icoias69065.2025.00011

## Gambaran Umum

Kajian ini (ICoIAS 2025) membandingkan tiga cara menjalankan detektor YOLOv11 untuk tandan buah segar (TBS) sawit pada robot dengan banyak kamera: inferensi satu citra, inferensi *batch* sembilan citra, dan *Concatenated Image Technique* (CIT). Pada CIT, sembilan citra dari kamera berbeda ditempel menjadi satu kisi 3×3 berukuran 640×640 piksel, lalu dideteksi dalam satu kali lintasan jaringan. Tujuannya menekan waktu dan beban perangkat keras, bukan menggabungkan pandangan pada tandan yang sama.

Data berisi 4.782 citra TBS berlabel dari berbagai kebun, dibagi 3.000 latih, 882 validasi, dan 900 uji. Model 1 dilatih dengan citra tunggal, model 2 dengan citra kisi 3×3, masing-masing 300 *epoch* dengan hiperparameter sama. Kecepatan diukur pada GPU RTX 2080 dan pada CPU saja memakai 900 citra uji.

Akurasi hanya dilaporkan sebagai F1 dari kurva latih: 0,98 untuk model 1 dan 0,95 untuk model 2, dengan waktu latih turun dari 2 jam 22 menit menjadi 26 menit 55 detik (sekitar 81%). Pada GPU, *batch*-9 mencapai 77,56 citra/detik, CIT 69,63 citra/detik, dan inferensi tunggal 66,76 citra/detik; beban GPU CIT 5,6% berbanding 23,5% dan 30,2%. Pada CPU, CIT mencapai 35,03 citra/detik, sekitar 3,3 kali lipat dari 10,53 dan 10,46 citra/detik.

Batasnya: tidak ada pencacahan, tidak ada evaluasi mAP pada 900 citra uji, dan setiap kotak dideteksi per citra. Kisi sembilan citra tidak berasal dari sisi pohon yang sama dan tidak ada penautan tandan antarcitra.
