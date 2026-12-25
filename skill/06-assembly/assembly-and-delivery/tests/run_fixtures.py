#!/usr/bin/env python3
"""Fixtures: good path must PASS, every bad path must be caught.

Covers build_subtitles.py (style from format file, BGR colour order,
multi-word names, kata_ts anchors, burn_in:false SRT-only, missing
format = exit 2), chapters.py (order/same-second), manifest_check.py
(fallback, Rel five inputs, JN id, script sha/text), assembly_qc.py
(empty/garbage/shifted/zero-duration SRT, --srt without --manifest,
script mismatch, NOT MEASURED = exit 3, digital silence FAIL, black
video FAIL, good media at -16 LUFS exit 0).

Media is generated with the external ffmpeg binary when present
(no download/install). If ffmpeg/ffprobe are absent or generation
fails, media cases are NOT MEASURED and the run exits 3 INCOMPLETE
— never a silent PASS. Exit 0 all pass, 1 mismatch, 3 incomplete.
"""
import hashlib, json, pathlib, re, shutil, subprocess, sys, tempfile, wave
ROOT = pathlib.Path(__file__).resolve().parent.parent
FAILURES = []


def run(script, *args):
    r = subprocess.run([sys.executable, "-I", str(ROOT / script), *args],
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def check(name, cond, detail=""):
    print(("PASS" if cond else "FAIL"), name, detail if not cond else "")
    if not cond:
        FAILURES.append(name)


SCRIPT = """# Fixture script (locked)

- **JN1** — The world in 1251 was already coming apart.
- **B01-01** — Baghdad was the centre of learning — and of wealth.
- **B01-02** — In the west, Badr al-Din Lu'lu' taxed his own barons, because the crusade had emptied his treasury.
- **B02-01** — A verified quote is held on screen here.
"""


def manifest(script_sha):
    return {
        "schema": "assembly-manifest/1", "episode": "fixture",
        "script_sha256": script_sha,
        "format_file": "format.json", "font_dir": "fonts",
        "subtitle_names": ["Badr al-Din Lu'lu'"],
        "output": {"width": 1920, "height": 1080, "fps": 30,
                   "kind": "ANIMATIC"},
        "acts": [
            {"id": "act-1", "title": "Act One",
             "chapter_title": "The Fixture Opens (1251)",
             "blocks": [
                 {"id": "B01", "heading": "Opening", "onset_s": 0.0,
                  "rel_in": {
                      "background": "rel/bg.png", "rel": "rel/rail.png",
                      "script": "Opening description from script",
                      "still": "rel/still.png", "map": "rel/map.png",
                      "peta_jenis": "world",
                      "jn_line_id": "JN1",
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
                       "images": [{"file": "img/a.png", "kind": "map",
                                   "display": "fullscreen", "owner": "04",
                                   "potong_kata": None,
                                   "fallback_tier": 0}]},
                      {"id": "B01-01",
                       "text": "Baghdad was the centre of learning — and of wealth.",
                       "vo_file": "vo/B01-01.wav", "onset_s": 4.5,
                       "duration_s": 4.0, "pause_after_s": 0.5,
                       "images": [{"file": "img/b.png", "kind": "map",
                                   "display": "fullscreen", "owner": "04",
                                   "potong_kata": None,
                                   "fallback_tier": 0}]},
                      {"id": "B01-02",
                       "text": "In the west, Badr al-Din Lu'lu' taxed his own barons, because the crusade had emptied his treasury.",
                       "vo_file": "vo/B01-02.wav", "onset_s": 9.0,
                       "duration_s": 6.0, "pause_after_s": 0.5,
                       "kata_ts": kata_ts_fixture(),
                       "images": [{"file": "img/c.png", "kind": "still",
                                   "display": "fullscreen", "owner": "04",
                                   "potong_kata": None,
                                   "fallback_tier": 0}]}]}]},
            {"id": "act-2", "title": "Act Two",
             "chapter_title": "The Fixture Closes (1264)",
             "blocks": [
                 {"id": "B02", "heading": "Closing", "onset_s": 16.0,
                  "rel_in": {
                      "background": "rel/bg.png", "rel": "rel/rail.png",
                      "script": "Closing description",
                      "still": "rel/still2.png", "map": "rel/map.png",
                      "peta_jenis": "world",
                      "fase": [
                          {"nama": "quote", "mulai_s": 16.0,
                           "selesai_s": 23.0, "jenis": "quote",
                           "quote": "A verified quote"}]},
                  "lines": [
                      {"id": "B02-01",
                       "text": "A verified quote is held on screen here.",
                       "vo_file": "vo/B02-01.wav", "onset_s": 23.5,
                       "duration_s": 3.0, "pause_after_s": 0.0,
                       "burn_in": False,
                       "images": [{"file": "img/d.png", "kind": "still",
                                   "display": "fullscreen", "owner": "04",
                                   "potong_kata": None,
                                   "fallback_tier": 0}]}]}]}],
        "audio": {"vo_ref_lufs": -23.0, "bed": "audio/bed.wav",
                  "assets_dir": "audio",
                  "credits_manifest": "credits.json"},
        "subtitles": {"ass": "subs.ass", "srt": "subs.srt",
                      "burn_in": True}}


def kata_ts_fixture():
    words = ("In the west, Badr al-Din Lu'lu' taxed his own barons, "
             "because the crusade had emptied his treasury.").split()
    total = sum(len(w) + 1 for w in words)
    out, acc = [], 0
    for w in words:
        out.append({"kata": w, "mulai_s": round(6.0 * acc / total, 3),
                    "selesai_s": round(6.0 * (acc + len(w)) / total, 3)})
        acc += len(w) + 1
    return out


def write_tree(td):
    (td / "script.md").write_text(SCRIPT)
    sha = hashlib.sha256(SCRIPT.encode()).hexdigest()
    (td / "format.json").write_text(json.dumps({"subtitles": {
        "font": "Alegreya", "font_size": 24, "text_color": "#262626",
        "plaque_color": "#E8DCC0", "outline_px": 6, "margin_lr_px": 40,
        "margin_v_px": 51, "alignment": 2}}))
    for rel in ("fonts/x.ttf", "rel/bg.png", "rel/rail.png",
                "rel/still.png", "rel/still2.png", "rel/map.png",
                "img/a.png", "img/b.png", "img/c.png", "img/d.png"):
        p = td / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b"fixture")
    for rel, dur in (("vo/JN1.wav", 3.0), ("vo/B01-01.wav", 4.0),
                     ("vo/B01-02.wav", 6.0), ("vo/B02-01.wav", 3.0),
                     ("audio/bed.wav", 2.0)):
        p = td / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        with wave.open(str(p), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(8000)
            w.writeframes(b"\x00\x00" * int(8000 * dur))
    bed_sha = hashlib.sha256((td / "audio/bed.wav").read_bytes()).hexdigest()
    # REAL 05 ledger schema (credits-manifest/1 aset[]), not invented
    (td / "credits.json").write_text(json.dumps({"aset": [
        {"id": "bgm01", "jenis": "musik", "nama": "Fixture Bed",
         "sumber": "incompetech", "lisensi": "CC-BY-4.0",
         "lisensi_url": "https://creativecommons.org/licenses/by/4.0/",
         "atribusi": "Fixture Bed\nKevin MacLeod (incompetech.com)",
         "dipakai_di": "act-1", "status": "jelas",
         "catatan": f"file=bed.wav sha256={bed_sha}"}]}))
    man = td / "assembly-manifest.json"
    man.write_text(json.dumps(manifest(sha)))
    return man, sha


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

        # --- manifest_check: good + bad paths
        code, out = run("review-qc/scripts/manifest_check.py",
                        "--manifest", str(man), "--script", str(script))
        check("manifest_check good PASS", code == 0, out)
        code, out = run("review-qc/scripts/manifest_check.py",
                        "--manifest", str(man))
        check("manifest_check no script = exit 3", code == 3, out)
        for name, mutate in (
                ("fallback_tier>0",
                 lambda m: m["acts"][0]["blocks"][0]["lines"][0]
                 ["images"][0].update(fallback_tier=1)),
                ("missing Rel map",
                 lambda m: m["acts"][0]["blocks"][0]["rel_in"].pop("map")),
                ("jn_line_id dangling",
                 lambda m: m["acts"][0]["blocks"][0]["rel_in"]
                 .update(jn_line_id="JN9")),
                ("text != locked script",
                 lambda m: m["acts"][0]["blocks"][0]["lines"][1]
                 .update(text="Baghdad was something else entirely.")),
                ("bad script_sha256",
                 lambda m: m.update(script_sha256="0" * 64))):
            bad = manifest(sha)
            mutate(bad)
            badp = td / "bad.json"
            badp.write_text(json.dumps(bad))
            code, out = run("review-qc/scripts/manifest_check.py",
                            "--manifest", str(badp), "--script", str(script))
            check(f"manifest_check catches {name}", code == 1, out)

        # --- build_subtitles: good + style/burn_in/name rules
        code, out = run("creator/scripts/build_subtitles.py",
                        "--manifest", str(man), "--ass", str(td / "subs.ass"),
                        "--srt", str(td / "subs.srt"))
        check("build_subtitles good exit 0", code == 0, out)
        ass = (td / "subs.ass").read_text()
        srt = (td / "subs.srt").read_text()
        check("ASS plaque colour BGR &H00C0DCE8", "&H00C0DCE8" in ass, ass)
        check("ASS OutlineColour in Format", "OutlineColour" in ass)
        check("burn_in:false line SRT-only",
              "verified quote is held" in srt
              and "verified quote is held" not in ass)
        check("multi-word name not split across lines",
              all("Badr al-Din" not in ln or "Lu'lu'" in ln
                  for ln in srt.splitlines()))
        nofmt = manifest(sha)
        del nofmt["format_file"]
        nofmtp = td / "nofmt.json"
        nofmtp.write_text(json.dumps(nofmt))
        code, out = run("creator/scripts/build_subtitles.py",
                        "--manifest", str(nofmtp),
                        "--ass", str(td / "x.ass"), "--srt", str(td / "x.srt"))
        check("build_subtitles no format_file = exit 2", code == 2, out)

        # --- chapters
        code, out = run("creator/scripts/chapters.py",
                        "--manifest", str(man))
        check("chapters good", code == 0 and out.startswith("00:00"), out)
        bad = manifest(sha)
        bad["acts"][1]["blocks"][0]["onset_s"] = 0.4
        badp = td / "bad.json"
        badp.write_text(json.dumps(bad))
        code, out = run("creator/scripts/chapters.py",
                        "--manifest", str(badp))
        check("chapters same-second/out-of-order FAIL", code == 1, out)

        # --- assembly_qc SRT: good + bad paths
        qc = "review-qc/scripts/assembly_qc.py"
        code, out = run(qc, "--srt", str(td / "subs.srt"),
                        "--manifest", str(man), "--script", str(script))
        check("qc srt-only (no --file) = exit 3 SRT ONLY, never PASS",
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


        # --- Sonnet P0-A: credits gate on real 05 schemas
        final = manifest(sha); final["output"]["kind"] = "FINAL"
        fp = td / "final.json"; fp.write_text(json.dumps(final))
        code, out = run("review-qc/scripts/manifest_check.py",
                        "--manifest", str(fp), "--script", str(script),
                        "--final")
        check("FINAL with real aset[] ledger PASS", code == 0, out)
        invented = td / "credits-invented.json"
        invented.write_text(json.dumps({"assets": [
            {"file": "audio/bed.wav", "source": "fixture",
             "url": "https://example.invalid/bed", "licence": "CC0",
             "sha256": "0" * 64}]}))
        bad = manifest(sha); bad["output"]["kind"] = "FINAL"
        bad["audio"]["credits_manifest"] = "credits-invented.json"
        badp.write_text(json.dumps(bad))
        code, out = run("review-qc/scripts/manifest_check.py",
                        "--manifest", str(badp), "--script", str(script),
                        "--final")
        check("FINAL invented assets[] shape FAIL", code == 1, out)
        unclear = json.loads((td / "credits.json").read_text())
        unclear["aset"][0]["status"] = "belum-jelas"
        (td / "credits-unclear.json").write_text(json.dumps(unclear))
        bad = manifest(sha); bad["output"]["kind"] = "FINAL"
        bad["audio"]["credits_manifest"] = "credits-unclear.json"
        badp.write_text(json.dumps(bad))
        code, out = run("review-qc/scripts/manifest_check.py",
                        "--manifest", str(badp), "--script", str(script),
                        "--final")
        check("FINAL ledger status belum-jelas FAIL", code == 1, out)
        bad = manifest(sha); bad["output"]["kind"] = "FINAL"
        bad["audio"]["bed"] = "audio/other.wav"
        (td / "audio/other.wav").write_bytes(
            (td / "audio/bed.wav").read_bytes())
        badp.write_text(json.dumps(bad))
        code, out = run("review-qc/scripts/manifest_check.py",
                        "--manifest", str(badp), "--script", str(script),
                        "--final")
        check("FINAL bed without ledger entry FAIL", code == 1, out)
        (td / "audio/other.wav").unlink()
        catalog = {"catalog": "Atlas Chronicle BGM/SFX assets",
                   "assets": [{
                       "id": "bgm01", "name": "Fixture Bed", "kind": "BGM",
                       "source": "Incompetech",
                       "license": "Creative Commons: By Attribution 4.0",
                       "attribution_required": True,
                       "attribution": "Fixture Bed\nKevin MacLeod "
                                      "(incompetech.com)",
                       "url": "https://incompetech.com/fixture.mp3",
                       "local_file": "audio/bed.wav",
                       "sha256": hashlib.sha256(
                           (td / "audio/bed.wav").read_bytes()).hexdigest(),
                       "status": "verified-provenance; ear verdict pending"}]}
        (td / "catalog.json").write_text(json.dumps(catalog))
        bad = manifest(sha); bad["output"]["kind"] = "FINAL"
        bad["audio"]["credits_manifest"] = "catalog.json"
        badp.write_text(json.dumps(bad))
        code, out = run("review-qc/scripts/manifest_check.py",
                        "--manifest", str(badp), "--script", str(script),
                        "--final")
        check("FINAL real asset-catalog shape PASS", code == 0, out)
        catalog["assets"][0]["license"] = "CC BY-NC 4.0"
        (td / "catalog.json").write_text(json.dumps(catalog))
        code, out = run("review-qc/scripts/manifest_check.py",
                        "--manifest", str(badp), "--script", str(script),
                        "--final")
        check("FINAL catalog NC licence FAIL", code == 1, out)

        # --- Sonnet P1 cheap: FINAL format, burn_in, fase bounds
        for name, mutate in (
                ("FINAL 1280x720",
                 lambda m: m["output"].update(kind="FINAL", width=1280,
                                              height=720)),
                ("font_dir missing", lambda m: m.pop("font_dir")),
                ("images empty non-JN",
                 lambda m: m["acts"][0]["blocks"][0]["lines"][1]
                 .update(images=[])),
                ("burn_in:false outside quote",
                 lambda m: m["acts"][0]["blocks"][0]["lines"][1]
                 .update(burn_in=False)),
                ("ts_sumber estimated FINAL",
                 lambda m: (m["output"].update(kind="FINAL"),
                            m["acts"][0]["blocks"][0]["lines"][1]
                            .update(ts_sumber="estimated"))),
                ("quote fase 99999s",
                 lambda m: m["acts"][1]["blocks"][0]["rel_in"]["fase"][0]
                 .update(selesai_s=100015.0)),
                ("peta_jenis still opening",
                 lambda m: m["acts"][0]["blocks"][0]["rel_in"]
                 .update(peta_jenis="still")),
                ("duration_s != real WAV",
                 lambda m: m["acts"][0]["blocks"][0]["lines"][1]
                 .update(duration_s=4.5))):
            bad = manifest(sha); mutate(bad)
            badp.write_text(json.dumps(bad))
            code, out = run("review-qc/scripts/manifest_check.py",
                            "--manifest", str(badp), "--script",
                            str(script))
            check(f"manifest_check catches {name}", code == 1, out)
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

        # --- Sonnet P0-B: official 02 script fixture through 06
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
            lines, onset = [], 0.0
            for lid, text in texts.items():
                dur = 4.0
                wp = td / f"vo/{lid}.wav"
                with wave.open(str(wp), "wb") as w:
                    w.setnchannels(1); w.setsampwidth(2)
                    w.setframerate(8000)
                    w.writeframes(b"\x00\x00" * int(8000 * dur))
                lines.append({"id": lid, "text": text,
                              "vo_file": f"vo/{lid}.wav",
                              "onset_s": onset, "duration_s": dur,
                              "images": [{"file": "img/a.png",
                                          "kind": "map",
                                          "display": "fullscreen",
                                          "owner": "04",
                                          "fallback_tier": 0}]})
                onset += dur + 0.5
            # duplicate-image rule: give each line its own image file
            for i, ln in enumerate(lines):
                img = td / f"img/off{i}.png"; img.write_bytes(b"x")
                ln["images"][0]["file"] = f"img/off{i}.png"
            off = manifest(hashlib.sha256(
                official.read_bytes()).hexdigest())
            off["acts"] = [{"id": "act-1", "blocks": [
                {"id": "B01", "onset_s": 0.0, "lines": lines}]}]
            offp = td / "official-manifest.json"
            offp.write_text(json.dumps(off))
            code, out = run("review-qc/scripts/manifest_check.py",
                            "--manifest", str(offp), "--script",
                            str(official))
            check("official 02 script (JN/[NAPAS]/suffix/flags/"
                  "Lampiran) PASS in 06", code == 0, out)
            off["acts"][0]["blocks"][0]["lines"] = lines[:-1]
            offp.write_text(json.dumps(off))
            code, out = run("review-qc/scripts/manifest_check.py",
                            "--manifest", str(offp), "--script",
                            str(official))
            check("official script missing line FAIL", code == 1, out)

        # --- Sonnet P1-5/6: qc segments/priming/truncated cue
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
                     "-c:v", "libx264", "-preset",
                     "ultrafast", "-pix_fmt", "yuv420p",
                     "-color_primaries", "bt709", "-color_trc", "bt709",
                     "-colorspace", "bt709", "-r", "30",
                     "-c:a", "aac", "-b:a", "320k", str(media)],
                    capture_output=True, text=True)
                return media if r.returncode == 0 else None

            # measure a sine, then gain it to -16 LUFS for the good file
            probe_wav = td / "probe.wav"
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f",
                            "lavfi", "-i",
                            "sine=frequency=440:sample_rate=48000:d=28",
                            str(probe_wav)], capture_output=True)
            r = subprocess.run(["ffmpeg", "-nostdin", "-i", str(probe_wav),
                                "-af", "ebur128=peak=true", "-f", "null", "-"],
                               capture_output=True, text=True)
            m = re.search(r"I:\s*(-?[\d.]+) LUFS",
                          r.stderr[r.stderr.rfind("Summary:"):])
            gain = -16.0 - float(m.group(1)) if m else None
            good = gen("good.mp4",
                       "testsrc2=size=1920x1080:rate=30",
                       f"sine=frequency=440:sample_rate=48000,"
                       f"volume={gain:.2f}dB") if gain is not None else None
            silent = gen("silent.mp4", "testsrc2=size=1920x1080:rate=30",
                         "anullsrc=channel_layout=stereo:sample_rate=48000")
            black = gen("black.mp4", "color=c=black:size=1920x1080:rate=30",
                        f"sine=frequency=440:sample_rate=48000,"
                        f"volume={gain:.2f}dB") if gain is not None else None
            if not (good and silent and black):
                print("NOT MEASURED media fixtures (ffmpeg generate failed)")
                incomplete = True
            else:
                segs = td / "segments.json"
                segs.write_text(json.dumps(
                    [{"id": "B01", "path": str(good)}, {"id": "B02", "path": str(good)}]))
                code, out = run(qc, "--file", str(good),
                                "--expect", "1920x1080", "--detect",
                                "--srt", str(td / "subs.srt"),
                                "--manifest", str(man),
                                "--script", str(script),
                                "--segments", str(segs))
                check("qc good media -16 LUFS exit 0", code == 0, out)
                code, out = run(qc, "--file", str(good),
                                "--expect", "1920x1080", "--detect",
                                "--srt", str(td / "subs.srt"),
                                "--manifest", str(man),
                                "--script", str(script),
                                "--segments", str(td / "seg-empty.json"))
                check("qc segments [] FAIL (never PASS)", code == 1, out)
                code, out = run(qc, "--file", str(good),
                                "--expect", "1920x1080")
                check("qc file without --detect/--srt = exit 3",
                      code == 3 and "NOT MEASURED" in out, out)
                code, out = run(qc, "--file", str(silent),
                                "--expect", "1920x1080", "--detect",
                                "--srt", str(td / "subs.srt"),
                                "--manifest", str(man),
                                "--script", str(script),
                                "--segments", str(segs))
                check("qc digital silence FAIL (loudness -inf)",
                      code == 1 and "FAIL loudness-I" in out, out)
                code, out = run(qc, "--file", str(black),
                                "--expect", "1920x1080", "--detect",
                                "--srt", str(td / "subs.srt"),
                                "--manifest", str(man),
                                "--script", str(script),
                                "--segments", str(segs))
                check("qc black video FAIL (blackdetect)",
                      code == 1 and "FAIL blackdetect" in out, out)
    if FAILURES:
        print("FAIL fixtures:", ", ".join(FAILURES))
        return 1
    if incomplete:
        print("INCOMPLETE fixtures (media NOT MEASURED)")
        return 3
    print("PASS fixtures (good PASS, bad paths caught)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
