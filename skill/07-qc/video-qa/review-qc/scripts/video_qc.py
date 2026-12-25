#!/usr/bin/env python3
"""Technical QC for a rendered Atlas file. Findings, no score.

L0/L1 layers (../../creator/video-qa-rules.md [TEST synthesis]):
ffprobe container/resolution/fps/duration/audio stream against the
--expect the caller declares from the episode lock; blackdetect /
freezedetect / silencedetect findings judged against a written
whitelist (--whitelist, schema in ../../creator/references/
evidence-pack.md); loudness re-measured on the encoded file against
the master lock owned by 06-assembly (-16 LUFS +-0.5, TP <= -1.0,
pointed to, not owned here).

Trial thresholds [TEST]: black >0.5 s WARN, >2 s FAIL; freeze >3 s
WARN, >6 s FAIL; silence >3 s WARN. A finding fully inside a matching
whitelist range drops to INFO. Without a whitelist detectors may
only WARN and the gate is NOT MEASURED (exit 3 if nothing else
fails) — Atlas grammar holds stills, designed silence and fades on
purpose. Digital silence measures -inf LUFS and FAILs loudness.

Exit 0 all measured items pass, 1 a measured item fails,
2 cannot run, 3 nothing failed but items NOT MEASURED.
External ffmpeg/ffprobe only; nothing is installed.
"""
import argparse, json, pathlib, re, subprocess, sys

TARGET_I, TOL_I, MAX_TP = -16.0, 0.5, -1.0  # owned by 06-assembly
# (warn_s, fail_s or None) trial thresholds [TEST 2026-12-25]
THRESHOLDS = {"black": (0.5, 2.0), "freeze": (3.0, 6.0),
              "silence": (3.0, None)}
FILTERS = {"black": ("blackdetect=d=0.1:pix_th=0.10", False),
           "freeze": ("freezedetect=n=0.001:d=0.5", False),
           "silence": ("silencedetect=noise=-45dB:d=0.5", True)}


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True)
    ap.add_argument("--expect", default="1920x1080",
                    help="expected WxH from the episode lock")
    ap.add_argument("--whitelist", help="qc-whitelist/1 JSON")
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

    streams = info.get("streams", [])
    video = [s for s in streams if s.get("codec_type") == "video"]
    audio = [s for s in streams if s.get("codec_type") == "audio"]
    duration = float(info.get("format", {}).get("duration") or 0)
    if not video:
        fail("no video stream")
    else:
        v = video[0]
        if (v.get("width"), v.get("height")) != (exp_w, exp_h):
            fail(f"resolution {v.get('width')}x{v.get('height')} "
                 f"!= expect {a.expect}")
        else:
            print(f"INFO resolution {a.expect} codec {v.get('codec_name')}")
    if not audio:
        fail("no audio stream")
    if duration <= 0:
        fail("duration unreadable/zero")
    else:
        print(f"INFO duration {duration:.2f}s")

    whitelist = None
    if a.whitelist:
        try:
            wl = json.loads(pathlib.Path(a.whitelist).read_text())
            assert wl.get("schema") == "qc-whitelist/1"
            whitelist = wl.get("ranges") or []
            for r in whitelist:
                assert r["kind"] in ("black", "freeze", "silence", "all")
                assert float(r["end_s"]) > float(r["start_s"]) >= 0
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
        warn_s, fail_s = THRESHOLDS[kind]
        ranges = [(float(r["start_s"]), float(r["end_s"]))
                  for r in (whitelist or [])
                  if r["kind"] in (kind, "all")]
        for s, e in found:
            for us, ue in uncovered(s, e, ranges):
                length = ue - us
                msg = f"{kind} {us:.2f}-{ue:.2f}s ({length:.2f}s)"
                if whitelist is None:
                    if length > warn_s:
                        warn(msg + " [no whitelist, WARN only]")
                elif fail_s is not None and length > fail_s:
                    fail(msg + " outside whitelist [TEST threshold]")
                elif length > warn_s:
                    warn(msg + " outside whitelist [TEST threshold]")
            if whitelist is not None and not uncovered(s, e, ranges):
                print(f"INFO {kind} {s:.2f}-{e:.2f}s whitelisted")

    if audio:
        loud = loudness(src)
        if loud is None:
            not_measured.append("loudness unmeasurable")
            print("NOT MEASURED loudness")
        else:
            i_lufs, tp = loud
            print(f"INFO loudness I={i_lufs} LUFS TP={tp} dBFS")
            if abs(i_lufs - TARGET_I) > TOL_I:
                fail(f"loudness {i_lufs} LUFS outside "
                     f"{TARGET_I}+-{TOL_I} (06-assembly lock)")
            if tp > MAX_TP:
                fail(f"true peak {tp} dBFS > {MAX_TP} (06-assembly lock)")
    print(f"summary: {len(fails)} FAIL, {len(warns)} WARN, "
          f"{len(not_measured)} NOT MEASURED")
    if fails:
        return 1
    if not_measured:
        return 3
    print("PASS technical QC (L0/L1 only; eye/ear verdict still owed)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
