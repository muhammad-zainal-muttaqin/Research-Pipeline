#!/usr/bin/env python3
"""Property-based & invariant test suite for Meja Validasi Manusia main8."""
from __future__ import annotations

import json, random, subprocess, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))
import server  # noqa: E402


def test_bug1_idm_pdf_stream_and_traversal(base_url: str) -> None:
    # Property: /api/pdf-stream/<key> never ends with .pdf, returns octet-stream, no attachment header, valid %PDF bytes
    v3 = json.loads(urllib.request.urlopen(base_url + "/api/sheet/v3").read())
    key = v3["rows"][0]["key"]
    with urllib.request.urlopen(f"{base_url}/api/pdf-stream/{key}") as r:
        assert r.status == 200
        assert r.headers.get("Content-Type") == "application/octet-stream"
        assert "attachment" not in (r.headers.get("Content-Disposition") or "").lower()
        data = r.read(16)
        assert data.startswith(b"%PDF"), "Not a PDF stream"

    # Invariant 3: path traversal must always be rejected
    attacks = ["../TUGAS.md", "..%2F..%2FREADME.md", "..\\..\\AGENTS.md", "C:/Windows/win.ini", "nonexistent", "foo.txt"]
    for bad in attacks:
        assert server.safe_pdf_path(bad, ensure_ext=True) is None, f"Traversal allowed: {bad}"
        assert server.safe_pdf_path(bad, ensure_ext=False) is None, f"Traversal allowed: {bad}"
    print("[PASS] Bug 1 (anti-IDM PDF stream) & Invariant 3 (path traversal)")


def test_bug2_translations_integrity() -> None:
    tr = json.loads((BASE / "terjemahan_abstrak_300.json").read_text(encoding="utf-8"))
    assert len(tr) == 300
    assert set(tr.keys()) == {str(i) for i in range(1, 301)}
    total = same = 0
    for no, pairs in tr.items():
        assert isinstance(pairs, list) and len(pairs) >= 1, f"Empty pairs at #{no}"
        for p in pairs:
            en, idt = p["en"].strip(), p["id"].strip()
            assert en and idt, f"Empty sentence at #{no}"
            assert not idt.lower().startswith("terjemahan akademik:"), f"Fake prefix at #{no}"
            total += 1
            if en.lower() == idt.lower():
                same += 1
    assert same / total < 0.01, f"Too many untranslated sentences: {same}/{total}"
    print(f"[PASS] Bug 2 (translations integrity: 300/300, {total} sents, {same} identical)")


def test_bug3_immutable_cols_and_concurrent_writes(base_url: str) -> None:
    # Capture original row #1 to restore cleanly after test
    v1_orig = json.loads(urllib.request.urlopen(base_url + "/api/sheet/v1").read())["rows"][0]
    orig_title, orig_doi, orig_abs = v1_orig["title"], v1_orig["doi"], v1_orig["abstract"]
    orig_p1, orig_note = v1_orig["keputusan_penulis_1"], v1_orig["catatan"]

    rng = random.Random(42)

    def send_update(i: int) -> int:
        payload = {
            "no": "1",
            "updates": {
                "keputusan_penulis_1": rng.choice(["eligible", "ineligible"]),
                "catatan": f"fuzz-{i}",
                # Forbidden immutable columns that MUST be ignored
                "title": "HACKED_TITLE",
                "doi": "HACKED_DOI",
                "abstract": "HACKED_ABS",
                "no": "999",
            },
        }
        req = urllib.request.Request(
            base_url + "/api/sheet/v1/row",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=10) as r:
            res = json.loads(r.read())
            assert res["ok"]
            assert res["row"]["title"] == orig_title
            assert res["row"]["doi"] == orig_doi
            assert res["row"]["abstract"] == orig_abs
            assert res["row"]["no"] == "1"
            return r.status

    # Concurrent stress test: 32 parallel writes on the same CSV (proves Invariant 2: lock + unique tmp)
    with ThreadPoolExecutor(max_workers=8) as ex:
        statuses = list(ex.map(send_update, range(32)))
    assert all(s == 200 for s in statuses)

    # Restore original row #1
    req = urllib.request.Request(
        base_url + "/api/sheet/v1/row",
        data=json.dumps({"no": "1", "updates": {"keputusan_penulis_1": orig_p1, "catatan": orig_note}}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=10) as r:
        assert r.status == 200
    print("[PASS] Bug 3 (immutable columns) & Invariant 2 (32 concurrent atomic writes)")


def test_bug4_ui_and_antislop_invariants() -> None:
    html = (BASE / "index.html").read_text(encoding="utf-8")
    assert "\u2014" not in html, "Em dash forbidden (R-02)"
    assert "max-width: 1360px" not in html, "Desktop must stay full-width"
    assert 'id="btn-translate"' in html and 'aria-pressed="false"' in html, "Translate must default OFF"
    assert "Eligible (E): Lolos" in html and "Ineligible (X): Keluarkan" in html, "Criteria clues missing"
    assert "patchSidebarRow" in html, "O(1) sidebar DOM patch missing"
    assert "pdfCache" in html, "PDF Blob LRU cache missing"
    assert '<html lang="id">' in html and ":focus-visible" in html and "prefers-reduced-motion" in html
    print("[PASS] Bug 4 (UI full-width, default-OFF translate, criteria clues, a11y, O(1) DOM)")


def test_invariant1_cohen_kappa_properties() -> None:
    rng = random.Random(2026)
    # Counterexample check: pe == 1.0 -> kappa MUST be None (undefined 0/0), never 1.0
    for n in (1, 5, 50):
        res = server.cohen_kappa(["eligible"] * n, ["eligible"] * n)
        assert res["agreement_pct"] == 100.0 and res["kappa"] is None, f"pe=1 bug: {res}"

    # 200 randomized property checks
    for _ in range(200):
        n = rng.randint(2, 60)
        a = [rng.choice(["eligible", "ineligible"]) for _ in range(n)]
        b = [rng.choice(["eligible", "ineligible"]) for _ in range(n)]
        kab = server.cohen_kappa(a, b)
        kba = server.cohen_kappa(b, a)
        assert kab["kappa"] == kba["kappa"], "Symmetry violated"
        if kab["kappa"] is not None:
            assert -1.0 <= kab["kappa"] <= 1.0, f"Out of range: {kab['kappa']}"
        if len(set(a)) == 2:
            assert server.cohen_kappa(a, a)["kappa"] == 1.0, "Identity violated"
    print("[PASS] Invariant 1 (Cohen's kappa: 200 property checks + pe=1 undefined counterexample)")


def main() -> None:
    test_bug2_translations_integrity()
    test_bug4_ui_and_antislop_invariants()
    test_invariant1_cohen_kappa_properties()

    proc = subprocess.Popen([sys.executable, "-X", "utf8", str(BASE / "server.py"), "8769"],
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        time.sleep(0.8)
        base_url = "http://127.0.0.1:8769"
        test_bug1_idm_pdf_stream_and_traversal(base_url)
        test_bug3_immutable_cols_and_concurrent_writes(base_url)

        # Benchmark post-optimization latency
        s_loc = len((BASE / "server.py").read_text(encoding="utf-8").splitlines())
        h_loc = len((BASE / "index.html").read_text(encoding="utf-8").splitlines())
        print(f"\nNEW LOC: server.py={s_loc}, index.html={h_loc}, total={s_loc+h_loc}")
        for ep in ("/api/sheets", "/api/sheet/v1", "/api/translations", "/api/summary"):
            t0 = time.perf_counter()
            N = 100
            for _ in range(N):
                with urllib.request.urlopen(base_url + ep) as r:
                    r.read()
            ms = (time.perf_counter() - t0) * 1000 / N
            print(f"NEW {ep}: {ms:.3f} ms/req")
    finally:
        proc.terminate()
        proc.wait(timeout=5)


if __name__ == "__main__":
    main()
