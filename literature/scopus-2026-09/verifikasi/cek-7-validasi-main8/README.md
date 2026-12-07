# Paket Validasi Manusia `main8` (TUGAS 5.18)

Folder ini berisi 3 lembar kerja untuk menutup tiga blok `\authorcheck{Validation pending}` pada Seksi 2.3 dan 2.4 naskah `main8`. Kunci pembanding keputusan awal (model/AI) disimpan terpisah di `../.teknis/` agar penilaian berlangsung secara buta (*blind*).

## 1. Sampel Buta 300 Rekaman (Judul + Abstrak)
- **Berkas:** `validasi_1_sampel_300_judul_abstrak.csv` (sampel acak, *seed* `20261206`, dari 5.723 rekaman yang disaring).
- **Penilai:** Penulis 1 dan Penulis 2 menilai **secara terpisah** tanpa melihat keputusan satu sama lain atau keputusan model.
- **Cara isi:** Isi kolom `keputusan_penulis_1` / `keputusan_penulis_2` dengan nilai biner:
  - `eligible` (lolos untuk dinilai teks lengkapnya sesuai kriteria inklusi Seksi 2.2)
  - `ineligible` (dikeluarkan sesuai kriteria eksklusi Seksi 2.2)
- **Catatan abstrak:** Sebanyak 44/300 baris sudah memuat abstrak dari cache lokal `enrich.jsonl`; 256 baris sisanya adalah rekaman yang sebelumnya dikeluarkan dari judul sehingga abstraknya belum diunduh lokal (DOI sudah tersedia dan dapat dilengkapi terlebih dahulu lewat OpenAlex/Crossref sebelum penilaian dimulai).

## 2. Pemeriksaan 47 Eksklusi Teks Lengkap
- **Berkas:** `validasi_2_eksklusi_teks_lengkap_47.csv` (seluruh 47 laporan berstatus *Excluded at full text* pada `main8-supplementary-studies.csv`).
- **Penilai:** Penulis 2 (Bu Fatma).
- **Cara isi:**
  - `setuju_eksklusi_penulis_2`: isi `Y` jika setuju dikeluarkan, atau `T` jika tidak setuju.
  - `usulan_kelompok_jika_tidak_setuju`: jika `T`, tulis kelompok usulan (mis. `C1` multi-observasi, `C2` hitung 1 foto, `C3` sawit, `C4` kelas 1 foto, `C5` depth/3D, `R` tinjauan terdahulu, `M` metode luar pertanian).

## 3. Pengodean Mandiri 50 Laporan Multi-Pengamatan (`C1`)
- **Berkas:** `validasi_3_kode_mandiri_50_c1.csv` (sampel acak 50 dari 256 laporan `C1`, *seed* `20261206`, lengkap dengan jalur PDF lokal).
- **Penilai:** Penilai manusia secara mandiri (tanpa melihat `matriks_bukti.csv`).
- **Cara isi 5 variabel:**
  - `akuisisi`: `V` (video), `S` (3D scan), `D` (discrete views), atau `T` (revisits)
  - `mekanisme`: satu atau gabungan dengan `+` dari `M0` (no association), `M1` (statistical correction), `M2` (appearance), `M3` (temporal tracking), `M4` (geometric/3D), `M5` (learned), atau `DATA` (dataset paper)
  - `per_kelas`: `Y` atau `N` (apakah melaporkan hasil per kelas kematangan/ukuran/mutu)
  - `referensi_hitung`: `Field count`, `Annotation`, `Both`, `None`, atau `Not stated`
  - `tingkat_metrik`: satu atau gabungan dengan `;` dari `hitung`, `identitas`, `deteksi`, atau `tanpa`
