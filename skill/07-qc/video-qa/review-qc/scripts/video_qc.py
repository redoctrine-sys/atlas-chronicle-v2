#!/usr/bin/env python3
"""Technical QC evidence for a rendered Atlas file. Findings, no score.

Ownership [TEST 2026-12-25, pending Skipper]: the assembled file's
technical QC is owned by 06-assembly (`assembly_qc.py`); this
script is subordinate to that report. It verifies the report
(--assembly-report) names this exact file by sha256 and its RESULT,
and it measures and prints its own evidence — resolution, fps,
codec, format/stream durations, audio/video duration difference,
subtitle stream/sidecar, black/freeze/silence intervals (short
black intervals included, never silently dropped), loudness, and
the cream/white edge-margin measurement (executor here; the
numbers' one home is continuity-review creator/continuity-rules.md).
Expectation mismatches and [TEST] detector thresholds are WARN
here and never override the 06 report; without the report the
technical layer is NOT MEASURED (exit 3), never PASS.

Whitelist limits [LOCKED]: a whitelist can never whitewash a
full-file black picture or digital silence (room tone fills
silence, digital silence is forbidden [LOCKED 2026-12-23];
no black frames at joins, 06-assembly). Those FAIL whatever the
whitelist says. Other whitelisted findings drop to INFO; without
a whitelist detectors only WARN and the gate is NOT MEASURED.

Exit 0 all measured gate items pass, 1 a gate item fails,
2 cannot run (missing file/tool, invalid arguments/whitelist),
3 nothing failed but items NOT MEASURED.
External ffmpeg/ffprobe only; nothing is installed.
"""
import argparse, hashlib, json, math, pathlib, re, subprocess, sys
from collections import Counter

TARGET_I, TOL_I, MAX_TP = -16.0, 0.5, -1.0  # owned by 06-assembly
# (warn_s,) trial thresholds [TEST 2026-12-25]: WARN only, never FAIL
WARN_S = {"black": 0.5, "freeze": 3.0, "silence": 3.0}
FILTERS = {"black": ("blackdetect=d=0.03:pix_th=0.10", False),
           "freeze": ("freezedetect=n=0.001:d=0.5", False),
           "silence": ("silencedetect=noise=-45dB:d=0.5", True)}
# Cream/white edge margin: numbers' one home is continuity-review
# creator/continuity-rules.md [TEST]; copied here only as executor
# constants, never restated as a second rule.
EDGE_PX, CREAM_RGB, CREAM_TOL = 24, (0xF2, 0xE1, 0xB8), 16
WHITE_MIN, CREAM_WHITE_MAX, WHITE_MAX = 250, 0.45, 0.10


class ToolMissing(Exception):
    pass


def run(cmd, binary=False):
    try:
        r = subprocess.run(cmd, capture_output=True, text=not binary)
    except FileNotFoundError as e:
        raise ToolMissing(e.filename or cmd[0])
    return r.returncode, r.stdout, r.stderr


def probe(path):
    code, out, _ = run(["ffprobe", "-v", "error", "-show_streams",
                        "-show_format", "-of", "json", str(path)])
    return json.loads(out) if code == 0 else None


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


def detect(path, kind, duration):
    filt, audio = FILTERS[kind]
    code, _, err = run(["ffmpeg", "-nostdin", "-i", str(path),
                        "-af" if audio else "-vf", filt, "-f", "null", "-"])
    if code != 0:
        return None
    starts = [float(x) for x in
              re.findall(rf"{kind}_start:\s*(-?[\d.]+)", err)]
    ends = [float(x) for x in
            re.findall(rf"{kind}_end:\s*(-?[\d.]+)", err)]
    out = []
    for i, s in enumerate(starts):
        e = ends[i] if i < len(ends) else duration
        out.append((max(s, 0.0), min(e, duration)))
    return out


def digital_silence(path, duration):
    """Intervals at/below -80 dB: digital silence, not designed
    silence over room tone. Whitelist can never exempt these."""
    code, _, err = run(["ffmpeg", "-nostdin", "-i", str(path), "-vn",
                        "-af", "silencedetect=noise=-80dB:d=0.5",
                        "-f", "null", "-"])
    if code != 0:
        return None
    starts = [float(x) for x in re.findall(r"silence_start:\s*(-?[\d.]+)", err)]
    ends = [float(x) for x in re.findall(r"silence_end:\s*(-?[\d.]+)", err)]
    return [(max(s, 0.0), min(ends[i] if i < len(ends) else duration, duration))
            for i, s in enumerate(starts)]


def uncovered(start, end, ranges):
    """[(s,e)] parts of [start,end] outside whitelist ranges."""
    parts = [(start, end)]
    for rs, re_ in ranges:
        nxt = []
        for s, e in parts:
            if re_ <= s or rs >= e:
                nxt.append((s, e))
                continue
            if rs > s:
                nxt.append((s, rs))
            if re_ < e:
                nxt.append((re_, e))
        parts = nxt
    return [(s, e) for s, e in parts if e - s > 1e-6]


def edge_margin(path, width, height, every_s):
    """Worst cream/white edge-strip fractions over sampled frames.

    Executor for the continuity-review margin rule (numbers there).
    Returns (worst_cream_white, worst_white, frames) or None."""
    if width < 2 * EDGE_PX or height < 2 * EDGE_PX or every_s <= 0:
        return None
    e = EDGE_PX
    filt = (f"fps=1/{every_s},split=4[a][b][c][d];"
            f"[a]crop=iw:{e}:0:0[top];[b]crop=iw:{e}:0:ih-{e}[bot];"
            f"[c]crop={e}:ih:0:0[left];[d]crop={e}:ih:iw-{e}:0[right];"
            f"[top][bot]vstack=inputs=2[tb];[left][right]hstack=inputs=2[lr];"
            f"[tb]pad=iw:{height}:0:0[tbp];[tbp][lr]hstack=inputs=2")
    code, raw, _ = run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(path),
                        "-vf", filt, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       binary=True)
    if code != 0 or not raw:
        return None
    collage_w = width + 2 * e
    frame_bytes = collage_w * height * 3
    frames = len(raw) // frame_bytes
    if frames == 0:
        return None
    worst_cw = worst_w = 0.0
    for f in range(frames):
        data = raw[f * frame_bytes:(f + 1) * frame_bytes]
        # valid pixels: top/bottom strips (rows < 2e, x < width) plus
        # left/right strips (x >= width, all rows); pad is excluded
        valid = bytearray()
        row = collage_w * 3
        for y in range(height):
            seg = data[y * row:(y + 1) * row]
            if y < 2 * e:
                valid += seg[:width * 3]
            valid += seg[width * 3:]
        counts = Counter(bytes(valid[i:i + 3])
                         for i in range(0, len(valid) - 2, 3))
        total = sum(counts.values())
        if not total:
            continue
        cream = white = 0
        for px, n in counts.items():
            r, g, b = px
            if r >= WHITE_MIN and g >= WHITE_MIN and b >= WHITE_MIN:
                white += n
            elif (abs(r - CREAM_RGB[0]) <= CREAM_TOL
                  and abs(g - CREAM_RGB[1]) <= CREAM_TOL
                  and abs(b - CREAM_RGB[2]) <= CREAM_TOL):
                cream += n
        worst_cw = max(worst_cw, (cream + white) / total)
        worst_w = max(worst_w, white / total)
    return worst_cw, worst_w, frames


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True)
    ap.add_argument("--expect", required=True,
                    help="expected WxH from the episode lock (no default: "
                         "the caller declares the lock)")
    ap.add_argument("--expect-fps", type=float,
                    help="expected fps from the episode lock")
    ap.add_argument("--expect-codec", help="expected video codec_name")
    ap.add_argument("--expect-duration-s", type=float,
                    help="expected duration from the shot plan")
    ap.add_argument("--duration-tol-s", type=float, default=0.5,
                    help="operational [TEST] duration tolerance")
    ap.add_argument("--subtitle", help="subtitle sidecar (SRT/VTT) path")
    ap.add_argument("--assembly-report",
                    help="06-assembly assembly_qc.py report for this file")
    ap.add_argument("--whitelist", help="qc-whitelist/1 JSON")
    ap.add_argument("--margin-every-s", type=float, default=6.0,
                    help="edge-margin sampling interval; 0 disables "
                         "(then NOT MEASURED)")
    a = ap.parse_args()
    src = pathlib.Path(a.file)
    if not src.exists():
        print(f"cannot run: file not found: {src}")
        return 2
    m = re.fullmatch(r"(\d+)x(\d+)", a.expect or "")
    if not m:
        print("cannot run: --expect must be WxH")
        return 2
    exp_w, exp_h = int(m.group(1)), int(m.group(2))
    try:
        return run_qc(a, src, exp_w, exp_h)
    except ToolMissing as e:
        print(f"cannot run: tool missing: {e}")
        return 2


def run_qc(a, src, exp_w, exp_h):
    info = probe(src)
    if info is None:
        print("cannot run: ffprobe failed")
        return 2
    fails, warns, not_measured = [], [], []

    def fail(msg):
        fails.append(msg)
        print("FAIL", msg)

    def warn(msg):
        warns.append(msg)
        print("WARN", msg)

    data = src.read_bytes()
    file_sha = hashlib.sha256(data).hexdigest()
    print(f"INFO sha256 {file_sha} bytes {len(data)}")

    # 06-assembly report subordination [TEST pending Skipper ownership]
    if not a.assembly_report:
        not_measured.append("06-assembly technical QC report absent: "
                            "07 technical layer NOT MEASURED")
        print("NOT MEASURED assembly report (06 owns technical QC "
              "[TEST pending Skipper]; 07 evidence below does not pass it)")
    else:
        rpath = pathlib.Path(a.assembly_report)
        if not rpath.exists():
            print(f"cannot run: assembly report not found: {rpath}")
            return 2
        report = rpath.read_text(errors="replace")
        rsha = re.search(r"sha256\s+([0-9a-f]{64})", report)
        rresult = re.search(r"RESULT\s+(PASS|FAIL|INCOMPLETE)", report)
        if not rsha or not rresult:
            fail("assembly report carries no sha256/RESULT line "
                 "(not an assembly_qc.py report)")
        elif rsha.group(1) != file_sha:
            fail(f"assembly report sha256 {rsha.group(1)[:12]}… != file "
                 f"sha256 {file_sha[:12]}… (report is for another file)")
        elif rresult.group(1) == "FAIL":
            fail("06-assembly technical QC RESULT FAIL — 07 cannot pass "
                 "what 06 failed")
        elif rresult.group(1) == "INCOMPLETE":
            not_measured.append("06-assembly RESULT INCOMPLETE")
            print("NOT MEASURED 06-assembly report RESULT INCOMPLETE")
        else:
            print("INFO 06-assembly report RESULT PASS, sha256 matches "
                  "this file")

    streams = info.get("streams", [])
    video = [s for s in streams if s.get("codec_type") == "video"]
    audio = [s for s in streams if s.get("codec_type") == "audio"]
    subs = [s for s in streams if s.get("codec_type") == "subtitle"]
    duration = float(info.get("format", {}).get("duration") or 0)
    fps = None
    if not video:
        fail("no video stream")
    else:
        v = video[0]
        num, _, den = (v.get("avg_frame_rate") or v.get("r_frame_rate")
                       or "0/1").partition("/")
        try:
            fps = float(num) / float(den or 1)
        except (ValueError, ZeroDivisionError):
            fps = None
        print(f"INFO video {v.get('width')}x{v.get('height')} "
              f"codec {v.get('codec_name')} fps "
              f"{fps:.3f}" if fps else
              f"INFO video {v.get('width')}x{v.get('height')} "
              f"codec {v.get('codec_name')} fps unreadable")
        if (v.get("width"), v.get("height")) != (exp_w, exp_h):
            warn(f"resolution {v.get('width')}x{v.get('height')} != expect "
                 f"{a.expect} [TEST pending Skipper: 06 report governs]")
        if a.expect_fps is None:
            not_measured.append("fps expectation not declared")
            print("NOT MEASURED fps expectation (no --expect-fps)")
        elif fps is None or abs(fps - a.expect_fps) > 0.01:
            warn(f"fps {fps} != expect {a.expect_fps} "
                 "[TEST pending Skipper: 06 report governs]")
        if a.expect_codec is None:
            not_measured.append("codec expectation not declared")
            print("NOT MEASURED codec expectation (no --expect-codec)")
        elif v.get("codec_name") != a.expect_codec:
            warn(f"codec {v.get('codec_name')} != expect {a.expect_codec} "
                 "[TEST pending Skipper: 06 report governs]")
    if not audio:
        fail("no audio stream")
    if duration <= 0:
        fail("duration unreadable/zero")
    else:
        print(f"INFO duration {duration:.2f}s")
        if a.expect_duration_s is None:
            not_measured.append("duration expectation not declared")
            print("NOT MEASURED duration expectation "
                  "(no --expect-duration-s from the shot plan)")
        elif abs(duration - a.expect_duration_s) > a.duration_tol_s:
            warn(f"duration {duration:.2f}s != expect "
                 f"{a.expect_duration_s}s (tol {a.duration_tol_s}s [TEST])")
    if video and audio:
        vd, ad = video[0].get("duration"), audio[0].get("duration")
        if vd is None or ad is None:
            not_measured.append("stream durations absent")
            print("NOT MEASURED audio/video duration difference "
                  "(stream durations absent)")
        else:
            diff = abs(float(vd) - float(ad))
            frame = 1.0 / fps if fps else 1.0 / 30
            print(f"INFO audio/video duration difference {diff:.3f}s "
                  f"(video {float(vd):.2f}s, audio {float(ad):.2f}s, "
                  f"1 frame = {frame:.3f}s)")
            if diff > frame + 0.1:
                warn(f"audio/video duration difference {diff:.3f}s over "
                     "1 frame + AAC priming allowance "
                     "[TEST pending Skipper: 06 report governs]")
    if subs:
        print(f"INFO subtitle stream(s): "
              f"{[s.get('codec_name') for s in subs]}")
    elif a.subtitle:
        spath = pathlib.Path(a.subtitle)
        if not spath.exists() or spath.stat().st_size == 0 \
                or "-->" not in spath.read_text(errors="replace"):
            fail(f"subtitle sidecar {a.subtitle} missing/empty/no cues")
        else:
            print(f"INFO subtitle sidecar {a.subtitle} present with cues "
                  "(burn-in presence is frame evidence, checklist-owned)")
    else:
        not_measured.append("subtitle stream/sidecar absent")
        print("NOT MEASURED subtitles (no subtitle stream, no "
              "--subtitle sidecar; burn-in not measured by this script)")

    whitelist = None
    if a.whitelist:
        try:
            wl = json.loads(pathlib.Path(a.whitelist).read_text())
            assert wl.get("schema") == "qc-whitelist/1"
            whitelist = wl.get("ranges") or []
            for r in whitelist:
                assert r["kind"] in ("black", "freeze", "silence", "all")
                assert float(r["end_s"]) > float(r["start_s"]) >= 0
                assert duration == 0 or float(r["end_s"]) <= duration + 0.5
                assert r.get("reason")
        except Exception as e:
            print(f"cannot run: whitelist unreadable/invalid: {e}")
            return 2
    else:
        not_measured.append("no whitelist: detectors WARN only")
        print("NOT MEASURED whitelist (detectors may only WARN)")

    for kind in ("black", "freeze", "silence"):
        if kind == "silence" and not audio:
            continue
        found = detect(src, kind, duration)
        if found is None:
            not_measured.append(f"{kind}detect failed to run")
            print(f"NOT MEASURED {kind}detect")
            continue
        ranges = [(float(r["start_s"]), float(r["end_s"]))
                  for r in (whitelist or [])
                  if r["kind"] in (kind, "all")]
        for s, e in found:
            length = e - s
            print(f"INFO {kind} interval {s:.2f}-{e:.2f}s ({length:.2f}s)")
            if kind == "black" and duration > 0 \
                    and length >= 0.95 * duration:
                fail(f"black {s:.2f}-{e:.2f}s covers the whole file — "
                     "a whitelist can never whitewash a full black "
                     "picture [LOCKED]")
                continue
            for us, ue in uncovered(s, e, ranges):
                ulen = ue - us
                if ulen > WARN_S[kind]:
                    warn(f"{kind} {us:.2f}-{ue:.2f}s ({ulen:.2f}s) outside "
                         "whitelist [TEST threshold, WARN only]"
                         + (" [no whitelist]" if whitelist is None else ""))
            if whitelist is not None and not uncovered(s, e, ranges):
                print(f"INFO {kind} {s:.2f}-{e:.2f}s whitelisted")
    if audio:
        ds = digital_silence(src, duration)
        if ds is None:
            not_measured.append("digital-silence detect failed to run")
            print("NOT MEASURED digital-silence detect")
        else:
            for s, e in ds:
                fail(f"digital silence {s:.2f}-{e:.2f}s — room tone fills "
                     "silence, digital silence is forbidden [LOCKED "
                     "2026-12-23]; a whitelist can never exempt it")
        loud = loudness(src)
        if loud is None:
            not_measured.append("loudness unmeasurable")
            print("NOT MEASURED loudness")
        else:
            i_lufs, tp = loud
            print(f"INFO loudness I={i_lufs} LUFS TP={tp} dBFS")
            if not math.isfinite(i_lufs):
                fail("loudness -inf LUFS (digital silence) [LOCKED]")
            elif abs(i_lufs - TARGET_I) > TOL_I or tp > MAX_TP:
                warn(f"loudness I={i_lufs} LUFS TP={tp} dBFS outside the "
                     "06-assembly master lock "
                     "[TEST pending Skipper: 06 report governs]")
    if video and a.margin_every_s > 0:
        margin = edge_margin(src, int(video[0].get("width") or 0),
                             int(video[0].get("height") or 0),
                             a.margin_every_s)
        if margin is None:
            not_measured.append("edge-margin measurement failed")
            print("NOT MEASURED cream/white edge margin")
        else:
            cw, wht, nframes = margin
            print(f"INFO cream/white edge margin worst over {nframes} "
                  f"sampled frame(s): cream+white {cw:.3f}, white "
                  f"{wht:.3f} (numbers: continuity-review rules [TEST])")
            if cw > CREAM_WHITE_MAX or wht > WHITE_MAX:
                warn(f"cream/white box margin: cream+white {cw:.3f} / "
                     f"white {wht:.3f} over the continuity-review "
                     "thresholds [TEST, WARN only]")
    else:
        not_measured.append("edge margin not sampled")
        print("NOT MEASURED cream/white edge margin "
              "(--margin-every-s 0 or no video)")
    print(f"summary: {len(fails)} FAIL, {len(warns)} WARN, "
          f"{len(not_measured)} NOT MEASURED")
    if fails:
        return 1
    if not_measured:
        return 3
    print("PASS technical QC evidence (06 report PASS for this sha256; "
          "eye/ear verdict still owed)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
