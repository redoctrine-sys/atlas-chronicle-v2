#!/usr/bin/env python3
"""Fixture mini ep2 jalur assembly satu manifest (paket 1 Lane C).

2 blok segmen sintetis 1920x1080@24 bersih subtitle + deklarasi
cue_sfx 05, VO-manifest writer 02 asli, bed/room/SFX ber-ledger
06, kartu subtitle detik tetap. Positif: klip ANIMATIC/UJI tanpa
perintah Skipper -> exit 3, assembly_qc exit 0, bukti plaque
frame dari file final, sfx_cues fps24 hasil jembatan.
Negatif persis rencana: tanpa perintah FINAL/episode-penuh
ditolak, segmen 30fps ditolak, segmen ber-subtitle dinyatakan
bersih ditolak, banner UJI di FINAL ditolak (perintah tidak
mem-bypass gate), sfx_cues fps30 ditolak, cue asing ditolak,
durasi segmen != manifest ditolak, build_subtitles tanpa fps
exit 2. Tanpa render full episode; semua sintetis di tempdir.
Exit 0 pass, 1 mismatch, 3 ffmpeg absen (NOT MEASURED).
"""
import hashlib, json, math, pathlib, shutil, subprocess, sys
import tempfile, wave

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT.parents[1]
FAILURES, COUNT = [], [0]

SCRIPT = """# Script: Fixture ep2 mini — locked
STATUS: LOCKED BY SKIPPER 2026-12-28
## BABAK I — 1251–1258 · Opening
### Blok 1 — Baghdad · visit I (1251–1258)
- **B1-01** [TAHUN: 1251] — In Baghdad, the river market opened at dawn.
## BABAK II — 1258–1264 · Closing
### Blok 2 — Cairo · visit I (1260)
- **B2-01** [TAHUN: 1260] — In Cairo, the riders gathered for the storm.
### Blok 3 — Damascus · visit I (1261)
- **B3-01** [TAHUN: 1261] — In Damascus, the gates stayed shut.
"""
ATTRIBUTION = ("Fixture Bed\nKevin MacLeod (incompetech.com)\n"
               "Licensed under Creative Commons: By Attribution 4.0\n"
               "https://creativecommons.org/licenses/by/4.0/")


def run(script, *args):
    r = subprocess.run([sys.executable, "-X", "utf8", "-I", str(ROOT / script),
                        *args], capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def check(name, cond, detail=""):
    COUNT[0] += 1
    print(("PASS" if cond else "FAIL"), name,
          detail[-1200:] if not cond else "")
    if not cond:
        FAILURES.append(name)


def write_wav(path, dur, freq, amp=0.25, rate=48000):
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
        w.writeframes(b"".join(
            int(32767 * amp * math.sin(2 * math.pi * freq * i / rate))
            .to_bytes(2, "little", signed=True)
            for i in range(int(rate * dur))))


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def seg_video(path, fps=24, dur=4.0):
    pathlib.Path(path).parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
         f"testsrc2=size=1920x1080:rate={fps}:duration={dur}",
         "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p",
         "-crf", "23", "-preset", "veryfast", str(path)],
        capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise RuntimeError(r.stderr)


def img(name):
    return {"file": name, "kind": "map", "display": "fullscreen",
            "owner": "05", "potong_kata": None, "fallback_tier": 0}


def write_tree(td):
    (td / "script.md").write_text(SCRIPT, encoding="utf-8", newline="\n")
    script_sha = hashlib.sha256(SCRIPT.encode()).hexdigest()
    (td / "format.json").write_text(json.dumps({"subtitles": {
        "font": "Alegreya", "font_size": 41, "text_color": "#262626",
        "plaque_color": "#E8DCC0", "outline_px": 6,
        "margin_lr_px": 40, "margin_v_px": 51, "alignment": 2,
        "card": {"font_file": "Alegreya.ttf", "font_px": 28,
                 "height_px": 56, "line_gap_px": 6, "radius_px": 12,
                 "pad_total_px": 60, "bottom_px": 51, "outline_px": 2,
                 "shadow_offset_px": [4, 5]},
        "border_color": "#8A6A3B", "shadow_color": "#3E2C1C"}}), encoding="utf-8", newline="\n")
    font_src = (SKILL / "03-raw-asset" / "typography" / "result"
                / "font" / "alegreya" / "Alegreya.ttf")
    (td / "fonts").mkdir(exist_ok=True)
    shutil.copy(font_src, td / "fonts" / "Alegreya.ttf")
    for rel in ("rel/bg.png", "rel/rail.png", "rel/still2.png",
                "rel/map.png", "img/a.png", "img/b.png"):
        p = td / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b"fixture-" + rel.encode())
    for lid in ("B1-01", "B2-01", "B3-01"):
        write_wav(td / f"vo/{lid}.wav", 3.0, 440, amp=0.25)
    vo_writer = (SKILL / "02-voice-over" / "vo-production"
                 / "creator" / "scripts" / "vo_manifest.py")
    r = subprocess.run(
        [sys.executable, "-X", "utf8", "-I", str(vo_writer), "--naskah",
         str(td / "script.md"), "--vo-dir", str(td / "vo"),
         "--bahasa", "en", "--speed", "92", "--napas-dtk", "2.5",
         "--batch-id", "fixture-ep2",
         "--keluar", str(td / "vo-manifest.json")],
        capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise RuntimeError(f"02 vo_manifest.py: {r.stdout}{r.stderr}")
    write_wav(td / "audio/bed.wav", 2.0, 220, amp=0.05)
    write_wav(td / "audio/room.wav", 2.0, 110, amp=0.01)
    write_wav(td / "audio/sfx.wav", 0.5, 880, amp=0.3)
    (td / "credits.json").write_text(json.dumps({"aset": [
        {"id": "bgm01", "jenis": "musik", "nama": "Fixture Bed",
         "sumber": "incompetech", "lisensi": "CC-BY-4.0",
         "lisensi_url": "https://creativecommons.org/licenses/by/4.0/",
         "atribusi": ATTRIBUTION, "dipakai_di": "act-1",
         "status": "jelas",
         "catatan": f"file=bed.wav sha256={sha(td/'audio/bed.wav')}"},
        {"id": "room01", "jenis": "ambience", "nama": "Fixture Room",
         "sumber": "mixkit",
         "lisensi": "Mixkit Sound Effects Free License",
         "lisensi_url": "https://mixkit.co/free-sound-effects/",
         "atribusi": "", "dipakai_di": "all", "status": "jelas",
         "catatan": f"file=room.wav sha256={sha(td/'audio/room.wav')}"},
        {"id": "sfx01", "jenis": "sfx", "nama": "Fixture Whoosh",
         "sumber": "mixkit",
         "lisensi": "Mixkit Sound Effects Free License",
         "lisensi_url": "https://mixkit.co/free-sound-effects/",
         "atribusi": "", "dipakai_di": "B1-01", "status": "jelas",
         "catatan": f"file=sfx.wav sha256={sha(td/'audio/sfx.wav')}"}]}), encoding="utf-8", newline="\n")
    (td / "cues.json").write_text(json.dumps([
        {"id": "C01", "anchor": "B1-01", "trigger": "zoom starts",
         "kind": "SFX", "description": "soft whoosh",
         "asset_id": "sfx01", "family": "whoosh",
         "jenis_sfx": "zoom-peta", "gain_db": -16},
        {"id": "C02", "anchor": "B2-01", "trigger": "wash reveal",
         "kind": "SFX", "description": "soft sweep",
         "asset_id": "sfx01", "family": "whoosh",
         "jenis_sfx": "wash-sapu", "gain_db": -15}]), encoding="utf-8", newline="\n")
    (td / "description.txt").write_text(
        "Fixture.\n\n" + ATTRIBUTION + "\n", encoding="utf-8", newline="\n")
    (td / "credit-card.txt").write_text("Music\n" + ATTRIBUTION + "\n", encoding="utf-8", newline="\n")
    segments = []
    for i, (sid, onset, jenis, momen) in enumerate((
            ("B01", 0.0, "zoom-peta", "zoom-mulai"),
            ("B02", 4.0, "wash-sapu", "wash-reveal-Abbasid"))):
        seg_video(td / f"seg/{sid}.mp4")
        dek = {"kode": sid, "fps": 24,
               "jalur_renderer": "render_frame_peta.py",
               "subtitle_dibakar_di": "07-assembly",
               "subtitle_terbakar": False,
               "cue_sfx": [{"detik": 0.55, "jenis": jenis,
                            "momen": momen}]}
        (td / f"seg/{sid}.deklarasi.json").write_text(json.dumps(dek), encoding="utf-8", newline="\n")
        segments.append({
            "id": sid, "file": f"seg/{sid}.mp4",
            "sha256": sha(td / f"seg/{sid}.mp4"),
            "width": 1920, "height": 1080, "fps": 24,
            "frames": 96, "durasi_s": 4.0, "onset_s": onset,
            "subtitle_bersih": True, "subtitle_terbakar": False,
            "deklarasi": f"seg/{sid}.deklarasi.json",
            "deklarasi_sha256": sha(td / f"seg/{sid}.deklarasi.json"),
            "status": "UJI",
            "status_aset": {"mask": "TEST", "banner": "UJI"}})
    man = {
        "schema": "assembly-manifest/1", "episode": 2,
        "cakupan": "klip-uji", "script_file": "script.md",
        "script_sha256": script_sha,
        "format_file": "format.json", "font_dir": "fonts",
        "vo_manifest": "vo-manifest.json",
        "jalur_renderer": "render_frame_peta.py",
        "subtitle_dibakar_di": "07-assembly",
        "subtitle_terbakar": False,
        "status_kunci": {"mask": "TEST", "banner": "UJI"},
        "output": {"width": 1920, "height": 1080, "fps": 24,
                   "kind": "ANIMATIC", "durasi_s": 8.0,
                   "nama_file": "fixture-ep2-mini"},
        "segments": segments,
        "acts": [{"id": "act-1", "title": "Act One",
                  "chapter_title": "Fixture (1251)",
                  "blocks": [
                      {"id": "B01",
                       "heading": "Blok 1 — Baghdad · visit I (1251–1258)",
                       "onset_s": 0.0,
                       "lines": [{
                           "id": "B1-01",
                           "text": "In Baghdad, the river market opened at dawn.",
                           "vo_file": "vo/B1-01.wav", "onset_s": 0.5,
                           "duration_s": 3.0, "pause_after_s": 0.0,
                           "subtitle_kartu": [
                               {"teks": "In Baghdad, the river market",
                                "mulai_detik": 0.5,
                                "selesai_detik": 2.0},
                               {"teks": "opened at dawn.",
                                "mulai_detik": 2.0,
                                "selesai_detik": 3.5}],
                           "images": [img("img/a.png")]}]},
                      {"id": "B02",
                       "heading": "Blok 2 — Cairo · visit I (1260)",
                       "onset_s": 4.0,
                       "rel_in": {
                           "background": "rel/bg.png",
                           "rel": "rel/rail.png",
                           "script": "Closing description",
                           "still": "rel/still2.png",
                           "map": "rel/map.png",
                           "peta_jenis": "world",
                           "fase": [{"nama": "rail-move",
                                     "mulai_s": 4.0,
                                     "selesai_s": 4.5,
                                     "jenis": "gerak"}]},
                       "lines": [{
                           "id": "B2-01",
                           "text": "In Cairo, the riders gathered for the storm.",
                           "vo_file": "vo/B2-01.wav", "onset_s": 4.5,
                           "duration_s": 3.0, "pause_after_s": 0.0,
                           "subtitle_kartu": [
                               {"teks": "In Cairo, the riders gathered for the storm.",
                                "mulai_detik": 4.5,
                                "selesai_detik": 7.5}],
                           "images": [img("img/b.png")]}]}]}],
        "audio": {"vo_ref_lufs": -15.5,
                  "beds": [{"act": "act-1", "file": "audio/bed.wav",
                            "anchor": "B1-01", "volume_db": -18.0,
                            "fade_in_s": 0.5, "fade_out_s": 0.5}],
                  "room_tone": "audio/room.wav",
                  "room_tone_volume_db": -30.0,
                  "cues": "cues.json", "assets_dir": "audio",
                  "credits_manifest": "credits.json",
                  "description": "description.txt",
                  "credit_card": "credit-card.txt"},
        "subtitles": {"ass": "subs.ass", "srt": "subs.srt",
                      "burn_in": True}}
    (td / "assembly-manifest.json").write_text(json.dumps(man), encoding="utf-8", newline="\n")
    return man


def main():
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        print("INCOMPLETE ffmpeg/ffprobe absen (NOT MEASURED)")
        return 3
    asm = "creator/scripts/assemble_full_episode.py"
    mc = "review-qc/scripts/manifest_check.py"
    with tempfile.TemporaryDirectory() as tmp:
        td = pathlib.Path(tmp)
        man = write_tree(td)
        mpath = td / "assembly-manifest.json"

        def tulis(m, nama="assembly-manifest.json"):
            (td / nama).write_text(json.dumps(m), encoding="utf-8", newline="\n")
            return td / nama

        def salin():
            return json.loads(json.dumps(man))

        # positif klip UJI/ANIMATIC tanpa perintah
        code, out = run(asm, "--episode", "2", "--manifest",
                        str(mpath), "--out", str(td / "out"))
        check("klip UJI ep2 exit 3 ANIMATIC", code == 3, out)
        final = td / "out" / "fixture-ep2-mini_UJI.mp4"
        check("output berlabel _UJI ada", final.exists(), out)
        rep = json.loads((td / "out/assembly-report.json").read_text(encoding="utf-8"))
        check("assembly_qc exit 0 di report",
              rep.get("assembly_qc_exit") == 0, json.dumps(rep))
        check("satu gain + premaster tercatat",
              "gain_db" in rep.get("loudness", {})
              and (td / "out/premaster.wav").exists(), out)
        sfx = json.loads((td / "out/sfx_cues.json").read_text(encoding="utf-8"))
        check("jembatan sfx_cues fps24 global onset+detik",
              sfx["fps"] == 24 and [c["detik"] for c in sfx["cues"]]
              == [0.55, 4.55]
              and [c["cue_id"] for c in sfx["cues"]] == ["C01", "C02"]
              and len({c["id"] for c in sfx["cues"]}) == 2,
              json.dumps(sfx))
        srt = (td / "out/subs.srt").read_text(encoding="utf-8")
        check("kartu detik tetap verbatim di SRT",
              "00:00:00,500 --> 00:00:02,000" in srt
              and "00:00:02,000 --> 00:00:03,500" in srt, srt)
        check("bukti plaque frame per blok dari file final",
              all((td / f"out/evidence/{b}.png").stat().st_size > 0
                  for b in ("B01", "B02")), out)
        r = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=width,height,r_frame_rate,pix_fmt",
             "-of", "csv=p=0", str(final)],
            capture_output=True, text=True, encoding="utf-8")
        check("final 1920x1080@24 yuv420p",
              r.stdout.strip() == "1920,1080,yuv420p,24/1", r.stdout)

        # klip-uji yang memuat seluruh naskah = render penuh: perlu perintah
        (td / "script-2blok.md").write_text(
            SCRIPT.split("### Blok 3")[0], encoding="utf-8", newline="\n")
        m = salin(); m["script_file"] = "script-2blok.md"
        code, out = run(asm, "--episode", "2", "--manifest",
                        str(tulis(m, "m-penuh.json")), "--out",
                        str(td / "o-penuh"))
        check("klip-uji seluruh naskah tanpa perintah ditahan",
              code == 2 and "seluruh naskah" in out, out)

        # tanpa room tone [Skipper 2027-01-01] tetap terakit
        m = salin(); del m["audio"]["room_tone"]
        code, out = run(asm, "--episode", "2", "--manifest",
                        str(tulis(m, "m-noruang.json")), "--out",
                        str(td / "o-noruang"))
        check("tanpa room_tone terakit exit 3", code == 3, out)

        # peta_suara: musik per emosi adegan lewat campur_suara.py
        write_wav(td / "audio/bed-panjang.wav", 9.0, 220, amp=0.05)
        cr = json.loads((td / "credits.json").read_text(encoding="utf-8"))
        cr["aset"][0]["catatan"] = (
            "file=bed-panjang.wav sha256="
            + sha(td / "audio/bed-panjang.wav"))
        (td / "credits-peta.json").write_text(json.dumps(cr), encoding="utf-8", newline="\n")
        (td / "katalog.json").write_text(json.dumps({"assets": [
            {"id": "bgm01", "local_file": "bed-panjang.wav"}]}), encoding="utf-8", newline="\n")
        peta = {"skema": "peta-suara/1", "status": "UJI",
                "adegan": [{"id": "E1", "baris": [1, 2]}],
                "musik": [{"id": "M1", "aset": "bgm01", "adegan": ["E1"],
                           "mulai": "BLOK", "selesai": "B2-01",
                           "keluar_s": 0.5}],
                "ambience": [], "sfx": [], "hening": []}
        (td / "peta.json").write_text(json.dumps(peta), encoding="utf-8", newline="\n")
        m = salin()
        for k in ("beds",):
            m["audio"].pop(k)
        m["audio"].update(peta_suara="peta.json", katalog="katalog.json",
                          credits_manifest="credits-peta.json")
        (td / "audio/bed.wav").rename(td / "bed-simpan.wav")
        code, out = run(asm, "--episode", "2", "--manifest",
                        str(tulis(m, "m-peta.json")), "--out",
                        str(td / "o-peta"))
        rep = json.loads((td / "o-peta/assembly-report.json").read_text(encoding="utf-8"))
        check("peta_suara dirakit exit 3",
              code == 3 and [c["id"] for c in rep["campur_suara"]["cue"]]
              == ["M1"], out)
        # jarak musik gaya A2: tidak lebih dekat dari 10 LU
        sys.path.insert(0, str(ROOT / "review-qc" / "scripts"))
        import manifest_check
        for lu, ditolak in ((None, False), (9, True), (10, False)):
            peta["musik"][0].pop("bawah_vo_lu", None)
            if lu:
                peta["musik"][0]["bawah_vo_lu"] = lu
            (td / "peta.json").write_text(json.dumps(peta), encoding="utf-8", newline="\n")
            f = [x for x in manifest_check.audio_used(m, td)["final_problems"]
                 if "10 LU" in x]
            check(f"peta_suara {lu or 'bawaan'} LU di FINAL "
                  + ("ditolak" if ditolak else "tidak ditolak"),
                  bool(f) == ditolak, f)
        peta["musik"][0].pop("bawah_vo_lu")
        peta["musik"][0]["selesai"] = "B9-99"
        (td / "peta.json").write_text(json.dumps(peta), encoding="utf-8", newline="\n")
        code, out = run(asm, "--episode", "2", "--manifest",
                        str(td / "m-peta.json"), "--out",
                        str(td / "o-peta2"))
        check("peta_suara jangkar mati ditolak",
              code == 1 and "B9-99" in out, out)
        peta["musik"] = []
        (td / "peta.json").write_text(json.dumps(peta), encoding="utf-8", newline="\n")
        code, out = run(asm, "--episode", "2", "--manifest",
                        str(td / "m-peta.json"), "--out",
                        str(td / "o-peta3"))
        check("peta_suara tanpa musik dan tanpa alasan ditolak",
              code == 1 and "tanpa_musik" in out, out)
        (td / "bed-simpan.wav").rename(td / "audio/bed.wav")
        (td / "audio/bed-panjang.wav").unlink()

        # negatif: tanpa perintah FINAL / episode-penuh
        m = salin(); m["output"]["kind"] = "FINAL"
        m["cakupan"] = "episode-penuh"
        code, out = run(asm, "--episode", "2", "--manifest",
                        str(tulis(m, "m-final.json")), "--out",
                        str(td / "o-final"))
        check("tanpa perintah FINAL ditolak RENDER DITAHAN",
              code == 2 and "RENDER DITAHAN" in out, out)
        m = salin(); m["cakupan"] = "episode-penuh"
        code, out = run(asm, "--episode", "2", "--manifest",
                        str(tulis(m, "m-penuh.json")), "--out",
                        str(td / "o-penuh"))
        check("tanpa perintah ANIMATIC episode-penuh ditolak",
              code == 2 and "RENDER DITAHAN" in out, out)

        # negatif: segmen 30fps
        seg_video(td / "seg/B01-30.mp4", fps=30)
        m = salin()
        m["segments"][0].update(
            file="seg/B01-30.mp4", fps=30, frames=120,
            sha256=sha(td / "seg/B01-30.mp4"))
        code, out = run(asm, "--episode", "2", "--manifest",
                        str(tulis(m, "m-30.json")), "--out",
                        str(td / "o-30"))
        check("segmen 30fps ditolak", code == 1 and "30" in out, out)

        # negatif: ber-subtitle dinyatakan bersih
        dek = json.loads((td / "seg/B01.deklarasi.json").read_text(encoding="utf-8"))
        dek["subtitle_terbakar"] = True
        (td / "seg/B01-sub.deklarasi.json").write_text(json.dumps(dek), encoding="utf-8", newline="\n")
        m = salin()
        m["segments"][0].update(
            deklarasi="seg/B01-sub.deklarasi.json",
            deklarasi_sha256=sha(td / "seg/B01-sub.deklarasi.json"))
        code, out = run(asm, "--episode", "2", "--manifest",
                        str(tulis(m, "m-sub.json")), "--out",
                        str(td / "o-sub"))
        check("segmen ber-subtitle dinyatakan bersih ditolak",
              code == 1 and "dinyatakan bersih" in out, out)

        # negatif: banner UJI di FINAL, perintah tidak mem-bypass
        (td / "perintah.json").write_text(json.dumps(
            {"tanggal": "2026-12-28",
             "kutipan": "fixture sintetis, bukan perintah nyata",
             "episode": 2}), encoding="utf-8", newline="\n")
        m = salin(); m["output"]["kind"] = "FINAL"
        m["cakupan"] = "episode-penuh"
        code, out = run(asm, "--episode", "2", "--manifest",
                        str(tulis(m, "m-final2.json")), "--out",
                        str(td / "o-final2"), "--skipper-order",
                        str(td / "perintah.json"))
        check("banner UJI di FINAL ditolak walau ada perintah",
              code == 1 and "banner UJI di FINAL" in out, out)

        # negatif: sfx_cues fps30 (manifest_check)
        (td / "sfx30.json").write_text(json.dumps(
            {"fps": 30, "cues": [{"id": "C01", "frame": 30,
                                  "detik": 1.0}]}), encoding="utf-8", newline="\n")
        m = salin(); m["audio"]["sfx_cues"] = "sfx30.json"
        code, out = run(mc, "--manifest",
                        str(tulis(m, "m-sfx30.json")), "--script",
                        str(td / "script.md"))
        check("sfx_cues fps30 ditolak",
              code == 1 and "sfx_cues.fps 30" in out, out)

        # negatif: cue asing dari deklarasi 05
        dek = json.loads((td / "seg/B01.deklarasi.json").read_text(encoding="utf-8"))
        dek["cue_sfx"] = [{"detik": 0.5, "jenis": "jenis-asing",
                           "momen": "x"}]
        (td / "seg/B01-asing.deklarasi.json").write_text(
            json.dumps(dek), encoding="utf-8", newline="\n")
        m = salin()
        m["segments"][0].update(
            deklarasi="seg/B01-asing.deklarasi.json",
            deklarasi_sha256=sha(td / "seg/B01-asing.deklarasi.json"))
        code, out = run(asm, "--episode", "2", "--manifest",
                        str(tulis(m, "m-asing.json")), "--out",
                        str(td / "o-asing"))
        check("cue asing ditolak jembatan",
              code == 1 and "cue asing" in out, out)

        # negatif: durasi segmen != manifest
        m = salin()
        m["segments"][1].update(frames=120, durasi_s=5.0)
        code, out = run(mc, "--manifest",
                        str(tulis(m, "m-dur.json")), "--script",
                        str(td / "script.md"))
        check("durasi gabungan segmen != manifest ditolak",
              code == 1 and "durasi gabungan" in out, out)

        # negatif: build_subtitles tanpa fps senyap
        m = salin(); del m["output"]["fps"]
        code, out = run("creator/scripts/build_subtitles.py",
                        "--manifest", str(tulis(m, "m-nofps.json")),
                        "--ass", str(td / "x.ass"), "--srt",
                        str(td / "x.srt"))
        check("build_subtitles tanpa output.fps exit 2",
              code == 2 and "tanpa default senyap" in out, out)
    if FAILURES:
        print(f"FAIL test_assembly_ep2 ({COUNT[0]} checks):",
              ", ".join(FAILURES))
        return 1
    print(f"PASS test_assembly_ep2 ({COUNT[0]} checks)")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
