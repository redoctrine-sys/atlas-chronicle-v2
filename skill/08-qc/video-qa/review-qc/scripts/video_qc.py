#!/usr/bin/env python3
"""Technical QC evidence for a rendered Atlas file. Findings, no score.

Ownership [Skipper 2026-12-29 10:51 WIB "Setuju semua"]:
07-assembly `assembly_qc.py` owns and measures the assembled
file's technical QC; 08 reads its report. Loudness/true peak are
read from a valid RESULT PASS report for this exact file and only
measured here when there is no such report. What stays here,
because a gate that passes a damaged file is worse than no gate:

- A measured violation of a [LOCKED] rule FAILs here whoever
  owns the check: resolution against the declared episode lock
  (episode 2+ final 1920x1080 [LOCKED 2026-12-21]), the master
  loudness lock owned by 07-assembly (-16 LUFS +/-0.5, TP
  <= -1.0 [LOCKED]), no black frames at joins / visible damage
  (a majority-black picture FAILs; the fraction is an
  operational threshold, not a Skipper number), digital silence
  as a whole file (-inf LUFS; other sound fills silence
  [LOCKED 2026-12-23]), subtitles mandatory [LOCKED], and the
  declared brief itself (fps/codec/duration expectations the
  caller declares from the episode lock / shot plan — the brief
  is the spec [LOCKED]; measurement tolerances are operational).
  A present 07 report that says PASS does not override a
  measured [LOCKED] violation: that is an evidence
  contradiction, and it FAILs.
- Items only the 07 report holds and this script does not
  measure (pix_fmt/colour tags, per-segment A/V difference,
  1-frame black at joins, designed-silence/quote exemptions,
  SRT against manifest/locked script) are NOT MEASURED when
  the report is absent or RESULT INCOMPLETE — never PASS, exit
  3.
- [TEST] items WARN and never hold the gate: detector trial
  thresholds, cream/white edge margin, and the digital-silence
  interval threshold 0.5 s at/below -80 dB, whose number comes
  from an agent script (2026-12-25), not from Skipper — its
  status is [TEST pending Skipper], so an interval over it
  WARNs here and never FAILs on that number alone. The
  prohibition itself stays [LOCKED] (see -inf / missing-audio
  coverage above).

Evidence is not taken on trust: the 07 report must be a real
assembly_qc.py report (exactly one `INFO sha256 ... bytes N`
line naming this file's sha256 and byte size, exactly one
RESULT line as the last line, item lines consistent with that
RESULT — a two-line handwritten PASS, or PASS followed by
FAIL, refuses); a declared subtitle sidecar is validated cue
block by cue block (a malformed cue refuses, never silently
dropped beside a good one); and the file is fully decoded, so
a truncated file whose faststart header still claims the full
duration FAILs on decode errors / short decoded duration.
Whitelist limits [LOCKED]: a whitelist can never whitewash a
majority/full black picture or whole-file digital silence.
Other whitelisted detector findings drop to INFO, except
digital-silence intervals, which stay WARN [TEST pending
Skipper] even whitelisted; without a whitelist detectors only
WARN and the gate is NOT MEASURED. Memory is bounded: the
file hash and the edge-margin frames are streamed (one
collage frame held at a time), never the whole file or every
sampled frame.

Exit 0 all measured gate items pass, 1 a gate item fails,
2 cannot run (missing file/tool, invalid arguments/whitelist),
3 nothing failed but items NOT MEASURED.
External ffmpeg/ffprobe only; nothing is installed.
"""
import argparse, hashlib, json, math, pathlib, re, subprocess, sys
from collections import Counter

TARGET_I, TOL_I, MAX_TP = -16.0, 0.5, -1.0  # master lock [LOCKED],
# numbers owned by 07-assembly; a measured violation FAILs here
# whoever owns technical QC (see docstring).
# Digital-silence interval threshold 0.5 s at/below -80 dB: the
# number comes from an agent script (this script, 2026-12-25,
# a5b576b; 07 assembly_qc.py had 1.0 s the same day), not from
# Skipper. "Newer wins" between two agent constants is not a
# lock, so the threshold is [TEST pending Skipper] and an
# interval over it WARNs here, never FAILs on the number alone.
# The prohibition (music or other sound fills silence) is [LOCKED
# 2026-12-23] and FAILs in its unambiguous forms: -inf LUFS
# whole file, no audio stream, gross missing audio coverage.
DIGITAL_SILENCE_S, DIGITAL_SILENCE_DB = 0.5, -80
# Cumulative black at/over this fraction of the duration is a
# majority-black picture: visible damage [LOCKED publish
# blocker; no black frames at joins], FAIL whatever the
# whitelist says. The fraction is an operational threshold
# (not a Skipper number), set at a majority so no fade/join
# grammar can reach it; shorter black stays [TEST] WARN.
MAJORITY_BLACK_FRACTION = 0.5
# trial thresholds [TEST 2026-12-25]: WARN only, never FAIL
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
    """Intervals at/below -80 dB for >= DIGITAL_SILENCE_S (0.5 s
    [TEST pending Skipper], see constant): digital silence, not
    designed silence over room tone. Reported WARN; the number
    alone never FAILs."""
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


def decode_check(path, duration):
    """(ok, message): fully decode video+audio. A truncated file
    whose faststart header still claims the full duration must
    not pass on probe metadata alone: decode errors, or a
    decoded duration grossly short of the declared one, FAIL."""
    code, _, err = run(["ffmpeg", "-nostdin", "-v", "error",
                        "-stats", "-i", str(path),
                        "-map", "0:v?", "-map", "0:a?",
                        "-f", "null", "-"])
    times = re.findall(r"time=(\d+):(\d{2}):(\d{2}(?:\.\d+)?)", err)
    decoded = None
    if times:
        hh, mm, ss = times[-1]
        decoded = int(hh) * 3600 + int(mm) * 60 + float(ss)
    errors = [ln.strip() for ln in err.splitlines()
              if ln.strip() and "time=" not in ln
              and not ln.strip().startswith(("frame=", "size="))]
    if code != 0:
        return False, (f"full decode failed (ffmpeg exit {code}): "
                       + (errors[0] if errors else "no detail"))
    if errors:
        return False, (f"full decode reported {len(errors)} "
                       f"error(s), first: {errors[0]} "
                       "(corrupt/truncated file, header metadata "
                       "does not overrule decode)")
    if decoded is None:
        return False, "full decode produced no decoded duration"
    if duration > 0 and decoded < duration - 0.5:
        return False, (f"decoded duration {decoded:.2f}s is "
                       f"grossly short of declared {duration:.2f}s "
                       "(truncated file; 0.5 s is an operational "
                       "tolerance, not a Skipper number)")
    return True, (f"full decode clean, decoded {decoded:.2f}s of "
                  f"declared {duration:.2f}s")


# Items only the 07 report holds; this script does not measure
# them, so without a PASS report they are NOT MEASURED.
REPORT_ONLY_ITEMS = (
    "07-report-only items (pix_fmt/colour tags, per-segment A/V "
    "difference, 1-frame black at joins, designed-silence/quote "
    "exemptions, SRT vs manifest/locked script)")


def loudness_dari_laporan(text):
    """(I, TP) dari laporan 07 yang sudah lolos parse, atau None."""
    i = re.findall(r"^PASS loudness-I (-?[\d.]+) LUFS", text, re.M)
    tp = re.findall(r"^PASS true-peak (-?[\d.]+) dBTP", text, re.M)
    if len(i) != 1 or len(tp) != 1:
        return None
    return float(i[0]), float(tp[0])


def parse_assembly_report(text, file_sha, file_bytes):
    """(state, problems): state in PASS/FAIL/INCOMPLETE/INVALID.

    A real assembly_qc.py report: exactly one
    `INFO sha256 <64hex> bytes <n>` line naming this file,
    exactly one RESULT line and it is the last non-empty line,
    and PASS/FAIL/NOT MEASURED item lines consistent with the
    RESULT. Anything else is defective evidence: a handwritten
    two-line PASS, PASS followed by FAIL, or a report for
    another file refuses instead of being read first-match."""
    lines = [ln.rstrip() for ln in text.splitlines() if ln.strip()]
    problems = []
    sha_lines = [ln for ln in lines
                 if re.match(r"INFO sha256 [0-9a-f]{64} bytes \d+$",
                             ln)]
    if len(sha_lines) != 1:
        problems.append(f"{len(sha_lines)} 'INFO sha256 ... bytes "
                        "N' line(s), expected exactly 1")
    else:
        m = re.match(r"INFO sha256 ([0-9a-f]{64}) bytes (\d+)$",
                     sha_lines[0])
        if m.group(1) != file_sha:
            problems.append(f"sha256 {m.group(1)[:12]}… != file "
                            f"sha256 {file_sha[:12]}… (report is "
                            "for another file)")
        if int(m.group(2)) != file_bytes:
            problems.append(f"bytes {m.group(2)} != file bytes "
                            f"{file_bytes}")
    results = [ln for ln in lines
               if re.match(r"RESULT (PASS|FAIL|INCOMPLETE)\b", ln)]
    if len(results) != 1:
        problems.append(f"{len(results)} RESULT line(s), expected "
                        "exactly 1")
        return "INVALID", problems
    if not lines or lines[-1] != results[0]:
        problems.append("RESULT line is not the last line of the "
                        "report (trailing content after the verdict)")
    result = re.match(r"RESULT (PASS|FAIL|INCOMPLETE)\b",
                      results[0]).group(1)
    pass_items = [ln for ln in lines if ln.startswith("PASS ")]
    fail_items = [ln for ln in lines if ln.startswith("FAIL ")]
    nm_items = [ln for ln in lines
                if ln.startswith("NOT MEASURED")]
    if result == "PASS":
        if not pass_items:
            problems.append("RESULT PASS with no PASS item lines "
                            "(not an assembly_qc.py report)")
        if fail_items:
            problems.append(f"RESULT PASS but {len(fail_items)} "
                            "FAIL item line(s) present")
        if nm_items:
            problems.append(f"RESULT PASS but {len(nm_items)} "
                            "NOT MEASURED line(s) present")
    elif result == "FAIL" and not fail_items:
        problems.append("RESULT FAIL with no FAIL item lines "
                        "(not an assembly_qc.py report)")
    elif result == "INCOMPLETE":
        if fail_items:
            problems.append("RESULT INCOMPLETE but FAIL item "
                            "line(s) present")
        if not nm_items:
            problems.append("RESULT INCOMPLETE with no NOT "
                            "MEASURED lines (not an "
                            "assembly_qc.py report)")
    if problems:
        return "INVALID", problems
    return result, []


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
            ["ffmpeg", "-nostdin", "-v", "error",
             # decoder frame threads grow with core count and hold one
             # frame each; capped so peak RSS does not depend on the PC
             "-threads", "4", "-i", str(path),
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
    """(ok, message): validated cue block by cue block. Every
    block (blank-line separated; WEBVTT header and NOTE/STYLE/
    REGION blocks excepted) must carry exactly one well-formed
    timestamp line (minutes/seconds < 60, end after start,
    inside the file) and non-empty text. A malformed cue beside
    a good one refuses — broken cues are never silently dropped
    and counted away; a bare '-->' proves nothing."""
    spath = pathlib.Path(path)
    if not spath.exists() or spath.stat().st_size == 0:
        return False, f"subtitle sidecar {path} missing/empty"
    text = spath.read_text(errors="replace", encoding="utf-8").replace("\r\n", "\n")
    blocks = [b for b in re.split(r"\n[ \t]*\n", text.strip())
              if b.strip()]
    cues, prev_start = 0, -1.0
    for bi, block in enumerate(blocks):
        lines = [ln for ln in block.split("\n") if ln.strip()]
        head = lines[0].strip()
        if bi == 0 and head.startswith("WEBVTT"):
            # header block: any '-->' inside it is a broken cue,
            # not header metadata
            if "-->" in block:
                return False, (f"subtitle sidecar {path} WEBVTT "
                               "header block contains a cue "
                               "timestamp (broken cue layout)")
            continue
        if head.startswith(("NOTE", "STYLE", "REGION")):
            if "-->" in block:
                return False, (f"subtitle sidecar {path} {head} "
                               "block contains a cue timestamp "
                               "(broken cue layout)")
            continue
        ts_at = [i for i, ln in enumerate(lines) if "-->" in ln]
        if len(ts_at) != 1:
            return False, (f"subtitle sidecar {path} cue block "
                           f"{bi + 1} has {len(ts_at)} timestamp "
                           "line(s), expected exactly 1 (broken "
                           "cue is not dropped): "
                           f"{head[:60]!r}")
        i = ts_at[0]
        if i > 1:
            return False, (f"subtitle sidecar {path} cue block "
                           f"{bi + 1} has {i} line(s) before its "
                           "timestamp (broken cue)")
        m = _CUE_TS.match(lines[i].strip())
        if not m or lines[i].strip()[m.end():].strip() \
                and not re.fullmatch(
                    r"[\w-]+:[^\s]+(\s+[\w-]+:[^\s]+)*",
                    lines[i].strip()[m.end():].strip()):
            return False, (f"subtitle sidecar {path} cue block "
                           f"{bi + 1} timestamp line malformed: "
                           f"{lines[i].strip()[:60]!r}")
        if int(m.group(2)) >= 60 or int(m.group(3)) >= 60 \
                or int(m.group(6)) >= 60 or int(m.group(7)) >= 60:
            return False, (f"subtitle sidecar {path} cue block "
                           f"{bi + 1} timestamp has minutes/"
                           f"seconds >= 60: {lines[i].strip()[:60]!r}")
        start = _cue_seconds(*m.group(1, 2, 3, 4))
        end = _cue_seconds(*m.group(5, 6, 7, 8))
        cues += 1
        if end <= start:
            return False, (f"subtitle sidecar {path} cue {cues} "
                           f"ends at/before its start ({start:.2f}-"
                           f"{end:.2f}s)")
        if start < prev_start:
            return False, (f"subtitle sidecar {path} cue {cues} "
                           f"starts at {start:.2f}s before the "
                           f"previous cue's {prev_start:.2f}s "
                           "(out of order)")
        prev_start = start
        if duration > 0 and (start >= duration
                             or end > duration + 1.0):
            return False, (f"subtitle sidecar {path} cue {cues} "
                           f"{start:.2f}-{end:.2f}s lies outside the "
                           f"{duration:.2f}s file")
        body = re.sub(r"<[^>]+>", "", "\n".join(lines[i + 1:])).strip()
        if not body:
            return False, (f"subtitle sidecar {path} cue {cues} "
                           "has no text")
    if not cues:
        return False, (f"subtitle sidecar {path} has no well-formed "
                       "cue timestamps")
    return True, (f"subtitle sidecar {path} present with "
                  f"{cues} well-formed cue(s), every cue block "
                  "validated (burn-in presence is frame evidence, "
                  "checklist-owned)")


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
                    help="operational duration tolerance")
    ap.add_argument("--subtitle", help="subtitle sidecar (SRT/VTT) path")
    ap.add_argument("--assembly-report",
                    help="07-assembly assembly_qc.py report for this file")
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

    # 07 owns technical QC (Skipper 2026-12-29 10:51 WIB);
    # unmeasured is unmeasured: without a PASS report the items
    # only 07 holds are NOT MEASURED (exit 3), never PASS; a
    # defective/contradictory report FAILs as evidence; measured
    # [LOCKED] violations below FAIL whoever owns the check.
    loud_07 = None
    if not a.assembly_report:
        warn("no 07-assembly technical QC report (07 owns "
             "technical QC, 08 reads its report)")
        not_measured.append(REPORT_ONLY_ITEMS + " — no 07 report")
        print("NOT MEASURED " + REPORT_ONLY_ITEMS
              + " (no 07-assembly report; not PASS)")
    else:
        rpath = pathlib.Path(a.assembly_report)
        if not rpath.exists():
            print(f"cannot run: assembly report not found: {rpath}")
            return 2
        state, problems = parse_assembly_report(
            rpath.read_text(errors="replace", encoding="utf-8"), file_sha, nbytes)
        if state == "INVALID":
            fail("07-assembly report is defective evidence: "
                 + "; ".join(problems))
        elif state == "FAIL":
            fail("07-assembly technical QC RESULT FAIL — 08 cannot "
                 "pass what 07 failed")
        elif state == "INCOMPLETE":
            warn("07-assembly report RESULT INCOMPLETE (07 owns "
                 "technical QC, 08 reads its report)")
            not_measured.append(REPORT_ONLY_ITEMS
                                + " — 07 report INCOMPLETE")
            print("NOT MEASURED " + REPORT_ONLY_ITEMS
                  + " (07 report INCOMPLETE; not PASS)")
        else:
            loud_07 = loudness_dari_laporan(
                rpath.read_text(errors="replace", encoding="utf-8"))
            print("INFO 07-assembly report RESULT PASS, sha256 + "
                  "bytes match this file, item lines consistent")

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
            fail(f"resolution {v.get('width')}x{v.get('height')} != "
                 f"declared episode lock {a.expect} [LOCKED "
                 "resolution; FAILs in 08 whoever owns technical "
                 "QC, a PASS report does not override it]")
        if a.expect_fps is None:
            not_measured.append("fps expectation not declared")
            print("NOT MEASURED fps expectation (no --expect-fps)")
        elif fps is None or abs(fps - a.expect_fps) > 0.01:
            fail(f"fps {fps} != declared episode lock "
                 f"{a.expect_fps} (brief is the spec [LOCKED]; "
                 "0.01 is an operational measurement tolerance)")
        if a.expect_codec is None:
            not_measured.append("codec expectation not declared")
            print("NOT MEASURED codec expectation (no --expect-codec)")
        elif v.get("codec_name") != a.expect_codec:
            fail(f"codec {v.get('codec_name')} != declared "
                 f"expectation {a.expect_codec} (brief is the "
                 "spec [LOCKED])")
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
            fail(f"duration {duration:.2f}s != declared shot-plan "
                 f"duration {a.expect_duration_s}s (brief is the "
                 f"spec [LOCKED]; tol {a.duration_tol_s}s is an "
                 "operational tolerance, not a Skipper number)")
    if video and audio:
        vd, ad = video[0].get("duration"), audio[0].get("duration")
        if vd is None or ad is None:
            not_measured.append("stream durations absent")
            print("NOT MEASURED audio/video duration difference "
                  "(stream durations absent)")
        else:
            diff = abs(float(vd) - float(ad))
            frame = 1.0 / fps if fps else 1.0 / 24  # fps ep2+ 24 vonis 1 2026-12-28
            print(f"INFO audio/video duration difference {diff:.3f}s "
                  f"(video {float(vd):.2f}s, audio {float(ad):.2f}s, "
                  f"1 frame = {frame:.3f}s)")
            if diff > 0.5:
                # audio (or video) coverage simply ends: the
                # remainder is missing/digitally silent, which
                # is audible damage, not the [TEST] 0.5 s
                # silence-interval threshold. 0.5 s here is an
                # operational gross-coverage bound.
                fail(f"audio/video duration difference {diff:.3f}s: "
                     "one stream ends grossly before the other "
                     "(missing coverage / trailing digital "
                     "silence) [LOCKED audible damage]")
            elif diff > frame + 0.1:
                warn(f"audio/video duration difference {diff:.3f}s "
                     "over 1 frame + AAC priming allowance "
                     "[TEST integration gate, pending Skipper]")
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

    ok, msg = decode_check(src, duration)
    if ok:
        print("INFO", msg)
    else:
        fail(msg)

    whitelist = None
    if a.whitelist:
        try:
            wl = json.loads(pathlib.Path(a.whitelist).read_text(encoding="utf-8"))
            assert isinstance(wl, dict)
            assert wl.get("schema") == "qc-whitelist/1"
            whitelist = wl.get("ranges")
            assert isinstance(whitelist, list)
            for r in whitelist:
                assert isinstance(r, dict)
                assert r["kind"] in ("black", "freeze", "silence", "all")
                assert type(r["start_s"]) in (int, float)
                assert type(r["end_s"]) in (int, float)
                assert float(r["end_s"]) > float(r["start_s"]) >= 0
                assert duration == 0 or float(r["end_s"]) <= duration + 0.5
                assert isinstance(r.get("reason"), str) \
                    and r["reason"].strip()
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
        # Majority/full black is cumulative: intervals totalling
        # >= 50% of the duration FAIL whatever the whitelist or
        # a PASS report says (visible damage / no black frames
        # at joins [LOCKED]; the fraction is operational).
        # Shorter black is WARN here [TEST trial threshold];
        # 1-frame black at joins is a 07-report-only item above.
        black_total = sum(e - s for s, e in found)
        full_black = kind == "black" and duration > 0 and \
            black_total >= MAJORITY_BLACK_FRACTION * duration
        if full_black:
            fail(f"black intervals total {black_total:.2f}s of "
                 f"{duration:.2f}s "
                 f"({black_total / duration:.0%}, majority/full "
                 "black picture) — a whitelist can never "
                 "whitewash it [LOCKED visible damage; fraction "
                 "operational, not a Skipper number]")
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
                warn(f"digital silence {s:.2f}-{e:.2f}s (>= "
                     f"{DIGITAL_SILENCE_S}s at/below "
                     f"{DIGITAL_SILENCE_DB} dB) — other sound fills "
                     "silence, digital silence is forbidden "
                     "[LOCKED 2026-12-23], but the 0.5 s number "
                     "is agent-origin [TEST pending Skipper], so "
                     "this interval WARNs and never FAILs on the "
                     "number alone; a whitelist does not drop it "
                     "to INFO")
            if duration and sum(e - s for s, e in ds) >= duration - 0.1:
                # seluruh berkas sunyi: laporan 07 tidak menutupinya
                loud_07 = None
        loud = loud_07 or loudness(src)
        if loud is None:
            not_measured.append("loudness unmeasurable")
            print("NOT MEASURED loudness")
        else:
            i_lufs, tp = loud
            print(f"INFO loudness I={i_lufs} LUFS TP={tp} dBFS "
                  + ("(read from the 07 report)" if loud_07
                     else "(measured here: no usable 07 report)"))
            if not math.isfinite(i_lufs):
                fail("loudness -inf LUFS (whole-file digital "
                     "silence) [LOCKED]")
            elif abs(i_lufs - TARGET_I) > TOL_I or tp > MAX_TP:
                fail(f"loudness I={i_lufs} LUFS TP={tp} dBFS "
                     "outside the master lock owned by "
                     f"07-assembly ({TARGET_I} +/-{TOL_I} LUFS, "
                     f"TP <= {MAX_TP}) [LOCKED; FAILs in 08 "
                     "whoever owns technical QC, a PASS report "
                     "does not override the measurement]")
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
    print("PASS technical QC evidence (all gate items measured; "
          "WARNs above stand, incl. any [TEST pending Skipper] "
          "item; eye/ear verdict still owed)")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
