#!/usr/bin/env python3
"""Fixture proof: candidate_check + footage_ledger_check.

Every Sonnet P0 probe (2026-12-25) as a break-one-thing fixture,
plus P1/P2 probes and one combined credits-manifest/1 proved through
both the footage CLI and the 06-audio ledger CLI in one folder.
"""
import copy
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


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
            "search_spec": "person-photo · subject · 1258 · variant · still · claim",
            "searched_types": ["person-photo", "painting"],
            "candidates": [
                {"id": "c1", "page_url": "https://commons.wikimedia.org/wiki/File:A",
                 "licence": "CC BY 4.0", "width": 2400, "height": 1600, "status": "selected"},
                {"id": "c2", "page_url": "https://commons.wikimedia.org/wiki/File:B",
                 "licence": "CC0 1.0", "width": 2000, "height": 1200, "status": "backup"},
                {"id": "c3", "status": "rejected", "code": "LIS"}]}
    shot.update(over)
    return {"format": {"frame_width": 1920, "frame_height": 1080}, "shots": [shot]}


# --- candidate lane: P0-1 shot list, P0-5 panel slot, P0-6 frame floor
f, w = cand.check(cand_set(), ["S06"])
expect("candidate good set passes", not f)
f, w = cand.check(cand_set(), ["S06", "S07"])
expect("P0-1 deleted frozen shot fails", any("missing" in x for x in f))
f, w = cand.check(cand_set(), None)
expect("P0-1 no shot list fails (not optional)", bool(f))
f, w = cand.check(cand_set(), [])
expect("P0-1 empty shot list fails", bool(f))
for raw, name in (({"shot_ids": ["S06"]}, "shot_ids shape"),
                  ({"shots": [{"name": "S06"}]}, "shots entry without id"),
                  ("S06", "bare string"), ([], "empty list")):
    try:
        cand.parse_shot_list(raw)
        ok = False
    except ValueError:
        ok = True
    expect(f"P0-1b unrecognised shot-list shape fails: {name}", ok)
expect("shot-list {shots:[{id}]} shape parses",
       cand.parse_shot_list({"shots": [{"id": "S06"}]}) == ["S06"])
gap = {"shots": [{"id": "S09", "asset_type": "historical-map", "gap": True,
                  "search_spec": "historical-map · region · 1258 · still · claim",
                  "searched_types": ["historical-map"],
                  "ladder_rung": 4, "gap_reason": "no original map survives"}]}
f, w = cand.check(gap, ["S09"])
expect("honest gap passes", not f)
bad = copy.deepcopy(gap); bad["shots"][0]["ladder_rung"] = "banana"
f, w = cand.check(bad, ["S09"])
expect("P2 ladder_rung banana fails", bool(f))
bad = cand_set(); bad["shots"][0]["candidates"] = bad["shots"][0]["candidates"][:1]
f, w = cand.check(bad, ["S06"])
expect("thin supply without note fails", any("supply_note" in x for x in f))
bad = cand_set(panel=True, slot_width=1400, slot_height=800)
bad["shots"][0]["candidates"][0].update(width=1280, height=200,
                                       crop_width=1280, crop_height=200)
f, w = cand.check(bad, ["S06"])
expect("panel crop below slot fails", any("slot" in x for x in f))
bad = cand_set(panel=True)
bad["shots"][0]["candidates"][0].update(width=1280, height=200)
f, w = cand.check(bad, ["S06"])
expect("P0-5 panel 1280x200 without slot fails", any("slot" in x for x in f))
bad = cand_set(); bad["format"]["frame_width"] = 100
bad["shots"][0]["candidates"][0].update(width=706, height=500)
bad["shots"][0]["candidates"][1].update(width=706, height=500)
f, w = cand.check(bad, ["S06"])
expect("P0-6 frame floor cannot be input-lowered", any("floor" in x for x in f))
bad = cand_set(panel=True, slot_width=1400, slot_height=800)
bad["format"]["panel_min_width"] = 100
bad["shots"][0]["candidates"][0].update(width=706, height=500)
f, w = cand.check(bad, ["S06"])
expect("panel floor cannot be input-lowered", any("floor" in x for x in f))
# --- candidate lane: P1 backup licence, portrait, clip, asset types
for lic, name in (("GFDL 1.2", "GFDL"), ("CC BY-SA 2.0", "SA 2.0"),
                  ("All rights reserved", "all rights reserved"),
                  ("CC0", "CC0 without version")):
    bad = cand_set(); bad["shots"][0]["candidates"][1]["licence"] = lic
    f, w = cand.check(bad, ["S06"])
    expect(f"P1-3 backup licence fails: {name}", bool(f))
bad = cand_set(); bad["shots"][0]["candidates"][0].update(width=1200, height=1800)
bad["shots"][0]["candidates"][1].update(width=1200, height=1800)
f, w = cand.check(bad, ["S06"])
expect("P1-6 portrait 1200x1800 passes on height", not f)
bad = cand_set(medium="clip")
for c in bad["shots"][0]["candidates"][:2]:
    c.update(width=1920, height=1080, duration_s=9)
f, w = cand.check(bad, ["S06"])
expect("P1-7 clip shot without duration_s fails", bool(f))
bad = cand_set(medium="clip", duration_s=6)
for c in bad["shots"][0]["candidates"][:2]:
    c.update(width=1920, height=1080)
bad["shots"][0]["candidates"][0]["duration_s"] = 9
f, w = cand.check(bad, ["S06"])
expect("P1-7 backup clip duration unrecorded fails", bool(f))
bad = cand_set(medium="clip", duration_s=6)
for c in bad["shots"][0]["candidates"][:2]:
    c.update(width=1920, height=1080, duration_s=9)
f, w = cand.check(bad, ["S06"])
expect("clip with duration and floor passes", not f)
bad = cand_set(asset_type="painting-only")
f, w = cand.check(bad, ["S06"])
expect("unknown asset_type fails", any("asset_type" in x for x in f))
bad = cand_set(searched_types=["painting"])
f, w = cand.check(bad, ["S06"])
expect("P1-8 painting-only search for person-photo fails",
       any("incomplete" in x for x in f))
bad = cand_set(search_spec="subject · 1258 · still · claim")
f, w = cand.check(bad, ["S06"])
expect("P1-8 search spec without asset_type fails", bool(f))
gen = cand_set(asset_type="generative",
               search_spec="generative · subject · 1258 · still · claim",
               searched_types=["person-photo", "painting"])
gen["shots"][0]["candidates"][0].update(licence="own work", page_url="")
gen["shots"][0]["candidates"][1].update(licence="own work", page_url="")
f, w = cand.check(gen, ["S06"])
expect("P1-8 generative without original-route evidence fails", bool(f))
gen["shots"][0].update(
    original_search_evidence="Commons/LOC person-photo routes exhausted, LIS/RES",
    generative_brief="behind/far/silhouette, non-graphic")
gen["shots"][0]["candidates"][0]["ai_label"] = "AI generated"
gen["shots"][0]["candidates"][1]["ai_label"] = "AI generated"
f, w = cand.check(gen, ["S06"])
expect("generative with evidence + brief + label passes", not f)

ALLOW = sorted(ledg.ACCEPTED | ledg.WARN_PENDING)

with tempfile.TemporaryDirectory() as td:
    blob = b"fake-jpeg-bytes"
    blob2 = b"fake-jpeg-backup"
    open(os.path.join(td, "S06__a.jpg"), "wb").write(blob)
    sha = hashlib.sha256(blob).hexdigest()
    sha2 = hashlib.sha256(blob2).hexdigest()

    def entry(**over):
        e = {"id": "a1", "jenis": "still", "nama": "A",
             "sumber": "https://commons.wikimedia.org/wiki/File:A",
             "lisensi": "CC-BY-4.0",
             "lisensi_url": "https://creativecommons.org/licenses/by/4.0/",
             "atribusi": "Photo by X, CC BY 4.0", "dipakai_di": ["S06"],
             "status": "jelas", "tanggal_baca_lisensi": "2026-12-20",
             "catatan": f"file=S06__a.jpg sha256={sha}"}
        e.update(over)
        return e

    def sidecar_for(e):
        berkas, _ = ledg.parse_catatan(e)
        if not berkas or berkas.startswith(".."):
            return
        json.dump({"source": "fixture", "licence": e.get("lisensi"),
                   "origin_url": e.get("sumber"),
                   "licence_page": e.get("lisensi_url"),
                   "attribution": e.get("atribusi", "")},
                  open(os.path.join(td, berkas + ".lisensi.json"), "w", encoding="utf-8"))

    def run(entries, allow=ALLOW):
        for e in entries:
            if isinstance(e, dict) and (e.get("jenis") or "").lower() in ledg.VISUAL:
                sidecar_for(e)
        return ledg.check(entries, td, allow)

    f, w = run([entry()])
    expect("ledger real-schema CC BY passes", not f and not w)
    f, w = ledg.check([entry()], td, None)
    expect("P1-4 no allowlist fails (not optional)", bool(f))
    f, w = ledg.check([entry()], td, set())
    expect("P1-4 empty allowlist fails", bool(f))
    # P0-2 licence evidence: PD / NASA / own work
    f, w = run([entry(lisensi="PD", lisensi_url="https://x.example/")])
    expect("P0-2 PD with random lisensi_url fails", bool(f))
    f, w = run([entry(lisensi="PD",
                      lisensi_url="https://commons.wikimedia.org/wiki/File:A")])
    expect("PD with source-domain rights page passes", not f)
    f, w = run([entry(lisensi="NASA-Media", lisensi_url="https://x.example/")])
    expect("P0-2 NASA-Media with random lisensi_url fails", bool(f))
    f, w = run([entry(lisensi="NASA-Media",
                      sumber="https://images.nasa.gov/details/x",
                      lisensi_url="https://www.nasa.gov/image-article/x/")])
    expect("NASA-Media with NASA source+page passes", not f)
    f, w = run([entry(lisensi="PD-US-Gov", lisensi_url="https://x.example/")])
    expect("P0-2 PD-US-Gov with random lisensi_url fails", bool(f))
    f, w = run([entry(lisensi="own work",
                      sumber="https://www.youtube.com/watch?v=x",
                      lisensi_url="", tanggal_baca_lisensi="")])
    expect("P0-3 own work from YouTube without evidence fails", bool(f))
    f, w = run([entry(lisensi="own work", sumber="sendiri", lisensi_url="",
                      sumber_kelas="sendiri",
                      atribusi="Photo by Skipper")])
    expect("own work declared sendiri with creator+date passes", not f)
    f, w = run([entry(lisensi="own work", sumber="sendiri", lisensi_url="",
                      sumber_kelas="ai")])
    expect("P0-3 own work AI without label/tool/date fails", bool(f))
    f, w = run([entry(lisensi="buatan-sendiri", sumber="sendiri",
                      lisensi_url="", sumber_kelas="ai",
                      ai={"ai_generated": True, "tool": "fixture",
                          "tanggal": "2026-12-20", "prompt_ref": "p1",
                          "label_layar": "AI generated"})])
    expect("AI own work with label+tool+date+prompt passes", not f)
    # P0-4 unknown jenis hiding a visual asset
    for jenis in ("aset lain", "image", "video", ""):
        f, w = run([entry(jenis=jenis)])
        expect(f"P0-4 GFDL-class entry under jenis {jenis!r} fails", bool(f))
    f, w = run([{"id": "m1", "jenis": "musik", "status": "jelas"}])
    expect("manifest without visual entries fails", bool(f))
    # licence forms and evidence matching
    f, w = run([entry(lisensi="CC0 1.0 Universal",
                      lisensi_url="https://creativecommons.org/licenses/by-nc/4.0/")])
    expect("CC0 claim with by-nc URL fails", bool(f))
    f, w = run([entry(lisensi="CC0",
                      lisensi_url="https://creativecommons.org/publicdomain/zero/1.0/")])
    expect("P2 CC0 without version fails", bool(f))
    f, w = run([entry(lisensi_url="https://www.creativecommons.org/licenses/by/4.0/")])
    expect("P2 www.creativecommons.org passes", not f)
    f, w = run([entry(sumber="https://www.youtube.com/watch?v=x", lisensi="PD",
                      lisensi_url="https://commons.wikimedia.org/wiki/File:A")])
    expect("YouTube source fails", bool(f))
    f, w = run([entry(status="pending")])
    expect("status not exactly jelas fails", bool(f))
    f, w = run([entry(lisensi="Creative Commons Attribution 4.0 International")])
    expect("long CC BY form passes", not f)
    f, w = run([entry(lisensi="CC BY-SA 2.0",
                      lisensi_url="https://creativecommons.org/licenses/by-sa/2.0/")])
    expect("SA 2.0 fails closed", bool(f))
    f, w = run([entry(lisensi="CC-BY-SA-4.0",
                      lisensi_url="https://creativecommons.org/licenses/by-sa/4.0/")])
    expect("SA 4.0 warns [TEST pending Skipper]", not f and bool(w))
    f, w = run([entry(tanggal_baca_lisensi="2999-01-01")])
    expect("P2 future licence-read date fails", bool(f))
    # panel + backup panel (P1-1)
    f, w = run([entry(panel=True, event_id="E1", dipakai_di=["S1", "S2"])])
    expect("panel image two shots fails", bool(f))
    f, w = run([entry(panel=True)])
    expect("panel without event_id fails", bool(f))
    open(os.path.join(td, "S06__b.jpg"), "wb").write(blob2)
    backup = entry(id="a2", panel=True, event_id="E1", peran="cadangan",
                   dipakai_di=[], catatan=f"file=S06__b.jpg sha256={sha2}")
    f, w = run([entry(panel=True, event_id="E1"), backup])
    expect("P1-1 panel backup packaged honestly passes", not f)
    used_backup = dict(backup, dipakai_di=["S07"])
    f, w = run([entry(panel=True, event_id="E1"), used_backup])
    expect("P1-1 backup with dipakai_di fails", bool(f))
    f, w = run([backup])
    expect("P1-1 panel backup without selected fails", bool(f))
    os.remove(os.path.join(td, "S06__b.jpg"))
    os.remove(os.path.join(td, "S06__b.jpg.lisensi.json"))
    f, w = run([entry(dipakai_di=["S1", "S2"])])
    expect("reuse warns [TEST pending Skipper vs 06]", not f and bool(w))
    # files, sidecar (P1-5), orphans, symlink (P2)
    f, w = run([entry(catatan=f"file=../escape.jpg sha256={sha}")])
    expect("file escape fails", bool(f))
    sidecar_for(entry())
    os.remove(os.path.join(td, "S06__a.jpg.lisensi.json"))
    f, w = ledg.check([entry()], td, ALLOW)
    expect("P1-5 missing sidecar fails (LOCKED)", bool(f))
    open(os.path.join(td, "S06__a.jpg.lisensi.json"), "w", encoding="utf-8").write("{}")
    f, w = ledg.check([entry()], td, ALLOW)
    expect("P1-5 empty sidecar fails", bool(f))
    open(os.path.join(td, "orphan.jpg"), "wb").write(b"x")
    f, w = run([entry()])
    expect("orphan visual file fails", any("orphan" in x for x in f))
    os.remove(os.path.join(td, "orphan.jpg"))
    outside = os.path.join(os.path.dirname(td), "outside-fixture.jpg")
    open(outside, "wb").write(blob)
    try:  # Windows tanpa hak istimewa menolak membuat symlink
        os.symlink(outside, os.path.join(td, "link.jpg"))
    except OSError:
        print("LEWAT P2 symlink: mesin tidak mengizinkan symlink")
        os.remove(outside)
    else:
        f, w = run([entry(catatan=f"file=link.jpg sha256={sha}")])
        expect("P2 symlink escape fails", bool(f))
        os.remove(os.path.join(td, "link.jpg")); os.remove(outside)
        os.remove(os.path.join(td, "link.jpg.lisensi.json"))
    # CLI: required inputs and bad shapes exit non-zero, never skip
    work = os.path.join(os.path.dirname(td), "footage-fixture-work")
    os.makedirs(work, exist_ok=True)
    manifest = os.path.join(work, "credits-manifest.json")
    allow_file = os.path.join(work, "allowlist.json")
    json.dump(["CC-BY-4.0", "CC0-1.0"], open(allow_file, "w", encoding="utf-8"))
    sidecar_for(entry())
    json.dump({"skema": "credits-manifest/1", "aset": [entry()]},
              open(manifest, "w", encoding="utf-8"))
    ledg_cli = os.path.join(ROOT, "review-qc/scripts/footage_ledger_check.py")
    r = subprocess.run([sys.executable, "-X", "utf8", ledg_cli, manifest,
                        "--assets-dir", td, "--allowlist", allow_file],
                       capture_output=True, text=True, encoding="utf-8")
    expect("CLI good manifest + allowlist exit 0", r.returncode == 0)
    r = subprocess.run([sys.executable, "-X", "utf8", ledg_cli, manifest,
                        "--assets-dir", td], capture_output=True, text=True, encoding="utf-8")
    expect("CLI without --allowlist exit non-zero", r.returncode != 0)
    json.dump({"licences": ["CC-BY-4.0"]}, open(allow_file, "w", encoding="utf-8"))
    r = subprocess.run([sys.executable, "-X", "utf8", ledg_cli, manifest,
                        "--assets-dir", td, "--allowlist", allow_file],
                       capture_output=True, text=True, encoding="utf-8")
    expect("CLI allowlist wrong shape exit 1", r.returncode == 1)
    json.dump(["CC-BY-4.0", "CC0-1.0"], open(allow_file, "w", encoding="utf-8"))
    json.dump({"aset": [entry(status="belum-jelas")]}, open(manifest, "w", encoding="utf-8"))
    r = subprocess.run([sys.executable, "-X", "utf8", ledg_cli, manifest,
                        "--assets-dir", td, "--allowlist", allow_file],
                       capture_output=True, text=True, encoding="utf-8")
    expect("CLI bad manifest exit 1", r.returncode == 1)
    cand_file = os.path.join(work, "candidates.json")
    shot_file = os.path.join(work, "shot-list.json")
    json.dump(cand_set(), open(cand_file, "w", encoding="utf-8"))
    cand_cli = os.path.join(ROOT, "creator/scripts/candidate_check.py")
    r = subprocess.run([sys.executable, "-X", "utf8", cand_cli, cand_file],
                       capture_output=True, text=True, encoding="utf-8")
    expect("CLI without --shot-list exit non-zero", r.returncode != 0)
    json.dump({"shot_ids": ["S06"]}, open(shot_file, "w", encoding="utf-8"))
    r = subprocess.run([sys.executable, "-X", "utf8", cand_cli, cand_file,
                        "--shot-list", shot_file],
                       capture_output=True, text=True, encoding="utf-8")
    expect("CLI shot-list unknown shape exit 1", r.returncode == 1)
    json.dump(["S06"], open(shot_file, "w", encoding="utf-8"))
    r = subprocess.run([sys.executable, "-X", "utf8", cand_cli, cand_file,
                        "--shot-list", shot_file],
                       capture_output=True, text=True, encoding="utf-8")
    expect("CLI good candidate set exit 0", r.returncode == 0)
    # P1-2 combined manifest: one folder, footage CLI + 06 CLI both pass
    audio_blob = b"fake-mp3-bytes"
    open(os.path.join(td, "bgm01.mp3"), "wb").write(audio_blob)
    audio_sha = hashlib.sha256(audio_blob).hexdigest()
    combined = {"skema": "credits-manifest/1", "aset": [
        entry(),
        {"id": "bgm01", "jenis": "musik", "nama": "Fixture Bed",
         "sumber": "https://incompetech.com/music/royalty-free/",
         "lisensi": "CC-BY-4.0",
         "lisensi_url": "https://creativecommons.org/licenses/by/4.0/",
         "atribusi": "Fixture Bed by Fixture Composer, CC BY 4.0",
         "dipakai_di": ["S06"], "status": "jelas",
         "tanggal_baca_lisensi": "2026-12-20",
         "catatan": f"file=bgm01.mp3 sha256={audio_sha}"}]}
    json.dump(combined, open(manifest, "w", encoding="utf-8"))
    sidecar_for(entry())
    r1 = subprocess.run([sys.executable, "-X", "utf8", ledg_cli, manifest,
                         "--assets-dir", td, "--allowlist", allow_file],
                        capture_output=True, text=True, encoding="utf-8")
    audio_cli = os.path.normpath(os.path.join(
        ROOT, "..", "..", "06-audio", "bgm-sfx-creator",
        "review-qc", "scripts", "ledger_check.py"))
    expect("06 ledger CLI present for combined proof",
           os.path.isfile(audio_cli))
    r2 = subprocess.run([sys.executable, "-X", "utf8", audio_cli, "--manifest", manifest,
                         "--assets-dir", td],
                        capture_output=True, text=True, encoding="utf-8")
    expect("P1-2 combined manifest passes footage CLI (audio not orphan)",
           r1.returncode == 0)
    expect("P1-2 combined manifest passes 06 CLI (visual not orphan)",
           r2.returncode == 0)
    if r1.returncode or r2.returncode:
        print(r1.stdout, r1.stderr, r2.stdout, r2.stderr)

print(f"fixtures: {passed} PASS, {failed} FAIL")
sys.exit(1 if failed else 0)
