# Tugas Peninjau

Diperbarui 30 November 2026. Ini satu-satunya daftar keputusan yang menunggu
Anda.

- [ ] **4.34.** Apakah PDF untuk Bolouri dkk. perlu diganti dengan artikel *CottonSense* (DOI 10.1016/j.compag.2023.108531)? [Lembar teks lengkap](cek-4-teks-lengkap/teks_lengkap.csv), baris 144. Salinan lokal adalah tesis Bolouri, sedangkan artikel memiliki lima penulis. Pilihan sumber menentukan angka yang dapat diatribusikan kepada artikel di Lampiran A.
- [ ] **4.35.** Apakah tersedia makalah konferensi Ripa dan Arif untuk menggantikan salinan tesis? [Lembar teks lengkap](cek-4-teks-lengkap/teks_lengkap.csv), baris 205. DOI 10.1109/M2VIP55626.2022.10041098 menunjuk makalah konferensi, sedangkan halaman judul salinan lokal menyatakan tesis Leon Ripa, Massey University, 2023. Makalah konferensi diperlukan untuk memastikan metode penautan dan acuan hasil hitung pada baris itu.
- [ ] **4.36.** Apakah kajian yang menggabungkan foto atau hasil pemindaian ini masuk kelompok banyak pengamatan? [Daftar kajian](../../../manuscript/output/papers/main7-supplementary-studies.csv), saring penulis Payne (2013 dan 2014), Mirhaji (2021), Li (2025, blueberry), Linker (2018), Islam (2022), dan Rist (2018). Teks lengkap Payne dan Mirhaji membandingkan atau menjumlahkan hitungan dari beberapa sisi. Li menggabungkan tiga pandang dengan regresi. Linker menggunakan hitungan dari foto kedua sisi, dan Islam merata-ratakan deteksi dari sisi timur dan barat untuk kalibrasi. Rist membandingkan pemindaian satu sisi dengan model satu putaran penuh. Keputusan memengaruhi jumlah kelompok dan cakupan Lampiran A.
- [ ] **5.8.** Apakah tiga isian tanaman dan pembawa kamera berikut dapat disahkan dari metode masing-masing artikel? [Lembar teks lengkap](cek-4-teks-lengkap/teks_lengkap.csv), baris 79, 115, dan 187. Untuk Mejías-Hernández dkk., periksa apakah pembawa kamera dijelaskan untuk ortomosaik yang dipakai. Maheswari dkk. menyebut kamera yang dipegang tangan. Sarron dkk. menyebut mangga Kent, tetapi uraian pengambilan foto tidak menetapkan kendaraan sebagai pembawa kamera. Keputusan memengaruhi tabulasi tanaman dan platform serta Lampiran A.
- [ ] **5.9.** Apakah tanaman pada tabel hasil Zhang dkk. (StableSort-CMC), Zhou dkk. (NeRF), Vasconcelos dkk., dan Wang dkk. (SLAM-PYE) sesuai dengan isian? [Lembar teks lengkap](cek-4-teks-lengkap/teks_lengkap.csv), baris 35, 39, 160, dan 165. Periksa nektarin sebagai bahan uji utama pada Zhang yang juga memakai data jeruk, jeruk pada Zhou, paprika kuning pada uji pencacahan Vasconcelos, dan buah naga pada Wang. Keputusan menentukan label tanaman di Lampiran A dan gambar.
- [ ] **5.10.** Apakah metode penautan, satuan hitungan, dan jenis metrik di empat baris perlu diperbaiki? [Lembar pengodean ulang](cek-5-kode-ulang/kode_ulang_C1.csv), baris 142, 143, 195, dan 215. Li dkk. (longan) memakai DeepSORT dan Zhou dkk. (stroberi) memakai StrongSORT. Ramos dkk. menghitung titik warna pada awan titik kopi untuk menaksir proporsi kematangan. Lyu dkk. melaporkan galat hitung jeruk pada Tabel 5 dan 6. Keputusan memengaruhi tabulasi metode, hitungan per kelas, dan metrik.
- [ ] **5.11.** Apakah empat perbandingan yang menunjukkan tambahan pandang tidak mengurangi galat juga dihitung pada temuan pertama Tabel 5 (hitungan mendekati acuan saat pandang atau penanganan pengamatan berulang berubah)? [Daftar perbandingan](../../../manuscript/output/papers/main7-supplementary-comparisons.csv), saring kolom `finding` pada "Adding views or frames", empat baris dengan arah mendukung: Vijayakumar dkk. (2023), Zhu dkk. (2024, jeruk), Isobe dkk. (2025), dan Linker (2017). Keempatnya sekarang hanya masuk temuan terakhir. Seksi 9.2 naskah sudah menyatakan bahwa kedua baris memakai perbandingan yang berbeda. Bila keempatnya dimasukkan sebagai bukti yang menentang, tingkat kepastian temuan pertama turun dari tinggi ke rendah.

- [ ] **5.7 Bagian naskah yang hanya dapat diisi penulis.** Apakah sumber
  dana dan ucapan terima kasih sudah benar? Kerangkanya ada di akhir naskah,
  sebelum Data availability (`manuscript/source/main7-body.tex`, cari
  `\authorcheck`; di PDF tercetak merah). Peran CRediT dan penulis
  korespondensi (Fatma Indriani) sudah diisi. Hal yang masih harus diputuskan
  penulis:
  - Ada atau tidaknya dana hibah.
  - Isi ucapan terima kasih, atau hapus seksinya.
  - Tempat data. Menurut [panduan jurnal](https://www.sciencedirect.com/journal/computers-and-electronics-in-agriculture/publish/guide-for-authors), data riset perlu disimpan di repositori dan ditautkan saat pengiriman. Jika data tidak dapat dibagikan, nyatakan alasannya. Cantumkan tautan atau DOI yang diputuskan penulis di bagian Data availability.
  - Periksa isi akhir dan deklarasi penggunaan AI. Saat mengirim, unggah 3–5 butir *highlights* untuk main7 dalam berkas terpisah yang dapat disunting, masing-masing paling panjang 85 karakter termasuk spasi.

  Hapus semua `\authorcheck` sebelum dikirim. Dampaknya: tanpa isian ini,
  naskah belum dapat dikirim.

