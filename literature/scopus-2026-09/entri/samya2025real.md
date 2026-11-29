# Real-Time Mango Counting Using Ghost-YOLOv11: A Lightweight Object Detection Approach

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `samya2025real` |
| Judul asli | Real-Time Mango Counting Using Ghost-YOLOv11: A Lightweight Object Detection Approach |
| Penulis | Samya, Banoth; Rambabu, Bandi; Lakumarapu, Srikanth; Reddy, Algubelly Yashwanth; Prasad, Gollanapalli V |
| Tahun | 2025 |
| Venue | 2nd Asian Conference on Intelligent Technologies Acoit 2025 |
| Kode | C2 (Pencacahan satu pandang) |
| Tanaman | mango |

## Tautan Akses
- PDF: [samya2025real.pdf](../pdf/samya2025real.pdf)
- DOI resmi: https://doi.org/10.1109/acoit66109.2025.11436762

## Gambaran Umum

Kajian ini (konferensi ACOIT 2025) mengusulkan Ghost-YOLOv11n untuk pencacahan mangga secara waktu nyata pada perangkat tepi. Model mengganti lapisan Conv dan blok C3k2 pada YOLOv11n dengan GhostConv dan C3k2Ghost, yaitu modul yang membangkitkan sebagian peta fitur melalui transformasi linear murah. Lapisan Conv pertama, SPPF, dan C2PSA dipertahankan.

Data berupa MangoYOLO. Setelah augmentasi (pembalikan, rotasi 90 derajat, pemangkasan, saturasi dan kecerahan) terdapat 4.154 citra: 3.636 latih, 346 validasi, 172 uji, semuanya berukuran 512 x 512. Semua model dilatih dari awal selama 150 epoch pada satu GPU Tesla T4. Ambang kepercayaan 0,55 dan IoU 0,25 dipilih dengan pencarian kisi pada validasi YOLOv11n dan dipakai untuk semua model.

Pada citra uji, Ghost-YOLOv11n memiliki 1,84 juta parameter (YOLOv11n 2,58 juta) dan latensi 4,9 ms (YOLOv11n 7,4 ms). MAE hitungan 0,773 dan RMSE 1,287, dibandingkan 0,884 dan 1,351 pada YOLOv11n serta 0,814 dan 1,276 pada YOLOv11m. mAP@50-95 70,33% berada di bawah YOLOv11n (71,31%).

Setiap citra dicacah sendiri, acuan hitung adalah anotasi kotak per citra, dan hanya ada satu split uji. Le dkk. 2026 memakai model, data, pembagian data, dan hasil hitung yang sama dengan penulis yang berbeda; sebabnya belum diketahui. Laporan itu dikeluarkan dari peta sebagai laporan kedua.
