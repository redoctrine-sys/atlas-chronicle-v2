#!/usr/bin/env python3
"""Fixture proof for candidate_check + footage_ledger_check."""
import hashlib
import importlib.util
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, rel))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


cand = load("candidate_check", "creator/scripts/candidate_check.py")
ledg = load("footage_ledger_check", "review-qc/scripts/footage_ledger_check.py")

passed = failed = 0


def expect(name, cond):
    global passed, failed
    if cond:
        passed += 1
        print(f"PASS {name}")
    else:
        failed += 1
        print(f"FAIL {name}")


def cand_set(**over):
    shot = {
        "id": "S06", "medium": "still", "panel": False,
        "candidates": [
            {"id": "c1", "page_url": "https://commons.wikimedia.org/wiki/File:A",
             "licence": "CC BY 4.0", "width": 2400, "height": 1600, "status": "selected"},
            {"id": "c2", "page_url": "https://commons.wikimedia.org/wiki/File:B",
             "licence": "CC0", "width": 2000, "height": 1200, "status": "backup"},
            {"id": "c3", "status": "rejected", "code": "LIS"},
        ],
    }
    shot.update(over)
    return {"format": {"frame_width": 1920, "panel_min_width": 1280}, "shots": [shot]}


f, w = cand.check(cand_set())
expect("candidate good set passes", not f)

bad = cand_set()
bad["shots"][0]["candidates"] = bad["shots"][0]["candidates"][:1]
f, w = cand.check(bad)
expect("thin supply without note fails", any("supply_note" in x for x in f))

bad = cand_set()
bad["shots"][0]["candidates"][0]["width"] = 706
f, w = cand.check(bad)
expect("below floor without decision fails", any("below floor" in x for x in f))

bad = cand_set(panel=True)
bad["shots"][0]["candidates"][0]["width"] = 1400
f, w = cand.check(bad)
expect("panel floor 1280 passes at 1400", not f)

bad = cand_set()
bad["shots"][0]["candidates"][2] = {"id": "c3", "status": "rejected"}
f, w = cand.check(bad)
expect("rejected without code fails", any("valid code" in x for x in f))

with tempfile.TemporaryDirectory() as td:
    blob = b"fake-jpeg-bytes"
    with open(os.path.join(td, "S06__a.jpg"), "wb") as fh:
        fh.write(blob)
    sha = hashlib.sha256(blob).hexdigest()

    def entry(**over):
        e = {
            "id": "a1", "jenis": "still", "berkas": "S06__a.jpg",
            "sumber_kelas": "cc", "sumber_url": "https://commons.wikimedia.org/wiki/File:A",
            "halaman_lisensi_url": "https://creativecommons.org/licenses/by/4.0/",
            "tanggal_baca_lisensi": "2026-12-25", "lisensi": "CC-BY-4.0",
            "pembuat": "X", "atribusi_teks": "Photo by X, CC BY 4.0",
            "sha256": sha, "tampil_di": ["S06"], "status": "jelas",
        }
        e.update(over)
        return e

    f, w = ledg.check([entry()], td)
    expect("ledger good CC BY passes", not f and not w)

    f, w = ledg.check([entry(lisensi="CC BY-SA 2.0")], td)
    expect("SA 2.0 fails closed", bool(f))

    f, w = ledg.check([entry(lisensi="GFDL 1.2")], td)
    expect("GFDL fails closed", bool(f))

    f, w = ledg.check([entry(lisensi="CC-BY-SA-4.0")], td)
    expect("SA 4.0 warns pending, not fail", not f and bool(w))

    f, w = ledg.check([entry(atribusi_teks="")], td)
    expect("CC BY without attribution fails", bool(f))

    f, w = ledg.check([entry(sha256="0" * 64)], td)
    expect("sha mismatch with disk fails", bool(f))

    f, w = ledg.check([entry(status="belum-jelas")], td)
    expect("belum-jelas fails", bool(f))

    f, w = ledg.check([entry(tampil_di=["S1", "S2", "S3"])], td)
    expect("display budget 3 fails", bool(f))

    f, w = ledg.check([entry(event_id="E1"), entry(id="a2", event_id="E1",
                        berkas="S06__a.jpg", sha256=hashlib.sha256(b"other").hexdigest())], td)
    expect("panel event reuse fails", any("one image per event" in x for x in f))

    f, w = ledg.check([entry(sumber_kelas="ai", lisensi="buatan-sendiri",
                        ai={"ai_generated": True})], td)
    expect("ai without label fails", bool(f))

print(f"fixtures: {passed} PASS, {failed} FAIL")
sys.exit(1 if failed else 0)
