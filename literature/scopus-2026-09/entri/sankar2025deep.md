# Deep learning based Mango Yield Prediction and Classification Enhancement using YOLOv11L and DenseNet121 Architecture

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `sankar2025deep` |
| Judul asli | Deep learning based Mango Yield Prediction and Classification Enhancement using YOLOv11L and DenseNet121 Architecture |
| Penulis | Sankar Sai Prasad, Pasupuleti Siva; Kumar Chandra Sekhar, Aakash; Shaik, Ayesha; Murugesan, Shanmugakumar; Balasundaram, A |
| Tahun | 2025 |
| Venue | 2025 3rd International Conference on Sustainable Computing and Smart Systems Icscss 2025 |
| Kode | C4 (Atribut kelas dan pencacahan) |
| Tanaman | mango |

## Tautan Akses
- PDF: [sankar2025deep.pdf](../pdf/sankar2025deep.pdf)
- DOI resmi: https://doi.org/10.1109/icscss64956.2025.11500660

## Gambaran Umum

Makalah ini mengusulkan alur dua tahap untuk mangga pada pohon di kebun: YOLOv11-L mendeteksi buah, lalu DenseNet121 mengklasifikasikan setiap potongan buah ke empat tahap kematangan (awal, pramatang, matang, dan mulai masak). Hasilnya berupa laporan jumlah buah per tahap untuk setiap citra, dan dari jumlah itu hasil panen diperkirakan dengan penjumlahan bobot per tahap.

Citra diambil di Distrik Chittoor, Andhra Pradesh, dengan telepon pintar dan kamera DSLR pada berbagai jam dan cahaya. Jumlah citra per kelas adalah 510, 520, 523, dan 500. Data dibagi menjadi 3.261 citra latih, 508 citra validasi, dan 257 citra uji, dan penulis menyatakan pembagian dilakukan tanpa kebocoran data. Pelatihan dilakukan 100 epoch pada MacBook Air tanpa GPU terpisah.

Hasil utama detektor berupa mAP@0,50, presisi, dan *recall*. Abstrak menyebut 92,3%, 88,3%, dan 88,8%, sedangkan bagian hasil menyebut 95%, 94%, dan 92% serta F1 93%. Perbandingan dengan YOLOv5, Faster R-CNN, dan SSD hanya diuraikan secara kualitatif.

Batas yang dapat diperiksa: setiap citra diproses sendiri tanpa penggabungan pandang. Hitungan buah dan perkiraan hasil panen tidak dievaluasi terhadap hitungan manual atau data panen. Tidak ada angka hasil per kelas kematangan selain gambar matriks kebingungan.
