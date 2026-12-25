#!/usr/bin/env python3
"""Build a contact sheet + frame sidecar from a rendered file.

External ffmpeg/ffprobe only (no install, no Pillow). Frames are
extracted at explicit --times (seconds) or every --every seconds
(default 6, the episode frame-QC sampling), clamped to duration-0.05,
written as individual PNGs plus one tiled sheet, and listed with
exact timestamps in frames.json beside the sheet. A sampled sheet
never proves a duration defect absent (see ../video-qa-rules.md).

Exit 0 sheet built, 2 cannot run (missing file/tool, no frames).
"""
import argparse, json, math, pathlib, subprocess, sys


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr


def duration(path):
    code, out, _ = run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "json", str(path)])
    if code != 0:
        return None
    try:
        return float(json.loads(out)["format"]["duration"])
    except Exception:
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True)
    ap.add_argument("--out", required=True, help="output directory")
    ap.add_argument("--times", help="comma-separated seconds, e.g. 0,6,12")
    ap.add_argument("--every", type=float, default=6.0,
                    help="sampling interval when --times absent")
    ap.add_argument("--cols", type=int, default=2)
    ap.add_argument("--cell", default="960x540")
    a = ap.parse_args()
    src = pathlib.Path(a.file)
    if not src.exists():
        print(f"cannot run: file not found: {src}")
        return 2
    dur = duration(src)
    if dur is None or dur <= 0:
        print("cannot run: ffprobe duration unreadable")
        return 2
    if a.times:
        try:
            times = [float(t) for t in a.times.split(",") if t.strip()]
        except ValueError:
            print("cannot run: --times must be comma-separated seconds")
            return 2
    else:
        if a.every <= 0:
            print("cannot run: --every must be > 0")
            return 2
        times = [round(i * a.every, 3) for i in range(int(dur // a.every) + 1)]
    times = sorted({min(max(t, 0.0), max(dur - 0.05, 0.0)) for t in times})
    if not times:
        print("cannot run: no frame times")
        return 2
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    frames = []
    for i, t in enumerate(times):
        p = out / f"frame-{i:04d}-{t:.2f}s.png"
        code, _, err = run(["ffmpeg", "-nostdin", "-v", "error", "-ss",
                            f"{t:.3f}", "-i", str(src), "-frames:v", "1",
                            "-vf", f"scale={a.cell.replace('x', ':')}",
                            str(p)])
        if code != 0 or not p.exists():
            print(f"cannot run: frame extract failed at {t}s: {err.strip()}")
            return 2
        frames.append({"index": i, "time_s": t, "file": p.name})
    rows = math.ceil(len(frames) / a.cols)
    sheet = out / "contact-sheet.png"
    inputs = []
    for f in frames:
        inputs += ["-i", str(out / f["file"])]
    filt = (f"xstack=inputs={len(frames)}:layout="
            + "|".join(f"{(i % a.cols) * int(a.cell.split('x')[0])}_"
                       f"{(i // a.cols) * int(a.cell.split('x')[1])}"
                       for i in range(len(frames))))
    code, _, err = run(["ffmpeg", "-nostdin", "-v", "error", *inputs,
                        "-filter_complex", filt, "-frames:v", "1",
                        str(sheet)])
    if code != 0 or not sheet.exists():
        print(f"cannot run: sheet tile failed: {err.strip()}")
        return 2
    sidecar = {"schema": "contact-sheet/1", "source": str(src),
               "duration_s": dur, "cols": a.cols, "rows": rows,
               "cell": a.cell, "sheet": sheet.name, "frames": frames}
    (out / "frames.json").write_text(json.dumps(sidecar, indent=2))
    print(f"PASS contact sheet {sheet} ({len(frames)} frames, "
          f"{a.cols}x{rows}, sidecar frames.json)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
