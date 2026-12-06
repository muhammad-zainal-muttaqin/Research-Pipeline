# Naskah

Naskah *review* dalam format LaTeX, figur final, laporan eksperimen, dan keluaran kompilasi (PDF dan presentasi).

## Saya ingin...

| Tujuan | Buka ini |
|---|---|
| Menyunting naskah aktif (`main8`) | [Badan `main8`](source/main8-body.tex) dan [driver LaTeX](source/main8.tex) |
| Melihat naskah pembanding (`main7`) | [Badan `main7`](source/main7-body.tex) dan [driver LaTeX](source/main7.tex) |
| Mengompilasi naskah | Dari `manuscript/source/`, jalankan `tectonic -Z search-path=../templates/els-cas-templates main8.tex` (dan `main8-supplementary.tex`), lalu pindahkan PDF ke `output/papers/` |
| Membaca hasil terbaru (`main8`) | [Naskah utama](output/papers/main8.pdf), [bahan tambahan](output/papers/main8-supplementary.pdf), [daftar kajian](output/papers/main8-supplementary-studies.csv), dan [perbandingan](output/papers/main8-supplementary-comparisons.csv) |
| Membaca pembanding (`main7`) | [Naskah `main7`](output/papers/main7.pdf), [bahan tambahan](output/papers/main7-supplementary.pdf), dan [daftar kajian](output/papers/main7-supplementary-studies.csv) |
| Melihat gambar | [`figures/main8/`](figures/main8/) (dibuat `tools/scopus/naskah_main8.py`), [`figures/main7/`](figures/main7/) (`gambar_galat_inventaris.py`), dan [`figures/main6/`](figures/main6/) (`gambar_tinjauan.py`, dipakai bersama `main7` dan `main8`) |
| Melihat figur laporan eksperimen | [`figures/`](figures/) - seri F/C/H/N/R yang dipakai `reports/*.tex` |
| Memeriksa asal angka korpus | [`../literature/scopus-2026-09/`](../literature/scopus-2026-09/README.md) |
| Melihat dek presentasi | [`output/presentation/`](output/presentation/) |

## Versi naskah

| Berkas | Isi | Status |
|---|---|---|
| `main8.tex` + `main8-body.tex` | Revisi `main7` berdasarkan masukan Bu Fatma dan temuan Deep Review yang terverifikasi; keluaran khususnya dibuat `tools/scopus/naskah_main8.py` | **Kandidat aktif** |
| `main7.tex` + `main7-body.tex` | Sintesis berdasarkan kondisi pengambilan citra, cara menautkan buah, dan jenis rujukan hitung | Pembanding |

Naskah `main7` dan `main8` memakai `references6.bib` (serta `references8.bib` untuk `main8`) dan berkas korpus bersama berawalan `main6-*` (`main6-angka.tex`, `main6-appendix-*.tex`, `main6-certainty.tex`, `figures/main6/`). Laporan eksperimen memakai `references.bib` dan `experiment-ledgers.tex`.

Versi lama telah diarsipkan di Git tag:
- `arsip-pra-main8-2026-12-06`: `main6` serta naskah 182 sumber (`main`, `main-elsarticle`).
- `arsip-pra-rapi-2026-11-18`: iterasi `main2`–`main5v3`.

## Isi folder

| Lokasi | Isi |
|---|---|
| `source/` | Sumber LaTeX `main8` & `main7`, berkas korpus bersama (`main6-angka.tex`, `main6-appendix-*.tex`, `main6-certainty.tex`), `main8-angka.tex`, `main8-appendix-c1.tex`, `main8-certainty.tex`, `main8-class-error.tex`, `references{,6,8}.bib`, dan `experiment-ledgers.tex` |
| `figures/` | Gambar `main8/`, `main7/`, `main6/` (keluaran skrip) serta figur raster laporan eksperimen |
| `reports/` | `reports.tex` (laporan lengkap), `reports-simple.tex` (ringkas EN), `reports-simple-id.tex` (ringkas ID) |
| `output/papers/` | PDF dan lampiran CSV/TXT hasil kompilasi (`main8*`, `main7*`, `reports*`) |
| `output/presentation/` | Dek presentasi PPTX |

## Catatan

- Driver (`main*.tex`) hanya memuat preambul, abstrak, dan `\input` isi; isi naskah disunting di `*-body.tex`.
- Hanya `tectonic` yang tersedia; `latexmk` dan `pdflatex` tidak terpasang.
- Berkas keluaran skrip (`main{6,8}-angka.tex`, `main{6,8}-appendix-*.tex`, `main{6,8}-certainty.tex`, `main8-class-error.tex`, `references6.bib`, `figures/main{6,8}/F*`) jangan disunting tangan; jalankan ulang skrip di `tools/scopus/` bila data korpus berubah.
- `reports.tex` dikompilasi dari folder `reports/`: `cd manuscript/reports && tectonic reports.tex`.
