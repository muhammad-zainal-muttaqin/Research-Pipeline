#!/usr/bin/env python3
"""Server lokal validasi manusia main8 (TUGAS 5.18): in-memory cache + atomic CSV write."""
from __future__ import annotations

import csv, json, mimetypes, os, sys, threading, urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PDF_DIR = (BASE_DIR.parents[1] / "pdf").resolve()
TEKNIS_DIR = BASE_DIR.parent / ".teknis"
V3_REQ = ("akuisisi", "mekanisme", "per_kelas", "referensi_hitung", "tingkat_metrik")

SHEET_SPECS = {
    "v1": ("Sampel 300 (Judul + Abstrak)", "validasi_1_sampel_300_judul_abstrak.csv",
           "kunci_validasi_1_sampel_300.csv", ("keputusan_penulis_1", "keputusan_penulis_2", "catatan")),
    "v2": ("47 Eksklusi Teks Lengkap", "validasi_2_eksklusi_teks_lengkap_47.csv",
           None, ("setuju_eksklusi_penulis_2", "usulan_kelompok_jika_tidak_setuju", "catatan")),
    "v3": ("50 Kode Mandiri C1", "validasi_3_kode_mandiri_50_c1.csv",
           "kunci_validasi_3_kode_50.csv", (*V3_REQ, "catatan")),
}


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with open(path, encoding="utf-8-sig", newline="") as f:
        rd = csv.DictReader(f)
        return list(rd.fieldnames or []), list(rd)


def write_csv_atomic(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    tmp = path.with_name(f".{path.name}.{os.getpid()}.{threading.get_ident()}.tmp")
    with open(tmp, "w", encoding="utf-8-sig", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=fields)
        wr.writeheader()
        wr.writerows(rows)
    os.replace(tmp, path)


def cohen_kappa(a: list[str], b: list[str]) -> dict[str, object]:
    n = len(a)
    if n == 0:
        return {"n": 0, "agree": 0, "agreement_pct": None, "kappa": None}
    agree = sum(x == y for x, y in zip(a, b))
    po = agree / n
    pe = sum((a.count(lbl) / n) * (b.count(lbl) / n) for lbl in (set(a) | set(b)))
    # Invariant: when pe == 1 (all items assigned same class by both raters), kappa is undefined (0/0), not 1.0
    kappa = None if pe >= 1.0 - 1e-12 else round((po - pe) / (1.0 - pe), 3)
    return {"n": n, "agree": agree, "agreement_pct": round(100.0 * po, 1), "kappa": kappa}


class SheetCache:
    def __init__(self, sid: str) -> None:
        title, fname, kname, editable = SHEET_SPECS[sid]
        self.id, self.title = sid, title
        self.path = BASE_DIR / fname
        self.key_path = (TEKNIS_DIR / kname) if kname else None
        self.editable = frozenset(editable)
        self.lock = threading.Lock()
        self.fields, self.rows = read_csv(self.path)
        self.by_no = {str(r.get("no", "")).strip(): r for r in self.rows}
        self.keys = read_csv(self.key_path)[1] if self.key_path and self.key_path.exists() else []
        self._json_bytes: bytes | None = None
        self._progress_cache: dict[str, object] | None = None

    def progress(self) -> dict[str, object]:
        if self._progress_cache is not None:
            return self._progress_cache
        total = len(self.rows)
        if self.id == "v1":
            d1 = sum(bool(r.get("keputusan_penulis_1", "").strip()) for r in self.rows)
            d2 = sum(bool(r.get("keputusan_penulis_2", "").strip()) for r in self.rows)
            p = {"id": "v1", "title": self.title, "total": total, "done": d1, "done_p1": d1, "done_p2": d2}
        elif self.id == "v2":
            d = sum(bool(r.get("setuju_eksklusi_penulis_2", "").strip()) for r in self.rows)
            p = {"id": "v2", "title": self.title, "total": total, "done": d}
        else:
            d = sum(all(r.get(c, "").strip() for c in V3_REQ) for r in self.rows)
            p = {"id": "v3", "title": self.title, "total": total, "done": d}
        self._progress_cache = p
        return p

    def to_json_bytes(self) -> bytes:
        if self._json_bytes is None:
            payload = {"id": self.id, "title": self.title, "filename": self.path.name,
                       "fields": self.fields, "rows": self.rows, "progress": self.progress()}
            self._json_bytes = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        return self._json_bytes

    def update_row(self, row_no: str, updates: dict[str, object]) -> dict[str, object] | None:
        with self.lock:
            row = self.by_no.get(row_no)
            if row is None:
                return None
            for col, val in updates.items():
                if col in self.editable:
                    row[col] = "" if val is None else str(val).strip()
            write_csv_atomic(self.path, self.fields, self.rows)
            self._json_bytes = None
            self._progress_cache = None
            return {"ok": True, "no": row_no, "row": row, "progress": self.progress()}


class Store:
    def __init__(self) -> None:
        self.sheets = {sid: SheetCache(sid) for sid in SHEET_SPECS}
        self._trans_mtime = -1.0
        self._trans_bytes = b'{"count":0,"translations":{}}'
        self._html_mtime = -1.0
        self._html_bytes = b""

    def sheets_bytes(self) -> bytes:
        return json.dumps({"sheets": [self.sheets[s].progress() for s in ("v1", "v2", "v3")]},
                          ensure_ascii=False).encode("utf-8")

    def html_bytes(self) -> bytes:
        p = BASE_DIR / "index.html"
        mt = p.stat().st_mtime
        if mt != self._html_mtime:
            self._html_bytes = p.read_bytes()
            self._html_mtime = mt
        return self._html_bytes

    def translations_bytes(self) -> bytes:
        p = BASE_DIR / "terjemahan_abstrak_300.json"
        if p.exists():
            mt = p.stat().st_mtime
            if mt != self._trans_mtime:
                tr = json.loads(p.read_text(encoding="utf-8"))
                self._trans_bytes = json.dumps({"count": len(tr), "translations": tr}, ensure_ascii=False).encode("utf-8")
                self._trans_mtime = mt
        return self._trans_bytes

    def summary_bytes(self) -> bytes:
        v1, v2, v3 = self.sheets["v1"], self.sheets["v2"], self.sheets["v3"]
        k1 = {r["no"]: r for r in v1.keys}
        hh_a, hh_b, m1_a, m1_b, m2_a, m2_b = [], [], [], [], [], []
        for r in v1.rows:
            p1, p2 = r.get("keputusan_penulis_1", "").strip().lower(), r.get("keputusan_penulis_2", "").strip().lower()
            ai = "ineligible" if k1.get(r["no"], {}).get("keputusan_judul_awal", "").strip() in ("X", "X0") else "eligible"
            if p1 and p2: hh_a.append(p1); hh_b.append(p2)
            if p1: m1_a.append(p1); m1_b.append(ai)
            if p2: m2_a.append(p2); m2_b.append(ai)

        k3 = {r["no"]: r for r in v3.keys}
        v3_agree = {}
        for col_h, col_k in (("akuisisi", "akuisisi_manual"), ("mekanisme", "mekanisme"),
                             ("per_kelas", "per_kelas"), ("referensi_hitung", "referensi_hitung"),
                             ("tingkat_metrik", "tingkat_metrik")):
            pairs = [(r.get(col_h, "").strip().lower(), k3.get(r["no"], {}).get(col_k, "").strip().lower())
                     for r in v3.rows if r.get(col_h, "").strip()]
            n, m = len(pairs), sum(a == b for a, b in pairs)
            v3_agree[col_h] = {"n": n, "match": m, "pct": round(100.0 * m / n, 1) if n else None}

        payload = {
            "sheets": [s.progress() for s in (v1, v2, v3)],
            "v1_kappa": {"human_human": cohen_kappa(hh_a, hh_b), "p1_vs_model": cohen_kappa(m1_a, m1_b),
                         "p2_vs_model": cohen_kappa(m2_a, m2_b)},
            "v2_stats": {
                "total": len(v2.rows),
                "setuju": sum(r.get("setuju_eksklusi_penulis_2", "").strip().upper() == "Y" for r in v2.rows),
                "tidak_setuju": sum(r.get("setuju_eksklusi_penulis_2", "").strip().upper() == "T" for r in v2.rows),
            },
            "v3_agreement": v3_agree,
        }
        return json.dumps(payload, ensure_ascii=False).encode("utf-8")


STORE = Store()


def safe_pdf_path(raw_name: str, ensure_ext: bool = False) -> Path | None:
    name = Path(urllib.parse.unquote(raw_name)).name
    if ensure_ext:
        name = name if name.lower().endswith(".pdf") else f"{name}.pdf"
    if not name.lower().endswith(".pdf"):
        return None
    cand = (PDF_DIR / name).resolve()
    return cand if cand.parent == PDF_DIR and cand.is_file() else None


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *_: object) -> None:
        return

    def send_raw(self, data: bytes, ctype: str, status: int = 200, dl: str | None = None) -> None:
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        if dl:
            self.send_header("Content-Disposition", f'attachment; filename="{dl}"')
        self.end_headers()
        self.wfile.write(data)

    def send_json(self, obj: object, status: int = 200) -> None:
        self.send_raw(json.dumps(obj, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8", status)

    def do_GET(self) -> None:
        p = urllib.parse.urlparse(self.path).path
        if p in ("/", "/index.html"):
            return self.send_raw(STORE.html_bytes(), "text/html; charset=utf-8")
        if p == "/api/sheets":
            return self.send_raw(STORE.sheets_bytes(), "application/json; charset=utf-8")
        if p == "/api/summary":
            return self.send_raw(STORE.summary_bytes(), "application/json; charset=utf-8")
        if p == "/api/translations":
            return self.send_raw(STORE.translations_bytes(), "application/json; charset=utf-8")
        if p.startswith("/api/pdf-stream/"):
            fp = safe_pdf_path(p[16:], ensure_ext=True)
            return self.send_raw(fp.read_bytes(), "application/octet-stream") if fp else self.send_json({"error": "PDF tidak ditemukan"}, 404)
        if p.startswith("/pdf/"):
            fp = safe_pdf_path(p[5:], ensure_ext=False)
            return self.send_raw(fp.read_bytes(), "application/pdf") if fp else self.send_json({"error": "PDF tidak ditemukan"}, 404)
        parts = p.strip("/").split("/")
        if len(parts) in (3, 4) and parts[:2] == ["api", "sheet"] and parts[2] in STORE.sheets:
            sh = STORE.sheets[parts[2]]
            if len(parts) == 3:
                return self.send_raw(sh.to_json_bytes(), "application/json; charset=utf-8")
            if parts[3] == "export":
                return self.send_raw(sh.path.read_bytes(), "text/csv; charset=utf-8", dl=sh.path.name)
        self.send_json({"error": "Rute tidak ditemukan"}, 404)

    def do_POST(self) -> None:
        parts = urllib.parse.urlparse(self.path).path.strip("/").split("/")
        if len(parts) != 4 or parts[:2] != ["api", "sheet"] or parts[3] != "row" or parts[2] not in STORE.sheets:
            return self.send_json({"error": "Rute simpan tidak valid"}, 404)
        try:
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", "0"))).decode("utf-8"))
        except Exception as e:
            return self.send_json({"error": f"JSON tidak valid: {e}"}, 400)
        row_no, updates = str(body.get("no", "")).strip(), body.get("updates")
        if not row_no or not isinstance(updates, dict):
            return self.send_json({"error": "Field 'no' dan 'updates' wajib diisi"}, 400)
        res = STORE.sheets[parts[2]].update_row(row_no, updates)
        self.send_json(res, 200) if res else self.send_json({"error": f"Baris no={row_no} tidak ditemukan"}, 404)


def main() -> None:
    port = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else int(os.environ.get("VALIDASI_PORT", "8765"))
    srv = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"Server Validasi main8 aktif di http://127.0.0.1:{port}", flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        srv.server_close()


if __name__ == "__main__":
    main()
