#!/usr/bin/env python3
"""Build labelled contact sheets + frame sidecar from a rendered file.

Modes (format: ../support/evidence-pack.md):
- episode: 1 frame / --every s (default 6) or explicit --times,
  960x540 cells, two columns [LOCKED 2026-12-18], paginated
  (--rows-per-sheet) so a long episode never becomes one giant PNG.
- shot: --shots shots.json [{id, start_s, end_s}] — first frame,
  tail (end-2 s) and last frame per shot, one sheet per shot
  (paginated if needed).
- join: --joins joins.json [{id, at_s}] — frames at at-1 s, last
  frame of A, first frame of B, at+1 s per join, one sheet per join.

Every panel carries a burned label band above the image (id, role,
timestamp) drawn with the explicit --font file; there is no silent
system-font fallback, so --font is required. The JSON sidecar lists
every frame with exact timestamp, label, role and sheet file.
A sampled sheet never proves a duration defect absent.
Declared times are validated against the probed duration: an
out-of-range time (e.g. a join at 9999 s in a 6 s file) is refused
(exit 2), never silently clamped to the last frame and passed off
as boundary evidence.

Exit 0 sheets built, 2 cannot run (missing file/tool/font, invalid
arguments, no frames). External ffmpeg/ffprobe only.
"""
import argparse, json, math, pathlib, re, subprocess, sys


class ToolMissing(Exception):
    pass


def run(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    except FileNotFoundError as e:
        raise ToolMissing(e.filename or cmd[0])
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


def clamp(t, dur):
    return min(max(t, 0.0), max(dur - 0.05, 0.0))


def plan_frames(a, dur):
    """[(group_id, time_s, role)] or raises ValueError."""
    if a.mode == "episode":
        if a.times:
            times = [float(t) for t in a.times.split(",") if t.strip()]
            for t in times:
                if not 0 <= t <= dur:
                    raise ValueError(
                        f"--times {t}s outside file duration "
                        f"0-{dur:.2f}s (refused, never clamped)")
        else:
            if a.every <= 0:
                raise ValueError("--every must be > 0")
            times = [round(i * a.every, 3)
                     for i in range(int(dur // a.every) + 1)]
        return [("episode", clamp(t, dur), "sample")
                for t in sorted({clamp(t, dur) for t in times})]
    path = a.shots if a.mode == "shot" else a.joins
    if not path:
        raise ValueError(f"--mode {a.mode} requires "
                         f"--{'shots' if a.mode == 'shot' else 'joins'}")
    items = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    if not isinstance(items, list) or not items:
        raise ValueError(f"{path}: non-empty JSON list required")
    frames = []
    for it in items:
        gid = str(it.get("id") or "")
        if not gid:
            raise ValueError(f"{path}: every entry needs an id")
        if a.mode == "shot":
            start, end = float(it["start_s"]), float(it["end_s"])
            if end <= start:
                raise ValueError(f"{gid}: end_s must exceed start_s")
            if start < 0 or end > dur + 0.001:
                raise ValueError(
                    f"{gid}: shot {start}-{end}s outside file "
                    f"duration 0-{dur:.2f}s (refused, never clamped)")
            cand = [(start, "first")]
            if end - 2.0 >= start:  # tail frame inside this shot only
                cand.append((end - 2.0, "tail-2s"))
            cand.append((end - 0.05, "last"))
        else:
            at = float(it["at_s"])
            if not 0 < at < dur:
                raise ValueError(
                    f"{gid}: join at {at}s outside file duration "
                    f"0-{dur:.2f}s (refused, never clamped)")
            cand = [(at - 1.0, "before-1s"), (at - 0.04, "last-A"),
                    (at, "first-B"), (at + 1.0, "after-1s")]
            for t, role in cand:
                if not 0 <= t <= dur:
                    raise ValueError(
                        f"{gid}: {role} frame at {t:.2f}s outside "
                        f"file duration 0-{dur:.2f}s (join too close "
                        "to a file edge for +-1 s evidence; refused, "
                        "never clamped)")
        seen = set()
        for t, role in cand:
            t = round(clamp(t, dur), 3)
            if t in seen and a.mode == "shot":
                continue
            seen.add(t)
            frames.append((gid, t, role))
    return frames


def drawtext_escape(text):
    return (text.replace("\\", "\\\\").replace("'", "\\'")
            .replace(":", "\\:").replace("%", "\\%"))


def drawtext_fontfile(path):
    # Windows drive colon splits the drawtext option list, so it is
    # escaped like the label text; backslash paths become forward slash.
    return pathlib.Path(path).as_posix().replace(":", "\\:")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True)
    ap.add_argument("--out", required=True, help="output directory")
    ap.add_argument("--mode", choices=("episode", "shot", "join"),
                    default="episode")
    ap.add_argument("--times", help="episode mode: comma-separated seconds")
    ap.add_argument("--every", type=float, default=6.0,
                    help="episode sampling interval when --times absent")
    ap.add_argument("--shots", help="shot mode: JSON [{id,start_s,end_s}]")
    ap.add_argument("--joins", help="join mode: JSON [{id,at_s}]")
    ap.add_argument("--font", required=True,
                    help="explicit font file for panel labels "
                         "(episode font folder; no system fallback)")
    ap.add_argument("--cols", type=int, default=2)
    ap.add_argument("--rows-per-sheet", type=int, default=6)
    ap.add_argument("--cell", default="960x540")
    ap.add_argument("--label-band", type=int, default=40)
    a = ap.parse_args()
    src = pathlib.Path(a.file)
    if not src.exists():
        print(f"cannot run: file not found: {src}")
        return 2
    if not pathlib.Path(a.font).exists():
        print(f"cannot run: font not found: {a.font}")
        return 2
    m = re.fullmatch(r"(\d+)x(\d+)", a.cell or "")
    if not m or a.cols < 1 or a.rows_per_sheet < 1 or a.label_band < 16:
        print("cannot run: --cell must be WxH, --cols/--rows-per-sheet "
              ">= 1, --label-band >= 16")
        return 2
    cell_w, cell_h = int(m.group(1)), int(m.group(2))
    try:
        dur = duration(src)
        if dur is None or dur <= 0:
            print("cannot run: ffprobe duration unreadable")
            return 2
        planned = plan_frames(a, dur)
    except ToolMissing as e:
        print(f"cannot run: tool missing: {e}")
        return 2
    except Exception as e:
        print(f"cannot run: {e}")
        return 2
    if not planned:
        print("cannot run: no frame times")
        return 2
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    frames = []
    try:
        for i, (gid, t, role) in enumerate(planned):
            label = f"{gid} {role} {t:.2f}s"
            p = out / f"frame-{i:04d}-{t:.2f}s.png"
            vf = (f"scale={cell_w}:{cell_h},"
                  f"pad={cell_w}:{cell_h + a.label_band}:0:{a.label_band}"
                  f":color=black,"
                  f"drawtext=fontfile='{drawtext_fontfile(a.font)}':"
                  f"text='{drawtext_escape(label)}':x=8:y=8:"
                  f"fontsize={min(24, a.label_band - 12)}:fontcolor=white")
            code, _, err = run(["ffmpeg", "-nostdin", "-v", "error", "-ss",
                                f"{t:.3f}", "-i", str(src), "-frames:v", "1",
                                "-vf", vf, str(p)])
            if code != 0 or not p.exists():
                print(f"cannot run: frame extract failed at {t}s: "
                      f"{err.strip()}")
                return 2
            frames.append({"index": i, "group": gid, "role": role,
                           "time_s": t, "label": label, "file": p.name})
        # paginate: episode flows across sheets; shot/join keep each
        # group on its own sheet(s), never one giant PNG
        groups = []
        for f in frames:
            if a.mode == "episode":
                key = "episode"
            else:
                key = f["group"]
            if groups and groups[-1][0] == key:
                groups[-1][1].append(f)
            else:
                groups.append((key, [f]))
        per_sheet = a.cols * a.rows_per_sheet
        sheets = []
        for key, gframes in groups:
            for start in range(0, len(gframes), per_sheet):
                chunk = gframes[start:start + per_sheet]
                safe = re.sub(r"[^A-Za-z0-9_.-]+", "-", key)
                sheet = out / f"sheet-{safe}-{len(sheets) + 1:03d}.png"
                inputs = []
                for f in chunk:
                    inputs += ["-i", str(out / f["file"])]
                panel_h = cell_h + a.label_band
                filt = (f"xstack=inputs={len(chunk)}:layout="
                        + "|".join(f"{(j % a.cols) * cell_w}_"
                                   f"{(j // a.cols) * panel_h}"
                                   for j in range(len(chunk))))
                # xstack minimal 2 masukan; sisa satu frame disalin
                gabung = ["-filter_complex", filt] if len(chunk) > 1 else []
                code, _, err = run(["ffmpeg", "-nostdin", "-v", "error",
                                    *inputs, *gabung,
                                    "-frames:v", "1", str(sheet)])
                if code != 0 or not sheet.exists():
                    print(f"cannot run: sheet tile failed: {err.strip()}")
                    return 2
                for f in chunk:
                    f["sheet"] = sheet.name
                sheets.append(sheet.name)
    except ToolMissing as e:
        print(f"cannot run: tool missing: {e}")
        return 2
    sidecar = {"schema": "contact-sheet/2", "mode": a.mode,
               "source": str(src), "duration_s": dur, "cols": a.cols,
               "rows_per_sheet": a.rows_per_sheet, "cell": a.cell,
               "label_band_px": a.label_band, "sheets": sheets,
               "frames": frames}
    (out / "frames.json").write_text(json.dumps(sidecar, indent=2), encoding="utf-8")
    print(f"PASS contact sheets {sheets} ({len(frames)} labelled frames, "
          f"mode {a.mode}, sidecar frames.json)")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
