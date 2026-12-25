#!/usr/bin/env python3
"""Fixtures: good path must PASS, every bad path must be caught.

The good tree uses the REAL cross-stage contracts: 01 stage-format
script (## BABAK / ### Blok headings, [NAPAS — hening], [QUOTE],
aksen= tagged words) parsed by 02 parse_naskah, 02 vo-manifest
unit[] (berkas/sha256/teks_kanon/durasi_dtk/kata_ts per word with
ts_sumber), 05 credits ledger aset[] and 06 asset catalog assets[]
(both judged by 05 ledger_check.py), 05 cues.json asset_id link.
Probes break exactly one thing from a FINAL manifest that passes:
fake quote fase hiding subtitles, kata_ts estimated/missing on a
tagged line, catalog GPL / All rights reserved / CC BY without
attribution / status verified* variants, SFX and beds outside the
ledger, missing bed/room_tone, merged blocks skipping Rel, swapped
line onsets, directed pause mapped to ~0, silence fase over VO,
quote text mismatch, swapped VO WAV, missing fallback_tier,
duplicate image content, attribution placement missing/wrong,
NaN onset, peta_jenis still opening = WARN [TEST pending].

Media is generated with the external ffmpeg binary when present
(no download/install). If ffmpeg/ffprobe are absent or generation
fails, media cases are NOT MEASURED and the run exits 3 INCOMPLETE
— never a silent PASS. Exit 0 all pass, 1 mismatch, 3 incomplete.
"""
import hashlib, json, math, pathlib, re, shutil, subprocess, sys
import tempfile, wave
ROOT = pathlib.Path(__file__).resolve().parent.parent
FAILURES = []
COUNT = [0]


def run(script, *args):
    r = subprocess.run([sys.executable, "-I", str(ROOT / script), *args],
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def check(name, cond, detail=""):
    COUNT[0] += 1
    print(("PASS" if cond else "FAIL"), name, detail if not cond else "")
    if not cond:
        FAILURES.append(name)


SCRIPT = """# Script: Fixture — locked
STATUS: LOCKED BY SKIPPER 2026-12-25
## BABAK I — 1251–1258 · Opening
### Blok 1 — Baghdad · visit I (1251–1258)
- **JN1** [TAHUN: 1251] — The world in 1251 was already coming apart.
- **B01-01** — Baghdad was the centre of learning — and of wealth.
- **B01-02** [aksen=barons] — In the west, Badr al-Din Lu'lu' taxed his own barons, because the crusade had emptied his treasury.
- **[NAPAS — hening 3 s]**
## BABAK II — 1258–1264 · Closing
### Blok 2 — Egypt · visit I (1260)
- **B02-01** — A verified quote is held on screen here.
- **[QUOTE 7 s — Fixture Source: "A verified quote"]**
## Lampiran A
- **B9-99** — Appendix line that must never be read as VO.
"""

ATTRIBUTION = ("Fixture Bed\nKevin MacLeod (incompetech.com)\n"
               "Licensed under Creative Commons: By Attribution 4.0\n"
               "https://creativecommons.org/licenses/by/4.0/")


def kata_ts_fixture():
    words = ("In the west, Badr al-Din Lu'lu' taxed his own barons, "
             "because the crusade had emptied his treasury.").split()
    total = sum(len(w) + 1 for w in words)
    out, acc = [], 0
    for i, w in enumerate(words):
        out.append({"kata": w, "i": i,
                    "mulai_s": round(6.0 * acc / total, 3),
                    "selesai_s": round(6.0 * (acc + len(w)) / total, 3),
                    "ts_sumber": "listened"})
        acc += len(w) + 1
    return out


def img(name):
    return {"file": name, "kind": "map", "display": "fullscreen",
            "owner": "05", "potong_kata": None, "fallback_tier": 0}


def manifest(script_sha):
    return {
        "schema": "assembly-manifest/1", "episode": "fixture",
        "script_sha256": script_sha,
        "format_file": "format.json", "font_dir": "fonts",
        "vo_manifest": "vo-manifest.json",
        "subtitle_names": ["Badr al-Din Lu'lu'"],
        "output": {"width": 1920, "height": 1080, "fps": 30,
                   "kind": "ANIMATIC"},
        "acts": [
            {"id": "act-1", "title": "Act One",
             "chapter_title": "The Fixture Opens (1251)",
             "blocks": [
                 {"id": "B01",
                  "heading": "Blok 1 — Baghdad · visit I (1251–1258)",
                  "onset_s": 0.0,
                  "rel_in": {
                      "background": "rel/bg.png", "rel": "rel/rail.png",
                      "script": "Opening description from script",
                      "still": "rel/still.png", "map": "rel/map.png",
                      "peta_jenis": "world", "jn_line_id": "JN1",
                      "fase": [
                          {"nama": "zoom-out", "mulai_s": 0.0,
                           "selesai_s": 1.0, "jenis": "gerak"},
                          {"nama": "rail-move", "mulai_s": 1.0,
                           "selesai_s": 3.0, "jenis": "jn"}]},
                  "lines": [
                      {"id": "JN1",
                       "text": "The world in 1251 was already coming apart.",
                       "vo_file": "vo/JN1.wav", "onset_s": 1.0,
                       "duration_s": 3.0, "pause_after_s": 0.5,
                       "images": [img("img/a.png")]},
                      {"id": "B01-01",
                       "text": "Baghdad was the centre of learning — and of wealth.",
                       "vo_file": "vo/B01-01.wav", "onset_s": 4.5,
                       "duration_s": 4.0, "pause_after_s": 0.5,
                       "images": [img("img/b.png")]},
                      {"id": "B01-02",
                       "text": "In the west, Badr al-Din Lu'lu' taxed his own barons, because the crusade had emptied his treasury.",
                       "vo_file": "vo/B01-02.wav", "onset_s": 9.0,
                       "duration_s": 6.0, "pause_after_s": 3.0,
                       "kata_ts": kata_ts_fixture(),
                       "images": [dict(img("img/c.png"), kind="still")]}]}]},
            {"id": "act-2", "title": "Act Two",
             "chapter_title": "The Fixture Closes (1264)",
             "blocks": [
                 {"id": "B02",
                  "heading": "Blok 2 — Egypt · visit I (1260)",
                  "onset_s": 15.0,
                  "rel_in": {
                      "background": "rel/bg.png", "rel": "rel/rail.png",
                      "script": "Closing description",
                      "still": "rel/still2.png", "map": "rel/map.png",
                      "peta_jenis": "world",
                      "fase": [
                          {"nama": "hening", "mulai_s": 15.0,
                           "selesai_s": 18.0, "jenis": "silence"},
                          {"nama": "quote", "mulai_s": 18.5,
                           "selesai_s": 25.5, "jenis": "quote",
                           "quote": "A verified quote"}]},
                  "lines": [
                      {"id": "B02-01",
                       "text": "A verified quote is held on screen here.",
                       "vo_file": "vo/B02-01.wav", "onset_s": 18.5,
                       "duration_s": 7.0, "pause_after_s": 7.0,
                       "burn_in": False,
                       "images": [dict(img("img/d.png"),
                                       kind="still")]}]}]}],
        "audio": {"vo_ref_lufs": -23.0, "bed": "audio/bed.wav",
                  "room_tone": "audio/room.wav",
                  "sfx_cues": "sfx_cues.json", "cues": "cues.json",
                  "assets_dir": "audio",
                  "credits_manifest": "credits.json",
                  "description": "description.txt",
                  "credit_card": "credit-card.txt"},
        "subtitles": {"ass": "subs.ass", "srt": "subs.srt",
                      "burn_in": True}}


def final_manifest(script_sha):
    m = manifest(script_sha)
    m["output"]["kind"] = "FINAL"
    return m


def write_wav(path, dur, freq=0):
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(8000)
        if freq:
            frames = b"".join(
                int(8000 * math.sin(2 * math.pi * freq * i / 8000))
                .to_bytes(2, "little", signed=True)
                for i in range(int(8000 * dur)))
        else:
            frames = b"\x00\x00" * int(8000 * dur)
        w.writeframes(frames)


def write_tree(td):
    (td / "script.md").write_text(SCRIPT)
    sha = hashlib.sha256(SCRIPT.encode()).hexdigest()
    (td / "format.json").write_text(json.dumps({"subtitles": {
        "font": "Alegreya", "font_size": 24, "text_color": "#262626",
        "plaque_color": "#E8DCC0", "outline_px": 6, "margin_lr_px": 40,
        "margin_v_px": 51, "alignment": 2}}))
    for rel in ("fonts/x.ttf", "rel/bg.png", "rel/rail.png",
                "rel/still.png", "rel/still2.png", "rel/map.png",
                "img/a.png", "img/b.png", "img/c.png", "img/d.png",
                "evidence/B01.png", "evidence/B02.png"):
        p = td / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b"fixture-" + rel.encode())  # distinct content
    vo = {"JN1": ("The world in 1251 was already coming apart.", 3.0, 0.5),
          "B01-01": ("Baghdad was the centre of learning — and of wealth.",
                     4.0, 0.5),
          "B01-02": ("In the west, Badr al-Din Lu'lu' taxed his own "
                     "barons, because the crusade had emptied his "
                     "treasury.", 6.0, 3.0),
          "B02-01": ("A verified quote is held on screen here.", 7.0, 7.0)}
    units = []
    for lid, (text, dur, jeda) in vo.items():
        write_wav(td / f"vo/{lid}.wav", dur)
        units.append({
            "id_unit": f"u{len(units)+1:03d}", "id_baris": lid,
            "babak": None, "teks_kanon": text, "teks_tts": text,
            "berkas": f"{lid}.wav",
            "sha256": hashlib.sha256(
                (td / f"vo/{lid}.wav").read_bytes()).hexdigest(),
            "durasi_dtk": dur, "jeda_sesudah_rancang": jeda,
            "penanda_jeda": None,
            "kata_aksen": ["barons"] if lid == "B01-02" else [],
            "kata_ts": kata_ts_fixture() if lid == "B01-02" else None})
    (td / "vo-manifest.json").write_text(json.dumps({
        "versi_manifest": "1.0", "hanya_id": None, "unit": units}))
    for rel, dur in (("audio/bed.wav", 2.0), ("audio/room.wav", 2.0),
                     ("audio/sfx.wav", 1.0)):
        write_wav(td / rel, dur)
    def asha(rel):
        return hashlib.sha256((td / rel).read_bytes()).hexdigest()
    # REAL 06 ledger schema (credits-manifest/1 aset[])
    (td / "credits.json").write_text(json.dumps({"aset": [
        {"id": "bgm01", "jenis": "musik", "nama": "Fixture Bed",
         "sumber": "incompetech", "lisensi": "CC-BY-4.0",
         "lisensi_url": "https://creativecommons.org/licenses/by/4.0/",
         "atribusi": ATTRIBUTION, "dipakai_di": "act-1",
         "status": "jelas",
         "catatan": f"file=bed.wav sha256={asha('audio/bed.wav')}"},
        {"id": "room01", "jenis": "ambience", "nama": "Fixture Room",
         "sumber": "mixkit",
         "lisensi": "Mixkit Sound Effects Free License",
         "lisensi_url": "https://mixkit.co/free-sound-effects/",
         "atribusi": "", "dipakai_di": "all", "status": "jelas",
         "catatan": f"file=room.wav sha256={asha('audio/room.wav')}"},
        {"id": "sfx01", "jenis": "sfx", "nama": "Fixture Whoosh",
         "sumber": "mixkit",
         "lisensi": "Mixkit Sound Effects Free License",
         "lisensi_url": "https://mixkit.co/free-sound-effects/",
         "atribusi": "", "dipakai_di": "B01-01", "status": "jelas",
         "catatan": f"file=sfx.wav sha256={asha('audio/sfx.wav')}"}]}))
    (td / "cues.json").write_text(json.dumps([
        {"id": "C01", "anchor": "B01-01", "trigger": "map zoom starts",
         "kind": "SFX", "description": "soft whoosh",
         "asset_id": "sfx01", "family": "whoosh"}]))
    (td / "sfx_cues.json").write_text(json.dumps(
        {"fps": 30, "cues": [{"id": "C01", "frame": 135}]}))
    (td / "description.txt").write_text(
        "Fixture description.\n\n" + ATTRIBUTION + "\n")
    (td / "credit-card.txt").write_text("Music\n" + ATTRIBUTION + "\n")
    man = td / "assembly-manifest.json"
    man.write_text(json.dumps(manifest(sha)))
    return man, sha


def catalog(td):
    def asha(rel):
        return hashlib.sha256((td / rel).read_bytes()).hexdigest()
    return {"catalog": "Atlas Chronicle BGM/SFX assets", "assets": [
        {"id": "bgm01", "name": "Fixture Bed", "kind": "BGM",
         "source": "Incompetech",
         "license": "Creative Commons: By Attribution 4.0",
         "attribution_required": True, "attribution": ATTRIBUTION,
         "url": "https://incompetech.com/fixture.mp3",
         "local_file": "audio/bed.wav", "sha256": asha("audio/bed.wav"),
         "status": "verified-provenance"},
        {"id": "room01", "name": "Fixture Room", "kind": "SFX",
         "source": "Mixkit SFX",
         "license": "Mixkit Sound Effects Free License (tanpa atribusi)",
         "attribution_required": False, "attribution": "",
         "url": "https://mixkit.co/free-sound-effects/download/1/",
         "local_file": "audio/room.wav",
         "sha256": asha("audio/room.wav"),
         "status": "verified-provenance"},
        {"id": "sfx01", "name": "Fixture Whoosh", "kind": "SFX",
         "source": "Mixkit SFX",
         "license": "Mixkit Sound Effects Free License (tanpa atribusi)",
         "attribution_required": False, "attribution": "",
         "url": "https://mixkit.co/free-sound-effects/download/2/",
         "local_file": "audio/sfx.wav", "sha256": asha("audio/sfx.wav"),
         "status": "verified-provenance"}]}


def shift_srt(text, delta_s):
    def bump(m):
        t = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + \
            int(m.group(3)) + int(m.group(4)) / 1000 + delta_s
        ms = int(round(t * 1000))
        h, ms = divmod(ms, 3600000)
        mi, ms = divmod(ms, 60000)
        s, ms = divmod(ms, 1000)
        return f"{h:02d}:{mi:02d}:{s:02d},{ms:03d}"
    return re.sub(r"(\d\d):(\d\d):(\d\d),(\d{3})", bump, text)


def main():
    incomplete = False
    with tempfile.TemporaryDirectory() as td_s:
        td = pathlib.Path(td_s)
        man, sha = write_tree(td)
        script = td / "script.md"
        mc = "review-qc/scripts/manifest_check.py"

        def probe(name, m, expect, needle=None, script_arg=True):
            p = td / "bad.json"
            p.write_text(json.dumps(m))
            args = ["--manifest", str(p)]
            if script_arg:
                args += ["--script", str(script)]
            code, out = run(mc, *args)
            ok = code == expect and (needle is None or needle in out)
            check(name, ok, f"exit {code} want {expect}\n{out}")

        # --- good paths
        code, out = run(mc, "--manifest", str(man),
                        "--script", str(script))
        check("manifest_check good PASS", code == 0, out)
        probe("FINAL good PASS (ledger+placement+VO binding)",
              final_manifest(sha), 0, "RESULT PASS")
        code, out = run(mc, "--manifest", str(man))
        check("manifest_check no script = exit 3 NOT MEASURED",
              code == 3 and "NOT MEASURED" in out, out)

        # --- P0-1 fake quote fase / burn_in:false
        m = final_manifest(sha)
        m["acts"][0]["blocks"][0]["lines"][1]["burn_in"] = False
        probe("P0-1 burn_in:false on ordinary line FAIL", m, 1,
              "does not overlap a quote fase")
        m = final_manifest(sha)
        fase = m["acts"][1]["blocks"][0]["rel_in"]["fase"]
        fase[1].update(mulai_s=500.0, selesai_s=507.0)
        probe("P0-1 quote fase at t=500 FAIL", m, 1,
              "outside the block span")
        m = final_manifest(sha)
        m["acts"][1]["blocks"][0]["rel_in"]["fase"][1]["quote"] = \
            "An invented quote"
        probe("P1-2 quote text != script [QUOTE] FAIL", m, 1,
              "!= any script")

        # --- P0-2 kata_ts / ts_sumber per word (02 contract)
        m = final_manifest(sha)
        for k in m["acts"][0]["blocks"][0]["lines"][2]["kata_ts"]:
            k["ts_sumber"] = "estimated"
        probe("P0-2 kata_ts estimated FINAL FAIL", m, 1, "estimated")
        m = final_manifest(sha)
        del m["acts"][0]["blocks"][0]["lines"][2]["kata_ts"]
        # VO manifest still carries kata_ts; remove binding source too
        m["vo_manifest"] = "vo-manifest-nokata.json"
        vo = json.loads((td / "vo-manifest.json").read_text())
        for u in vo["unit"]:
            u["kata_ts"] = None
        (td / "vo-manifest-nokata.json").write_text(json.dumps(vo))
        probe("P0-2 kata_ts missing on tagged line FINAL FAIL", m, 1,
              "tagged words")
        m = final_manifest(sha)
        m["acts"][0]["blocks"][0]["lines"][1]["ts_sumber"] = "estimated"
        probe("P0-2 line-level ts_sumber invented shape FAIL", m, 1,
              "per word")
        m = final_manifest(sha)
        m["acts"][0]["blocks"][0]["lines"][2]["kata_ts"][0][
            "ts_sumber"] = ""
        probe("P0-2 kata_ts ts_sumber empty FINAL FAIL", m, 1, "empty")

        # --- P0-5 merged blocks / heading mapping
        m = final_manifest(sha)
        lines = [l for act in m["acts"] for b in act["blocks"]
                 for l in b["lines"]]
        m["acts"] = [{"id": "act-1", "blocks": [
            {"id": "B01", "heading": "Blok 1 — Baghdad · visit I (1251–1258)",
             "onset_s": 0.0, "lines": lines}]}]
        probe("P0-5 merged blocks, no Rel, FINAL FAIL", m, 1,
              "!= script headings")
        m = final_manifest(sha)
        del m["acts"][1]["blocks"][0]["rel_in"]
        probe("P0-5 second block without rel_in FAIL", m, 1, "rel_in")
        m = final_manifest(sha)
        m["acts"][1]["blocks"][0]["heading"] = "Somewhere else"
        probe("P0-5 block heading != script heading FAIL", m, 1,
              "!= script headings")

        # --- P1-1/P1-2 order and directed pauses
        m = final_manifest(sha)
        lns = m["acts"][0]["blocks"][0]["lines"]
        lns[0]["onset_s"], lns[1]["onset_s"] = 4.5, 1.0
        probe("P1-1 swapped line onsets FAIL", m, 1, "onset order")
        m = final_manifest(sha)
        blk = m["acts"][1]["blocks"][0]
        blk["onset_s"] = 15.0
        blk["rel_in"]["fase"] = [
            {"nama": "quote", "mulai_s": 15.5, "selesai_s": 22.5,
             "jenis": "quote", "quote": "A verified quote"}]
        blk["lines"][0]["onset_s"] = 15.5
        probe("P1-2 directed hening 3s mapped to 0.5s FAIL", m, 1,
              "directed pause")
        m = final_manifest(sha)
        m["acts"][0]["blocks"][0]["rel_in"]["fase"].append(
            {"nama": "hening", "mulai_s": 3.0, "selesai_s": 6.0,
             "jenis": "silence"})
        probe("P1-2 silence fase overlapping VO FAIL", m, 1,
              "silence fase")
        m = final_manifest(sha)
        m["acts"][0]["blocks"][0]["lines"][1]["onset_s"] = float("nan")
        probe("P2 NaN onset FAIL", m, 1, "non-finite")

        # --- P1-3 VO manifest binding
        m = final_manifest(sha)
        del m["vo_manifest"]
        probe("P1-3 FINAL without VO manifest = exit 3", m, 3,
              "VO manifest binding")
        vo = json.loads((td / "vo-manifest.json").read_text())
        vo["unit"][2]["berkas"] = "JN1.wav"
        vo["unit"][2]["sha256"] = vo["unit"][0]["sha256"]
        (td / "vo-manifest-swapped.json").write_text(json.dumps(vo))
        m = final_manifest(sha)
        m["vo_manifest"] = "vo-manifest-swapped.json"
        probe("P1-3 swapped VO WAV (berkas/sha) FAIL", m, 1, "berkas")

        # --- P1-4 image gate
        m = final_manifest(sha)
        del m["acts"][0]["blocks"][0]["lines"][0]["images"][0][
            "fallback_tier"]
        probe("P1-4 fallback_tier missing FAIL", m, 1, "missing")
        m = final_manifest(sha)
        m["acts"][0]["blocks"][0]["lines"][1]["images"][0].update(
            fallback_tier=1)
        probe("fallback_tier>0 FAIL", m, 1, "fallback_tier")
        (td / "img/a-copy.png").write_bytes((td / "img/a.png").read_bytes())
        m = final_manifest(sha)
        m["acts"][0]["blocks"][0]["lines"][1]["images"][0]["file"] = \
            "img/a-copy.png"
        probe("P1-4 duplicate image content, renamed, FAIL", m, 1,
              "duplicate image content")
        m = final_manifest(sha)
        m["acts"][0]["blocks"][0]["lines"][1]["images"] = []
        probe("images empty non-JN FAIL", m, 1, "images empty")
        m = final_manifest(sha)
        m["acts"][0]["blocks"][0]["rel_in"].pop("map")
        probe("missing Rel map FAIL", m, 1, "Rel input map")
        m = final_manifest(sha)
        m["acts"][0]["blocks"][0]["rel_in"].update(jn_line_id="JN9")
        probe("jn_line_id dangling FAIL", m, 1, "jn_line_id")
        m = final_manifest(sha)
        m["acts"][0]["blocks"][0]["lines"][1]["text"] = \
            "Baghdad was something else entirely."
        probe("text != locked script FAIL", m, 1, "locked script")
        m = final_manifest(sha)
        m["script_sha256"] = "0" * 64
        probe("bad script_sha256 FAIL", m, 1, "script_sha256")
        m = final_manifest(sha)
        m["output"].update(width=1280, height=720)
        probe("FINAL 1280x720 FAIL", m, 1, "1920x1080")
        m = final_manifest(sha)
        del m["font_dir"]
        probe("font_dir missing FAIL", m, 1, "font_dir")
        m = final_manifest(sha)
        m["acts"][1]["blocks"][0]["rel_in"]["fase"][1].update(
            selesai_s=100015.0)
        probe("quote fase 99999s FAIL", m, 1, "quote fase")
        m = manifest(sha)
        m["acts"][0]["blocks"][0]["rel_in"].update(peta_jenis="still")
        probe("peta_jenis still opening WARN [TEST pending], "
              "does not hold", m, 0, "TEST pending")
        m = final_manifest(sha)
        m["acts"][0]["blocks"][0]["lines"][1]["duration_s"] = 4.5
        probe("duration_s != real WAV FAIL", m, 1, "real WAV")

        # --- P0-4 audio coverage
        m = final_manifest(sha)
        del m["audio"]["room_tone"]
        probe("P0-4 no room_tone FAIL", m, 1, "room_tone")
        m = final_manifest(sha)
        del m["audio"]["bed"]
        probe("P0-4 no bed, no Gate 0 decision FAIL", m, 1, "Gate 0")
        m = final_manifest(sha)
        m["audio"]["beds"] = [{"act": "act-1", "file": "audio/bed.wav"},
                              {"act": "act-2", "file": "audio/other.wav"}]
        del m["audio"]["bed"]
        write_wav(td / "audio/other.wav", 2.0)
        probe("P0-4 beds[] outside ledger FAIL", m, 1, "no ledger")
        (td / "audio/other.wav").unlink()
        m = final_manifest(sha)
        m["audio"]["beds"] = [{"act": "act-1", "file": "audio/bed.wav"}]
        del m["audio"]["bed"]
        probe("P0-4 beds[] missing an act FAIL", m, 1, "no bed for act")
        m = final_manifest(sha)
        m["audio"]["surprise"] = "audio/bed.wav"
        probe("P0-4 unknown audio key FAIL", m, 1, "not a known")
        (td / "sfx_cues-unlinked.json").write_text(json.dumps(
            {"fps": 30, "cues": [{"id": "C99", "frame": 10,
                                  "file": "audio/unlinked.wav"}]}))
        write_wav(td / "audio/unlinked.wav", 1.0)
        m = final_manifest(sha)
        m["audio"]["sfx_cues"] = "sfx_cues-unlinked.json"
        probe("P0-4 SFX file without ledger entry FAIL", m, 1,
              "no ledger")
        (td / "audio/unlinked.wav").unlink()
        (td / "sfx_cues-nolink.json").write_text(json.dumps(
            {"fps": 30, "cues": [{"id": "C01", "frame": 135}]}))
        (td / "cues-noasset.json").write_text(json.dumps([
            {"id": "C01", "anchor": "B01-01", "kind": "SFX",
             "description": "whoosh", "empty_reason": "not searched"}]))
        m = final_manifest(sha)
        m["audio"]["sfx_cues"] = "sfx_cues-nolink.json"
        m["audio"]["cues"] = "cues-noasset.json"
        probe("P0-4 SFX cue without asset_id FAIL FINAL", m, 1,
              "asset_id")

        # --- P0-3/P1-6 credits: ledger path
        invented = td / "credits-invented.json"
        invented.write_text(json.dumps({"assets": [
            {"file": "audio/bed.wav", "source": "fixture",
             "url": "https://example.invalid/bed", "licence": "CC0",
             "sha256": "0" * 64}]}))
        m = final_manifest(sha)
        m["audio"]["credits_manifest"] = "credits-invented.json"
        probe("FINAL invented assets[] shape FAIL", m, 1)
        unclear = json.loads((td / "credits.json").read_text())
        unclear["aset"][0]["status"] = "belum-jelas"
        (td / "credits-unclear.json").write_text(json.dumps(unclear))
        m = final_manifest(sha)
        m["audio"]["credits_manifest"] = "credits-unclear.json"
        probe("FINAL ledger status belum-jelas FAIL", m, 1,
              "ledger_check")
        m = final_manifest(sha)
        del m["audio"]["description"], m["audio"]["credit_card"]
        probe("P1-6 FINAL without description/credit-card = exit 3",
              m, 3, "attribution placement")
        (td / "description-bare.txt").write_text("No credits here.\n")
        m = final_manifest(sha)
        m["audio"]["description"] = "description-bare.txt"
        probe("P1-6 attribution missing in description FAIL", m, 1,
              "ledger_check")

        # --- P0-3 catalog path through ledger_check
        def catalog_probe(name, mutate, expect, needle=None):
            cat = catalog(td)
            mutate(cat)
            (td / "catalog.json").write_text(json.dumps(cat))
            m = final_manifest(sha)
            m["audio"]["credits_manifest"] = "catalog.json"
            probe(name, m, expect, needle)

        catalog_probe("FINAL real asset-catalog shape PASS "
                      "(via ledger_check)", lambda c: None, 0,
                      "RESULT PASS")
        catalog_probe("P0-3 catalog GPL FAIL",
                      lambda c: c["assets"][0].update(license="GPL-3.0"),
                      1, "ledger_check")
        catalog_probe("P0-3 catalog All rights reserved FAIL",
                      lambda c: c["assets"][0].update(
                          license="All rights reserved"), 1,
                      "ledger_check")
        catalog_probe("P0-3 catalog youtube rip source FAIL",
                      lambda c: c["assets"][0].update(
                          source="youtube rip"), 1, "ledger_check")
        catalog_probe("P0-3 catalog CC BY-NC FAIL",
                      lambda c: c["assets"][0].update(
                          license="CC BY-NC 4.0"), 1, "ledger_check")
        catalog_probe("P0-3 catalog CC BY, attribution_required "
                      "false, no attribution FAIL",
                      lambda c: c["assets"][0].update(
                          attribution_required=False, attribution=""),
                      1, "ledger_check")
        catalog_probe("P0-3 catalog CC BY without attribution field "
                      "FAIL",
                      lambda c: c["assets"][0].pop("attribution"),
                      1, "ledger_check")
        catalog_probe("P0-3 catalog status verified-nothing FAIL",
                      lambda c: c["assets"][0].update(
                          status="verified-nothing"), 1, "ledger_check")
        catalog_probe("P0-3 catalog status ear verdict pending "
                      "FAIL FINAL",
                      lambda c: c["assets"][0].update(
                          status="verified-provenance; "
                                 "ear verdict pending"),
                      1, "ledger_check")

        # --- build_subtitles
        code, out = run("creator/scripts/build_subtitles.py",
                        "--manifest", str(man), "--ass", str(td / "subs.ass"),
                        "--srt", str(td / "subs.srt"))
        check("build_subtitles good exit 0", code == 0, out)
        ass = (td / "subs.ass").read_text()
        srt = (td / "subs.srt").read_text()
        check("ASS plaque colour BGR &H00C0DCE8", "&H00C0DCE8" in ass, ass)
        check("ASS OutlineColour in Format", "OutlineColour" in ass)
        check("burn_in:false quote line SRT-only",
              "verified quote is held" in srt
              and "verified quote is held" not in ass)
        check("multi-word name not split across lines",
              all("Badr al-Din" not in ln or "Lu'lu'" in ln
                  for ln in srt.splitlines()))
        bad = manifest(sha)
        bad["acts"][0]["blocks"][0]["lines"][1]["burn_in"] = False
        badp = td / "bad.json"; badp.write_text(json.dumps(bad))
        code, out = run("creator/scripts/build_subtitles.py",
                        "--manifest", str(badp),
                        "--ass", str(td / "y.ass"), "--srt", str(td / "y.srt"))
        check("P0-1 builder burn_in:false ordinary line FAIL",
              code == 1 and "does not overlap" in out, out)
        bad = manifest(sha)
        bad["acts"][1]["blocks"][0]["rel_in"]["fase"][1].update(
            mulai_s=500.0, selesai_s=507.0)
        badp.write_text(json.dumps(bad))
        code, out = run("creator/scripts/build_subtitles.py",
                        "--manifest", str(badp),
                        "--ass", str(td / "y.ass"), "--srt", str(td / "y.srt"))
        check("P0-1 builder fake quote fase t=500 FAIL", code == 1, out)
        nofmt = manifest(sha)
        del nofmt["format_file"]
        nofmtp = td / "nofmt.json"
        nofmtp.write_text(json.dumps(nofmt))
        code, out = run("creator/scripts/build_subtitles.py",
                        "--manifest", str(nofmtp),
                        "--ass", str(td / "x.ass"), "--srt", str(td / "x.srt"))
        check("build_subtitles no format_file = exit 2", code == 2, out)
        alloff = manifest(sha)
        for act in alloff["acts"]:
            for blk in act["blocks"]:
                for ln in blk["lines"]:
                    ln["burn_in"] = False
        badp.write_text(json.dumps(alloff))
        code, out = run("creator/scripts/build_subtitles.py",
                        "--manifest", str(badp), "--ass", str(td / "y.ass"),
                        "--srt", str(td / "y.srt"))
        check("builder all burn_in:false FAIL (empty ASS)", code == 1, out)

        # --- chapters
        code, out = run("creator/scripts/chapters.py",
                        "--manifest", str(man))
        check("chapters good", code == 0 and out.startswith("00:00"), out)
        bad = manifest(sha)
        bad["acts"][1]["blocks"][0]["onset_s"] = 0.4
        badp.write_text(json.dumps(bad))
        code, out = run("creator/scripts/chapters.py",
                        "--manifest", str(badp))
        check("chapters same-second/out-of-order FAIL", code == 1, out)

        # --- assembly_qc SRT paths
        qc = "review-qc/scripts/assembly_qc.py"
        code, out = run(qc, "--srt", str(td / "subs.srt"),
                        "--manifest", str(man), "--script", str(script))
        check("qc srt-only = exit 3 SRT ONLY, never PASS",
              code == 3 and "SRT ONLY" in out, out)
        code, out = run(qc, "--srt", str(td / "subs.srt"),
                        "--manifest", str(man))
        check("qc srt without script = exit 3 NOT MEASURED",
              code == 3 and "NOT MEASURED" in out, out)
        code, out = run(qc, "--srt", str(td / "subs.srt"))
        check("qc srt without manifest = exit 2", code == 2, out)
        (td / "empty.srt").write_text("")
        code, out = run(qc, "--srt", str(td / "empty.srt"),
                        "--manifest", str(man), "--script", str(script))
        check("qc empty SRT FAIL", code == 1, out)
        (td / "garbage.srt").write_text("not a subtitle at all\n")
        code, out = run(qc, "--srt", str(td / "garbage.srt"),
                        "--manifest", str(man), "--script", str(script))
        check("qc garbage SRT FAIL", code == 1, out)
        (td / "shifted.srt").write_text(shift_srt(srt, 6000))
        code, out = run(qc, "--srt", str(td / "shifted.srt"),
                        "--manifest", str(man), "--script", str(script))
        check("qc shifted SRT FAIL (timing vs onset)", code == 1, out)
        zero = re.sub(r"(--> )(\d\d:\d\d:\d\d,\d{3})",
                      lambda m: m.group(1) + "00:00:01,000", srt, count=1)
        (td / "zero.srt").write_text(zero)
        code, out = run(qc, "--srt", str(td / "zero.srt"),
                        "--manifest", str(man), "--script", str(script))
        check("qc zero-duration cue FAIL", code == 1, out)
        lower = srt.replace("Baghdad", "baghdad")
        (td / "lower.srt").write_text(lower)
        code, out = run(qc, "--srt", str(td / "lower.srt"),
                        "--manifest", str(man), "--script", str(script))
        check("qc lost capital FAIL (no .lower())", code == 1, out)
        bad = manifest(sha)
        bad["acts"][0]["blocks"][0]["lines"][1]["text"] = \
            "Baghdad was something else entirely."
        badp.write_text(json.dumps(bad))
        code, out = run(qc, "--srt", str(td / "subs.srt"),
                        "--manifest", str(badp), "--script", str(script))
        check("qc manifest text != locked script FAIL", code == 1, out)
        (td / "seg-empty.json").write_text("[]")
        code, out = run(qc, "--srt", str(td / "subs.srt"),
                        "--manifest", str(man), "--script", str(script),
                        "--aac-priming-s", "100")
        check("qc priming 100s = exit 2", code == 2, out)
        trunc = re.sub(r"(--> )00:00:04,000", r"\g<1>00:00:02,000",
                       srt, count=1)
        (td / "trunc.srt").write_text(trunc)
        code, out = run(qc, "--srt", str(td / "trunc.srt"),
                        "--manifest", str(man), "--script", str(script))
        check("qc truncated cue FAIL", code == 1, out)

        # --- official 02 script fixture through 06 (real headings)
        official = (ROOT.parents[1] / "02-voice-over" / "vo-production"
                    / "tests" / "fixture-script-official.md")
        check("official 02 fixture exists", official.exists())
        if official.exists():
            texts = {
                "P01": "This is the story of the years when the old "
                       "world broke apart.",
                "P02": "Baghdad was the centre of learning and wealth.",
                "B1-01": "In Baghdad, the caliph still signed decrees "
                         "for an empire that no longer obeyed him.",
                "B1-02a": "Seven years later, the same court was "
                          "counting grain and praying for rain.",
                "JN1": "The block that began in ceremony ended with "
                       "the river running black with ink.",
                "PA05a": "In Cairo, Qutuz gathered the riders who "
                         "would meet the storm at Ain Jalut.",
                "B2-01": "The city fell silent, and the silence itself "
                         "became the message."}
            # onsets honour script jeda: P02 [NAPAS]=2.5, B1-01
            # jeda=2.0, B1-02a jeda=1.5, JN1 hening 3.0, B2-01 1.0
            plan = [("P01", 0.0, 0.5), ("P02", 4.5, 2.5),
                    ("B1-01", 11.0, 2.0), ("B1-02a", 17.0, 1.5),
                    ("JN1", 22.5, 3.0), ("PA05a", 29.5, 0.5),
                    ("B2-01", 34.0, 1.0)]
            lines = []
            for i, (lid, onset, pause) in enumerate(plan):
                write_wav(td / f"vo/{lid}.wav", 4.0)
                (td / f"img/off{i}.png").write_bytes(
                    f"official-{i}".encode())
                lines.append({"id": lid, "text": texts[lid],
                              "vo_file": f"vo/{lid}.wav",
                              "onset_s": onset, "duration_s": 4.0,
                              "pause_after_s": pause,
                              "images": [img(f"img/off{i}.png")]})
            def rel(still, fase):
                return {"background": "rel/bg.png", "rel": "rel/rail.png",
                        "script": "description", "still": still,
                        "map": "rel/map.png", "peta_jenis": "world",
                        "fase": fase}
            (td / "rel/still3.png").write_bytes(b"fixture-still3")
            off = manifest(hashlib.sha256(
                official.read_bytes()).hexdigest())
            del off["vo_manifest"]
            off["acts"] = [
                {"id": "act-1", "blocks": [
                    {"id": "PROLOG", "heading": "PROLOG", "onset_s": 0.0,
                     "lines": lines[0:2]},
                    {"id": "B1",
                     "heading": "Blok 1 — Baghdad · visit I (1251–1258)",
                     "onset_s": 9.0,
                     "rel_in": rel("rel/still.png", [
                         {"nama": "rail", "mulai_s": 9.0,
                          "selesai_s": 11.0, "jenis": "gerak"}]),
                     "lines": lines[2:5]}]},
                {"id": "act-2", "blocks": [
                    {"id": "B2",
                     "heading": "Blok 2 — Egypt · visit I (1260)",
                     "onset_s": 26.5,
                     "rel_in": rel("rel/still3.png", [
                         {"nama": "hening", "mulai_s": 26.5,
                          "selesai_s": 29.5, "jenis": "silence"}]),
                     "lines": lines[5:7]}]}]
            offp = td / "official-manifest.json"
            offp.write_text(json.dumps(off))
            code, out = run(mc, "--manifest", str(offp),
                            "--script", str(official))
            check("official 02 script (headings/JN/[NAPAS]/suffix/"
                  "flags/Lampiran) PASS in 06", code == 0, out)
            off["acts"][0]["blocks"] = [
                {"id": "PROLOG", "heading": "PROLOG", "onset_s": 0.0,
                 "lines": lines}]
            off["acts"] = off["acts"][:1]
            offp.write_text(json.dumps(off))
            code, out = run(mc, "--manifest", str(offp),
                            "--script", str(official))
            check("official script merged into one block FAIL",
                  code == 1 and "script headings" in out, out)

        # --- media cases
        if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
            print("NOT MEASURED media fixtures (ffmpeg/ffprobe absent)")
            incomplete = True
        else:
            def gen(name, vsrc, asrc, dur=28):
                media = td / name
                r = subprocess.run(
                    ["ffmpeg", "-nostdin", "-v", "error",
                     "-f", "lavfi", "-i", vsrc,
                     "-f", "lavfi", "-i", asrc,
                     "-t", str(dur), "-vf",
                     "format=yuv420p,setparams=range=tv:"
                     "color_primaries=bt709:color_trc=bt709:"
                     "colorspace=bt709",
                     "-c:v", "libx264", "-preset", "ultrafast",
                     "-pix_fmt", "yuv420p",
                     "-color_primaries", "bt709", "-color_trc", "bt709",
                     "-colorspace", "bt709", "-r", "30",
                     "-c:a", "aac", "-b:a", "320k", str(media)],
                    capture_output=True, text=True)
                return media if r.returncode == 0 else None

            probe_wav = td / "probe.wav"
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f",
                            "lavfi", "-i",
                            "sine=frequency=440:sample_rate=48000:d=28",
                            str(probe_wav)], capture_output=True)
            r = subprocess.run(["ffmpeg", "-nostdin", "-i", str(probe_wav),
                                "-af", "ebur128=peak=true", "-f", "null",
                                "-"], capture_output=True, text=True)
            m = re.search(r"I:\s*(-?[\d.]+) LUFS",
                          r.stderr[r.stderr.rfind("Summary:"):])
            gain = -16.0 - float(m.group(1)) if m else None
            sine = f"sine=frequency=440:sample_rate=48000"
            good = gen("good.mp4", "testsrc2=size=1920x1080:rate=30",
                       f"{sine},volume={gain:.2f}dB") \
                if gain is not None else None
            silent = gen("silent.mp4", "testsrc2=size=1920x1080:rate=30",
                         "anullsrc=channel_layout=stereo:"
                         "sample_rate=48000")
            black = gen("black.mp4", "color=c=black:size=1920x1080:rate=30",
                        f"{sine},volume={gain:.2f}dB") \
                if gain is not None else None
            quiet = gen("quiet.mp4", "testsrc2=size=1920x1080:rate=30",
                        f"{sine},volume={gain - 14:.2f}dB") \
                if gain is not None else None
            small = gen("small.mp4", "testsrc2=size=640x360:rate=30",
                        f"{sine},volume={gain:.2f}dB") \
                if gain is not None else None
            # 0.8 s digital silence mid-file (0.5 s threshold probe)
            gap_wav = td / "gap.wav"
            with wave.open(str(gap_wav), "wb") as w:
                w.setnchannels(2); w.setsampwidth(2)
                w.setframerate(48000)
                amp = 7000  # sine peak -13.4 dBFS, ~-16 LUFS
                frames = []
                for i in range(48000 * 28):
                    t = i / 48000
                    v = 0 if 10.0 <= t < 10.8 else int(
                        amp * math.sin(2 * math.pi * 440 * t))
                    frames.append(v.to_bytes(2, "little", signed=True)
                                  * 2)
                w.writeframes(b"".join(frames))
            gap = td / "gap.mp4"
            r = subprocess.run(
                ["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi",
                 "-i", "testsrc2=size=1920x1080:rate=30",
                 "-i", str(gap_wav), "-t", "28", "-vf",
                 "format=yuv420p,setparams=range=tv:"
                 "color_primaries=bt709:color_trc=bt709:colorspace=bt709",
                 "-c:v", "libx264", "-preset", "ultrafast",
                 "-pix_fmt", "yuv420p", "-color_primaries", "bt709",
                 "-color_trc", "bt709", "-colorspace", "bt709",
                 "-r", "30", "-c:a", "aac", "-b:a", "320k", str(gap)],
                capture_output=True, text=True)
            gap = gap if r.returncode == 0 else None
            if not (good and silent and black and quiet and small
                    and gap):
                print("NOT MEASURED media fixtures "
                      "(ffmpeg generate failed)")
                incomplete = True
            else:
                segs = td / "segments.json"
                segs.write_text(json.dumps(
                    [{"id": "B01", "path": str(good)},
                     {"id": "B02", "path": str(good)}]))
                full = ["--detect", "--srt", str(td / "subs.srt"),
                        "--manifest", str(man), "--script", str(script),
                        "--segments", str(segs),
                        "--ass", str(td / "subs.ass"),
                        "--burnin-evidence", str(td / "evidence"),
                        "--description", str(td / "description.txt"),
                        "--credit-card", str(td / "credit-card.txt")]
                code, out = run(qc, "--file", str(good), *full,
                                "--report",
                                str(td / "assembly-qc-report.txt"))
                check("qc good media -16 LUFS exit 0 (all measured)",
                      code == 0 and "RESULT PASS" in out, out)
                report = td / "assembly-qc-report.txt"
                check("qc report saved for 07 handover",
                      report.exists()
                      and "RESULT PASS" in report.read_text())
                code, out = run(qc, "--file", str(good), *full,
                                "--expect", "640x360")
                check("P1-5 qc --expect disagreeing with manifest "
                      "FAIL", code == 1 and "expect-vs-manifest" in out,
                      out)
                finp = td / "final-manifest.json"
                finp.write_text(json.dumps(final_manifest(sha)))
                code, out = run(qc, "--file", str(small),
                                "--expect", "640x360", "--detect",
                                "--srt", str(td / "subs.srt"),
                                "--manifest", str(finp),
                                "--script", str(script),
                                "--segments", str(segs),
                                "--ass", str(td / "subs.ass"),
                                "--burnin-evidence", str(td / "evidence"),
                                "--description",
                                str(td / "description.txt"),
                                "--credit-card",
                                str(td / "credit-card.txt"))
                check("P1-5 qc FINAL manifest, 640x360 file, "
                      "--expect 640x360 FAIL", code == 1
                      and "FAIL resolution" in out, out)
                noev = [x for x in full
                        if x not in ("--burnin-evidence",
                                     str(td / "evidence"))]
                code, out = run(qc, "--file", str(good), *noev)
                check("P1-5 qc without burn-in evidence = exit 3 "
                      "NOT MEASURED", code == 3
                      and "NOT MEASURED burn-in-frame-evidence" in out,
                      out)
                code, out = run(qc, "--file", str(good),
                                "--manifest", str(man),
                                "--ass", str(td / "subs.ass"),
                                "--burnin-evidence", str(td / "evidence"),
                                "--description",
                                str(td / "description.txt"),
                                "--credit-card",
                                str(td / "credit-card.txt"))
                check("qc file without --detect/--srt = exit 3",
                      code == 3 and "NOT MEASURED" in out, out)
                code, out = run(qc, "--file", str(good), *full,
                                "--segments", str(td / "seg-empty.json"))
                check("qc segments [] FAIL (never PASS)", code == 1, out)
                code, out = run(qc, "--file", str(silent), *full)
                check("qc digital silence FAIL (loudness -inf)",
                      code == 1 and "FAIL loudness-I" in out, out)
                code, out = run(qc, "--file", str(quiet), *full,
                                "--report", str(td / "quiet-report.txt"))
                check("P0-6 qc -30 LUFS FAIL loudness (07 report "
                      "governs, never WARN-pass)",
                      code == 1 and "FAIL loudness-I" in out
                      and "RESULT FAIL" in
                      (td / "quiet-report.txt").read_text(), out)
                code, out = run(qc, "--file", str(gap), *full)
                check("P2 qc 0.8s mid-file digital silence WARN "
                      "[TEST 0.5s threshold, does not hold gate]",
                      "WARN digital-silence" in out
                      and "FAIL digital-silence" not in out, out)
                code, out = run(qc, "--file", str(black), *full)
                check("qc black video FAIL (blackdetect)",
                      code == 1 and "FAIL blackdetect" in out, out)
    if FAILURES:
        print(f"FAIL fixtures ({COUNT[0]} checks):",
              ", ".join(FAILURES))
        return 1
    if incomplete:
        print(f"INCOMPLETE fixtures ({COUNT[0]} checks, media "
              "NOT MEASURED)")
        return 3
    print(f"PASS fixtures ({COUNT[0]} checks, good PASS, "
          "bad paths caught)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
