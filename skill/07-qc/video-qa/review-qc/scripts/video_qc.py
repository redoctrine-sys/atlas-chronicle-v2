#!/usr/bin/env python3
"""Technical QC evidence for a rendered Atlas file. Findings, no score.

Ownership [TEST 2026-12-25, pending Skipper]: the interim model
puts the assembled file's technical QC with 06-assembly
(`assembly_qc.py`); this script verifies the report
(--assembly-report) names this exact file by sha256 and its RESULT,
and it measures and prints its own evidence — resolution, fps,
codec, format/stream durations, audio/video duration difference,
subtitle stream/sidecar, black/freeze/silence intervals (short
black intervals included, never silently dropped), loudness, and
the cream/white edge-margin measurement per edge and per edge pair
(executor here; the numbers' one home is continuity-review
creator/continuity-rules.md). Expectation mismatches and [TEST]
detector thresholds are WARN here. Because the ownership model is
itself [TEST], a missing or INCOMPLETE 06 report is WARN reported
pending Skipper's verdict — it never holds this gate; a report that
is present but FAILs, or names another file by sha256, still FAILs
here (evidence contradiction, not ownership).

Whitelist limits [LOCKED]: a whitelist can never whitewash a
full-file black picture (black intervals totalling >= 95% of the
duration, single or cumulative) or digital silence (room tone
fills silence, digital silence is forbidden [LOCKED 2026-12-23];
no black frames at joins, 06-assembly). Those FAIL whatever the
whitelist says. Other whitelisted findings drop to INFO; without
a whitelist detectors only WARN and the gate is NOT MEASURED.
Memory is bounded: the file hash and the edge-margin frames are
streamed (one collage frame held at a time), never the whole file
or every sampled frame.

Exit 0 all measured gate items pass, 1 a gate item fails,
2 cannot run (missing file/tool, invalid arguments/whitelist),
3 nothing failed but items NOT MEASURED.
External ffmpeg/ffprobe only; nothing is installed.
"""
import argparse, hashlib, json, math, pathlib, re, subprocess, sys
from collections import Counter

TARGET_I, TOL_I, MAX_TP = -16.0, 0.5, -1.0  # owned by 06-assembly
# Aligned digital-silence FAIL threshold: 0.5 s at/below -80 dB.
# Source: this script, 2026-12-25 (a5b576b) — newer and tighter
# than 06-assembly assembly_qc.py's 1.0 s (9605f3e, same day), so
# 0.5 s wins and is recorded in creator/video-qa-rules.md; the 06
# executor flip is owed by the 06 owner (pointer in 06 rules).
DIGITAL_SILENCE_S, DIGITAL_SILENCE_DB = 0.5, -80
FULL_BLACK_FRACTION = 0.95  # cumulative black >= this = full-file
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
    """Intervals at/below -80 dB for >= DIGITAL_SILENCE_S (aligned
    0.5 s, see constant): digital silence, not designed silence
    over room tone. Whitelist can never exempt these."""
    code, _, err = run(["ffmpeg", "-nostdin", "-i", str(path), "-vn",
                        "-af", f"silencedetect=noise="
                               f"{DIGITAL_SILENCE_DB}dB:"
                               f"d={DIGITAL_SILENCE_S}",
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


def _strip_fractions(data):
    """(cream+white, white) fractions of an rgb24 byte string."""
    counts = Counter(bytes(data[i:i + 3])
                     for i in range(0, len(data) - 2, 3))
    total = sum(counts.values())
    if not total:
        return 0.0, 0.0
    cream = white = 0
    for px, n in counts.items():
        r, g, b = px
        if r >= WHITE_MIN and g >= WHITE_MIN and b >= WHITE_MIN:
            white += n
        elif (abs(r - CREAM_RGB[0]) <= CREAM_TOL
              and abs(g - CREAM_RGB[1]) <= CREAM_TOL
              and abs(b - CREAM_RGB[2]) <= CREAM_TOL):
            cream += n
    return (cream + white) / total, white / total


def edge_margin(path, width, height, every_s):
    """Worst cream/white edge fractions over sampled frames, per
    edge (top/bottom/left/right), per edge pair (top+bottom,
    left+right) and combined. A left+right-only margin must WARN
    even when the 4-edge combined fraction stays under threshold,
    so no single combined number decides.

    Executor for the continuity-review margin rule (numbers there).
    Frames are streamed from ffmpeg one collage frame at a time:
    memory held is O(one frame), independent of episode length or
    sample count. Returns (worst, frames) where worst maps
    edge/pair/combined name -> (cream_white, white), or None."""
    if width < 2 * EDGE_PX or height < 2 * EDGE_PX or every_s <= 0:
        return None
    e = EDGE_PX
    filt = (f"fps=1/{every_s},split=4[a][b][c][d];"
            f"[a]crop=iw:{e}:0:0[top];[b]crop=iw:{e}:0:ih-{e}[bot];"
            f"[c]crop={e}:ih:0:0[left];[d]crop={e}:ih:iw-{e}:0[right];"
            f"[top][bot]vstack=inputs=2[tb];[left][right]hstack=inputs=2[lr];"
            f"[tb]pad=iw:{height}:0:0[tbp];[tbp][lr]hstack=inputs=2")
    collage_w = width + 2 * e
    frame_bytes = collage_w * height * 3
    row = collage_w * 3
    names = ("top", "bottom", "left", "right",
             "top+bottom", "left+right", "combined")
    worst = {n: (0.0, 0.0) for n in names}
    frames = 0
    try:
        proc = subprocess.Popen(
            ["ffmpeg", "-nostdin", "-v", "error", "-i", str(path),
             "-vf", filt, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    except FileNotFoundError as ex:
        raise ToolMissing(ex.filename or "ffmpeg")
    try:
        while True:
            buf = bytearray()
            while len(buf) < frame_bytes:
                chunk = proc.stdout.read(
                    min(1 << 20, frame_bytes - len(buf)))
                if not chunk:
                    break
                buf += chunk
            if len(buf) < frame_bytes:
                break
            frames += 1
            strips = {
                "top": b"".join(buf[y * row:y * row + width * 3]
                                 for y in range(e)),
                "bottom": b"".join(buf[y * row:y * row + width * 3]
                                    for y in range(e, 2 * e)),
                "left": b"".join(
                    buf[y * row + width * 3:
                        y * row + (width + e) * 3]
                    for y in range(height)),
                "right": b"".join(
                    buf[y * row + (width + e) * 3:(y + 1) * row]
                    for y in range(height)),
            }
            frac = {n: _strip_fractions(d) for n, d in strips.items()}
            # pair strips have equal pixel counts, so the pair
            # fraction is the mean; combined is pixel-weighted
            frac["top+bottom"] = tuple(
                (frac["top"][i] + frac["bottom"][i]) / 2
                for i in (0, 1))
            frac["left+right"] = tuple(
                (frac["left"][i] + frac["right"][i]) / 2
                for i in (0, 1))
            tb_px, lr_px = 2 * e * width, 2 * e * height
            frac["combined"] = tuple(
                (frac["top+bottom"][i] * tb_px
                 + frac["left+right"][i] * lr_px) / (tb_px + lr_px)
                for i in (0, 1))
            for n in names:
                worst[n] = (max(worst[n][0], frac[n][0]),
                            max(worst[n][1], frac[n][1]))
    finally:
        if proc.stdout:
            proc.stdout.close()
        proc.wait()
    if proc.returncode != 0 or frames == 0:
        return None
    return worst, frames


_CUE_TS = re.compile(
    r"(?:(\d+):)?(\d{1,2}):(\d{2})[,.](\d{1,3})\s*-->\s*"
    r"(?:(\d+):)?(\d{1,2}):(\d{2})[,.](\d{1,3})")


def _cue_seconds(h, m, s, ms):
    return (int(h or 0) * 3600 + int(m) * 60 + int(s)
            + int(ms.ljust(3, "0")) / 1000.0)


def subtitle_sidecar(path, duration):
    """(ok, message): a sidecar passes only with >= 1 well-formed
    cue (end > start, inside the file, non-empty text) — a bare
    '-->' anywhere in the file proves nothing."""
    spath = pathlib.Path(path)
    if not spath.exists() or spath.stat().st_size == 0:
        return False, f"subtitle sidecar {path} missing/empty"
    text = spath.read_text(errors="replace")
    cues = list(_CUE_TS.finditer(text))
    if not cues:
        return False, (f"subtitle sidecar {path} has no well-formed "
                       "cue timestamps")
    for i, m in enumerate(cues):
        start = _cue_seconds(*m.group(1, 2, 3, 4))
        end = _cue_seconds(*m.group(5, 6, 7, 8))
        body = text[m.end():cues[i + 1].start()
                    if i + 1 < len(cues) else len(text)]
        body = re.sub(r"<[^>]+>", "", body).strip()
        # drop a trailing cue index number of the next cue
        body = re.sub(r"\n\s*\d+\s*$", "", body).strip()
        if end <= start:
            return False, (f"subtitle sidecar {path} cue {i + 1} "
                           f"ends at/before its start ({start:.2f}-"
                           f"{end:.2f}s)")
        if duration > 0 and (start >= duration
                             or end > duration + 1.0):
            return False, (f"subtitle sidecar {path} cue {i + 1} "
                           f"{start:.2f}-{end:.2f}s lies outside the "
                           f"{duration:.2f}s file")
        if not body:
            return False, (f"subtitle sidecar {path} cue {i + 1} "
                           "has no text")
    return True, (f"subtitle sidecar {path} present with "
                  f"{len(cues)} well-formed cue(s) (burn-in presence "
                  "is frame evidence, checklist-owned)")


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

    hasher, nbytes = hashlib.sha256(), 0
    with src.open("rb") as fh:  # streamed: never hold the whole file
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            hasher.update(chunk)
            nbytes += len(chunk)
    file_sha = hasher.hexdigest()
    print(f"INFO sha256 {file_sha} bytes {nbytes}")

    # 06-assembly report model [TEST pending Skipper ownership]:
    # absence/INCOMPLETE is WARN reported pending Skipper, never a
    # gate hold; a present FAIL or sha mismatch still FAILs below.
    if not a.assembly_report:
        warn("no 06-assembly technical QC report: ownership model "
             "[TEST pending Skipper], reported, does not hold "
             "G-VIDEO-QA; 07 evidence below stands on its own")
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
            warn("06-assembly report RESULT INCOMPLETE: ownership "
                 "model [TEST pending Skipper], reported, does not "
                 "hold G-VIDEO-QA")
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
        sub_durs = []
        for s in subs:
            try:
                sub_durs.append(float(s["duration"]))
            except (KeyError, TypeError, ValueError):
                sub_durs.append(None)
        print(f"INFO subtitle stream(s): "
              f"{[(s.get('codec_name'), d) for s, d in zip(subs, sub_durs)]}")
        if all(d is not None and d <= 0 for d in sub_durs):
            fail("subtitle stream(s) present but zero duration "
                 "(empty stream proves no subtitles)")
    if a.subtitle:
        # a declared sidecar is validated even when a stream exists:
        # a garbage sidecar never rides on a good stream
        ok, msg = subtitle_sidecar(a.subtitle, duration)
        if ok:
            print("INFO", msg)
        else:
            fail(msg)
    if not subs and not a.subtitle:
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
        # full-file black is cumulative: intervals totalling >= 95%
        # of the duration FAIL whatever the whitelist says [LOCKED
        # whitelist limit]; shorter black is WARN here [TEST] and
        # FAIL-governed by the 06 report (06 blackdetect FAILs any
        # black >= 1 frame), so the two layers never contradict
        full_black = kind == "black" and duration > 0 and \
            sum(e - s for s, e in found) >= FULL_BLACK_FRACTION * duration
        if full_black:
            fail(f"black intervals total "
                 f"{sum(e - s for s, e in found):.2f}s of "
                 f"{duration:.2f}s (>= {FULL_BLACK_FRACTION:.0%}) — "
                 "a whitelist can never whitewash a full black "
                 "picture [LOCKED]")
        for s, e in found:
            length = e - s
            print(f"INFO {kind} interval {s:.2f}-{e:.2f}s ({length:.2f}s)")
            if full_black:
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
                fail(f"digital silence {s:.2f}-{e:.2f}s (>= "
                     f"{DIGITAL_SILENCE_S}s at/below "
                     f"{DIGITAL_SILENCE_DB} dB, aligned threshold) — "
                     "room tone fills silence, digital silence is "
                     "forbidden [LOCKED 2026-12-23]; a whitelist can "
                     "never exempt it")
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
            worst, nframes = margin
            print(f"INFO cream/white edge margin worst over {nframes} "
                  "sampled frame(s), cream+white/white per edge: "
                  + ", ".join(f"{n} {worst[n][0]:.3f}/{worst[n][1]:.3f}"
                              for n in worst)
                  + " (numbers: continuity-review rules [TEST])")
            over = [n for n in worst
                    if worst[n][0] > CREAM_WHITE_MAX
                    or worst[n][1] > WHITE_MAX]
            if over:
                warn("cream/white box margin over the continuity-"
                     "review thresholds on "
                     + ", ".join(f"{n} (cream+white {worst[n][0]:.3f}"
                                 f" / white {worst[n][1]:.3f})"
                                 for n in over)
                     + " [TEST, WARN only; per edge/pair, never "
                       "hidden by the 4-edge combined fraction]")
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
    print("PASS technical QC evidence (WARNs above stand, incl. any "
          "[TEST pending Skipper] item; eye/ear verdict still owed)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
