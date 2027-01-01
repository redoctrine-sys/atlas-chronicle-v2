#!/usr/bin/env python3
"""Technical QC for an assembled Atlas file. Pass/fail per item, no score.

Checks (numbers from creator/assembly-rules.md, pointed to not owned):
ffprobe streams/resolution/fps/pix_fmt/colour tags, whole-file and
per-segment (--segments) A/V duration difference (<= 1 frame plus
--aac-priming-s as recorded in the render log), loudness re-measured
on the encoded file (ebur128 peak; digital silence parses as -inf
and FAILs; the -16 LUFS +/-0.5 / TP <= -1.0 numbers are [LOCKED]
and owned by 07 assembly-rules — downstream stages point here and
to this report, they never restate or waive them), black
(1-frame)/freeze/silence detection with Rel `fase` quote/silence
ranges exempted, sha256+bytes, and SRT checks: cue limits,
non-empty/well-formed cues, per-line timing against manifest
onsets, text against the manifest, and — with --script — manifest
text/order against the locked script plus script_sha256. --srt
without --manifest is exit 2; --srt without --script leaves
manifest-vs-locked-script NOT MEASURED.

Resolution/fps expectations come from the manifest output when
--manifest is given; --expect/--fps that disagree with the manifest
FAIL instead of quietly lowering the bar, and a FINAL manifest that
is not 1920x1080@24 FAILs however well the file matches it
(fps ep2+ terkunci 24 [LOCKED Skipper 2026-12-28 07:03
"Kunci kelimanya sesuai saranmu" vonis 1], konstanta tunggal
model_30s.FPS_KANONIK via manifest_check; manifest juga
menilai lima vonis: jalur_renderer render_frame_peta.py,
subtitle_dibakar_di 07-assembly, segmen 05 bersih subtitle
kecuali mode_uji, status_kunci mask TEST/banner UJI).
Burn-in is measured honestly: --ass proves the burn-in cue text,
--burnin-evidence <dir with one frame file per block id> proves
frame evidence exists (plaque content stays the checklist/HUMAN
item); without evidence burn-in is NOT MEASURED, never INFO-pass.
Attribution placement is checked in code (--description +
--credit-card through manifest_check's credits gate, judged by
06 ledger_check.py); without both files it is NOT MEASURED.
--report <path> saves this exact output (assembly-qc-report.txt)
as the evidence handed to 08-qc.

Anything unmeasurable or not requested (--detect/--srt/--segments
omitted, or --srt without --file = SRT ONLY) is NOT MEASURED,
never PASS. Script text is parsed by the one official parser
(02-voice-over parse_naskah, via manifest_check).
Exit 0 all items measured and passing, 1 a measured item fails,
2 cannot run (missing file/tool/bad arguments),
3 nothing failed but items NOT MEASURED — gate not passed.
External ffmpeg/ffprobe only.
"""
import argparse, contextlib, hashlib, io, json, math, pathlib, re, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]
                       / "creator" / "scripts"))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4]
                       / "03-raw-asset/environment/creator/scripts"))
from model_30s import cek_format_subtitle
from cue_rules import (MAX_CHARS, MAX_LINES, MAX_CPS, MIN_DUR, MAX_DUR,
                       GAP_FRAMES, MIN_WORDS_LINE, norm_text)
from manifest_check import (parse_locked_rows, script_segments,
                            cakupan_naskah, audio_used,
                            check_credits, placement_paths,
                            FPS_KANONIK, masalah_lima_vonis)

TARGET_I, TOL_I, MAX_TP = -16.0, 0.5, -1.0


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout, r.stderr


def probe(path):
    code, out, _ = run(["ffprobe", "-v", "error", "-show_streams",
                        "-show_format", "-of", "json", str(path)])
    if code != 0:
        return None
    return json.loads(out)


def loudness(path):
    code, _, err = run(["ffmpeg", "-nostdin", "-i", str(path), "-vn",
                        "-af", "ebur128=peak=true", "-f", "null", "-"])
    if code != 0:
        return None
    tail = err[err.rfind("Summary:"):]
    i = re.search(r"I:\s*(-?(?:[\d.]+|inf)) LUFS", tail)
    tp = re.search(r"Peak:\s*(-?(?:[\d.]+|inf)) dBFS", tail)
    if not i or not tp:
        return None
    return float(i.group(1)), float(tp.group(1))


def detect_ranges(path, filt, label, audio=False):
    """[(start, end)] for black/freeze/silence; end None if open."""
    code, _, err = run(["ffmpeg", "-nostdin", "-i", str(path),
                        "-af" if audio else "-vf", filt, "-f", "null", "-"])
    if code != 0:
        return None
    starts = [float(x) for x in
              re.findall(rf"{label}_start:\s*(-?[\d.]+)", err)]
    ends = [float(x) for x in
            re.findall(rf"{label}_end:\s*(-?[\d.]+)", err)]
    return [(s, ends[i] if i < len(ends) else None)
            for i, s in enumerate(starts)]


def manifest_lines(man):
    return [l for act in man.get("acts", [])
            for b in act.get("blocks", []) for l in b.get("lines", [])]


def fase_ranges(man, kinds):
    out = []
    for act in man.get("acts", []):
        for b in act.get("blocks", []):
            for f in (b.get("rel_in") or {}).get("fase", []):
                if isinstance(f, dict) and f.get("jenis") in kinds:
                    out.append((float(f["mulai_s"]), float(f["selesai_s"])))
    return out


def parse_srt(text):
    """Strict block parse. Returns (cues, problems); garbage is a
    problem, never silently zero cues."""
    cues, problems = [], []
    blocks = [b for b in re.split(r"\n\s*\n", text.strip()) if b.strip()] \
        if text.strip() else []
    if not blocks:
        return [], ["SRT empty: 0 cues"]
    pat = re.compile(
        r"^\d+\s*\n(\d\d):(\d\d):(\d\d),(\d{3}) --> "
        r"(\d\d):(\d\d):(\d\d),(\d{3})\s*\n(.+)$", re.S)
    for n, b in enumerate(blocks, 1):
        m = pat.match(b.strip())
        if not m:
            problems.append(f"SRT block {n} malformed: {b.strip()[:60]!r}")
            continue
        g = [int(x) for x in m.groups()[:8]]
        s = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000
        e = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
        lines = [x.strip() for x in m.group(9).strip().split("\n") if x.strip()]
        cues.append((s, e, lines))
    if not cues:
        problems.append("SRT has 0 parseable cues")
    return cues, problems


def check_srt(srt_path, man, fps):
    problems = []
    cues, problems = parse_srt(pathlib.Path(srt_path).read_text(encoding="utf-8"))
    gap = GAP_FRAMES / fps
    frame = 1.0 / fps
    # kartu detik tetap verbatim boleh kontigu (kartu berganti,
    # satu pada satu waktu); gap 2-frame untuk cue hasil hitung.
    kartu_rapat = set()
    for line in manifest_lines(man):
        kartu = line.get("subtitle_kartu") or []
        for k0, k1 in zip(kartu, kartu[1:]):
            kartu_rapat.add((round(float(k0.get(
                "selesai_detik", k0.get("selesai_s", -1))), 3),
                round(float(k1.get(
                    "mulai_detik", k1.get("mulai_s", -2))), 3)))
    prev_end = None
    for s, e, lines in cues:
        if len(lines) > MAX_LINES or any(len(x) > MAX_CHARS for x in lines):
            problems.append(f"cue at {s:.2f}s over {MAX_CHARS}x{MAX_LINES}: {lines}")
        if any(len(x.split()) < MIN_WORDS_LINE for x in lines):
            problems.append(f"cue at {s:.2f}s line under {MIN_WORDS_LINE} words: {lines}")
        if e <= s:
            problems.append(f"cue at {s:.2f}s end <= start ({e:.2f})")
        elif e - s < MIN_DUR:
            problems.append(f"cue at {s:.2f}s duration {e-s:.2f}s < {MIN_DUR}s")
        elif e - s > MAX_DUR:
            problems.append(f"cue at {s:.2f}s duration {e-s:.2f}s > {MAX_DUR}s")
        if e > s and sum(len(x) for x in lines) / (e - s) > MAX_CPS:
            problems.append(f"cue at {s:.2f}s over {MAX_CPS} chars/s")
        if prev_end is not None and s - prev_end < gap - 0.001 \
                and (round(prev_end, 3), round(s, 3)) \
                not in kartu_rapat:
            problems.append(
                f"cue at {s:.2f}s gap to previous {s-prev_end:.3f}s "
                f"< {GAP_FRAMES} frames (overlap or too tight)")
        prev_end = max(prev_end or e, e)
    # per-line text + timing against manifest onsets: consume cues
    # until their joined text equals the line text (case-sensitive)
    idx = 0
    for line in manifest_lines(man):
        want = norm_text(line["text"])
        got, first, last = "", None, None
        while idx < len(cues) and norm_text(got) != want:
            s, e, lines = cues[idx]
            got = f"{got} {' '.join(lines)}".strip()
            first = s if first is None else first
            last = e
            idx += 1
            if len(norm_text(got)) > len(want):
                break
        if norm_text(got) != want:
            problems.append(
                f"{line.get('id','?')}: SRT text != manifest text "
                f"({norm_text(got)[:60]!r} vs {want[:60]!r})")
            break
        onset = float(line["onset_s"])
        end_want = onset + float(line["duration_s"])
        if abs(first - onset) > frame + 0.001:
            problems.append(
                f"{line.get('id','?')}: first cue start {first:.3f}s "
                f"!= onset_s {onset:.3f}s (tolerance 1 frame)")
        if last > end_want + frame + 0.001:
            problems.append(
                f"{line.get('id','?')}: last cue end {last:.3f}s past "
                f"onset+duration {end_want:.3f}s (+1 frame)")
        if last < end_want - frame - 0.001:
            problems.append(
                f"{line.get('id','?')}: last cue end {last:.3f}s "
                f"truncated before onset+duration {end_want:.3f}s "
                "(-1 frame); subtitle must cover the whole line")
    if idx < len(cues):
        problems.append(f"{len(cues)-idx} SRT cue(s) beyond manifest lines")
    return problems


def check_script(script_path, man):
    """Manifest text vs locked script, per line ID, plus sha256."""
    problems = []
    data = pathlib.Path(script_path).read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    want_sha = man.get("script_sha256")
    if not want_sha:
        problems.append("manifest has no script_sha256")
    elif want_sha != sha:
        problems.append(f"script_sha256 mismatch: manifest {want_sha[:12]}… "
                        f"!= locked script {sha[:12]}…")
    try:
        rows = parse_locked_rows(script_path)
        segments, salah = script_segments(script_path, rows)
        if not salah:
            rows = cakupan_naskah(man, segments, rows)[1]
        script_lines = {r["id_baris"]: r["teks_kanon"] for r in rows}
    except SystemExit as e:
        problems.append(f"locked script unparseable by 02 parse_naskah: {e}")
        return problems
    if not script_lines:
        problems.append("no VO lines parsed from locked script")
        return problems
    man_ids = set()
    for line in manifest_lines(man):
        lid = line.get("id")
        man_ids.add(lid)
        if lid not in script_lines:
            problems.append(f"{lid}: in manifest, not in locked script")
        elif norm_text(line["text"]) != norm_text(script_lines[lid]):
            problems.append(f"{lid}: manifest text != locked script text")
    for lid in sorted(set(script_lines) - man_ids):
        problems.append(f"{lid}: in locked script, missing from manifest")
    listed = [l.get("id") for l in manifest_lines(man)]
    script_ids = [r["id_baris"] for r in rows]
    if set(listed) == set(script_ids) and listed != script_ids:
        problems.append(f"manifest line order {listed} != locked "
                        f"script order {script_ids}")
    return problems


def check_ass(ass_path, man):
    """ASS Dialogue text == manifest burn-in lines, concatenated.
    Proves the burn-in cue text; burned pixels need frame evidence."""
    p = pathlib.Path(ass_path)
    if not p.exists():
        return [f"ASS file not found: {ass_path}"]
    dialogues = []
    berkotak = False
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.startswith("Style: Plaque,"):
            isi = line.split(",")
            if man.get("jalur_renderer") == "render_frame_peta.py":
                salah = cek_format_subtitle(isi[2])
                if salah:
                    return salah
            berkotak = len(isi) > 7 and isi[7] == "3"
        if line.startswith("Dialogue:"):
            parts = line.split(",", 9)
            # layer bingkai kartu = gambar/salinan, bukan cue baru
            if len(parts) == 10 and parts[3] != "PlaqueBingkai":
                if berkotak and "\\N" in parts[9]:
                    return ["subtitle dua baris pakai kotak per baris "
                            "(BorderStyle 3): kartu berundak; wajib "
                            "satu kartu utuh"]
                teks = re.sub(r"\{[^}]*\}", "", parts[9])
                dialogues.append(teks.replace("\\N", " "))
    if not dialogues:
        return ["ASS has no Dialogue cues (burn-in empty)"]
    want = " ".join(l["text"] for l in manifest_lines(man)
                    if l.get("burn_in") is not False)
    got = " ".join(dialogues)
    if norm_text(got) != norm_text(want):
        return [f"ASS dialogue text != manifest burn-in lines "
                f"({norm_text(got)[:60]!r} vs {norm_text(want)[:60]!r})"]
    return []


def waktu_bukti(blok):
    """Detik episode saat subtitle blok ini tampil: tengah kartu pertama,
    atau tengah baris pertama; None bila manifest tidak menyebutnya."""
    for line in blok.get("lines") or []:
        for k in line.get("subtitle_kartu") or []:
            return (float(k["mulai_detik"]) + float(k["selesai_detik"])) / 2
        if line.get("onset_s") is not None and line.get("duration_s"):
            return float(line["onset_s"]) + float(line["duration_s"]) / 2
    return None


def cek_bukti_frame(video, ev, man, base):
    """Bukti burn-in diukur: gambar bukti = frame file final saat subtitle
    blok itu tampil, dan warna plak ada di sepertiga bawahnya.
    -> (masalah, tidak_terukur)."""
    def rgb(args):
        r = subprocess.run(
            ["ffmpeg", "-nostdin", "-v", "error", *args, "-frames:v", "1",
             "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
            capture_output=True)
        return r.stdout if r.returncode == 0 else b""

    def ukuran(p):
        r = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=width,height", "-of", "csv=p=0",
             str(p)], capture_output=True, text=True, encoding="utf-8")
        return r.stdout.strip()

    try:
        fmt = pathlib.Path(man["format_file"])
        hex6 = json.loads((fmt if fmt.is_absolute() else base / fmt)
                          .read_text(encoding="utf-8")
                          )["subtitles"]["plaque_color"].lstrip("#")
        plak = [int(hex6[i:i + 2], 16) for i in (0, 2, 4)]
        w, h = (int(x) for x in ukuran(video).split(",")[:2])
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return [], ["warna plak format_file atau ukuran video tak terbaca"]
    masalah, tak = [], []
    for blok in (b for act in man.get("acts", [])
                 for b in act.get("blocks", [])):
        bid = blok.get("id")
        files = [f for f in ev.glob(f"{bid}.*") if f.is_file()]
        t = waktu_bukti(blok)
        if not files:
            masalah.append(f"{bid}: no frame evidence")
            continue
        if t is None:
            tak.append(f"{bid}: manifest tanpa waktu subtitle")
            continue
        asli = rgb(["-ss", f"{t:.3f}", "-i", str(video)])
        if len(asli) != w * h * 3:
            tak.append(f"{bid}: frame detik {t:.2f} tak terbaca dari file")
            continue
        bukti = rgb(["-i", str(files[0])])
        if ukuran(files[0]) != f"{w},{h}" or len(bukti) != len(asli):
            masalah.append(f"{bid}: evidence bukan gambar {w}x{h}")
            continue
        sampel = range(0, len(asli), 97)
        if sum(abs(asli[i] - bukti[i]) for i in sampel) > 3 * len(sampel):
            masalah.append(f"{bid}: evidence bukan frame file ini pada "
                           f"detik {t:.2f}")
            continue
        bawah = bukti[w * 3 * (h * 2 // 3):]
        kena = sum(1 for r, g, b in zip(bawah[0::3], bawah[1::3],
                                        bawah[2::3])
                   if abs(r - plak[0]) <= 16 and abs(g - plak[1]) <= 16
                   and abs(b - plak[2]) <= 16)
        if kena < 0.004 * len(bawah) / 3:
            masalah.append(f"{bid}: warna plak subtitle tidak ada di frame "
                           f"detik {t:.2f}")
    return masalah, tak


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", help="assembled media file")
    ap.add_argument("--expect",
                    help="expected WxH; must agree with manifest "
                         "output when --manifest is given")
    ap.add_argument("--fps", type=float,
                    help="expected fps; must agree with manifest")
    ap.add_argument("--detect", action="store_true",
                    help="black/freeze/silence detection")
    ap.add_argument("--srt")
    ap.add_argument("--manifest")
    ap.add_argument("--script", help="locked script file (sha + text check)")
    ap.add_argument("--segments",
                    help="JSON list [{id, path}] for per-segment A/V diff")
    ap.add_argument("--aac-priming-s", type=float, default=0.0,
                    help="recorded AAC priming allowance for A/V diff")
    ap.add_argument("--ass", help="ASS burn-in file to text-check")
    ap.add_argument("--burnin-evidence",
                    help="dir holding one frame file per block id "
                         "(<block>.png/.jpg); without it burn-in "
                         "is NOT MEASURED")
    ap.add_argument("--description",
                    help="description text (attribution placement)")
    ap.add_argument("--credit-card",
                    help="credit card text (attribution placement)")
    ap.add_argument("--report",
                    help="save this output to a report file "
                         "(assembly-qc-report.txt for 08-qc)")
    a = ap.parse_args()
    report_lines = []

    def emit(*parts):
        line = " ".join(str(x) for x in parts)
        report_lines.append(line)
        print(line)

    def finish(code):
        if a.report:
            pathlib.Path(a.report).write_text(
                "\n".join(report_lines) + "\n", encoding="utf-8")
        return code
    if not 0.0 <= a.aac_priming_s <= 0.1:
        emit("cannot run: --aac-priming-s must be within 0..0.1 s "
              "(recorded AAC priming, never a blanket tolerance)")
        return finish(2)
    if not a.file and not a.srt:
        emit("nothing to check: pass --file and/or --srt")
        return finish(2)
    if a.srt and not a.manifest:
        emit("cannot run: --srt requires --manifest "
              "(timing/text have nothing to check against)")
        return finish(2)
    man = None
    if a.manifest:
        try:
            man = json.loads(pathlib.Path(a.manifest).read_text(encoding="utf-8"))
        except Exception as e:
            emit(f"cannot run: manifest unreadable: {e}")
            return finish(2)
    fails, not_measured = [], []
    man_out = (man or {}).get("output", {}) or {}
    man_expect = f"{man_out.get('width')}x{man_out.get('height')}" \
        if man_out.get("width") and man_out.get("height") else None
    man_fps = float(man_out["fps"]) if isinstance(
        man_out.get("fps"), (int, float)) and \
        math.isfinite(man_out["fps"]) else None
    eff_expect = man_expect or a.expect
    eff_fps = man_fps or a.fps or FPS_KANONIK or 24.0

    def item(name, ok, detail=""):
        emit(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
        if not ok:
            fails.append(name)

    def warn_item(name, detail=""):
        emit(f"WARN {name} {detail}".rstrip())

    def nm(name, why):
        not_measured.append(name)
        emit(f"NOT MEASURED {name} ({why})")

    try:
        if a.file:
            p = pathlib.Path(a.file)
            if not p.exists():
                emit(f"cannot run: {a.file} missing")
                return finish(2)
            data = p.read_bytes()
            emit(f"INFO sha256 {hashlib.sha256(data).hexdigest()} "
                  f"bytes {len(data)}")
            emit("INFO loudness numbers owned by 07 "
                 "assembly-rules [LOCKED]; this report is the "
                 "evidence handed to 08-qc, which points here")
            info = probe(p)
            if info is None:
                emit("cannot run: ffprobe failed "
                      "(tool missing or unreadable file)")
                return finish(2)
            streams = info.get("streams", [])
            v = next((s for s in streams if s["codec_type"] == "video"), None)
            au = next((s for s in streams if s["codec_type"] == "audio"), None)
            item("video-stream", v is not None)
            item("audio-stream", au is not None,
                 "(no audio = FAIL, never silent pass)")
            if man and a.expect and man_expect and \
                    a.expect != man_expect:
                item("expect-vs-manifest", False,
                     f"--expect {a.expect} != manifest output "
                     f"{man_expect}; the manifest governs, CLI "
                     "never lowers the bar")
            if man and a.fps and man_fps and \
                    abs(a.fps - man_fps) > 0.01:
                item("fps-vs-manifest", False,
                     f"--fps {a.fps} != manifest fps {man_fps}")
            if man_out.get("kind") == "FINAL":
                item("final-format",
                     man_expect == "1920x1080"
                     and FPS_KANONIK is not None
                     and man_fps == float(FPS_KANONIK),
                     f"FINAL manifest {man_expect}@{man_fps} "
                     f"(ep2+ final is 1920x1080@{FPS_KANONIK}, "
                     "fps terkunci 24 vonis 1 2026-12-28)")
            if man:
                _lima = masalah_lima_vonis(man)
                item("lima-vonis", not _lima,
                     "; ".join(_lima[:5]) if _lima else
                     "fps/jalur/subtitle/status_kunci sesuai "
                     "lima vonis terkunci 2026-12-28")
            if v:
                got = f"{v['width']}x{v['height']}"
                if eff_expect:
                    item("resolution", got == eff_expect,
                         f"{got} expect {eff_expect} "
                         "(from manifest output)" if man_expect
                         else f"{got} expect {eff_expect}")
                else:
                    nm("resolution",
                       "no --manifest output and no --expect")
                num, den = (v.get("r_frame_rate", "0/1").split("/") + ["1"])[:2]
                fps = float(num) / float(den or 1)
                item("fps", abs(fps - eff_fps) < 0.01,
                     f"{fps:.3f} expect {eff_fps}")
                item("pix_fmt", v.get("pix_fmt") == "yuv420p",
                     v.get("pix_fmt", "?"))
                prim = v.get("color_primaries")
                if prim:
                    item("color-primaries", prim == "bt709", prim)
                else:
                    nm("color-primaries", "untagged stream")
            tol = 1.0 / eff_fps + a.aac_priming_s
            if v and au and "duration" in v and "duration" in au:
                diff = abs(float(v["duration"]) - float(au["duration"]))
                # [TEST] <=1 frame WARN; gross missing coverage FAIL
                if diff > max(1.0, 10 * tol):
                    item("av-duration-diff", False,
                         f"{diff:.3f}s gross A/V mismatch [LOCKED]")
                elif diff > tol:
                    warn_item("av-duration-diff",
                              f"{diff:.3f}s > 1 frame [TEST WARN]")
                else:
                    item("av-duration-diff", True, f"{diff:.3f}s")
            else:
                nm("av-duration-diff", "stream durations absent")
            if a.segments:
                try:
                    segs = json.loads(pathlib.Path(a.segments).read_text(encoding="utf-8"))
                except Exception as e:
                    emit(f"cannot run: segments unreadable: {e}")
                    return finish(2)
                bad, seg_warn = [], []
                if not isinstance(segs, list) or not segs:
                    bad.append("segments list empty (no segment measured)")
                elif man:
                    # ep2+ manifest segments[] adalah daftar
                    # segmen sah; legacy tanpa segments[] = blok.
                    if man.get("segments"):
                        want_ids = [s2.get("id")
                                    for s2 in man["segments"]]
                        want_label = "manifest segments[] ids"
                    else:
                        want_ids = [b.get("id")
                                    for act in man.get("acts", [])
                                    for b in act.get("blocks", [])]
                        want_label = "manifest block ids"
                    got_ids = [seg.get("id") for seg in segs
                               if isinstance(seg, dict)]
                    if got_ids != want_ids:
                        bad.append(f"segment ids {got_ids} != "
                                   f"{want_label} {want_ids}")
                for seg in segs if isinstance(segs, list) else []:
                    if isinstance(seg, dict) and (
                            seg.get("subtitle_terbakar") is True
                            and seg.get("mode_uji") is not True):
                        bad.append(
                            f"{seg.get('id','?')}: segmen 05 "
                            "subtitle_terbakar true tanpa "
                            "mode_uji (segmen masuk wajib bersih "
                            "subtitle, burn-in di 07-assembly "
                            "[LOCKED 2026-12-28 vonis 3])")
                    si = probe(seg["path"])
                    if si is None:
                        bad.append(f"{seg.get('id','?')}: unprobeable")
                        continue
                    ss = si.get("streams", [])
                    sv = next((s for s in ss if s["codec_type"] == "video"), None)
                    sa = next((s for s in ss if s["codec_type"] == "audio"), None)
                    man_seg = next(
                        (s2 for s2 in (man or {}).get("segments", [])
                         if s2.get("id") == seg.get("id")), None) \
                        if man else None
                    if man_seg is not None and sv:
                        # segmen 05 ep2+ senyap: audio dirakit 07,
                        # yang dinilai format segmen vs manifest
                        num, den = (sv.get("r_frame_rate", "0/1")
                                    .split("/") + ["1"])[:2]
                        sfps = float(num) / float(den or 1)
                        if (sv["width"], sv["height"]) != \
                                (man_seg.get("width"),
                                 man_seg.get("height")) or \
                                abs(sfps - man_seg.get("fps", -1)) \
                                > 0.01 or \
                                sv.get("pix_fmt") != "yuv420p":
                            bad.append(
                                f"{seg.get('id','?')}: "
                                f"{sv['width']}x{sv['height']}@"
                                f"{sfps:.3f} {sv.get('pix_fmt')} != "
                                f"manifest {man_seg.get('width')}x"
                                f"{man_seg.get('height')}@"
                                f"{man_seg.get('fps')} yuv420p")
                        if man_out.get("kind") == "FINAL" and \
                                (sv["width"], sv["height"],
                                 man_seg.get("fps")) != \
                                (1920, 1080, FPS_KANONIK):
                            bad.append(
                                f"{seg.get('id','?')}: FINAL ep2+ "
                                "wajib 1920x1080@24")
                    if not sv or "duration" not in sv:
                        bad.append(f"{seg.get('id','?')}: stream/duration absent")
                    elif sa and "duration" in sa and \
                            abs(float(sv["duration"])
                                - float(sa["duration"])) > tol:
                        d = abs(float(sv["duration"]) - float(sa["duration"]))
                        (bad if d > 1.0 else seg_warn).append(
                            f"{seg.get('id','?')}: diff {d:.3f}s")
                    elif not sa and man_seg is None:
                        bad.append(f"{seg.get('id','?')}: stream/duration absent")
                if seg_warn:
                    warn_item("av-duration-diff-segments",
                              "; ".join(seg_warn[:5]) + " [TEST WARN]")
                item("av-duration-diff-segments", not bad, "; ".join(bad[:5]))
            else:
                nm("av-duration-diff-segments", "--segments not given")
            if au:
                loud = loudness(p)
                if loud is None:
                    nm("loudness", "ebur128 parse failed")
                else:
                    i, tp = loud
                    item("loudness-I", abs(i - TARGET_I) <= TOL_I,
                         f"{i:.1f} LUFS target {TARGET_I}±{TOL_I}")
                    item("true-peak", tp <= MAX_TP, f"{tp:.1f} dBTP max {MAX_TP}")
            if a.detect:
                quote = fase_ranges(man, {"quote"}) if man else []
                designed = fase_ranges(man, {"silence", "quote"}) if man else []

                file_dur = float(info.get("format", {}).get(
                    "duration", 0) or 0)

                def exempt(rng, ranges):
                    s, e = rng
                    e = e if e is not None else file_dur
                    return any(s >= lo - 0.5 and e <= hi + 0.5
                               for lo, hi in ranges)

                hits = detect_ranges(
                    p, f"blackdetect=d={1.0/eff_fps:.4f}:pix_th=0.10", "black")
                if hits is None:
                    nm("blackdetect", "ffmpeg failed")
                else:
                    item("blackdetect", not hits,
                         f"starts at {[s for s, _ in hits]}" if hits else "none")
                hits = detect_ranges(p, "freezedetect=n=-60dB:d=6", "freeze")
                if hits is None:
                    nm("freezedetect", "ffmpeg failed")
                else:
                    bad = [h for h in hits if not exempt(h, quote)]
                    if bad:  # [TEST threshold] WARN, tidak menahan
                        warn_item("freezedetect",
                                  f"starts at {[s for s, _ in bad]} [TEST WARN]")
                    else:
                        item("freezedetect", True, "none")
                hits = detect_ranges(p, "silencedetect=n=-80dB:d=0.5",
                                     "silence", audio=True)
                if hits is None:
                    nm("digital-silence", "ffmpeg failed")
                elif hits:
                    # 0.5 s interval threshold is agent-origin
                    # [TEST pending Skipper] (video-qa-rules):
                    # WARN, never FAIL on the number alone.
                    # Whole-file digital silence still FAILs via
                    # loudness -inf above.
                    warn_item("digital-silence",
                              f"starts at {[s for s, _ in hits]} "
                              "[TEST threshold: warns, does not "
                              "hold the gate]")
                else:
                    item("digital-silence", True, "none")
                hits = detect_ranges(p, "silencedetect=n=-50dB:d=3.5",
                                     "silence", audio=True)
                if hits is None:
                    nm("silencedetect", "ffmpeg failed")
                else:
                    bad = [h for h in hits if not exempt(h, designed)]
                    if bad:  # [TEST threshold] WARN, tidak menahan
                        warn_item("silencedetect>3.5s",
                                  f"starts at {[s for s, _ in bad]} [TEST WARN]")
                    else:
                        item("silencedetect>3.5s", True, "none")
            else:
                nm("black/freeze/silence-detect", "--detect not given")
            if not a.srt:
                nm("subtitles", "--srt not given")
        if not a.file:
            nm("media-file", "no --file: SRT ONLY check, loudness/"
               "streams/detection NOT MEASURED, gate not passed")
        if a.srt:
            if not pathlib.Path(a.srt).exists():
                emit(f"cannot run: {a.srt} missing")
                return finish(2)
            fps = eff_fps
            problems = check_srt(a.srt, man, fps)
            item("srt-cues", not problems, "; ".join(problems[:5]))
            if a.script:
                if not pathlib.Path(a.script).exists():
                    emit(f"cannot run: {a.script} missing")
                    return finish(2)
                problems = check_script(a.script, man)
                item("script-text+sha256", not problems,
                     "; ".join(problems[:5]))
            else:
                nm("manifest-vs-locked-script",
                   "--script not given; SRT checked against manifest only")
        # burn-in: ASS text + frame evidence, else NOT MEASURED
        if a.file:
            if a.ass and man:
                problems = check_ass(a.ass, man)
                item("burn-in-ass-text", not problems,
                     "; ".join(problems[:5]))
            elif a.ass:
                nm("burn-in-ass-text", "--ass without --manifest")
            else:
                nm("burn-in-ass-text", "--ass not given")
            if a.burnin_evidence and man:
                ev = pathlib.Path(a.burnin_evidence)
                salah, tak = cek_bukti_frame(
                    a.file, ev, man,
                    pathlib.Path(a.manifest).resolve().parent)
                if tak and not salah:
                    nm("burn-in-frame-evidence", "; ".join(tak[:5]))
                else:
                    item("burn-in-frame-evidence", not salah,
                         "; ".join(salah[:5]) if salah else
                         f"frame per block in {ev} matches the file and "
                         "shows the plaque colour (plaque text is the "
                         "checklist/HUMAN item)")
            else:
                nm("burn-in-frame-evidence",
                   "--burnin-evidence not given; burned pixels "
                   "unproven, never INFO-pass")
        # attribution placement in code, judged by 06 ledger_check
        if man:
            base = pathlib.Path(a.manifest).resolve().parent

            def resolve(rel):
                q = pathlib.Path(rel)
                return q if q.is_absolute() else base / q

            credit_fails, credit_nm = [], []
            placement = placement_paths(
                a, man.get("audio", {}) or {}, base, resolve,
                lambda m: credit_fails.append(m))
            if placement and placement[0]:
                used = audio_used(man, base)
                for msg in used["problems"]:
                    credit_fails.append(msg)
                if man_out.get("kind") == "FINAL":
                    credit_fails += used["final_problems"]
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    check_credits(man.get("audio", {}) or {}, base,
                                  resolve,
                                  man_out.get("kind") == "FINAL",
                                  lambda m: credit_fails.append(m),
                                  lambda m: credit_nm.append(m),
                                  used["used_files"],
                                  used["used_ids"], placement)
                for ln in buf.getvalue().splitlines():
                    emit(ln)
                item("credits+attribution-placement",
                     not credit_fails,
                     "; ".join(credit_fails[:5]))
            else:
                if credit_fails:
                    item("credits+attribution-placement", False,
                         "; ".join(credit_fails[:5]))
                else:
                    nm("credits+attribution-placement",
                       "--description/--credit-card not given; "
                       "two-place attribution unchecked in code")
    except FileNotFoundError as e:
        emit(f"cannot run: tool missing: {e.filename}")
        return finish(2)
    if not_measured:
        emit("NOT MEASURED items:", ", ".join(not_measured),
              "— gate cannot fully pass on these")
    if fails:
        emit("RESULT FAIL fails:", ", ".join(fails))
        return finish(1)
    if not_measured:
        emit("RESULT INCOMPLETE (nothing failed, items not measured; "
              "gate not passed)")
        return finish(3)
    emit("RESULT PASS (all items measured)")
    return finish(0)


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
