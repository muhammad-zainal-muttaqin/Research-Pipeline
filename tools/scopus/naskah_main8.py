#!/usr/bin/env python3
"""Membuat angka, tabel, daftar, dan gambar khusus naskah main8.

Masukan: matriks_bukti.csv, kepastian_klaim.tsv, kepastian_main8.tsv, galat_kelas.tsv,
jumlah_dua_sisi.csv, nilai_terlapor.csv, kode_C3.txt, berkas penyaringan, dan lembar Cek 1
di literature/scopus-2026-09. Keluaran main6 dan main7 tidak diubah.
Keluaran:
- manuscript/source/main8-angka.tex, main8-appendix-c1.tex, main8-certainty.tex, main8-class-error.tex
- manuscript/output/papers/main8-supplementary-studies.csv dan main8-supplementary-comparisons.csv
- manuscript/figures/main8/ (alur PRISMA, peta celah bukti, jumlah dua sisi, hasil, pilihan mekanisme)

  python -X utf8 tools/scopus/naskah_main8.py            # semua keluaran
  python -X utf8 tools/scopus/naskah_main8.py gambar     # gambar saja
"""
import csv
import re
import sys
from collections import Counter
from pathlib import Path

import gambar_tinjauan as gt
import tabel_lampiran as tl
from gaya_gambar import (ABU, AKSEN, AKSEN2, C, FS, FS_KECIL, GARIS, LATAR, LEBAR_TEKS, REDUP, SOROT,
                         WARNA_MEK, campur, kotak, panah, simpan)
from kode_bukti import muat_teks_lengkap
from latex_teks import ke_latex
from verifikasi_kappa import biner, kappa, muat

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
KORPUS = ROOT / "literature/scopus-2026-09"
BUKTI = KORPUS / "topik/bukti"
SARING = KORPUS / "topik/penyaringan"
VER = KORPUS / "verifikasi"
SUMBER = ROOT / "manuscript/source"
PAPERS = ROOT / "manuscript/output/papers"
GAMBAR = ROOT / "manuscript/figures/main8"
KEPALA = "%% Dibuat otomatis oleh tools/scopus/naskah_main8.py; jangan disunting manual.\n"

MEK = ["M3", "M4", "M2", "M1", "M5", "M0"]
AKUISISI = [("V", "Video"), ("S", "3D scan"), ("D", "Discrete\nviews"), ("T", "Revisits")]
BUKTI_HITUNG = [("tanpa", "No count\nreference"), ("anotasi", "Annotated\nimages,\nno identity"),
                ("identitas", "Identity\nmetric, no\nfield count"), ("lapang", "Field count,\nno identity\nmetric"),
                ("keduanya", "Field count\nand identity\nmetric")]
TANAMAN = [("apple", "Apple"), ("tomato", "Tomato"), ("citrus", "Citrus"), ("grape", "Grape"), ("mango", "Mango"),
           ("strawberry", "Strawberry"), ("sweet pepper", "Sweet pepper"), ("oil palm", "Oil palm")]


def baca(jalur):
    with open(jalur, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def baca_tsv(jalur):
    with open(jalur, encoding="utf-8") as f:
        return [l.rstrip("\n").split("\t") for l in f if l.strip() and not l.startswith("#")]


MATRIKS = baca(BUKTI / "matriks_bukti.csv")
C1 = [r for r in MATRIKS if r["kode"] == "C1"]
METODE = [r for r in C1 if r["mekanisme"] != "DATA"]


def lapangan(r):
    return any(k in r["referensi_hitung"] for k in ("pohon", "panen", "packhouse"))


def identitas(r):
    return "identitas" in r["tingkat_metrik"]


def jenis_bukti(r):
    if lapangan(r):
        return "keduanya" if identitas(r) else "lapang"
    if identitas(r):
        return "identitas"
    return "anotasi" if "anotasi" in r["referensi_hitung"] else "tanpa"


def per_kelas(r):
    return r["per_kelas"] == "Y"


def bermekanisme(m):
    return lambda r: m in r["mekanisme"].split("+")


# ------------------------------------------------------------------ penyaringan
def angka_penyaringan():
    tahap = baca(SARING / "tahap_judul.csv")
    judul_x = {r["idx"] for r in tahap if r["keputusan_judul"] == "X"}
    ulang = {r["idx"] for r in baca(VER / ".teknis/ulang_eksklusi_judul.csv")}
    sampel_baca = baca(VER / ".teknis/sampel_judul_dibaca_abstrak.csv")
    belum = judul_x - ulang - {r["idx"] for r in sampel_baca}
    kelayakan = gt.muat_keputusan()
    keluar_kelayakan = sum(1 for k, _ in kelayakan.values() if k == "X")
    sampel = baca(VER / "cek-1-sampel-buta/sampel_judul.csv")
    sampel_keluar = [r for r in sampel if r["keputusan_ai"] == "dikeluarkan"]
    return {"disaring": sum(r["keputusan_judul"] != "X0" for r in tahap), "judul_x": len(judul_x),
            "belum_abstrak": len(belum), "keluar_kelayakan": keluar_kelayakan,
            "keluar": len(judul_x) + keluar_kelayakan,
            "keluar_abstrak": len(judul_x) + keluar_kelayakan - len(belum),
            "sampel_keluar": len(sampel_keluar), "sampel_dibaca": len(sampel_baca),
            "sampel_layak": sum(r["kode"] != "X" for r in sampel_baca)}


def ribuan(n):
    return f"{n:,}".replace(",", "{,}")


def tulis_angka():
    m = {}
    s = angka_penyaringan()
    m["nScreened"] = ribuan(s["disaring"])
    m["nScreenExcl"] = ribuan(s["keluar"])
    m["nScreenTitleOnly"] = ribuan(s["belum_abstrak"])
    m["nScreenAbsExcl"] = ribuan(s["keluar_abstrak"])
    m["nSampleExclTitles"] = s["sampel_keluar"]
    m["nSampleExclRead"] = s["sampel_dibaca"]
    m["nSampleExclEligible"] = s["sampel_layak"]
    m["pSampleExclEligible"] = f"{100 * s['sampel_layak'] / s['sampel_keluar']:.1f}"

    judul, abstrak = muat()
    for nama, x, y in (("Title", [d["hm"] for d in judul], [d["ai"] for d in judul]),
                       ("Elig", [biner(d["manusia"]) for d in abstrak], [biner(d["ai"]) for d in abstrak])):
        k = kappa(x, y)
        m[f"nBin{nama}"] = k["n"]
        m[f"pBin{nama}"] = f"{100 * k['po']:.0f}"
        m[f"kBin{nama}"] = f"{k['kappa']:.2f}"
        m[f"kBin{nama}Lo"] = f"{k['bawah']:.2f}".replace("-", "$-$")
        m[f"kBin{nama}Hi"] = f"{k['atas']:.2f}"
    hm, ai = [biner(d["manusia"]) for d in abstrak], [biner(d["ai"]) for d in abstrak]
    m["nBinEligHumanIn"], m["nBinEligModelIn"] = hm.count("masuk"), ai.count("masuk")

    hit = Counter(jenis_bukti(r) for r in METODE)
    n = len(METODE)
    assert sum(hit.values()) == n
    for kunci, nama in (("tanpa", "None"), ("anotasi", "Annot"), ("identitas", "Ident"), ("lapang", "Field"),
                        ("keduanya", "Both")):
        m[f"nEv{nama}"] = hit[kunci]
        m[f"pEv{nama}"] = f"{100 * hit[kunci] / n:.0f}"
    m["nEvFieldAny"] = hit["lapang"] + hit["keduanya"]
    m["pEvFieldAny"] = f"{100 * (hit['lapang'] + hit['keduanya']) / n:.0f}"
    m["nEvBothClass"] = sum(jenis_bukti(r) == "keduanya" and per_kelas(r) for r in METODE)
    for kode, nama in (("M1", "Stat"), ("M2", "App"), ("M3", "Track"), ("M4", "Geom"), ("M5", "Learn")):
        rs = [r for r in METODE if bermekanisme(kode)(r)]
        for arti, f in (("Field", lapangan), ("Id", identitas)):
            m[f"n{nama}{arti}"] = sum(map(f, rs))
            m[f"p{nama}{arti}"] = f"{100 * sum(map(f, rs)) / len(rs):.0f}"
    diskret = [r for r in METODE if r["akuisisi_manual"] == "D"]
    m["nDiscreteNone"] = sum(r["mekanisme"] == "M0" for r in diskret)
    m["nDiscreteIdent"] = sum(map(identitas, diskret))
    m["nDiscreteField"] = sum(map(lapangan, diskret))
    sawit = [r for r in METODE if "oil palm" in r["tanaman"].split(";")]
    m["nPalmMulti"] = len(sawit)
    kelas = [r for r in METODE if per_kelas(r)]
    tanpa_hitung = [r for r in kelas if "hitung" not in r["tingkat_metrik"]]
    m["nClassNoCount"] = len(tanpa_hitung)
    m["nClassCounted"] = len(kelas) - len(tanpa_hitung)

    ref = Counter(sel_rujukan(r) for r in C1)
    m["nRefColField"], m["nRefColAnnot"] = ref["Field count"], ref["Annotation"]
    m["nRefColBoth"], m["nRefColNone"] = ref["Both"], ref["None"]
    m["nRefColUnstated"] = ref["Not stated"]

    tugas = Counter(v["tugas"] for i, v in gt.muat_c3().items()
                    if str(i) in {r["idx"] for r in MATRIKS if r["kode"] == "C3"})
    m["nPalmOther"] = sum(tugas.values()) - tugas["KLS"] - tugas["DET"]

    k2m = [r for r in semua_perbandingan() if r["klaim"] == "M2"]
    m["nLeadChange"] = sum(r["arah"] == "dukung" for r in k2m)
    m["nLeadSame"] = sum(r["arah"] == "bantah" for r in k2m)
    m["nLeadAll"] = len(k2m)
    baris = [KEPALA.rstrip("\n")]
    for k, v in sorted(m.items()):
        baris.append(f"\\newcommand{{\\{k}}}{{{v}{'' if k.startswith('p') else chr(92) + 'xspace'}}}")
    (SUMBER / "main8-angka.tex").write_text("\n".join(baris) + "\n", encoding="utf-8", newline="\n")
    print(len(m), "makro -> main8-angka.tex")
    return m


# ------------------------------------------------------------------ Lampiran A
def sel_rujukan(r):
    ref = r["referensi_hitung"]
    if lapangan(r):
        return "Both" if "anotasi" in ref else "Field count"
    if "anotasi" in ref:
        return "Annotation"
    return "None" if ref == "tidak ada" else "Not stated"


def tulis_lampiran():
    baris = []
    for r in sorted(C1, key=lambda r: (int(r["year"]), r["first_author"])):
        tan = r["tanaman"].split(";")[0] if r["tanaman"] else "Not stated"
        tan = tl.CROP_ABBR.get(tan, tan).capitalize()
        plat = ", ".join({"Ground vehicle or robot": "Ground", "Fixed camera": "Fixed"}.get(tl.PLAT[p], tl.PLAT[p])
                         for p in r["platform"].split(";") if p in tl.PLAT) or "Not stated"
        mek = {"Geometric or 3D association": "Geometric", "Temporal tracking": "Tracking",
               "Statistical correction": "Statistical", "Dataset paper": "Dataset paper"}
        nama = tl.nama_mekanisme(r["mekanisme"])
        baris.append(f"\\citet{{{r['key']}}} & {tan} & {plat} & "
                     f"{tl.AKUISISI.get(r['akuisisi_manual'], 'Not stated')} & {mek.get(nama, nama)} & "
                     f"{'Yes' if per_kelas(r) else 'No'} & {tl.sel_metrik(r)} & {sel_rujukan(r)} \\\\")
    judul = (r"Study & Crop & Platform & Acquisition & Association & Class counts & Outcomes & Reference count\\")
    kepala = KEPALA + r"""\begin{scriptsize}
\setlength{\tabcolsep}{2.5pt}
\begin{longtable}{@{}L{3.6cm}L{1.4cm}L{1.7cm}L{1.5cm}L{2.7cm}L{0.8cm}L{2.9cm}L{\dimexpr\linewidth-14.6cm-14\tabcolsep\relax}@{}}
\caption{Coding records of the %d multi-observation reports.}\label{tab:c1matrix}\\
\toprule
%s
\midrule
\endfirsthead
\toprule
%s
\midrule
\endhead
\bottomrule
\endfoot
\bottomrule
\multicolumn{8}{@{}p{\textwidth}@{}}{\rule{0pt}{2.6ex}\textit{Note:} A plus sign joins the mechanisms that a study combines. Crop is the first crop whose fruit the study itself detected, counted, or tracked. Platform is what carried the camera, where Ground denotes a ground vehicle or robot. Class counts marks reports coded as giving results per class. Count, Identity, and Detection denote agreement with a count reference, a tracking or identity metric, and detection quality, and None indicates that none of the three was coded. Reference count is a field count (on the plant, at harvest, or at the packhouse), an annotation of the images or video, both, or none (Both and None). Not stated denotes a value that is unrecorded. Principal results are given in Supplementary Data S1. UAV, unmanned aerial vehicle.}\\
\endlastfoot
""" % (len(C1), judul, judul)
    (SUMBER / "main8-appendix-c1.tex").write_text(
        kepala + "\n".join(baris) + "\n\\end{longtable}\n\\end{scriptsize}\n", encoding="utf-8", newline="\n")
    print(len(baris), "baris -> main8-appendix-c1.tex")


# ------------------------------------------------------------------ Tabel 5
KOLOM = ["klaim", "key", "kelompok", "tanaman", "acuan", "arah", "lengan_sendiri", "nilai", "lokasi", "pembanding"]
ARAH_BALIK = {"dukung": "bantah", "bantah": "dukung", "campur": "campur"}
PANDANG_SAMA = {"hani2020comparative", "roy2019vision", "hu2023fruit", "zhou2024advancing", "zheng2023efficient",
                "zhang2025row"}
PANDANG_BERUBAH = {"stein2016image", "wang2019mango", "gongal2016apple", "genemola2020fruit", "liu2019monocular"}
K4_PANDANG_BERUBAH = {"stein2016image", "gongal2016apple"}


def semua_perbandingan():
    rows = [dict(zip(KOLOM, b)) for f in ("kepastian_klaim.tsv", "kepastian_main8.tsv") for b in baca_tsv(BUKTI / f)]
    k1 = {r["key"] for r in rows if r["klaim"] == "K1"}
    assert k1 - PANDANG_SAMA - PANDANG_BERUBAH == {"felippomes2026video"}, k1
    return rows


def perbandingan_kelas(satuan, uji):
    """Baris galat_kelas.tsv sebagai perbandingan; uji(kolom) memberi dukung, bantah, atau None (tidak dihitung)."""
    matriks = {r["key"]: r for r in MATRIKS}
    keluar = []
    for g in baca_tsv(BUKTI / "galat_kelas.tsv"):
        arah = uji(g) if (g[1] == "unik") == (satuan == "unik") else None
        if arah:
            r = matriks[g[0]]
            acuan = "T" if "pohon" in r["referensi_hitung"] else "H" if "panen" in r["referensi_hitung"] else "A"
            keluar.append({"klaim": "kelas", "key": g[0], "kelompok": g[0], "tanaman": r["tanaman"].split(";")[0],
                           "acuan": acuan, "arah": arah, "lengan_sendiri": "ya", "nilai": g[3], "lokasi": g[9],
                           "pembanding": "Results for each class, " + g[2]})
    return keluar


def temuan():
    """Daftar (pertanyaan, [(teks, baris perbandingan, dinilai, pembanding_ada)])."""
    rows = semua_perbandingan()

    def klaim(*kode, kecuali=(), hanya=None, balik=False):
        out = []
        for r in rows:
            if r["klaim"] in kode and r["key"] not in kecuali and (hanya is None or r["key"] in hanya):
                out.append(dict(r, arah=ARAH_BALIK[r["arah"]]) if balik else r)
        return out

    def terlemah(g):
        return {"ya": "dukung", "tidak": "bantah"}.get(g[7])

    def tengah(g):
        return None if g[6] == "NA" else "dukung" if g[6] == "tengah" else "bantah"

    return [
        ("(1) What information does each mechanism need?", [
            ("A lower frame rate worsened tracking or tracked counts", klaim("K8a"), True, True),
            ("A generic appearance descriptor helped mainly when detections went missing", klaim("K2b"), True, True),
            ("A descriptor built for the fruit improved the tracker", klaim("K6"), True, True),
            ("Registration recovered links across passes or visits that were lost without it", klaim("M1"), True, True)]),
        ("(2) When do mechanisms reduce duplicates and misses?", [
            ("With the same views, changing how repeated observations were handled moved counts towards their reference",
             klaim("K1", hanya=PANDANG_SAMA), True, True),
            ("Changing the views and their linking together moved counts towards their reference",
             klaim("K1", hanya=PANDANG_BERUBAH), True, True),
            ("Adding views or frames lowered the count error", klaim("K8b", balik=True), True, True),
            ("With the same views, a geometric or 3D step brought multi-pass counts closer to their reference",
             klaim("K4", "M3", kecuali=K4_PANDANG_BERUBAH), True, True),
            ("Depth or 3D position used to remove background, far-row, or repeated detections improved tracked counts",
             klaim("K7"), True, True),
            ("The rule used to count tracks changed how pipelines ranked by count error", klaim("K3a"), True, True),
            ("Replacing a counting line reduced error more than changing the pipeline before it", klaim("K3b"), True, True),
            ("The first-ranked tracker depended on the metric", klaim("M2"), True, True),
            ("A statistical correction was accurate where it was fitted and lost accuracy elsewhere", klaim("K5"), True, True)]),
        ("(3) How can several observations support one class label?", [
            ("The weakest class was counted less accurately than the total on unique fruit",
             perbandingan_kelas("unik", terlemah), True, False),
            ("An intermediate maturity class was the weakest in image-level results",
             perbandingan_kelas("citra", tengah), True, False),
            ("An intermediate maturity class was the weakest in counts of unique fruit",
             perbandingan_kelas("unik", tengah), True, False),
            ("The most frequent class over linked observations was more accurate than their mean", klaim("M4"), True, True),
            ("Linking with and without class constraints on the same observations", [], False, True),
            ("A confusion matrix evaluated on matched unique fruit", [], False, True)]),
        ("(4) Which parts of an on-palm census have been demonstrated?", [
            ("Bunches were detected on standing palms held out from training", klaim("M5"), False, False),
            ("A correction fitted on training palms moved class counts towards the visible reference",
             klaim("M6"), True, True),
            ("Automatic linking of standing bunches across the sides of a palm", [], False, True),
            ("A field count that includes bunches hidden from every photograph", [], False, True),
            ("Harvest-window labels from a census compared with the dates of harvest", [], False, True)]),
    ]


def tulis_kepastian():
    ya = {True: "Yes", False: "No"}
    isi = []
    for tanya, daftar in temuan():
        isi.append(f"\\multicolumn{{7}}{{@{{}}l}}{{\\textit{{{tanya}}}}} \\\\")
        isi.append("\\addlinespace[1pt]")
        for teks, rs, dinilai, pembanding in daftar:
            if not rs:
                isi.append(f"{teks} & \\multicolumn{{6}}{{c}}{{No report found in the map}} \\\\")
            else:
                dukung = [r for r in rs if r["arah"] == "dukung"]
                hit = Counter(r["arah"] for r in rs)
                gd = {r["kelompok"] for r in dukung}
                gb = {r["kelompok"] for r in rs if r["arah"] == "bantah"}
                lain = ya[any(r["lengan_sendiri"] == "tidak" for r in dukung)] if pembanding else "n/a"
                isi.append(f"{teks} & {hit['dukung']}/{hit['campur']}/{hit['bantah']} & {len(gd)} ({len(gb)}) & "
                           f"{len({r['tanaman'] for r in rs} - {''})} & {ya[any(r['acuan'] in 'HT' for r in dukung)]} & {lain} & "
                           f"{tl.kepastian(rs) if dinilai else 'Not graded'} \\\\")
            isi.append("\\addlinespace[1pt]")
        isi.append("\\midrule")
    isi = isi[:-1]
    teks = KEPALA + r"""\begin{table*}[!t]
\caption{Main findings by review question, with the comparisons that bear on each and their certainty.}\label{tab:certainty}
\footnotesize
\setlength{\tabcolsep}{3pt}
\begin{tabularx}{\textwidth}{@{}X*{5}{>{\centering\arraybackslash}p{1.55cm}}L{1.6cm}@{}}
\toprule
Finding & Comparisons S/M/O & Supporting groups (opposing) & Crops & Field reference & Other method favoured & Certainty\\
\midrule
""" + "\n".join(isi) + r"""
\bottomrule
\end{tabularx}

\smallskip
\parbox{\textwidth}{\rmfamily\footnotesize\textit{Note:} S/M/O, comparisons that supported the finding, were mixed, or opposed it. A group is a research group or a shared dataset, and its comparisons count once. Crops counts all comparisons in the row. Field reference, at least one supporting comparison used a harvest, packhouse, or hand count on the plant. Other method favoured, at least one supporting comparison favoured a method other than that of the study's own authors, and n/a marks findings that do not compare methods. Section~\ref{sec:appraisal} gives the grading rule, under which a mixed result neither supports nor opposes. Evaluations of one system without an alternative are listed but not graded.}
\end{table*}
"""
    (SUMBER / "main8-certainty.tex").write_text(teks, encoding="utf-8", newline="\n")
    studi = {r["key"]: r for r in MATRIKS}
    grup = {}
    acuan = {"H": "Harvest or packhouse count", "T": "Hand count on the plant", "V": "Manual video count",
             "A": "Annotated imagery"}
    arah = {"dukung": "Supports", "campur": "Mixed", "bantah": "Opposes"}
    n = 0
    with (PAPERS / "main8-supplementary-comparisons.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(("question", "finding", "report_title", "year", "doi", "comparison", "evidence_group", "crop",
                    "reference", "direction", "study_authors_method_favoured"))
        for tanya, daftar in temuan():
            for teks_t, rs, _, pembanding in daftar:
                for r in rs:
                    s = studi[r["key"]]
                    w.writerow((tanya[1], teks_t, tl.tanpa_em_dash(s["title"]), s["year"], s["doi"], r["pembanding"],
                                grup.setdefault(r["kelompok"], len(grup) + 1), r["tanaman"], acuan[r["acuan"]],
                                arah[r["arah"]], ("Yes" if r["lengan_sendiri"] == "ya" else "No") if pembanding else "n/a"))
                    n += 1
                if not rs:
                    w.writerow((tanya[1], teks_t, "", "", "", "No report found in the map", "", "", "", "", ""))
    print(n, "perbandingan -> main8-certainty.tex, main8-supplementary-comparisons.csv")


def latex_aman(s):
    return re.sub(r"(?<!\\)([%&#_])", r"\\\1", ke_latex(s))


def tulis_galat_kelas():
    satuan = {"unik": "Unique fruit", "citra": "Image count", "deteksi": "Detection"}
    posisi = {"tengah": "Intermediate", "termentah": "Least mature", "termatang": "Most mature", "NA": "Two classes"}
    banding = {"ya": "Yes", "tidak": "No", "NA": "Not reported"}
    baris = [f"\\citet{{{g[0]}}} & {satuan[g[1]]} & {latex_aman(g[2].split(';')[0])} & {posisi[g[6]]} & {banding[g[7]]} \\\\"
             for g in baca_tsv(BUKTI / "galat_kelas.tsv")]
    teks = KEPALA + r"""\begin{footnotesize}
\begin{longtable}{@{}L{3.6cm}L{2.2cm}L{4.6cm}L{2.2cm}L{\dimexpr\linewidth-12.6cm-8\tabcolsep\relax}@{}}
\caption{Results reported for each maturity class, with the position of the weakest class.}\label{tab:class-error}\\
\toprule
Study & Unit & Metric & Weakest class & Weaker than total\\
\midrule
\endfirsthead
\toprule
Study & Unit & Metric & Weakest class & Weaker than total\\
\midrule
\endhead
\bottomrule
\endlastfoot
""" + "\n".join(baris) + "\n\\end{longtable}\n\\end{footnotesize}\n"
    (SUMBER / "main8-class-error.tex").write_text(teks, encoding="utf-8", newline="\n")
    print(len(baris), "baris -> main8-class-error.tex")


def polos(s):
    s = re.sub(r"\\cite[a-z]*\{[^}]*\}", "", s)
    s = re.sub(r"\\([%&#_$])", r"\1", s).replace("{,}", ",").replace("--", "-").replace("~", " ")
    return re.sub(r"\$|\\(?:times|pm|textit|mathrm)|[{}]", "", s).strip()


def tulis_daftar_kajian():
    tl.daftar_kajian("main8")
    jalur = PAPERS / "main8-supplementary-studies.csv"
    temuan_c1 = {b[0]: polos(b[1]) for b in baca_tsv(BUKTI / "temuan_C1.tsv") if len(b) > 1}
    rujukan = {r["key"]: sel_rujukan(r) for r in C1}
    kunci_doi = {r["doi"]: r["key"] for r in C1 if r["doi"]}
    kunci_judul = {tl.tanpa_em_dash(r["title"]): r["key"] for r in C1}
    rows = baca(jalur)
    terisi = 0
    for r in rows:
        kunci = (kunci_doi.get(r["doi"]) or kunci_judul.get(r["title"])) if r["group"] == tl.KATEGORI["C1"] else None
        r["reference_count"] = rujukan.get(kunci, "")
        r["principal_result"] = temuan_c1.get(kunci, "")
        terisi += bool(r["principal_result"])
    with jalur.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    assert terisi == len(C1), f"hasil utama terisi {terisi} dari {len(C1)}"
    print(terisi, "hasil utama ->", jalur.name)


# ------------------------------------------------------------------ gambar
def gambar_prisma():
    s = angka_penyaringan()
    unik = sum(1 for _ in baca(KORPUS / "topik/records_all.csv"))
    diambil = sum(int(r["retrieved"]) for r in baca(KORPUS / "topik/counts.csv"))
    tahap = muat_teks_lengkap(KORPUS / "topik")
    tak = sum(1 for v in tahap.values() if v[0] == "tidak diperoleh")
    dinilai = [v for v in tahap.values() if v[0] == "dinilai"]
    xt = Counter(e for _, k, e in dinilai if k == "X")
    masuk = Counter(k for _, k, _ in dinilai if k != "X")
    lain = gt.muat_tambahan()
    semua = masuk + Counter(r["kode"] for r in lain if r["kode"] != "X")
    fig, ax = plt.subplots(figsize=(6.66, 6.3))
    ax.set_xlim(0, 128)
    ax.set_ylim(17, 132)
    ax.axis("off")
    fig.subplots_adjust(0, 0, 1, 1)

    def kt(x, y, w, h, teks, warna="white", fs=FS):
        kotak(ax, x, y, w, h, warna)
        ax.text(x + w / 2, y + h / 2, teks, ha="center", va="center", fontsize=fs, linespacing=1.25)

    for y, lab in [(116, "Identification"), (81, "Screening"), (50, "Eligibility"), (24, "Included")]:
        ax.text(1, y, lab, rotation=90, ha="left", va="center", fontsize=FS, fontweight="bold")
    ax.text(30, 130, "Identification of studies via Scopus", ha="center", fontsize=FS, style="italic")
    ax.text(114.5, 130, "Identification of studies via other methods", ha="center", fontsize=FS, style="italic")
    kt(8, 115, 44, 11, f"Records identified from Scopus\nn = {diambil:,}")
    kt(60, 115, 36, 11, f"Duplicate records removed\nn = {diambil - unik:,}", LATAR)
    panah(ax, 52, 120.5, 60, 120.5)
    kt(8, 98, 44, 10, f"Unique records\nn = {unik:,}")
    panah(ax, 30, 115, 30, 108)
    kt(60, 96, 36, 14, "Records removed by document type\n(proceedings front matter, errata,\nnotes, editorials, letters,\n"
       f"retractions), n = {unik - s['disaring']}", LATAR)
    panah(ax, 52, 103, 60, 103)
    kt(8, 76, 44, 12, f"Records screened on title and abstract\nn = {s['disaring']:,}")
    panah(ax, 30, 98, 30, 88)
    kt(56, 74, 42, 16, f"Records excluded, n = {s['keluar']:,}\nIneligible after title and available abstract: "
       f"{s['keluar_abstrak']:,}\nClearly ineligible on title: {s['belum_abstrak']:,}".replace(
           "and available abstract", "and\navailable abstract"), LATAR, fs=FS_KECIL)
    panah(ax, 52, 82, 56, 82)
    kt(8, 58, 44, 10, f"Reports sought for retrieval\nn = {len(tahap):,}")
    panah(ax, 30, 76, 30, 68)
    kt(60, 58, 36, 10, f"Reports not retrieved\nn = {tak:,}", LATAR)
    panah(ax, 52, 63, 60, 63)
    kt(8, 40, 44, 10, f"Reports assessed for eligibility\nn = {len(dinilai):,}")
    panah(ax, 30, 58, 30, 50)
    kt(56, 36, 42, 18, f"Reports excluded, n = {sum(xt.values())}\n" + "\n".join(
        f"{nama}: {xt[e]}" for e, nama in tl.ALASAN if xt[e]), LATAR, fs=FS_KECIL)
    panah(ax, 52, 45, 56, 45)
    nama = {"C1": "multi-observation", "C2": "single-view counting", "C3": "oil palm",
            "C4": "single-image class-wise counting", "C5": "depth and 3D sensing",
            "R": "earlier reviews", "T": "methods outside agriculture"}
    kt(8, 18, 118, 12, f"Reports included, n = {sum(semua.values())}\n"
       + ", ".join(f"{nama[k]} {semua[k]}" for k in ("C1", "C2", "C3", "C4")) + ",\n"
       + ", ".join(f"{nama[k]} {semua[k]}" for k in ("C5", "R", "T")), SOROT)
    panah(ax, 30, 40, 30, 30)
    kt(103, 115, 23, 11, f"Records identified from\nreference lists and\nknown papers\nn = {len(lain)}")
    kt(103, 58, 23, 10, f"Reports sought\nfor retrieval\nn = {len(lain)}")
    kt(103, 40, 23, 10, f"Reports assessed\nfor eligibility\nn = {len(lain)}")
    panah(ax, 114.5, 115, 114.5, 68)
    panah(ax, 114.5, 58, 114.5, 50)
    panah(ax, 114.5, 40, 114.5, 30)
    print("F01 lebar", simpan(fig, GAMBAR / "F01_prisma"))


def peta_gelembung(ax, baris, kolom, maks, judul, pemisah=()):
    """baris: [(label, kajian)], kolom: [(label, uji)]; luas lingkaran sebanding dengan jumlah kajian."""
    for j in range(len(kolom) + 1):
        ax.axvline(j - 0.5, color="#E4E4E4", lw=0.4, zorder=0)
    for i in range(len(baris) + 1):
        ax.axhline(i - 0.5, color="#E4E4E4", lw=0.4, zorder=0)
    for j in pemisah:
        ax.axvline(j - 0.5, color=GARIS, lw=0.7, zorder=1)
    for i, (_, rs) in enumerate(baris):
        for j, (_, uji) in enumerate(kolom):
            n = sum(1 for r in rs if uji(r))
            if not n:
                ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor="#F4EDE2", lw=0, zorder=0))
                ax.text(j, i, "0", ha="center", va="center", fontsize=FS_KECIL, color=REDUP)
                continue
            besar = n >= 0.12 * maks
            ax.scatter([j - (0 if besar else 0.1)], [i], s=max(430 * n / maks, 4), color=campur(AKSEN, 0.4),
                       edgecolor=AKSEN, linewidth=0.5, zorder=2)
            ax.text(j if besar else j + 0.1, i, str(n), ha="center" if besar else "left", va="center",
                    fontsize=FS_KECIL, zorder=3)
    ax.set_xlim(-0.5, len(kolom) - 0.5)
    ax.set_ylim(len(baris) - 0.5, -0.5)
    ax.set_yticks(range(len(baris)))
    ax.set_yticklabels([l for l, _ in baris])
    ax.set_xticks(range(len(kolom)))
    ax.set_xticklabels([l for l, _ in kolom], fontsize=FS_KECIL, linespacing=1.1)
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    ax.set_title(judul, pad=8)


def gambar_celah():
    kolom = [(l, (lambda k: lambda r: r["akuisisi_manual"] == k)(k)) for k, l in AKUISISI]
    kolom += [(l, (lambda k: lambda r: jenis_bukti(r) == k)(k)) for k, l in BUKTI_HITUNG]
    kolom += [("Results\nper class", per_kelas),
              ("Field,\nidentity,\nand class", lambda r: jenis_bukti(r) == "keduanya" and per_kelas(r))]
    nama = {"M0": "No association", "M1": "Statistical correction", "M2": "Appearance matching",
            "M3": "Temporal tracking", "M4": "Geometric or 3D", "M5": "Learned association"}
    bar_m = [(f"All method studies ({len(METODE)})", METODE)]
    for m in MEK:
        rs = [r for r in METODE if bermekanisme(m)(r)]
        bar_m.append((f"{nama[m]} ({len(rs)})", rs))
    bar_t = []
    for k, l in TANAMAN:
        rs = [r for r in METODE if k in r["tanaman"].split(";")]
        bar_t.append((f"{l} ({len(rs)})", rs))
    lainnya = [r for r in METODE if not set(r["tanaman"].split(";")) & {k for k, _ in TANAMAN}]
    bar_t.append((f"Other or not stated ({len(lainnya)})", lainnya))
    fig, (a, b) = plt.subplots(2, 1, figsize=(6.75, 6.1), gridspec_kw={"height_ratios": [len(bar_m), len(bar_t)],
                                                                      "hspace": 0.42})
    peta_gelembung(a, bar_m, kolom, 170, "(a) By association mechanism", (4, 9))
    peta_gelembung(b, bar_t, kolom, 40, "(b) By crop", (4, 9))
    for ax in (a, b):
        for x, t in ((1.5, "Acquisition"), (6, "Strongest reference and identity evidence"), (9.5, "Classes")):
            ax.text(x, len(ax.get_yticks()) - 0.42, t, ha="center", va="top", fontsize=FS_KECIL, style="italic")
    fig.subplots_adjust(left=0.2, right=0.995, top=0.9, bottom=0.03)
    print("F14 lebar", simpan(fig, GAMBAR / "F14_peta_celah"))


def gambar_celah_sawit():
    idx = {r["idx"] for r in MATRIKS if r["kode"] == "C3"}
    c3 = [v for i, v in gt.muat_c3().items() if str(i) in idx]
    lokasi = [("POHON", "On the\npalm"), ("TANAH", "Ground or\ncollection\npoint"), ("KEBUN", "Plantation,\nposition\nunstated"),
              ("CAMPUR", "Several\nsettings"), ("PABRIK", "Mill,\nconveyor,\nor lab"), ("UAV", "UAV"),
              ("WEB", "Web or\npublic set"), ("?", "Not\nstated")]
    ditautkan = [{"key": "shiddiq2023counting", "lokasi": "PABRIK"}, {"key": "aji2021automatic", "lokasi": "PABRIK"}]
    satuan = [{"key": "daud2022loose", "lokasi": "TANAH"}, {"key": "daud2023detection", "lokasi": "TANAH"}]
    penanda = [{"key": "kassim2012oil", "lokasi": "POHON"}, {"key": "indriani2026sawitmvc", "lokasi": "POHON"}]
    ada = {r["key"] for r in METODE if "oil palm" in r["tanaman"].split(";")}
    assert ada == {d["key"] for d in ditautkan + satuan + penanda}, ada
    baris = [("Several views of one bunch or palm", [v for v in c3 if v["multipandang"] == "Y"]),
             ("Bunch or loose-fruit detection", [v for v in c3 if v["tugas"] in ("DET", "LF")]),
             ("Ripeness, quality, or non-RGB grading", [v for v in c3 if v["tugas"] in ("KLS", "MUTU", "SENSOR")]),
             ("Links given by tags or annotators", penanda),
             ("Palm tracked, loose fruit not linked", satuan),
             ("Bunches tracked automatically", ditautkan),
             ("Bunches counted in images", [v for v in c3 if v["tugas"] == "HIT"]),
             ("Standing bunches linked across sides", []),
             ("Field count including hidden bunches", [])]
    fig, ax = plt.subplots(figsize=(6.6, 2.95))
    peta_gelembung(ax, baris, [(l, (lambda k: lambda v: v["lokasi"] == k)(k)) for k, l in lokasi], 40, "")
    fig.subplots_adjust(left=0.3, right=0.995, top=0.82, bottom=0.02)
    print("F15 lebar", simpan(fig, GAMBAR / "F15_celah_sawit"))


def gambar_dua_sisi():
    rows = baca(BUKTI / "jumlah_dua_sisi.csv")
    label = gt.label_sitasi({r["kunci"] for r in rows})
    gaya = {"hand labels": ("Fruit labelled by hand in the images", ABU, "o"),
            "detector": ("Detector output", AKSEN, "s"), "tracker": ("Tracked within each side", AKSEN2, "D")}
    rows.sort(key=lambda r: float(r["nilai_bawah"]))
    fig, ax = plt.subplots(figsize=(6.5, 0.36 * len(rows) + 0.95))
    for i, r in enumerate(rows):
        _, warna, penanda = gaya[r["masukan"]]
        ax.plot([float(r["nilai_bawah"]), float(r["nilai_atas"])], [i, i], color=REDUP, lw=0.8, zorder=1)
        for t in r["titik"].split(";"):
            ax.plot(float(t), i, penanda, color=warna, ms=5, mec=GARIS, mew=0.4, zorder=3)
        ax.text(168, i, r["kanopi"][0].upper() + r["kanopi"][1:], va="center", fontsize=FS_KECIL)
    ax.axvline(100, color=GARIS, lw=0.6, ls="--")
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([f"{label[r['kunci']]}\n{r['data']}" for r in rows], linespacing=1.15, fontsize=FS_KECIL)
    ax.set_ylim(len(rows) - 0.5, -0.8)
    ax.set_xlim(20, 160)
    ax.set_xticks(range(25, 151, 25))
    ax.text(168, -0.8, "Canopy or fruit position as described", fontsize=FS_KECIL, style="italic", va="bottom")
    ax.set_xlabel("Sum of two opposite sides (% of the reference count)")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(handles=[plt.Line2D([], [], marker=m, color=c, ls="", mec=GARIS, mew=0.4, label=n)
                       for n, c, m in gaya.values()], loc="upper center", bbox_to_anchor=(0.6, -0.15), ncol=3)
    fig.subplots_adjust(left=0.235, right=0.675, top=0.93, bottom=0.2)
    print("F16 lebar", simpan(fig, GAMBAR / "F16_dua_sisi"))


def gambar_pilihan():
    fig, ax = plt.subplots(figsize=(6.75, 3.55))
    fig.subplots_adjust(0, 0, 1, 1)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 53)
    ax.axis("off")
    kol = [(0.5, 17, "Capture"), (20, 19, "What survives between two sightings"), (41.5, 17, "Mechanism that uses it"),
           (61, 18.5, "How the link fails"), (82, 17.5, "Measurement that shows it")]
    for x, w, t in kol:
        ax.text(x + w / 2, 51.6, t, ha="center", va="center", fontsize=FS, fontweight="bold")
    isi = [("Overlapping frames\nin one pass", "Position in the image\nover a few frames",
            "Temporal tracking,\nwith appearance to\nrejoin broken tracks", "Fragments, swaps, and\na new fruit taking the\nidentity of a lost one",
            "Splits and merges on\nannotated tracks", "M3"),
           ("Two sides of a row,\nor several passes\nwith pose", "Position on the plant,\nif registration error is\nsmall against spacing",
            "Geometric or 3D\nassociation", "Neighbours merged in\nclusters, sides misaligned,\nhidden fruit lost",
            "Matched pairs across\nsides, and a field count", "M4"),
           ("A few discrete views\nof one plant", "Position with respect to\nlandmarks, part of the\nsurface", "Geometry with local\nor learned cues\n(untested on palms)",
            "No continuity, few shared\nneighbours, one-view\nfruit rejected", "Links checked by tags,\nand a field count", "M5"),
           ("Revisits after days\nor weeks", "Arrangement on the\nbranch, not texture", "Registration of the\nsupporting structure",
            "Growth, harvest, and loss\nread as tracking errors", "Verified links across\nvisits and class change", "M4"),
           ("No link attempted", "A stable ratio of observed\nto true counts", "Statistical correction", "Change of canopy,\nseason, light, or input",
            "Error on plants and\nseasons held out", "M1")]
    for i, (*sel, m) in enumerate(isi):
        y = 40.5 - 10.0 * i
        for j, ((x, w, _), t) in enumerate(zip(kol, sel)):
            kotak(ax, x, y, w, 7.8, campur(WARNA_MEK[m], 0.3) if j == 2 else "white", sudut=0.6)
            ax.text(x + w / 2, y + 3.9, t, ha="center", va="center", fontsize=FS_KECIL, linespacing=1.15)
            if j:
                px, pw, _ = kol[j - 1]
                panah(ax, px + pw + 0.3, y + 3.9, x - 0.3, y + 3.9)
    print("F17 lebar", simpan(fig, GAMBAR / "F17_pilihan"))


def gambar_hasil():
    gt.OUT = GAMBAR
    ket = {"stein2016image": "both changed", "wang2019mango": "both changed",
           "hani2020comparative": "same views", "hu2023fruit": "same views"}
    print("F12", gt.gambar_hasil(MATRIKS, ket))


def main():
    GAMBAR.mkdir(parents=True, exist_ok=True)
    if "gambar" not in sys.argv[1:]:
        tulis_angka()
        tulis_lampiran()
        tulis_kepastian()
        tulis_galat_kelas()
        if (SUMBER / "main8.tex").exists():
            tulis_daftar_kajian()
    gambar_prisma()
    gambar_celah()
    gambar_celah_sawit()
    gambar_dua_sisi()
    gambar_pilihan()
    gambar_hasil()


if __name__ == "__main__":
    main()
