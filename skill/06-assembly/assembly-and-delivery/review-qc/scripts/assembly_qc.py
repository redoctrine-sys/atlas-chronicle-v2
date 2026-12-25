#!/usr/bin/env python3
"""Technical QC for an assembled Atlas file. Pass/fail per item, no score.

Checks (numbers from creator/assembly-rules.md, pointed to not owned):
ffprobe streams/resolution/fps/pix_fmt/colour tags, whole-file and
per-segment (--segments) A/V duration difference (<= 1 frame plus
--aac-priming-s as recorded in the render log), loudness re-measured
on the encoded file (ebur128 peak; digital silence parses as -inf
and FAILs), black (1-frame)/freeze/silence detection with Rel `fase`
quote/silence ranges exempted, sha256+bytes, and SRT checks: cue
limits, non-empty/well-formed cues, per-line timing against manifest
onsets, text against the manifest, and — with --script — manifest
text against the locked script plus script_sha256. --srt without
--manifest is exit 2; --srt without --script leaves
manifest-vs-locked-script NOT MEASURED. Burn-in presence is NOT
measured by this script; the checklist owns frame evidence.

Anything unmeasurable or not requested (--detect/--srt/--segments
omitted, or --srt without --file = SRT ONLY) is NOT MEASURED,
never PASS. Script text is parsed by the one official parser
(02-voice-over parse_naskah, via manifest_check).
Exit 0 all items measured and passing, 1 a measured item fails,
2 cannot run (missing file/tool/bad arguments),
3 nothing failed but items NOT MEASURED — gate not passed.
External ffmpeg/ffprobe only.
"""
import argparse, hashlib, importlib.util, json, pathlib, re, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]
                       / "creator" / "scripts"))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cue_rules import (MAX_CHARS, MAX_LINES, MAX_CPS, MIN_DUR, MAX_DUR,
                       GAP_FRAMES, MIN_WORDS_LINE, norm_text)
from manifest_check import parse_locked_script

TARGET_I, TOL_I, MAX_TP = -16.0, 0.5, -1.0


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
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
    cues, problems = parse_srt(pathlib.Path(srt_path).read_text())
    gap = GAP_FRAMES / fps
    frame = 1.0 / fps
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
        if prev_end is not None and s - prev_end < gap - 0.001:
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
        script_lines = parse_locked_script(script_path)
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
    return problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", help="assembled media file")
    ap.add_argument("--expect", default="1920x1080")
    ap.add_argument("--fps", type=float, default=30)
    ap.add_argument("--detect", action="store_true",
                    help="black/freeze/silence detection")
    ap.add_argument("--srt")
    ap.add_argument("--manifest")
    ap.add_argument("--script", help="locked script file (sha + text check)")
    ap.add_argument("--segments",
                    help="JSON list [{id, path}] for per-segment A/V diff")
    ap.add_argument("--aac-priming-s", type=float, default=0.0,
                    help="recorded AAC priming allowance for A/V diff")
    a = ap.parse_args()
    if not 0.0 <= a.aac_priming_s <= 0.1:
        print("cannot run: --aac-priming-s must be within 0..0.1 s "
              "(recorded AAC priming, never a blanket tolerance)")
        return 2
    if not a.file and not a.srt:
        print("nothing to check: pass --file and/or --srt")
        return 2
    if a.srt and not a.manifest:
        print("cannot run: --srt requires --manifest "
              "(timing/text have nothing to check against)")
        return 2
    man = None
    if a.manifest:
        try:
            man = json.loads(pathlib.Path(a.manifest).read_text())
        except Exception as e:
            print(f"cannot run: manifest unreadable: {e}")
            return 2
    fails, not_measured = [], []

    def item(name, ok, detail=""):
        print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
        if not ok:
            fails.append(name)

    def nm(name, why):
        not_measured.append(name)
        print(f"NOT MEASURED {name} ({why})")

    try:
        if a.file:
            p = pathlib.Path(a.file)
            if not p.exists():
                print(f"cannot run: {a.file} missing")
                return 2
            data = p.read_bytes()
            print(f"INFO sha256 {hashlib.sha256(data).hexdigest()} "
                  f"bytes {len(data)}")
            print("INFO burn-in presence not measured by this script; "
                  "checklist frame evidence owns it")
            info = probe(p)
            if info is None:
                print("cannot run: ffprobe failed "
                      "(tool missing or unreadable file)")
                return 2
            streams = info.get("streams", [])
            v = next((s for s in streams if s["codec_type"] == "video"), None)
            au = next((s for s in streams if s["codec_type"] == "audio"), None)
            item("video-stream", v is not None)
            item("audio-stream", au is not None,
                 "(no audio = FAIL, never silent pass)")
            if v:
                got = f"{v['width']}x{v['height']}"
                item("resolution", got == a.expect, f"{got} expect {a.expect}")
                num, den = (v.get("r_frame_rate", "0/1").split("/") + ["1"])[:2]
                fps = float(num) / float(den or 1)
                item("fps", abs(fps - a.fps) < 0.01, f"{fps:.3f} expect {a.fps}")
                item("pix_fmt", v.get("pix_fmt") == "yuv420p",
                     v.get("pix_fmt", "?"))
                prim = v.get("color_primaries")
                if prim:
                    item("color-primaries", prim == "bt709", prim)
                else:
                    nm("color-primaries", "untagged stream")
            tol = 1.0 / a.fps + a.aac_priming_s
            if v and au and "duration" in v and "duration" in au:
                diff = abs(float(v["duration"]) - float(au["duration"]))
                item("av-duration-diff", diff <= tol,
                     f"{diff:.3f}s (1 frame + {a.aac_priming_s}s priming)")
            else:
                nm("av-duration-diff", "stream durations absent")
            if a.segments:
                try:
                    segs = json.loads(pathlib.Path(a.segments).read_text())
                except Exception as e:
                    print(f"cannot run: segments unreadable: {e}")
                    return 2
                bad = []
                if not isinstance(segs, list) or not segs:
                    bad.append("segments list empty (no segment measured)")
                elif man:
                    want_ids = [b.get("id") for act in man.get("acts", [])
                                for b in act.get("blocks", [])]
                    got_ids = [seg.get("id") for seg in segs
                               if isinstance(seg, dict)]
                    if got_ids != want_ids:
                        bad.append(f"segment ids {got_ids} != manifest "
                                   f"block ids {want_ids}")
                for seg in segs if isinstance(segs, list) else []:
                    si = probe(seg["path"])
                    if si is None:
                        bad.append(f"{seg.get('id','?')}: unprobeable")
                        continue
                    ss = si.get("streams", [])
                    sv = next((s for s in ss if s["codec_type"] == "video"), None)
                    sa = next((s for s in ss if s["codec_type"] == "audio"), None)
                    if not sv or not sa or "duration" not in sv \
                            or "duration" not in sa:
                        bad.append(f"{seg.get('id','?')}: stream/duration absent")
                    elif abs(float(sv["duration"]) - float(sa["duration"])) > tol:
                        bad.append(f"{seg.get('id','?')}: diff "
                                   f"{abs(float(sv['duration'])-float(sa['duration'])):.3f}s")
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
                    p, f"blackdetect=d={1.0/a.fps:.4f}:pix_th=0.10", "black")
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
                    item("freezedetect", not bad,
                         f"starts at {[s for s, _ in bad]} "
                         "(quote fase exempt)" if bad else "none")
                hits = detect_ranges(p, "silencedetect=n=-80dB:d=1.0",
                                     "silence", audio=True)
                if hits is None:
                    nm("digital-silence", "ffmpeg failed")
                else:
                    item("digital-silence", not hits,
                         f"starts at {[s for s, _ in hits]}" if hits else "none")
                hits = detect_ranges(p, "silencedetect=n=-50dB:d=3.5",
                                     "silence", audio=True)
                if hits is None:
                    nm("silencedetect", "ffmpeg failed")
                else:
                    bad = [h for h in hits if not exempt(h, designed)]
                    item("silencedetect>3.5s", not bad,
                         f"starts at {[s for s, _ in bad]} "
                         "(justify vs Rel fase)" if bad else "none")
            else:
                nm("black/freeze/silence-detect", "--detect not given")
            if not a.srt:
                nm("subtitles", "--srt not given")
        if not a.file:
            nm("media-file", "no --file: SRT ONLY check, loudness/"
               "streams/detection NOT MEASURED, gate not passed")
        if a.srt:
            if not pathlib.Path(a.srt).exists():
                print(f"cannot run: {a.srt} missing")
                return 2
            fps = float(man.get("output", {}).get("fps", a.fps))
            problems = check_srt(a.srt, man, fps)
            item("srt-cues", not problems, "; ".join(problems[:5]))
            if a.script:
                if not pathlib.Path(a.script).exists():
                    print(f"cannot run: {a.script} missing")
                    return 2
                problems = check_script(a.script, man)
                item("script-text+sha256", not problems,
                     "; ".join(problems[:5]))
            else:
                nm("manifest-vs-locked-script",
                   "--script not given; SRT checked against manifest only")
    except FileNotFoundError as e:
        print(f"cannot run: tool missing: {e.filename}")
        return 2
    if not_measured:
        print("NOT MEASURED items:", ", ".join(not_measured),
              "— gate cannot fully pass on these")
    if fails:
        print("RESULT FAIL fails:", ", ".join(fails))
        return 1
    if not_measured:
        print("RESULT INCOMPLETE (nothing failed, items not measured; "
              "gate not passed)")
        return 3
    print("RESULT PASS (all items measured)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
