#!/usr/bin/env python3
"""Fixtures: good path must PASS, every bad path must be caught.

The good tree uses the REAL cross-stage contracts and the 01
template shape as written: PROLOG + [NAPAS], Blok 1 closing with
its JN summary line, then the act-boundary markers in template
order ([NAPAS — hening 3 s] then [QUOTE 7 s — ...]), then Blok 2.
The JN stays a line of the finished block in the script/manifest
while Blok 2's rel_in.jn_line_id points back at it and its jn fase
covers the JN interval (JN spoken over rail movement); the silence
and quote fase then cover their own sub-gaps in marker order. The
VO manifest is written by the real 02 vo_manifest.py from the
script + WAVs (kata_ts injected after, as the ASR step would).
05 credits ledger aset[] and 06 asset catalog assets[] are both
judged by 06 ledger_check.py; 06 cues.json asset_id link.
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
    r = subprocess.run([sys.executable, "-X", "utf8", "-I", str(ROOT / script), *args],
                       capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def check(name, cond, detail=""):
    COUNT[0] += 1
    print(("PASS" if cond else "FAIL"), name, detail if not cond else "")
    if not cond:
        FAILURES.append(name)


SCRIPT = """# Script: Fixture — locked
STATUS: LOCKED BY SKIPPER 2026-12-25
## PROLOG
- **P01** [TAHUN: 1251–1264] — This is the story of the years 1251 to 1264.
- **[NAPAS]**
## BABAK I — 1251–1258 · Opening
### Blok 1 — Baghdad · visit I (1251–1258)
- **B1-01** [TAHUN: 1251; aksen=barons] — In Baghdad, Badr al-Din Lu'lu' taxed his own barons, because the crusade had emptied his treasury.
- **JN1** [TAHUN: 1258] — Ceremony ended; the river ran black.
- **[NAPAS — hening 3 s]**
- **[QUOTE 7 s — Fixture Source, edition, page: "A verified quote"]**
## BABAK II — 1258–1264 · Closing
### Blok 2 — Egypt · visit I (1260)
- **B2-01** [TAHUN: 1260] — In Cairo, the riders gathered for the storm.
- **[Layar gelap]**
## Lampiran A
- **B9-99** — Appendix line that must never be read as VO.
"""

ATTRIBUTION = ("Fixture Bed\nKevin MacLeod (incompetech.com)\n"
               "Licensed under Creative Commons: By Attribution 4.0\n"
               "https://creativecommons.org/licenses/by/4.0/")


def kata_ts_fixture():
    words = ("In Baghdad, Badr al-Din Lu'lu' taxed his own barons, "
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
    # Timeline (01 template shape): P01 0-3, [NAPAS] 2.5 -> Blok 1
    # transition gerak 3-5.5, B1-01 5.5-11.5, JN1 12-15 spoken over
    # Blok 2's rail (jn fase 12-15, destination onset 12), then the
    # act-boundary sub-gaps in marker order: silence 15-18, quote
    # 18-25, B2-01 25-29. JN1 pause_after_s = 3+7 = 10.
    return {
        "schema": "assembly-manifest/1", "episode": "fixture",
        "script_sha256": script_sha,
        "format_file": "format.json", "font_dir": "fonts",
        "vo_manifest": "vo-manifest.json",
        "subtitle_names": ["Badr al-Din Lu'lu'"],
        # lima vonis terkunci 2026-12-28: fps 24, jalur
        # render_frame_peta.py, burn-in 07-assembly, segmen
        # 05 bersih subtitle, mask TEST/banner UJI.
        "jalur_renderer": "render_frame_peta.py",
        "subtitle_dibakar_di": "07-assembly",
        "subtitle_terbakar": False,
        "status_kunci": {"mask": "TEST", "banner": "UJI"},
        "output": {"width": 1920, "height": 1080, "fps": 24,
                   "kind": "ANIMATIC"},
        "acts": [
            {"id": "act-1", "title": "Act One",
             "chapter_title": "The Fixture Opens (1251)",
             "blocks": [
                 {"id": "PROLOG", "heading": "PROLOG",
                  "onset_s": 0.0,
                  "lines": [
                      {"id": "P01",
                       "text": "This is the story of the years 1251 to 1264.",
                       "vo_file": "vo/P01.wav", "onset_s": 0.0,
                       "duration_s": 3.0, "pause_after_s": 2.5,
                       "images": [img("img/a.png")]}]},
                 {"id": "B01",
                  "heading": "Blok 1 — Baghdad · visit I (1251–1258)",
                  "onset_s": 3.0,
                  "rel_in": {
                      "background": "rel/bg.png", "rel": "rel/rail.png",
                      "script": "Opening description from script",
                      "still": "rel/still.png", "map": "rel/map.png",
                      "peta_jenis": "world",
                      "fase": [
                          {"nama": "rail-move", "mulai_s": 3.0,
                           "selesai_s": 5.5, "jenis": "gerak"}]},
                  "lines": [
                      {"id": "B1-01",
                       "text": "In Baghdad, Badr al-Din Lu'lu' taxed his own barons, because the crusade had emptied his treasury.",
                       "vo_file": "vo/B1-01.wav", "onset_s": 5.5,
                       "duration_s": 6.0, "pause_after_s": 0.0,
                       "kata_ts": kata_ts_fixture(),
                       "images": [dict(img("img/b.png"),
                                       kind="still")]},
                      {"id": "JN1",
                       "text": "Ceremony ended; the river ran black.",
                       "vo_file": "vo/JN1.wav", "onset_s": 12.0,
                       "duration_s": 3.0, "pause_after_s": 10.0,
                       "images": []}]}]},
            {"id": "act-2", "title": "Act Two",
             "chapter_title": "The Fixture Closes (1264)",
             "blocks": [
                 {"id": "B02",
                  "heading": "Blok 2 — Egypt · visit I (1260)",
                  "onset_s": 12.0,
                  "rel_in": {
                      "background": "rel/bg.png", "rel": "rel/rail.png",
                      "script": "Closing description",
                      "still": "rel/still2.png", "map": "rel/map.png",
                      "peta_jenis": "world", "jn_line_id": "JN1",
                      "fase": [
                          {"nama": "rail-jn", "mulai_s": 12.0,
                           "selesai_s": 15.0, "jenis": "jn"},
                          {"nama": "hening", "mulai_s": 15.0,
                           "selesai_s": 18.0, "jenis": "silence"},
                          {"nama": "quote", "mulai_s": 18.0,
                           "selesai_s": 25.0, "jenis": "quote",
                           "quote": "A verified quote"}]},
                  "lines": [
                      {"id": "B2-01",
                       "text": "In Cairo, the riders gathered for the storm.",
                       "vo_file": "vo/B2-01.wav", "onset_s": 25.0,
                       "duration_s": 4.0, "pause_after_s": 0.0,
                       "images": [dict(img("img/c.png"),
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


GATE_NAMES = ("shotplan_check", "constraint_check", "state_check",
              "sync_check", "layout_check", "effect_check",
              "cue_check", "manifest_audit")


def gate_entries():
    return [{"nama": n, "laporan": f"gates/{n}.txt",
             "sha256": hashlib.sha256(
                 f"PASS {n}\n".encode()).hexdigest(),
             "hasil": "PASS"} for n in GATE_NAMES]


def waktu_bukti(blok):
    sys.path.insert(0, str(ROOT / "review-qc" / "scripts"))
    from assembly_qc import waktu_bukti as w
    return w(blok)


def final_manifest(script_sha):
    m = manifest(script_sha)
    m["output"]["kind"] = "FINAL"
    m["gate_inputs"] = {n: f"gates/{n}.txt" for n in GATE_NAMES
                        if n != "cue_check"}
    m["gate_inputs"]["asset_manifest"] = "gates/assets.json"
    return m


# Matriks lama menguji manifest_check sendiri, bukan delapan pemeriksa
# hulu: pemeriksa diganti stub exit 0 lewat pembungkus khusus tes.
# Pemeriksa asli diuji di bagian "gate dijalankan sendiri".
def tulis_pembungkus(td):
    (td / "stub_gate.py").write_text("print('stub PASS')\n",
                                     encoding="utf-8", newline="\n")
    w = td / "mc_stub.py"
    w.write_text(
        "import pathlib, sys\n"
        f"sys.path.insert(0, {str(ROOT / 'review-qc' / 'scripts')!r})\n"
        "import manifest_check as mc\n"
        "stub = str(pathlib.Path(__file__).with_name('stub_gate.py'))\n"
        "mc.GATE_SCRIPTS = {n: stub for n in mc.GATE_SCRIPTS}\n"
        "sys.exit(mc.main())\n", encoding="utf-8", newline="\n")
    return str(w)


def uji_gate_asli(td, sha, probe_asli):
    """Gate FINAL dijalankan dengan pemeriksa ASLI."""
    def hasil():
        d = json.loads((td / "bad.gate-results.json").read_text(
            encoding="utf-8"))
        return {g["nama"]: g["hasil"] for g in d["gates"]}

    def palsu():
        m = final_manifest(sha)
        del m["gate_inputs"]
        m["gates"] = gate_entries()
        return m

    probe_asli("gates[] palsu semua PASS tetap gagal --final", palsu(), 3,
               "belum lengkap")
    h = hasil()
    check("gates[] palsu: cue_check jalan sendiri, sisanya BELUM LENGKAP",
          h.pop("cue_check") == "PASS"
          and set(h.values()) == {"BELUM LENGKAP"}, str(h))
    m = palsu(); m["gate_inputs"] = {"state_check": "gates/tak-ada.json"}
    probe_asli("input gate hilang = belum lengkap", m, 3,
               "gate_inputs.state_check tidak ada")
    (td / "gates/effects.json").write_text(json.dumps({"effects": [
        {"id": "e1", "kind": "route-draw", "trigger_word": "Baghdad",
         "duration_s": 1.6, "data": {"route": "x"}}]}), encoding="utf-8")
    (td / "gates/states-bad.json").write_text(json.dumps(
        {"states": [{"id": "s1", "kind": "bukan", "block": "B1"}]}),
        encoding="utf-8")
    (td / "gates/rects.json").write_text(json.dumps(
        {"frame": [1920, 1080], "rects": [
            {"id": "a", "kind": "label", "x": 200, "y": 200, "w": 50,
             "h": 20}]}), encoding="utf-8")
    m = palsu(); m["gate_inputs"] = {
        "effect_check": "gates/effects.json",
        "state_check": "gates/states-bad.json",
        "layout_check": "gates/rects.json"}
    probe_asli("pemeriksa asli FAIL menahan --final", m, 1,
               "gate state_check FAIL")
    h = hasil()
    check("hasil direkam: PASS / FAIL / NOT MEASURED dibedakan",
          h["effect_check"] == "PASS" and h["state_check"] == "FAIL"
          and h["layout_check"] == "BELUM LENGKAP", str(h))
    m = manifest(sha)
    m["gates"] = gate_entries(); m["gates"][0]["hasil"] = "FAIL"
    probe_asli("ANIMATIC tetap membaca gates[] tertulis", m, 1,
               "hasil FAIL")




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
    (td / "script.md").write_text(SCRIPT, encoding="utf-8", newline="\n")
    sha = hashlib.sha256(SCRIPT.encode()).hexdigest()
    (td / "format.json").write_text(json.dumps({"subtitles": {
        "font": "Alegreya", "font_size": 41, "text_color": "#262626",
        "plaque_color": "#E8DCC0", "outline_px": 6, "margin_lr_px": 40,
        "margin_v_px": 51, "alignment": 2,
        "card": {"font_file": "Alegreya.ttf", "font_px": 28,
                 "height_px": 56, "line_gap_px": 6, "radius_px": 12,
                 "pad_total_px": 60, "bottom_px": 51, "outline_px": 2,
                 "shadow_offset_px": [4, 5]},
        "border_color": "#8A6A3B", "shadow_color": "#3E2C1C"}}), encoding="utf-8", newline="\n")
    (td / "fonts").mkdir(exist_ok=True)
    shutil.copy(ROOT.parents[1] / "03-raw-asset/typography/result/font/"
                "alegreya/Alegreya.ttf", td / "fonts/Alegreya.ttf")
    for rel in ("fonts/x.ttf", "rel/bg.png", "rel/rail.png",
                "rel/still.png", "rel/still2.png", "rel/map.png",
                "img/a.png", "img/b.png", "img/c.png", "img/d.png",
                "evidence/PROLOG.png", "evidence/B01.png",
                "evidence/B02.png"):
        p = td / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b"fixture-" + rel.encode())  # distinct content
    # VO manifest written by the REAL 02 writer from script + WAVs;
    # kata_ts injected into B1-01 afterwards, as the ASR step would.
    for lid, dur in (("P01", 3.0), ("B1-01", 6.0), ("JN1", 3.0),
                     ("B2-01", 4.0)):
        write_wav(td / f"vo/{lid}.wav", dur)
    vo_writer = (ROOT.parents[1] / "02-voice-over" / "vo-production"
                 / "creator" / "scripts" / "vo_manifest.py")
    r = subprocess.run(
        [sys.executable, "-X", "utf8", "-I", str(vo_writer), "--naskah",
         str(td / "script.md"), "--vo-dir", str(td / "vo"),
         "--bahasa", "en", "--speed", "92", "--napas-dtk", "2.5",  # plain [NAPAS]: explicit since vo-production 0.9.0
         "--batch-id", "fixture-batch",
         "--keluar", str(td / "vo-manifest.json")],
        capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise RuntimeError(f"02 vo_manifest.py failed: {r.stdout}{r.stderr}")
    vo = json.loads((td / "vo-manifest.json").read_text(encoding="utf-8"))
    for u in vo["unit"]:
        if u["id_baris"] == "B1-01":
            u["kata_ts"] = kata_ts_fixture()
    (td / "vo-manifest.json").write_text(json.dumps(vo), encoding="utf-8", newline="\n")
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
         "atribusi": "", "dipakai_di": "B1-01", "status": "jelas",
         "catatan": f"file=sfx.wav sha256={asha('audio/sfx.wav')}"}]}), encoding="utf-8", newline="\n")
    (td / "cues.json").write_text(json.dumps([
        {"id": "C01", "anchor": "B1-01", "trigger": "map zoom starts",
         "kind": "SFX", "description": "soft whoosh",
         "asset_id": "sfx01", "family": "whoosh"}]), encoding="utf-8", newline="\n")
    (td / "sfx_cues.json").write_text(json.dumps(
        {"fps": 24, "cues": [{"id": "C01", "frame": 108}]}), encoding="utf-8", newline="\n")
    (td / "description.txt").write_text(
        "Fixture description.\n\n" + ATTRIBUTION + "\n", encoding="utf-8", newline="\n")
    (td / "credit-card.txt").write_text("Music\n" + ATTRIBUTION + "\n", encoding="utf-8", newline="\n")
    (td / "gates").mkdir(exist_ok=True)
    (td / "gates/assets.json").write_text("[]", encoding="utf-8")
    for n in GATE_NAMES:
        gp = td / f"gates/{n}.txt"; gp.parent.mkdir(parents=True, exist_ok=True)
        gp.write_text(f"PASS {n}\n", encoding="utf-8", newline="\n")
    man = td / "assembly-manifest.json"
    man.write_text(json.dumps(manifest(sha)), encoding="utf-8", newline="\n")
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
        mc = tulis_pembungkus(td)
        mc_asli = "review-qc/scripts/manifest_check.py"

        def probe(name, m, expect, needle=None, script_arg=True,
                  skrip=None):
            p = td / "bad.json"
            p.write_text(json.dumps(m), encoding="utf-8", newline="\n")
            args = ["--manifest", str(p)]
            if script_arg:
                args += ["--script", str(script)]
            code, out = run(skrip or mc, *args)
            ok = code == expect and (needle is None or needle in out)
            check(name, ok, f"exit {code} want {expect}\n{out}")

        uji_gate_asli(td, sha, lambda *a: probe(*a, skrip=mc_asli))

        # --- good paths
        code, out = run(mc, "--manifest", str(man),
                        "--script", str(script))
        check("manifest_check good PASS", code == 0, out)
        probe("FINAL good PASS (ledger+placement+VO binding)",
              final_manifest(sha), 0, "RESULT PASS")
        # --- FINAL blok [Skipper 2027-01-01]: satu blok lengkap
        def blok_final(*ids):
            m = final_manifest(sha)
            m["cakupan"] = "blok"
            for a in m["acts"]:
                a["blocks"] = [b for b in a["blocks"] if b["id"] in ids]
            m["acts"] = [a for a in m["acts"] if a["blocks"]]
            return m
        probe("FINAL blok satu blok lengkap PASS", blok_final("PROLOG"), 0,
              "RESULT PASS")
        probe("FINAL blok dua blok FAIL", blok_final("PROLOG", "B01"), 1,
              "tepat satu blok")
        m = blok_final("PROLOG"); del m["cakupan"]
        probe("FINAL satu blok tanpa cakupan blok FAIL", m, 1)
        m = blok_final("B01"); del m["acts"][0]["blocks"][0]["lines"][0]
        probe("FINAL blok baris hilang FAIL", m, 1, "B1-01")
        m = blok_final("PROLOG"); m["output"]["kind"] = "ANIMATIC"
        probe("cakupan blok non-FINAL FAIL", m, 1, "hanya untuk")

        # --- lima vonis terkunci 2026-12-28 07:03
        m = final_manifest(sha); m["output"]["fps"] = 30
        probe("vonis1 FINAL fps 30 FAIL", m, 1, "lima_vonis")
        m = final_manifest(sha)
        m["jalur_renderer"] = "block_engine.py"
        probe("vonis2 jalur engine v1 FAIL", m, 1, "lima_vonis")
        m = final_manifest(sha)
        m["subtitle_dibakar_di"] = "05-video-creator"
        probe("vonis3 burn-in bukan 07 FAIL", m, 1, "lima_vonis")
        m = final_manifest(sha); m["subtitle_terbakar"] = True
        probe("vonis3 segmen 05 subtitle terbakar non-UJI FAIL",
              m, 1, "lima_vonis")
        m = final_manifest(sha)
        m["subtitle_terbakar"] = True; m["mode_uji"] = True
        probe("vonis3 pratinjau mode_uji PASS", m, 0, "RESULT PASS")
        m = final_manifest(sha)
        m["status_kunci"] = {"mask": "terkunci", "banner": "locked"}
        probe("vonis5 mask/banner klaim terkunci FAIL", m, 1,
              "lima_vonis")
        m = final_manifest(sha)
        m["acts"][1]["blocks"][0]["rel_in"]["fase"].append(
            {"nama": "hening liar", "mulai_s": 25.0, "selesai_s": 28.0,
             "jenis": "silence"})
        probe("silence fase without script marker FAIL", m, 1,
              "no script silence marker")
        code, out = run(mc, "--manifest", str(man))
        check("manifest_check no script = exit 3 NOT MEASURED",
              code == 3 and "NOT MEASURED" in out, out)

        # --- P0-1 fake quote fase / burn_in:false
        m = final_manifest(sha)
        m["acts"][0]["blocks"][1]["lines"][0]["burn_in"] = False
        probe("P0-1 burn_in:false on ordinary line FAIL", m, 1,
              "does not overlap a quote fase")
        m = final_manifest(sha)
        fase = m["acts"][1]["blocks"][0]["rel_in"]["fase"]
        fase[2].update(mulai_s=500.0, selesai_s=507.0)
        probe("P0-1 quote fase at t=500 FAIL", m, 1,
              "outside the block span")
        m = final_manifest(sha)
        m["acts"][1]["blocks"][0]["rel_in"]["fase"][2]["quote"] = \
            "An invented quote"
        probe("P1-2 quote text != script [QUOTE] FAIL", m, 1,
              "!= any script")

        # --- P0-2 kata_ts / ts_sumber per word (02 contract)
        m = final_manifest(sha)
        for k in m["acts"][0]["blocks"][1]["lines"][0]["kata_ts"]:
            k["ts_sumber"] = "estimated"
        probe("P0-2 kata_ts estimated FINAL FAIL", m, 1, "estimated")
        m = final_manifest(sha)
        del m["acts"][0]["blocks"][1]["lines"][0]["kata_ts"]
        # VO manifest still carries kata_ts; remove binding source too
        m["vo_manifest"] = "vo-manifest-nokata.json"
        vo = json.loads((td / "vo-manifest.json").read_text(encoding="utf-8"))
        for u in vo["unit"]:
            u["kata_ts"] = None
        (td / "vo-manifest-nokata.json").write_text(json.dumps(vo), encoding="utf-8", newline="\n")
        probe("P0-2 kata_ts missing on tagged line FINAL FAIL", m, 1,
              "tagged words")
        m = final_manifest(sha)
        m["acts"][0]["blocks"][1]["lines"][0]["ts_sumber"] = "estimated"
        probe("P0-2 line-level ts_sumber invented shape FAIL", m, 1,
              "per word")
        m = final_manifest(sha)
        m["acts"][0]["blocks"][1]["lines"][0]["kata_ts"][0][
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
        m["acts"][0]["blocks"][0]["lines"][0]["onset_s"] = 5.5
        m["acts"][0]["blocks"][1]["lines"][0]["onset_s"] = 0.0
        probe("P1-1 swapped line onsets FAIL", m, 1, "onset order")
        m = final_manifest(sha)
        blk = m["acts"][1]["blocks"][0]
        blk["lines"][0]["onset_s"] = 15.5
        probe("P1-2 directed hening+quote 10s mapped to 0.5s FAIL",
              m, 1, "directed pause")
        m = final_manifest(sha)
        m["acts"][0]["blocks"][1]["rel_in"]["fase"].append(
            {"nama": "hening", "mulai_s": 6.0, "selesai_s": 9.0,
             "jenis": "silence"})
        probe("P1-2 silence fase overlapping VO FAIL", m, 1,
              "silence fase")
        m = final_manifest(sha)
        m["acts"][0]["blocks"][1]["lines"][0]["onset_s"] = float("nan")
        probe("P2 NaN onset FAIL", m, 1, "non-finite")

        # --- P1-3 VO manifest binding
        m = final_manifest(sha)
        del m["vo_manifest"]
        probe("P1-3 FINAL without VO manifest = exit 3", m, 3,
              "VO manifest binding")
        vo = json.loads((td / "vo-manifest.json").read_text(encoding="utf-8"))
        vo["unit"][1]["berkas"] = "P01.wav"
        vo["unit"][1]["sha256"] = vo["unit"][0]["sha256"]
        (td / "vo-manifest-swapped.json").write_text(json.dumps(vo), encoding="utf-8", newline="\n")
        m = final_manifest(sha)
        m["vo_manifest"] = "vo-manifest-swapped.json"
        probe("P1-3 swapped VO WAV (berkas/sha) FAIL", m, 1, "berkas")

        # --- P1-4 image gate
        m = final_manifest(sha)
        del m["acts"][0]["blocks"][0]["lines"][0]["images"][0][
            "fallback_tier"]
        probe("P1-4 fallback_tier missing FAIL", m, 1, "missing")
        m = final_manifest(sha)
        m["acts"][0]["blocks"][1]["lines"][0]["images"][0].update(
            fallback_tier=1)
        probe("fallback_tier>0 FAIL", m, 1, "fallback_tier")
        (td / "img/a-copy.png").write_bytes((td / "img/a.png").read_bytes())
        m = final_manifest(sha)
        m["acts"][0]["blocks"][1]["lines"][0]["images"][0]["file"] = \
            "img/a-copy.png"
        probe("P1-4 duplicate image content, renamed, FAIL", m, 1,
              "duplicate image content")
        m = final_manifest(sha)
        m["acts"][0]["blocks"][1]["lines"][0]["images"] = []
        probe("images empty non-JN FAIL", m, 1, "images empty")
        m = final_manifest(sha)
        m["acts"][1]["blocks"][0]["rel_in"].pop("map")
        probe("missing Rel map FAIL", m, 1, "Rel input map")
        m = final_manifest(sha)
        m["acts"][1]["blocks"][0]["rel_in"].update(jn_line_id="JN9")
        probe("jn_line_id dangling FAIL", m, 1, "jn_line_id")
        m = final_manifest(sha)
        m["acts"][0]["blocks"][1]["lines"][0]["text"] = \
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
        m["acts"][1]["blocks"][0]["rel_in"]["fase"][2].update(
            selesai_s=100025.0)
        probe("quote fase 99999s FAIL", m, 1, "quote fase")
        m = manifest(sha)
        m["acts"][0]["blocks"][1]["rel_in"].update(peta_jenis="still")
        probe("peta_jenis still opening WARN [TEST pending], "
              "does not hold", m, 0, "TEST pending")
        m = final_manifest(sha)
        m["acts"][0]["blocks"][1]["lines"][0]["duration_s"] = 6.5
        probe("duration_s != real WAV FAIL", m, 1, "real WAV")

        # --- JN over rail + hening/quote sub-gaps (01 template)
        m = final_manifest(sha)
        del m["acts"][1]["blocks"][0]["rel_in"]["jn_line_id"]
        probe("JN summary not referenced by destination Rel FAIL",
              m, 1, "not referenced")
        m = final_manifest(sha)
        m["acts"][1]["blocks"][0]["rel_in"]["fase"][0].update(
            jenis="zoom")
        probe("JN not preceded by rail movement FAIL", m, 1,
              "not preceded by rail movement")
        m = final_manifest(sha)
        m["acts"][1]["blocks"][0]["rel_in"]["fase"][0].update(
            selesai_s=13.5)
        # [user 2027-01-01] boleh berlanjut di atas gambar diam
        probe("rail movement then held still mid-JN PASS", m, 0, "")
        m = final_manifest(sha)
        m["acts"][1]["blocks"][0]["onset_s"] = 13.0
        probe("destination onset after JN onset FAIL", m, 1,
              "starts after JN")
        m = final_manifest(sha)
        del m["acts"][1]["blocks"][0]["rel_in"]["fase"][1]
        probe("hening 3s without silence fase FAIL", m, 1,
              "silence fase covering")
        m = final_manifest(sha)
        del m["acts"][1]["blocks"][0]["rel_in"]["fase"][2]
        probe("quote 7s without quote fase FAIL", m, 1,
              "quote fase covering")
        m = final_manifest(sha)
        fase = m["acts"][1]["blocks"][0]["rel_in"]["fase"]
        fase[1].update(mulai_s=22.0, selesai_s=25.0)
        fase[2].update(mulai_s=15.0, selesai_s=22.0)
        fase[1], fase[2] = fase[2], fase[1]
        probe("quote before hening (marker order swapped) FAIL",
              m, 1, "fase covering")
        m = final_manifest(sha)
        jn = m["acts"][0]["blocks"][1]["lines"].pop()
        m["acts"][1]["blocks"][0]["lines"].insert(0, jn)
        probe("JN moved into destination block FAIL (script "
              "membership)", m, 1, "!= script headings")

        # --- P0-4 audio coverage
        m = final_manifest(sha)
        del m["audio"]["room_tone"]
        probe("no room_tone in FINAL passes", m, 0)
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
            {"fps": 24, "cues": [{"id": "C99", "frame": 10,
                                  "file": "audio/unlinked.wav"}]}), encoding="utf-8", newline="\n")
        write_wav(td / "audio/unlinked.wav", 1.0)
        m = final_manifest(sha)
        m["audio"]["sfx_cues"] = "sfx_cues-unlinked.json"
        probe("P0-4 SFX file without ledger entry FAIL", m, 1,
              "no ledger")
        (td / "audio/unlinked.wav").unlink()
        (td / "sfx_cues-nolink.json").write_text(json.dumps(
            {"fps": 24, "cues": [{"id": "C01", "frame": 108}]}), encoding="utf-8", newline="\n")
        (td / "cues-noasset.json").write_text(json.dumps([
            {"id": "C01", "anchor": "B1-01", "kind": "SFX",
             "description": "whoosh", "empty_reason": "not searched"}]), encoding="utf-8", newline="\n")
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
             "sha256": "0" * 64}]}), encoding="utf-8", newline="\n")
        m = final_manifest(sha)
        m["audio"]["credits_manifest"] = "credits-invented.json"
        probe("FINAL invented assets[] shape FAIL", m, 1)
        unclear = json.loads((td / "credits.json").read_text(encoding="utf-8"))
        unclear["aset"][0]["status"] = "belum-jelas"
        (td / "credits-unclear.json").write_text(json.dumps(unclear), encoding="utf-8", newline="\n")
        m = final_manifest(sha)
        m["audio"]["credits_manifest"] = "credits-unclear.json"
        probe("FINAL ledger status belum-jelas FAIL", m, 1,
              "ledger_check")
        m = final_manifest(sha)
        del m["audio"]["description"], m["audio"]["credit_card"]
        probe("P1-6 FINAL without description/credit-card = exit 3",
              m, 3, "attribution placement")
        (td / "description-bare.txt").write_text("No credits here.\n", encoding="utf-8", newline="\n")
        m = final_manifest(sha)
        m["audio"]["description"] = "description-bare.txt"
        probe("P1-6 attribution missing in description FAIL", m, 1,
              "ledger_check")

        # --- P0-3 catalog path through ledger_check
        def catalog_probe(name, mutate, expect, needle=None):
            cat = catalog(td)
            mutate(cat)
            (td / "catalog.json").write_text(json.dumps(cat), encoding="utf-8", newline="\n")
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
        ass = (td / "subs.ass").read_text(encoding="utf-8")
        srt = (td / "subs.srt").read_text(encoding="utf-8")
        check("ASS plaque colour BGR &H00C0DCE8", "&H00C0DCE8" in ass, ass)
        check("ASS OutlineColour in Format", "OutlineColour" in ass)
        check("JN line subtitled over the rail (ASS + SRT)",
              "river ran black" in srt
              and "river ran black" in ass)
        check("multi-word name not split across lines",
              all("Badr al-Din" not in ln or "Lu'lu'" in ln
                  for ln in srt.splitlines()))
        bad = manifest(sha)
        bad["acts"][0]["blocks"][1]["lines"][0]["burn_in"] = False
        badp = td / "bad.json"; badp.write_text(json.dumps(bad), encoding="utf-8", newline="\n")
        code, out = run("creator/scripts/build_subtitles.py",
                        "--manifest", str(badp),
                        "--ass", str(td / "y.ass"), "--srt", str(td / "y.srt"))
        check("P0-1 builder burn_in:false ordinary line FAIL",
              code == 1 and "does not overlap" in out, out)
        bad = manifest(sha)
        bad["acts"][1]["blocks"][0]["lines"][0]["burn_in"] = False
        bad["acts"][1]["blocks"][0]["rel_in"]["fase"][2].update(
            mulai_s=500.0, selesai_s=507.0)
        badp.write_text(json.dumps(bad), encoding="utf-8", newline="\n")
        code, out = run("creator/scripts/build_subtitles.py",
                        "--manifest", str(badp),
                        "--ass", str(td / "y.ass"), "--srt", str(td / "y.srt"))
        check("P0-1 builder fake quote fase t=500 FAIL", code == 1, out)
        nofmt = manifest(sha)
        del nofmt["format_file"]
        nofmtp = td / "nofmt.json"
        nofmtp.write_text(json.dumps(nofmt), encoding="utf-8", newline="\n")
        code, out = run("creator/scripts/build_subtitles.py",
                        "--manifest", str(nofmtp),
                        "--ass", str(td / "x.ass"), "--srt", str(td / "x.srt"))
        check("build_subtitles no format_file = exit 2", code == 2, out)
        alloff = manifest(sha)
        for act in alloff["acts"]:
            for blk in act["blocks"]:
                for ln in blk["lines"]:
                    ln["burn_in"] = False
        badp.write_text(json.dumps(alloff), encoding="utf-8", newline="\n")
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
        badp.write_text(json.dumps(bad), encoding="utf-8", newline="\n")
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
        (td / "empty.srt").write_text("", encoding="utf-8", newline="\n")
        code, out = run(qc, "--srt", str(td / "empty.srt"),
                        "--manifest", str(man), "--script", str(script))
        check("qc empty SRT FAIL", code == 1, out)
        (td / "garbage.srt").write_text("not a subtitle at all\n", encoding="utf-8", newline="\n")
        code, out = run(qc, "--srt", str(td / "garbage.srt"),
                        "--manifest", str(man), "--script", str(script))
        check("qc garbage SRT FAIL", code == 1, out)
        (td / "shifted.srt").write_text(shift_srt(srt, 6000), encoding="utf-8", newline="\n")
        code, out = run(qc, "--srt", str(td / "shifted.srt"),
                        "--manifest", str(man), "--script", str(script))
        check("qc shifted SRT FAIL (timing vs onset)", code == 1, out)
        zero = re.sub(r"(--> )(\d\d:\d\d:\d\d,\d{3})",
                      lambda m: m.group(1) + "00:00:01,000", srt, count=1)
        (td / "zero.srt").write_text(zero, encoding="utf-8", newline="\n")
        code, out = run(qc, "--srt", str(td / "zero.srt"),
                        "--manifest", str(man), "--script", str(script))
        check("qc zero-duration cue FAIL", code == 1, out)
        lower = srt.replace("Baghdad", "baghdad")
        (td / "lower.srt").write_text(lower, encoding="utf-8", newline="\n")
        code, out = run(qc, "--srt", str(td / "lower.srt"),
                        "--manifest", str(man), "--script", str(script))
        check("qc lost capital FAIL (no .lower())", code == 1, out)
        bad = manifest(sha)
        bad["acts"][0]["blocks"][1]["lines"][0]["text"] = \
            "Baghdad was something else entirely."
        badp.write_text(json.dumps(bad), encoding="utf-8", newline="\n")
        code, out = run(qc, "--srt", str(td / "subs.srt"),
                        "--manifest", str(badp), "--script", str(script))
        check("qc manifest text != locked script FAIL", code == 1, out)
        (td / "seg-empty.json").write_text("[]", encoding="utf-8", newline="\n")
        code, out = run(qc, "--srt", str(td / "subs.srt"),
                        "--manifest", str(man), "--script", str(script),
                        "--aac-priming-s", "100")
        check("qc priming 100s = exit 2", code == 2, out)
        trunc = re.sub(r"(--> )00:00:03,000", r"\g<1>00:00:02,000",
                       srt, count=1)
        (td / "trunc.srt").write_text(trunc, encoding="utf-8", newline="\n")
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
                     "onset_s": 22.5,
                     "rel_in": dict(rel("rel/still3.png", [
                         {"nama": "rail-jn", "mulai_s": 22.5,
                          "selesai_s": 26.5, "jenis": "jn"},
                         {"nama": "hening", "mulai_s": 26.5,
                          "selesai_s": 29.5, "jenis": "silence"}]),
                         jn_line_id="JN1"),
                     "lines": lines[5:7]}]}]
            offp = td / "official-manifest.json"
            offp.write_text(json.dumps(off), encoding="utf-8", newline="\n")
            code, out = run(mc, "--manifest", str(offp),
                            "--script", str(official))
            check("official 02 script (headings/JN/[NAPAS]/suffix/"
                  "flags/Lampiran) PASS in 06", code == 0, out)
            off["acts"][0]["blocks"] = [
                {"id": "PROLOG", "heading": "PROLOG", "onset_s": 0.0,
                 "lines": lines}]
            off["acts"] = off["acts"][:1]
            offp.write_text(json.dumps(off), encoding="utf-8", newline="\n")
            code, out = run(mc, "--manifest", str(offp),
                            "--script", str(official))
            check("official script merged into one block FAIL",
                  code == 1 and "script headings" in out, out)

        # --- media cases
        if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
            print("NOT MEASURED media fixtures (ffmpeg/ffprobe absent)")
            incomplete = True
        else:
            def gen(name, vsrc, asrc, dur=32):
                media = td / name
                r = subprocess.run(
                    ["ffmpeg", "-nostdin", "-v", "error",
                     "-f", "lavfi", "-i", vsrc,
                     "-f", "lavfi", "-i", asrc,
                     "-t", str(dur), "-vf",
                     "format=yuv420p,setparams=range=tv:"
                     "color_primaries=bt709:color_trc=bt709:"
                     "colorspace=bt709",
                     "-c:v", "libx264", "-preset", "ultrafast", "-crf", "32",
                     "-pix_fmt", "yuv420p",
                     "-color_primaries", "bt709", "-color_trc", "bt709",
                     "-colorspace", "bt709", "-r", "24",
                     "-c:a", "aac", "-b:a", "320k", str(media)],
                    capture_output=True, text=True, encoding="utf-8")
                return media if r.returncode == 0 else None

            probe_wav = td / "probe.wav"
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f",
                            "lavfi", "-i",
                            "sine=frequency=440:sample_rate=48000:d=32",
                            str(probe_wav)], capture_output=True)
            r = subprocess.run(["ffmpeg", "-nostdin", "-i", str(probe_wav),
                                "-af", "ebur128=peak=true", "-f", "null",
                                "-"], capture_output=True, text=True, encoding="utf-8")
            m = re.search(r"I:\s*(-?[\d.]+) LUFS",
                          r.stderr[r.stderr.rfind("Summary:"):])
            gain = -16.0 - float(m.group(1)) if m else None
            sine = f"sine=frequency=440:sample_rate=48000"
            BERPLAK = ("testsrc2=size=1920x1080:rate=24,drawbox=x=660:y=940:"
                       "w=600:h=56:color=0xE8DCC0:t=fill")
            good = gen("good.mp4", BERPLAK,
                       f"{sine},volume={gain:.2f}dB") \
                if gain is not None else None
            silent = gen("silent.mp4", BERPLAK,
                         "anullsrc=channel_layout=stereo:"
                         "sample_rate=48000")
            black = gen("black.mp4", "color=c=black:size=1920x1080:rate=24",
                        f"{sine},volume={gain:.2f}dB") \
                if gain is not None else None
            quiet = gen("quiet.mp4", BERPLAK,
                        f"{sine},volume={gain - 14:.2f}dB") \
                if gain is not None else None
            small = gen("small.mp4", "testsrc2=size=640x360:rate=24",
                        f"{sine},volume={gain:.2f}dB") \
                if gain is not None else None
            # 0.8 s digital silence mid-file (0.5 s threshold probe)
            gap_wav = td / "gap.wav"
            with wave.open(str(gap_wav), "wb") as w:
                w.setnchannels(2); w.setsampwidth(2)
                w.setframerate(48000)
                amp = 7000  # sine peak -13.4 dBFS, ~-16 LUFS
                frames = []
                for i in range(48000 * 32):
                    t = i / 48000
                    v = 0 if 10.0 <= t < 10.8 else int(
                        amp * math.sin(2 * math.pi * 440 * t))
                    frames.append(v.to_bytes(2, "little", signed=True)
                                  * 2)
                w.writeframes(b"".join(frames))
            gap = td / "gap.mp4"
            r = subprocess.run(
                ["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi",
                 "-i", BERPLAK,
                 "-i", str(gap_wav), "-t", "32", "-vf",
                 "format=yuv420p,setparams=range=tv:"
                 "color_primaries=bt709:color_trc=bt709:colorspace=bt709",
                 "-c:v", "libx264", "-preset", "ultrafast", "-crf", "32",
                 "-pix_fmt", "yuv420p", "-color_primaries", "bt709",
                 "-color_trc", "bt709", "-colorspace", "bt709",
                 "-r", "24", "-c:a", "aac", "-b:a", "320k", str(gap)],
                capture_output=True, text=True, encoding="utf-8")
            gap = gap if r.returncode == 0 else None
            if not (good and silent and black and quiet and small
                    and gap):
                print("NOT MEASURED media fixtures "
                      "(ffmpeg generate failed)")
                incomplete = True
            else:
                # bukti burn-in = frame file final saat subtitle tampil
                for act in json.loads(man.read_text(encoding="utf-8"))["acts"]:
                    for b in act["blocks"]:
                        subprocess.run(
                            ["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss",
                             f"{waktu_bukti(b):.3f}", "-i", str(good),
                             "-frames:v", "1",
                             str(td / f"evidence/{b['id']}.png")], check=True)
                segs = td / "segments.json"
                segs.write_text(json.dumps(
                    [{"id": "PROLOG", "path": str(good)},
                     {"id": "B01", "path": str(good)},
                     {"id": "B02", "path": str(good)}]), encoding="utf-8", newline="\n")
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
                      and "RESULT PASS" in report.read_text(encoding="utf-8"))
                code, out = run(qc, "--file", str(good), *full,
                                "--expect", "640x360")
                check("P1-5 qc --expect disagreeing with manifest "
                      "FAIL", code == 1 and "expect-vs-manifest" in out,
                      out)
                finp = td / "final-manifest.json"
                finp.write_text(json.dumps(final_manifest(sha)), encoding="utf-8", newline="\n")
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
                      (td / "quiet-report.txt").read_text(encoding="utf-8"), out)
                code, out = run(qc, "--file", str(gap), *full)
                check("P2 qc 0.8s mid-file digital silence WARN "
                      "[TEST 0.5s threshold, does not hold gate]",
                      "WARN digital-silence" in out
                      and "FAIL digital-silence" not in out, out)
                code, out = run(qc, "--file", str(black), *full)
                check("qc black video FAIL (blackdetect)",
                      code == 1 and "FAIL blackdetect" in out, out)
        # --- assembler guards (P0: no gate; paket 1 ep2+ satu
        # jalur manifest tunggal, hold = gerbang perintah —
        # fixture penuh di tests/test_assembly_ep2.py)
        asm = "creator/scripts/assemble_full_episode.py"
        code, out = run(asm, "--out", str(td / "o1"),
                        "--episode", "2")
        check("assembler ep2 tanpa manifest refused, no output",
              code != 0 and "wajib --manifest" in out
              and not (td / "o1").exists(), out)
        code, out = run(asm, "--assets", str(td), "--render-dir",
                        str(td), "--out", str(td / "o1b"),
                        "--episode", "2", "--manifest",
                        str(td / "assembly-manifest.json"))
        check("assembler ep2 menolak assets/render-dir (manifest "
              "tunggal)", code != 0 and "bukan input jalur ep2+"
              in out, out)
        code, out = run(asm, "--assets", str(td), "--render-dir",
                        str(td), "--out", str(td / "o2"))
        check("assembler without manifest refused before ffmpeg",
              code != 0 and "wajib --manifest" in out
              and not (td / "o2").exists(), out)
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
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
