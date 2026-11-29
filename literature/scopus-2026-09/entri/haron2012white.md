# White LED illumination for improving outdoor image analysis for palm oil fruit ripeness detection

## Metadata Ringkas
| Field | Nilai |
|---|---|
| Kunci BibTeX | `haron2012white` |
| Judul asli | White LED illumination for improving outdoor image analysis for palm oil fruit ripeness detection |
| Penulis | Haron, N. M. A. Nik; Halim, Zaini Abdul; Saleh, J. Mohd; Ibrahim, Haidi; Musa, Kabiru Ibrahim; Fadzilah, Nur |
| Tahun | 2012 |
| Venue | 2012 International Conference on Advanced Computer Science and Information Systems Icacsis 2012 Proceedings |
| Kode | C3 (Pencitraan TBS kelapa sawit) |
| Tanaman | oil palm |

## Tautan Akses
- PDF: [haron2012white.pdf](../pdf/haron2012white.pdf)

## Gambaran Umum

Kajian ini (konferensi ICACSIS, 2012) menguji apakah lampu LED putih tambahan mengurangi pengaruh perubahan cahaya matahari pada distribusi rona (*hue*) citra tandan sawit di pohon. Rona adalah komponen warna pada model HSI (rona, jenuh, intensitas) yang dipakai untuk menilai kematangan.

Sebuah kamera jaringan Vivotek dipasang pada tiang fiberglas 16 kaki, diarahkan ke satu tandan mentah di puncak pohon, dengan enam LED putih di jarak tetap. Citra diambil pukul 08.30, 10.00, dan 12.00, masing-masing tiga citra tanpa LED dan tiga dengan LED, jadi 18 citra. Latar disaring di MATLAB, lalu histogram rona dibandingkan.

Tanpa LED, puncak histogram bergeser dari rona 65 (08.30) ke 61 (10.00) dan 59 (12.00). Dengan LED, pola kurva pukul 10.00 menyerupai pola pukul 12.00. Penulis menyimpulkan LED memberi efek koreksi warna. Pukul 08.30 pola dengan LED tidak konsisten.

Batasnya: hanya satu tandan, satu pohon, satu kelas kematangan (mentah), dan satu hari. Tidak ada uji statistik, klasifikasi kematangan, pencacahan, atau pandang jamak. Kesimpulan didasarkan pada pembacaan visual kurva.
