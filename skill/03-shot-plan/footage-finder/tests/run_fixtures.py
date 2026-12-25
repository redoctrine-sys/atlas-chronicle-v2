#!/usr/bin/env python3
"""Fixture proof: candidate_check + footage_ledger_check, real
credits-manifest/1 shape, Opus P0 probes, CLI exit codes."""
import hashlib
import importlib.util
import json
import os
import subprocess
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
    print(f"{'PASS' if cond else 'FAIL'} {name}")
    passed, failed = passed + bool(cond), failed + (not cond)


def cand_set(**over):
    shot = {"id": "S06", "medium": "still", "panel": False,
            "asset_type": "person-photo",
            "candidates": [
                {"id": "c1", "page_url": "https://commons.wikimedia.org/wiki/File:A",
                 "licence": "CC BY 4.0", "width": 2400, "height": 1600, "status": "selected"},
                {"id": "c2", "page_url": "https://commons.wikimedia.org/wiki/File:B",
                 "licence": "CC0 1.0", "width": 2000, "height": 1200, "status": "backup"},
                {"id": "c3", "status": "rejected", "code": "LIS"}]}
    shot.update(over)
    return {"format": {"frame_width": 1920, "frame_height": 1080}, "shots": [shot]}


f, w = cand.check(cand_set(), ["S06"])
expect("candidate good set passes", not f)
f, w = cand.check(cand_set(), ["S06", "S07"])
expect("missing frozen shot fails (P0-1)", any("missing" in x for x in f))
gap = {"shots": [{"id": "S09", "asset_type": "historical-map", "gap": True,
                  "ladder_rung": 4, "gap_reason": "no original map survives"}]}
f, w = cand.check(gap, ["S09"])
expect("honest gap passes", not f)
bad = cand_set(); bad["shots"][0]["candidates"] = bad["shots"][0]["candidates"][:1]
f, w = cand.check(bad)
expect("thin supply without note fails", any("supply_note" in x for x in f))
bad = cand_set(panel=True, slot_width=1400, slot_height=800)
bad["format"]["panel_min_width"] = 100
bad["shots"][0]["candidates"][0].update(width=706, height=500)
f, w = cand.check(bad)
expect("panel floor cannot be input-lowered (P0-5)", any("fixed floor" in x for x in f))
bad = cand_set(panel=True, slot_width=1400, slot_height=800)
bad["shots"][0]["candidates"][0].update(width=1280, height=200, crop_width=1280, crop_height=200)
f, w = cand.check(bad)
expect("panel crop below slot fails", any("slot" in x for x in f))
bad = cand_set(); bad["shots"][0]["candidates"][1]["licence"] = "GFDL 1.2"
f, w = cand.check(bad)
expect("backup GFDL fails", any("GFDL" in x for x in f))
bad = cand_set(asset_type="painting-only")
f, w = cand.check(bad)
expect("unknown asset_type fails", any("asset_type" in x for x in f))
bad = cand_set(medium="clip", duration_s=6)
bad["shots"][0]["candidates"][0].update(width=1920, height=300)
f, w = cand.check(bad)
expect("clip height/duration fails", bool(f))

with tempfile.TemporaryDirectory() as td:
    blob = b"fake-jpeg-bytes"
    open(os.path.join(td, "S06__a.jpg"), "wb").write(blob)
    open(os.path.join(td, "S06__a.jpg.lisensi.json"), "w").write("{}")
    sha = hashlib.sha256(blob).hexdigest()

    def entry(**over):
        e = {"id": "a1", "jenis": "still", "nama": "A",
             "sumber": "https://commons.wikimedia.org/wiki/File:A",
             "lisensi": "CC-BY-4.0",
             "lisensi_url": "https://creativecommons.org/licenses/by/4.0/",
             "atribusi": "Photo by X, CC BY 4.0", "dipakai_di": ["S06"],
             "status": "jelas", "tanggal_baca_lisensi": "2026-12-25",
             "catatan": f"file=S06__a.jpg sha256={sha}"}
        e.update(over)
        return e

    f, w = ledg.check([entry()], td)
    expect("ledger real-schema CC BY passes", not f and not w)
    f, w = ledg.check([entry(), {"id": "m1", "jenis": "musik", "status": "jelas"}], td)
    expect("combined manifest: audio entry skipped for 05 judge", not f)
    f, w = ledg.check([entry(lisensi="CC0 1.0 Universal",
                        lisensi_url="https://creativecommons.org/licenses/by-nc/4.0/")], td)
    expect("CC0 claim with by-nc URL fails (P0-2)", bool(f))
    f, w = ledg.check([entry(sumber="https://www.youtube.com/watch?v=x",
                        lisensi="PD")], td)
    expect("YouTube source fails", bool(f))
    f, w = ledg.check([entry(status="pending")], td)
    expect("status not exactly jelas fails (P0-3)", bool(f))
    f, w = ledg.check([entry(lisensi="Creative Commons Attribution 4.0 International")], td)
    expect("long CC BY form passes", not f)
    f, w = ledg.check([entry(lisensi="CC BY-SA 2.0",
                        lisensi_url="https://creativecommons.org/licenses/by-sa/2.0/")], td)
    expect("SA 2.0 fails closed", bool(f))
    f, w = ledg.check([entry(lisensi="CC-BY-SA-4.0",
                        lisensi_url="https://creativecommons.org/licenses/by-sa/4.0/")], td)
    expect("SA 4.0 warns pending", not f and bool(w))
    f, w = ledg.check([entry(panel=True, event_id="E1", dipakai_di=["S1", "S2"])], td)
    expect("panel image two shots fails (P0-4)", bool(f))
    f, w = ledg.check([entry(panel=True)], td)
    expect("panel without event_id fails", bool(f))
    f, w = ledg.check([entry(catatan=f"file=../escape.jpg sha256={sha}")], td)
    expect("file escape fails", bool(f))
    open(os.path.join(td, "orphan.jpg"), "wb").write(b"x")
    f, w = ledg.check([entry()], td)
    expect("orphan package file fails", any("orphan" in x for x in f))
    os.remove(os.path.join(td, "orphan.jpg"))
    # CLI exit codes
    manifest = os.path.join(os.path.dirname(td), "credits-manifest-fixture.json")
    json.dump({"skema": "credits-manifest/1", "aset": [entry()]}, open(manifest, "w"))
    r = subprocess.run([sys.executable, os.path.join(
        ROOT, "review-qc/scripts/footage_ledger_check.py"),
        manifest, "--assets-dir", td], capture_output=True, text=True)
    expect("CLI good manifest exit 0", r.returncode == 0)
    json.dump({"aset": [entry(status="belum-jelas")]}, open(manifest, "w"))
    r = subprocess.run([sys.executable, os.path.join(
        ROOT, "review-qc/scripts/footage_ledger_check.py"),
        manifest, "--assets-dir", td], capture_output=True, text=True)
    expect("CLI bad manifest exit 1", r.returncode == 1)

print(f"fixtures: {passed} PASS, {failed} FAIL")
sys.exit(1 if failed else 0)
