# Tugas Peninjau

Diperbarui 29 November 2026. Ini satu-satunya daftar keputusan yang menunggu
Anda.

- [ ] **4.31 Kelompok 40 PDF baru (29 November 2026).** Apakah kelompok di bawah
  ini benar? Teks lengkapnya ada di `teks/<kunci>.txt`; nomor baris di kolom
  alasan merujuk berkas itu. Usul AI ditulis di
  [`../topik/penyaringan/teks_lengkap.txt`](../topik/penyaringan/teks_lengkap.txt)
  sesudah disetujui. Tabel pertama memuat 12 usul yang mengubah keanggotaan atau
  kelompok; tabel kedua memuat 28 usul yang tetap di kelompoknya.

  **Yang berubah (perlu perhatian khusus):**

  | Kajian | Kelompok di tahap abstrak | Usul dari teks lengkap | Alasan dan tempat di teks |
  |---|---|---|---|
  | Yang dkk. 2026, deteksi dan taksiran hasil bluberi (`yang2026yolo`) | Kelas dan hitungan dari citra tunggal (C4) | **Pindah ke kelompok multi-observasi (C1), koreksi statistik (M1), beberapa pandang diskret (D)**; pilihan lain: C4 tetap | Setiap tanaman difoto dari depan dan atas; jumlah atau rerata hitungan buah matang dari kedua foto menjadi masukan regresi hasil (baris 562-570), 66 tanaman ditimbang (baris 289-291). R² 0,93 dari depan saja, 0,84 dari atas, 0,93 gabungan; MAE 10,25, 16,45, dan 10,76 g (baris 1586-1600, Tabel 10). Gabungan tidak lebih baik daripada pandang depan |
  | Subasinghe dkk. 2026, CocoSense, kelapa (`subasinghe2026cocosense`) | Pencacahan dari satu pandang (C2) | **Pindah ke C1, penjumlahan tanpa koreksi (M0), D**; pilihan lain: C2 tetap | Dua foto dari sisi berlawanan, N = N_A + N_B (baris 367-378). Faktor 1,1 dikenakan pada taksiran hasil untuk buah yang tertutup penuh, bukan pada hitung ganda (baris 381-388). r = 0,89 terhadap jumlah buah sebenarnya (baris 663-664); jumlah pohon uji dan cara hitung acuan tidak dinyatakan |
  | Devanna dkk. 2023, tandan anggur dari robot kebun (`devanna2023automated`) | Depth, 3D, atau non-RGB (C5) | **Pindah ke C1, geometri (M4), video lintasan (V)**; pilihan lain: C5 tetap | Tiga citra berurutan per tanaman dijahit menjadi panorama, lalu tandan dicacah di panorama (baris 121-124); PROTOKOL §4 memasukkan panorama ke C1 M4. Pada 15 tanaman, galat rerata 1,87 terhadap hitungan di panorama dan 5,93 terhadap hitungan panen; R² 0,671 dan 0,157 (baris 129-135) |
  | Priyanka dkk. 2024, tomat matang dan mentah (`priyanka2024deep`) | C2 | **Pindah ke C4** | Tomat matang dan mentah dicacah terpisah pada citra uji; ketepatan rerata 97,57% dan 91,19% terhadap hitungan tangan (baris 301-484) |
  | Le dkk. 2026, Ghost-YOLOv11 mangga (`le2026ghost`) | C2 | **Dikeluarkan, E8 (laporan kedua)**; pilihan lain: Le dipertahankan dan Samya dikeluarkan, atau keduanya tetap | Penulis dan afiliasinya berbeda dari Samya dkk. 2025 (`samya2025real`), tetapi model, set data (4.154 citra, 3.636/346/172), dan hasilnya sama: MAE 0,773, RMSE 1,287, mAP50-95 70,34 (Le, baris 219-222 dan 262-312) dan 0,77326, 1,28724, 70,327 (Samya, baris 301-305 dan 636-676). Baris YOLOv8n, YOLOv11n, dan YOLOv11m juga sama; hanya galat YOLOv10n, jumlah komputasi, dan latensi yang berbeda. Samya terbit lebih dahulu (Oktober 2025). Alasan kesamaannya belum diketahui |
  | Aral dkk. 2024, zaitun (`aral2024tree`) | C2 | **Dikeluarkan, E5 (tanpa evaluasi hitungan)** | Hanya mAP 61%, presisi 70%, recall 55%; hitungan disebut mudah diperoleh tanpa angka (baris 413-415, 436-440) |
  | Sugiyama dan Yoshida 2024, yuzu (`sugiyama2024improving`) | C2 | **Dikeluarkan, E5** | Hanya kurva presisi-recall dan AP untuk tiga cara pelabelan buah tertutup (baris 165-222); tidak ada galat hitung |
  | Shrawne dkk. 2026, RetinaNet (`shrawne2026improving`) | C2 | **Dikeluarkan, E5** | Judulnya menyebut pencacahan, tetapi yang dilaporkan hanya mAP pada empat set data (baris 221-249, 291-309) |
  | Maheswari dkk. 2022, jambu biji dengan U-Net (`maheswari2022yield`) | C2 | **Dikeluarkan, E5** | Hanya akurasi piksel (uji 0,6217); hitungan disebut dapat dilakukan tanpa hasil (baris 374-379, 428) |
  | Choudhary dkk. 2025, bluberi liar (`choudhary2025innovative`) | C4 | **Dikeluarkan, E5**; pilihan lain: C4 tetap | Klasifikasi potongan foto menjadi hijau, merah, dan biru; tidak ada deteksi per buah dan tidak ada hitungan yang dibandingkan dengan acuan. MAE ditulis 75,5% tanpa besaran yang diukur (baris 204-213, 428-468) |
  | Liu dkk. 2026, ukuran lemon dengan LiDAR hiperspektral (`liu2026fruit`) | C5 | **Dikeluarkan, E2 (hanya laboratorium)**; pilihan lain: C5 tetap karena buah masih di pohon | Enam sampel pohon lemon dipindai di laboratorium dengan latar kain hitam (baris 161-167) |
  | Shao dkk. 2024, parameter buah lemon dengan LiDAR hiperspektral (`shao2024feasibility`) | C5 | **Dikeluarkan, E2 (hanya laboratorium)**; pilihan lain: C5 tetap karena buah masih di pohon | Lima pohon lemon dalam pot di laboratorium, satu buah ditempel dengan pita agar tidak jatuh (baris 201-209) |

  **Yang tetap:**

  | Kajian | Usul | Alasan dan tempat di teks |
  |---|---|---|
  | Samya dkk. 2025, Ghost-YOLOv11 mangga (`samya2025real`) | C2 tetap | MAE 0,773 per citra pada 172 citra uji MangoYOLO (baris 301-305, 636-676); lihat Le dkk. 2026 di atas |
  | Aggarwal dkk. 2025, tomat (`aggarwal2025agriculture`) | C2 tetap; pilihan lain: C1 | Foto dari depan, belakang, dan atas; faktor hitung ganda disebut tanpa nilai dan tidak dievaluasi (baris 187-192). Akurasi hitungan 98% dinilai per citra tanaman (baris 485-486, 555-556) |
  | He dkk. 2026, kenari dari UAV (`he2026walnut`) | C2 tetap | Petak 1024×1024 dicacah sendiri; R² 0,882 dan RMSE 7,49 pada data validasi (baris 184-201, 727-735) |
  | Lv dkk. 2024, jeruk (`lv2024ldc`) | C2 tetap | Empat arah per pohon, tetapi setiap citra dicacah sendiri; RMSE 8,63 pada 112 citra dari sebagian validasi dan uji (baris 214-218, 809-822) |
  | Mai dkk. 2019, peta kepadatan jeruk (`mai2019density`) | C2 tetap | MAE 2,78 per potongan dan 17,85 per citra asli (baris 576-580) |
  | Mai dkk. 2024, CMCNet (`mai2024cmcnet`) | C2 tetap | Pencacahan semi-terawasi per potongan citra; MAE 1,76 pada Clustered-Fruit, sama dengan metode terawasi penuh BL (baris 840-861, 905-910). Set datanya sama dengan Mai dkk. 2019, metodenya berbeda |
  | Pichhika dkk. 2026, mangga (`pichhika2026tree`) | C2 tetap | Hitungan dievaluasi hanya pada empat citra, akurasi 77,3% (baris 463-481) |
  | Poblete-Echeverría dkk. 2026, tandan anggur (`pobleteecheverria2026deep`) | C2 tetap | Satu foto per tanaman; hitungan per citra R² 0,767, kemiringan 0,88 (baris 320-331) |
  | Qu dan Zhang 2026, jumlah jeruk per pohon (`qu2026per`) | C2 tetap; pilihan lain: tidak ada | 929 foto dari 85 pohon, setiap foto memprediksi jumlah buah satu pohon tanpa digabung (baris 215-228). Validasi silang per pohon: MAE 20,32 dan R² 0,51 (baris 641-645). Oklusi berat memberi galat condong ke hitungan kurang |
  | Zhai dkk. 2024, bluberi (`zhai2024detection`) | C4 tetap | Dua kelas kematangan, 192 citra, mAP50 91,1%; hitungan per kelas hanya diperiksa pada tiga citra (baris 179-183, 703-718, 1016-1043) |
  | Prabhu dkk. 2025, pepaya (`prabhu2025yolo`) | C4 tetap; pilihan lain: dikeluarkan, E5 | Deteksi pepaya matang dan mentah di pohon; mAP50 YOLOv8 0,95 (baris 242-262, 495). Jumlah per kelas menjadi keluaran tanpa galat hitung; citra dibalik sebelum data dibagi (baris 302-312) |
  | Rajapaksha dkk. 2025, tandan kelapa (`rajapaksha2025coconut`) | C4 tetap; pilihan lain: C2 | Kematangan per citra tandan dan hitungan buah dikoreksi regresi, akurasi 94,2% (baris 143-147, 197-202, 367-368) |
  | Sankar dkk. 2025, mangga (`sankar2025deep`) | C4 tetap; pilihan lain: dikeluarkan, E5 | Deteksi lalu klasifikasi empat tahap per buah (baris 239-245); taksiran hasil tidak dievaluasi. Nilai mAP50 di abstrak (92,3%) dan hasil (95%) berbeda (baris 41-42, 528-537) |
  | Liu dkk. 2024, tiga kamera depth pada kiwi (`liu2024performance`) | C5 tetap | Azure Kinect, RealSense D435, dan ZED 2i pada tajuk yang sama; lokalisasi kaliks terhadap pengukur jarak laser pada 89 buah (baris 604-618) |
  | Yang dkk. 2023, persik RGB-D (`yang2023detection`) | C5 tetap | Depth hanya untuk membuang latar; AP 0,944 terhadap 0,867 untuk YOLOv4 (baris 149-154, 401-416) |
  | Subramanian dkk. 2026 (`subramanian2026advances`) | Tinjauan terdahulu (R) tetap | Tinjauan naratif AI untuk produksi buah tanpa metode pencarian; hitung ganda, pelacakan, dan multi-pandang tidak dibahas |
  | Zhou dkk. 2025 (`zhou2025review`) | R tetap | Tinjauan pengenalan kematangan buah, kajian lima tahun terakhir tanpa basis data atau kriteria (baris 168-174); hitung ganda dan multi-pandang tidak dibahas |
  | Jailani dkk. 2025 (`jailani2025concatenated`) | Sawit (C3) tetap; deteksi (DET), lokasi "?" menjadi KEBUN | 4.782 citra dari beberapa kebun (baris 226-231). Sembilan citra digabung dalam satu kisi untuk mempercepat inferensi, bukan beberapa pandang tandan yang sama (baris 243-249). F1 0,98 untuk citra tunggal dan 0,95 untuk kisi (baris 321-327) |
  | Nor dkk. 2025 (`nor2025evaluating`) | C3 tetap; mutu atau pose (MUTU), lokasi "?" menjadi POHON | Deteksi dan titik kunci tandan matang di pohon, 336 citra mentah (baris 105-113, 187-203) |
  | Nuwara dan Trinh 2025 (`nuwara2025improving`) | C3 tetap; DET, kode tidak berubah | 4.000 foto tandan yang sudah dipanen, enam kelas; tempat foto tidak disebut (baris 90-100) |
  | Harjanto dkk. 2025 (`harjanto2025lightweight`) | C3 tetap; klasifikasi (KLS), lokasi "?" menjadi set data publik (WEB) | 2.400 citra dari set data Mendeley menjadi 2.601 potongan tandan; akurasi 98,07% (baris 250-287, 415-418) |
  | Narendran dkk. 2024 (`narendran2024loose`) | C3 tetap; brondolan (LF), lokasi "?" menjadi KEBUN, modalitas RGB | 437 citra, 1.186 brondolan, difoto di kebun sawit (baris 132, 144-146); F1 81,7% (baris 207) |
  | Ramasenderan dkk. 2024 (`ramasenderan2024development`) | C3 tetap; DET, kode tidak berubah | 120 citra dari kunjungan kebun dan internet; posisi tandan tidak disebut (baris 213-214) |
  | Borman dkk. 2023 (`borman2023classification`) | C3 tetap; KLS, modalitas "?" menjadi RGB | 30 citra latih dan 20 citra uji; akurasi 85% (baris 94-99, 473-476) |
  | Khamis dkk. 2022 (`khamis2022comparison`) | C3 tetap; KLS, lokasi "?" menjadi KEBUN | 299 citra dari kebun sawit, tiga kelas (baris 151-156); uji hanya 29 citra (baris 291-297) |
  | Shiddiq dkk. 2022 (`shiddiq2022wavelength`) | C3 tetap; SENSOR, lokasi "?" menjadi PABRIK (laboratorium), modalitas MSI ditambah HSI | 45 tandan di atas konveyor dalam kotak hitam (baris 163-230); mentah dan kurang matang tidak terpisah pada PCA (baris 650-657) |
  | Suharjito dkk. 2022 (`suharjito2022effect`) | C3 tetap; KLS, lokasi "?" menjadi PABRIK | 677 citra dari bagian sortir pabrik, enam kelas (baris 252-266); bukan laporan kedua dari Suharjito dkk. 2021 karena jumlah citra dan pembagiannya berbeda |
  | Haron dkk. 2012 (`haron2012white`) | C3 tetap; lokasi "?" menjadi POHON, kelas per instans "ya" menjadi "tidak" | 18 citra satu tandan mentah di pohon untuk menguji lampu LED putih; tanpa klasifikasi (baris 201-206, 254-273) |

  Dampak bila semua usul disetujui: peta naik dari 925 menjadi 957 kajian
  (multi-observasi 256, satu pandang 171, sawit 165, kelas pada citra tunggal
  44, depth 113, tinjauan 121, metode dari luar pertanian 87), yang dinilai dari
  teks lengkap menjadi 1.003, yang dikeluarkan 46 (E5 26, E2 12, E8 4), dan
  yang tidak diperoleh 15. Angka naskah berubah lewat makro. Isi main7 yang
  diusulkan bertambah: Yang dkk. 2026 (dua pandang tidak lebih baik daripada
  pandang depan) di Seksi 5.1, Devanna dkk. 2023 (selisih hitungan panorama dan
  panen) di Seksi 5.4, serta Qu dan Zhang 2026 (hitungan kurang saat oklusi
  berat) di Seksi 4.

- [ ] **5.7 Bagian naskah yang hanya dapat diisi penulis.** Apakah sumber
  dana dan ucapan terima kasih sudah benar? Kerangkanya ada di akhir naskah,
  sebelum Data availability (`manuscript/source/main7-body.tex`, cari
  `\authorcheck`; di PDF tercetak merah). Peran CRediT dan penulis
  korespondensi (Fatma Indriani) sudah diisi. Hal yang masih harus diputuskan
  penulis:
  - Ada atau tidaknya dana hibah.
  - Isi ucapan terima kasih, atau hapus seksinya.
  - Tempat data. Jika keputusan penyaringan, matriks bukti, log, dan skrip
    diunggah ke repositori, cantumkan DOI atau tautannya di bagian Data
    availability.
  - Saat mengirim, periksa kembali dan unggah [lima butir *highlights*](../../../manuscript/output/papers/main6-highlights.txt)
    sebagai berkas terpisah dan periksa kebijakan AI di *Guide for Authors* jurnal
    *Computers and Electronics in Agriculture*.

  Hapus semua `\authorcheck` sebelum dikirim. Dampaknya: tanpa isian ini,
  naskah belum dapat dikirim.

