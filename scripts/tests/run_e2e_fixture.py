#!/usr/bin/env python3
"""End-to-end fixture 01 -> 08, as far as possible without render.

Real shapes only: 01 stage-format script (templates.md section 5),
02 vo_manifest.py writing the VO manifest from real WAV files, the
the real 03 result/MANIFEST.json inventories (plain list), a 04
shot plan citing real locked inventory entries by name, the
04->05 adapter feeding every 05 checker, 06 credits ledger, the
combined per-unit manifest + assembly extras feeding the 07
assembly manifest checker, and an 08 continuity frame pack built
from the combined units (fixture PNG frames, declared as such --
not a render). 08 video-qa needs a rendered file: asserted
NOT MEASURED here, never faked.

JN/hening/quote boundary behaviour is deliberately not exercised:
that contract is another lane's P0 and remains pending there.
Probes break exactly one thing per stage and must FAIL/HELD.
Exit 0 all pass, 1 mismatch.
"""
import copy
import hashlib
import json
import math
import pathlib
import struct
import subprocess
import sys
import tempfile
import wave
import zlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
SKILL = ROOT / "skill"
FAILURES = []

SCRIPT = """# Script: The World When Baghdad Fell (1251-1264)
STATUS: LOCKED BY SKIPPER 2026-12-25
## PROLOG
- **P01** [TAHUN: 1251-1264] — This is the story of the years 1251 to 1264.
## BABAK I — 1251-1258 · Opening
### Blok 1 — Baghdad · visit I (1251-1258)
- **B1-01** [TAHUN: 1258] — In Baghdad, the caliph waited behind his walls.
- **B1-02** [TAHUN: 1258] — Kitbuqa crossed the river toward the city.
## Lampiran A
"""
REL_REF = ("rel-background/20261225-baghdad-rel-timeline-"
           "rel-background-background-baghdad.png")
WORLD_REF = ("base-map/20261227-baghdad-environment-"
             "base-map-palet-v4-world.png")
WAR_REF = ("war-map/20261225-baghdad-environment-"
           "war-map-base-350-baghdad.webp")
MANIFESTS = sorted(SKILL.glob("03-raw-asset/*/result/MANIFEST.json"))


def run(*args):
    r = subprocess.run([sys.executable, "-I", *[str(x) for x in args]],
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def cek(name, cond, detail=""):
    print(f"[{'PASS' if cond else 'FAIL'}] {name}"
          + (f" -- {detail}" if detail and not cond else ""))
    if not cond:
        FAILURES.append(name)


def write_wav(path, dur, freq=220):
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(8000)
        w.writeframes(b"".join(
            int(6000 * math.sin(2 * math.pi * freq * i / 8000))
            .to_bytes(2, "little", signed=True)
            for i in range(int(8000 * dur))))


def png(width, height, rgb):
    def chunk(kind, data):
        c = struct.pack(">I", len(data)) + kind + data
        return c + struct.pack(">I", zlib.crc32(kind + data)
                               & 0xFFFFFFFF)
    raw = b"".join(b"\x00" + bytes(rgb) * width
                   for _ in range(height))
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height,
                                         8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw))
            + chunk(b"IEND", b""))


def shot_plan(script_sha):
    return {
        "blok": "B1", "naskah_sha256": script_sha,
        "vo_manifest": "vo-manifest.json",
        "aset_manifest": "03 result/MANIFEST.json (plain list)",
        "baris_wajib": ["P01", "B1-01", "B1-02"],
        "jn_hening": [],
        "rel_checklist": {"background": "pass", "rel": "pass",
                          "script": "pass", "still": "pass",
                          "map": "pass"},
        "legend": ["Kitbuqa"],
        "beats": [
            {"kode": "P01-R", "baris": ["P01"],
             "vo": "This is the story of the years 1251 to 1264.",
             "peran": "rel", "peta_jenis": "peta",
             "aset_ref": REL_REF, "teks_layar": [], "efek": [],
             "fallback": 0, "durasi_detik": 3},
            {"kode": "B1-01", "baris": ["B1-01"],
             "vo": "In Baghdad, the caliph waited behind his walls.",
             "peran": "peta", "aset_ref": WORLD_REF,
             "durasi_detik": 4, "frame_km": 2000,
             "kanvas": {"id": "world", "frame_km": 2000},
             "zoom": {"jenis": "kontinu", "dari": 1, "ke": 3,
                      "gerak": "zoom-in", "kata_pemicu": "Baghdad"},
             "pusat": "Baghdad", "alasan_zoom": "place word landing",
             "efek": [{"jenis": "wash-reveal",
                       "kata_pemicu": "Baghdad", "durasi_detik": 1.6,
                       "data": {"mask": "baghdad", "dose": 1}}],
             "teks_layar": ["Baghdad, 1258"], "fallback": 0,
             "rects": [{"id": "label-baghdad", "kind": "label",
                        "x": 200, "y": 200, "w": 300, "h": 40},
                       {"id": "legend", "kind": "legend",
                        "x": 1500, "y": 800, "w": 272, "h": 160}]},
            {"kode": "B1-02", "baris": ["B1-02"],
             "vo": "Kitbuqa crossed the river toward the city.",
             "peran": "peta", "aset_ref": WAR_REF,
             "durasi_detik": 4, "frame_km": 350,
             "zoom": {"jenis": "war", "dari": 1, "ke": 1,
                      "gerak": "tahan", "kata_pemicu": "Kitbuqa"},
             "pusat": "Tigris", "alasan_zoom": "war category",
             "efek": [], "teks_layar": [], "fallback": 0,
             "legend": ["Kitbuqa"], "siege": False,
             "encircled": False, "contact_shot": False,
             "contact_visible": False, "route": True,
             "route_source": "schematic river crossing",
             "schematic": True,
             "pasukan": [{"pihak": "Kitbuqa", "gerak": True,
                          "kontak": False, "garrison": False,
                          "vassal": False, "vo_named": True,
                          "labelled": True, "exits_castle": False,
                          "script_exit": False}]}]}


def main():
    with tempfile.TemporaryDirectory() as t:
        td = pathlib.Path(t)
        script = td / "script.md"
        script.write_text(SCRIPT, encoding="utf-8")
        sha = hashlib.sha256(SCRIPT.encode()).hexdigest()

        # 01 script check (stage format)
        rc, out = run(SKILL / "01-script/script-forge/creator/scripts"
                      "/script_stage.py", "check", script)
        cek("01 script_stage check", rc == 0, out)

        # 02 VO manifest from real WAVs
        for lid, dur in (("P01", 3.0), ("B1-01", 4.0), ("B1-02", 4.0)):
            write_wav(td / f"vo/{lid}.wav", dur)
        rc, out = run(SKILL / "02-voice-over/vo-production/creator"
                      "/scripts/vo_manifest.py",
                      "--naskah", script, "--vo-dir", td / "vo",
                      "--bahasa", "en", "--speed", "92",
                      "--batch-id", "e2e-fixture",
                      "--keluar", td / "vo-manifest.json")
        cek("02 vo_manifest writes unit[]", rc == 0, out)
        vo = json.loads((td / "vo-manifest.json").read_text())
        cek("02 unit ids/texts match script",
            [u["id_baris"] for u in vo["unit"]]
            == ["P01", "B1-01", "B1-02"], json.dumps(vo)[:300])

        # 03 real inventories (17 at 2026-12-28; count follows
        # the folders, a new raw-asset category updates this)
        cek("03 real manifests present", len(MANIFESTS) == 17,
            str(MANIFESTS))
        for man in MANIFESTS:
            checker = next(man.parents[1].glob(
                "review-qc/scripts/*_check.py"))
            rc, out = run(checker, man, "--assets-dir", man.parent,
                          "--inventory")
            cek(f"03 inventory {man.parents[1].name}",
                rc == 0 and "PASS" in out, out)

        # 04 shot plan against real manifests (render stage)
        plan = shot_plan(sha)
        (td / "plan.json").write_text(json.dumps(plan))
        asset_args = [x for m in MANIFESTS
                      for x in ("--asset-manifest", m)]
        rc, out = run(SKILL / "04-shot-plan/story-and-shots/review-qc"
                      "/scripts/shotplan_check.py",
                      "--manifest", td / "plan.json",
                      "--stage", "render", "--script", script,
                      "--vo-manifest", td / "vo-manifest.json",
                      *asset_args)
        cek("04 shotplan render PASS on real locked refs",
            rc == 0 and "PASS" in out, out)

        # probe: cite an UNSELECTED real still -> HELD sheet
        stills = json.loads((SKILL / "03-raw-asset/still/result"
                             "/MANIFEST.json").read_text())
        uns = next(x["name"] for x in stills
                   if "UNSELECTED" in x["status"])
        bad = copy.deepcopy(plan)
        bad["beats"][1]["aset_ref"] = uns
        (td / "plan-bad.json").write_text(json.dumps(bad))
        rc, out = run(SKILL / "04-shot-plan/story-and-shots/review-qc"
                      "/scripts/shotplan_check.py",
                      "--manifest", td / "plan-bad.json",
                      "--stage", "sheet", "--script", script,
                      "--vo-manifest", td / "vo-manifest.json",
                      *asset_args)
        cek("04 probe UNSELECTED ref HELD pending Skipper",
            rc == 2 and "UNSELECTED" in out, out)

        # 06 credits ledger (real credits-manifest/1 shape)
        for rel in ("audio/bed.wav", "audio/room.wav",
                    "audio/sfx.wav"):
            write_wav(td / rel, 1.0, freq=110)
        def asha(rel):
            return hashlib.sha256((td / rel).read_bytes()).hexdigest()
        attribution = ("Fixture Bed\nKevin MacLeod (incompetech.com)\n"
                       "Licensed under Creative Commons: "
                       "By Attribution 4.0")
        credits = {"skema": "credits-manifest/1", "aset": [
            {"id": "bgm01", "jenis": "musik", "nama": "Fixture Bed",
             "sumber": "https://incompetech.com/",
             "lisensi": "CC BY 4.0",
             "lisensi_url": "https://creativecommons.org/licenses/by/4.0/",
             "atribusi": attribution, "dipakai_di": "act-1",
             "status": "jelas",
             "catatan": f"file=bed.wav sha256={asha('audio/bed.wav')}"},
            {"id": "room01", "jenis": "ambience",
             "nama": "Fixture Room", "sumber": "mixkit",
             "lisensi": "Mixkit Sound Effects Free License",
             "lisensi_url": "https://mixkit.co/free-sound-effects/",
             "atribusi": "", "dipakai_di": "all", "status": "jelas",
             "catatan": f"file=room.wav sha256={asha('audio/room.wav')}"},
            {"id": "sfx01", "jenis": "sfx", "nama": "Fixture Whoosh",
             "sumber": "mixkit",
             "lisensi": "Mixkit Sound Effects Free License",
             "lisensi_url": "https://mixkit.co/free-sound-effects/",
             "atribusi": "", "dipakai_di": "B1-01",
             "status": "jelas",
             "catatan": f"file=sfx.wav sha256={asha('audio/sfx.wav')}"}]}
        (td / "credits.json").write_text(json.dumps(credits))
        (td / "cues.json").write_text(json.dumps([
            {"id": "C01", "anchor": "B1-01",
             "trigger": "wash reveal starts", "kind": "SFX",
             "description": "soft whoosh", "asset_id": "sfx01",
             "marker_word": "Baghdad"}]))
        (td / "sfx_cues.json").write_text(json.dumps(
            {"fps": 30, "cues": [{"id": "C01", "frame": 135}]}))
        (td / "description.txt").write_text(
            "Fixture.\n\n" + attribution + "\n")
        (td / "credit-card.txt").write_text(
            "Music\n" + attribution + "\n")
        rc, out = run(SKILL / "06-audio/bgm-sfx-creator/review-qc"
                      "/scripts/ledger_check.py",
                      "--manifest", td / "credits.json",
                      "--assets-dir", td / "audio",
                      "--description", td / "description.txt",
                      "--credit-card", td / "credit-card.txt")
        cek("06 ledger_check PASS", rc == 0, out)

        # 05 adapter + every 05 checker; assembly extras for 07
        (td / "format.json").write_text(json.dumps({"subtitles": {
            "font": "Alegreya", "font_size": 24,
            "text_color": "#262626", "plaque_color": "#E8DCC0",
            "outline_px": 6, "margin_lr_px": 40, "margin_v_px": 51,
            "alignment": 2}}))
        (td / "fonts").mkdir()
        (td / "fonts/x.ttf").write_bytes(b"fixture-font")
        for rel in ("rel/bg.png", "rel/rail.png", "rel/still.png",
                    "rel/map.png"):
            p = td / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(b"fixture-" + rel.encode())
        pause = {u["id_baris"]: u["jeda_sesudah_rancang"]
                 for u in vo["unit"]}
        blok_onset = 3.0 + pause["P01"]
        extras = {
            "episode": "e2e-fixture", "script_sha256": sha,
            "vo_manifest": "vo-manifest.json",
            "format_file": "format.json", "font_dir": "fonts",
            "subtitle_names": ["Kitbuqa"],
            "output": {"width": 1920, "height": 1080, "fps": 30,
                       "kind": "ANIMATIC"},
            "vo_root": "vo/",
            "acts": [{"id": "act-1", "title": "Opening",
                      "chapter_title": "Opening (1251-1258)",
                      "blocks": [
                          {"id": "PROLOG", "heading": "PROLOG",
                           "onset_s": 0.0, "lines_onset_s": 0.0,
                           "line_ids": ["P01"]},
                          {"id": "B01",
                           "heading": "Blok 1 — Baghdad · visit I "
                                      "(1251-1258)",
                           "onset_s": blok_onset,
                           "lines_onset_s": blok_onset + 1.0,
                           "rel_in": {
                               "background": "rel/bg.png",
                               "rel": "rel/rail.png",
                               "script": "Opening description",
                               "still": "rel/still.png",
                               "map": "rel/map.png",
                               "peta_jenis": "world",
                               "fase": [{"nama": "rail-move",
                                         "mulai_s": blok_onset,
                                         "selesai_s": blok_onset + 1.0,
                                         "jenis": "gerak"}]},
                           "line_ids": ["B1-01", "B1-02"]}]}],
            "audio": {"vo_ref_lufs": -23.0, "bed": "audio/bed.wav",
                      "room_tone": "audio/room.wav",
                      "sfx_cues": "sfx_cues.json",
                      "cues": "cues.json", "assets_dir": "audio",
                      "credits_manifest": "credits.json",
                      "description": "description.txt",
                      "credit_card": "credit-card.txt"},
            "subtitles": {"ass": "subs.ass", "srt": "subs.srt",
                          "burn_in": True}}
        (td / "extras.json").write_text(json.dumps(extras))
        rc, out = run(SKILL / "05-video-creator/motion/creator/scripts"
                      "/adapter_04_05.py",
                      "--shot-plan", td / "plan.json",
                      "--vo-manifest", td / "vo-manifest.json",
                      *asset_args,
                      "--assembly-extras", td / "extras.json",
                      "--out-dir", td)
        cek("05 adapter PASS (declared inputs mapped)", rc == 0, out)
        for name, checker, flag in (
                ("states", "effects/review-qc/scripts/state_check.py",
                 "--states"),
                ("effects", "motion/review-qc/scripts/effect_check.py",
                 "--effects"),
                ("shots", "motion/review-qc/scripts/constraint_check.py",
                 "--shots"),
                ("sync", "sync/review-qc/scripts/sync_check.py",
                 "--sync"),
                ("rects", "scene/review-qc/scripts/layout_check.py",
                 "--rects")):
            rc, out = run(SKILL / "05-video-creator" / checker,
                          flag, td / f"{name}.json")
            cek(f"05 {name} checker PASS", rc == 0, out)
        combined = json.loads((td / "combined-manifest.json")
                              .read_text())
        cek("combined per-unit manifest for 07",
            combined["schema"] == "combined-per-unit/1"
            and all(u["images"] and u["fallback_tier"] == 0
                    for u in combined["units"])
            and all(im["status_class"] == "locked"
                    for u in combined["units"]
                    for im in u["images"]),
            json.dumps(combined)[:400])

        # 07 assembly manifest checker (ANIMATIC, pre-render)
        rc, out = run(SKILL / "07-assembly/assembly-and-delivery"
                      "/review-qc/scripts/manifest_check.py",
                      "--manifest", td / "assembly-manifest.json",
                      "--script", script,
                      "--vo-manifest", td / "vo-manifest.json",
                      "--description", td / "description.txt",
                      "--credit-card", td / "credit-card.txt")
        cek("07 manifest_check PASS on adapter assembly manifest",
            rc == 0, out)
        # probe: fallback_tier broken one place
        asm = json.loads((td / "assembly-manifest.json").read_text())
        asm["acts"][0]["blocks"][1]["lines"][0]["images"][0][
            "fallback_tier"] = 1
        (td / "assembly-bad.json").write_text(json.dumps(asm))
        rc, out = run(SKILL / "07-assembly/assembly-and-delivery"
                      "/review-qc/scripts/manifest_check.py",
                      "--manifest", td / "assembly-bad.json",
                      "--script", script,
                      "--vo-manifest", td / "vo-manifest.json")
        cek("07 probe fallback_tier=1 FAILs", rc == 1, out)

        # 08 continuity pack from combined units (fixture frames)
        units, panels = [], []
        colours = [(200, 180, 140), (90, 120, 180), (180, 90, 90)]
        for i, unit in enumerate(combined["units"]):
            code = unit["baris"][0]
            rel = f"frames/{code}.png"
            p = td / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            data = png(1280, 720, colours[i])
            p.write_bytes(data)
            units.append({
                "id": code, "teks_kanon": unit["teks_kanon"],
                "claim": "fixture frame for continuity shape",
                "fact_refs": ["KF-e2e"], "fingerprint": f"fp-{code}",
                "important_names": [], "labels": [],
                "images": [{"file": rel,
                            "sha256": hashlib.sha256(data).hexdigest(),
                            "kind": unit["images"][0]["kind"],
                            "display": "fullscreen", "owner": "05",
                            "fallback_tier": 0,
                            "potong_kata": None}]})
            panels.append({"unit_id": code, "label": code})
        sheet = png(1920, 540, (240, 230, 200))
        (td / "frames/sheet.png").write_bytes(sheet)
        pack = {"schema": "frame-manifest/1", "episode": "e2e",
                "script_sha256": sha, "units": units,
                "sheets": [{"file": "frames/sheet.png",
                            "sha256": hashlib.sha256(sheet).hexdigest(),
                            "complete": True, "columns": 4,
                            "panel_width_px": 480, "panels": 3,
                            "filled": 3,
                            "panels_detail": panels}]}
        (td / "frame-manifest.json").write_text(json.dumps(pack))
        rc, out = run(SKILL / "08-qc/continuity-review/review-qc"
                      "/scripts/manifest_audit.py",
                      "--manifest", td / "frame-manifest.json",
                      "--script", script)
        cek("08 continuity audit PASS (fixture frames, MANUAL sheet "
            "WARN expected)", rc == 0, out)
        # probe: one frame hash broken
        pack["units"][1]["images"][0]["sha256"] = "0" * 64
        (td / "frame-bad.json").write_text(json.dumps(pack))
        rc, out = run(SKILL / "08-qc/continuity-review/review-qc"
                      "/scripts/manifest_audit.py",
                      "--manifest", td / "frame-bad.json",
                      "--script", script)
        cek("08 probe broken frame sha FAILs", rc == 1, out)

        # 08 video-qa without a render: NOT MEASURED, never PASS
        rc, out = run(SKILL / "08-qc/video-qa/review-qc/scripts"
                      "/video_qc.py", "--help")
        cek("08 video-qa present; rendered-file QC NOT MEASURED "
            "in this fixture (no render)", rc == 0, out)

    print("FAILURES", len(FAILURES))
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
