# AGENTS.md

Panduan ringkas untuk semua agen (`CLAUDE.md` mengimpor berkas ini).

## Proyek

Repositori ini berisi dua jalur riset tandan buah segar (TBS) kelapa sawit:

1. **Tinjauan pustaka** tentang identitas lintas pandang (*cross-view identity*) dalam pencacahan buah berbasis citra. Korpus Scopus (`literature/scopus-2026-09/`, 959 kajian, 256 multi-pengamatan) dipakai oleh naskah aktif **`main8`** dan pembandingnya **`main7`** (keduanya di cabang `main`; versi lama `main6` dan naskah 182 sumber diarsipkan di tag Git `arsip-pra-main8-2026-12-06`).
2. **Eksperimen deteksi** di `experiments/` dan pipeline produksi 4-kanal di `pipeline/`.

## Bahasa

- Percakapan dan dokumen repo: Bahasa Indonesia baku, ringkas, langsung ke pokok.
- Naskah jurnal LaTeX: bahasa Inggris akademik.
- Jangan mengarang angka; setiap angka harus merujuk data, skrip, atau sumber primer.

## Titik Masuk

| Kebutuhan | Berkas |
|---|---|
| Peta repo & perintah umum | `README.md` |
| Naskah aktif (`main8`) & pembanding (`main7`) | `manuscript/README.md`, `manuscript/source/main8-body.tex`, `manuscript/source/main7-body.tex` |
| Korpus, protokol, & angka naskah | `literature/scopus-2026-09/README.md`, `PROTOKOL.md`, `ANGKA-NASKAH.md` |
| Daftar tugas verifikasi peninjau | `literature/scopus-2026-09/verifikasi/TUGAS.md` |
| Status & metrik eksperimen | `experiments/README.md`, `experiments/METRICS.md`, `experiments/EKSPERIMEN.md` |
| Reproduksi E-021 & pipeline depth | `experiments/code/REPRODUCE.md`, `pipeline/README.md` |

## Perintah Umum

```bash
# Rakit ulang Ruang Baca (index.html) setelah mengubah entri, sintesis, katalog PDF, atau laporan
node site/build.js

# Kompilasi naskah LaTeX (hanya tectonic yang tersedia; pindahkan PDF ke manuscript/output/papers/)
cd manuscript/source
tectonic -Z search-path=../templates/els-cas-templates main8.tex

# Hitung ulang angka, gambar, dan lampiran korpus (dan keluaran khusus main8)
python3 tools/scopus/kode_bukti.py
python3 tools/scopus/angka_naskah.py
python3 tools/scopus/gambar_tinjauan.py
python3 tools/scopus/tabel_lampiran.py
python3 tools/scopus/lampiran_kueri.py
python3 tools/scopus/naskah_main8.py
```

## Batas Teknis & Fakta Kunci

- **Jangan sunting berkas keluaran skrip:** `index.html`, `manuscript/source/main{6,8}-angka.tex`, `main{6,8}-appendix-*.tex`, `main{6,8}-certainty.tex`, `main8-class-error.tex`, `references6.bib`, `manuscript/figures/main{6,8}/F*`, `manuscript/output/papers/main*-supplementary-*.csv`, dan `literature/scopus-2026-09/verifikasi/log_perubahan.csv`.
- **Ketergantungan bersama:** Berkas awalan `main6-*`, `references6.bib`, dan `manuscript/figures/main6/` tetap dipakai bersama oleh `main7` dan `main8`; jangan dihapus.
- **Naskah tinjauan:** Gunakan makro dari `main6-angka.tex` / `main8-angka.tex` untuk angka korpus. Jangan tampilkan kode internal (`M0–M5`, `C1–C5`, `R`, `T`, `V/D/S/T/1`) di teks naskah; gunakan nama Inggrisnya.
- **Ruang Baca (`site/build.js`):** Jangan ubah format nama berkas `literature/entries/NNN - YYYY - ...md` atau baris tabel `| Kunci BibTeX |`.
- **Verifikasi korpus:** Catat usul perubahan yang butuh keputusan peninjau di `literature/scopus-2026-09/verifikasi/TUGAS.md` sebelum mengubah data sumber (`topik/penyaringan/`, `topik/bukti/`).
- **Hasil deteksi final:** RF-DETR-L E-021 pada SawitMVC — test mAP50 **0,6038**, mAP50-95 **0,2770** (`experiments/METRICS.md`). Split pohon 716/96/141 bersifat tetap; evaluasi memakai `pycocotools` protokol tunggal.
- **Arah kelas:** **B1 = matang** → **B4 = mentah** (jangan dibalik).
- **Depth Orbbec (`SawitMVC-Depth`):** Pipeline reproyeksi (`experiments/code/build/reproject_depth.py`) tervalidasi, tetapi **belum ada klaim peningkatan deteksi yang sah**. Sidecar `"alignedTo": "color"` menyesatkan; kanal ke-4 produksi memakai *inverse depth* rentang tetap `fourch.Z_NEAR/Z_FAR` (`pipeline/README.md`).
