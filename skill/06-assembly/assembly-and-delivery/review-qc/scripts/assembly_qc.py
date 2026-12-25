#!/usr/bin/env python3
"""Technical QC for an assembled Atlas file. Pass/fail per item, no score.

Checks (numbers from creator/assembly-rules.md, pointed to not owned):
ffprobe streams/resolution/fps/pix_fmt/colour tags, A/V duration
difference, loudness re-measured on the encoded file (ebur128 peak),
optional black/freeze/silence detection, sha256+bytes, and SRT cue
checks against the manifest. Anything unmeasurable is reported
NOT MEASURED, never PASS. External ffmpeg/ffprobe only.
Exit 0 all measured items pass, 1 a measured item fails,
2 cannot run (missing file/tool).
"""
import argparse, hashlib, json, pathlib, re, subprocess, sys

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
    i = re.search(r"I:\s*(-?[\d.]+) LUFS", tail)
    tp = re.search(r"Peak:\s*(-?[\d.]+) dBFS", tail)
    if not i or not tp:
        return None
    return float(i.group(1)), float(tp.group(1))


def detect(path, filt, label):
    code, _, err = run(["ffmpeg", "-nostdin", "-i", str(path),
                        "-vf" if label != "silence" else "-af", filt,
                        "-f", "null", "-"])
    if code != 0:
        return None
    return re.findall(rf"{label}_start:\s*([\d.]+)", err)


def check_srt(srt_path, manifest_path):
    problems = []
    text = pathlib.Path(srt_path).read_text()
    cues = re.findall(r"(\d\d):(\d\d):(\d\d),(\d{3}) --> "
                      r"(\d\d):(\d\d):(\d\d),(\d{3})\n((?:.+\n?)+?)(?:\n|$)", text)
    spoken = []
    for c in cues:
        s = int(c[0]) * 3600 + int(c[1]) * 60 + int(c[2]) + int(c[3]) / 1000
        e = int(c[4]) * 3600 + int(c[5]) * 60 + int(c[6]) + int(c[7]) / 1000
        lines = [x for x in c[8].strip().split("\n") if x]
        spoken.append(" ".join(lines))
        if len(lines) > 2 or any(len(x) > 42 for x in lines):
            problems.append(f"cue at {s:.2f}s over 42x2: {lines}")
        if any(len(x.split()) < 2 for x in lines):
            problems.append(f"cue at {s:.2f}s line under 2 words: {lines}")
        if e - s > 7.0:
            problems.append(f"cue at {s:.2f}s duration {e-s:.2f}s > 7s")
        if e > s and sum(len(x) for x in lines) / (e - s) > 20:
            problems.append(f"cue at {s:.2f}s over 20 chars/s")
    if manifest_path:
        man = json.loads(pathlib.Path(manifest_path).read_text())
        want = " ".join(l["text"] for act in man.get("acts", [])
                        for b in act.get("blocks", []) for l in b.get("lines", []))
        norm = lambda t: re.sub(r"\s+([,.;:!?])", r"\1", re.sub(r"\s+", " ", t.replace("—", ","))).strip().lower()
        if norm(" ".join(spoken)) != norm(want):
            problems.append("SRT text != locked VO text in manifest")
    return problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", help="assembled media file")
    ap.add_argument("--expect", default="1920x1080")
    ap.add_argument("--fps", type=float, default=30)
    ap.add_argument("--detect", action="store_true",
                    help="also run black/freeze/silence detection (slower)")
    ap.add_argument("--srt")
    ap.add_argument("--manifest")
    a = ap.parse_args()
    if not a.file and not a.srt:
        print("nothing to check: pass --file and/or --srt"); return 2
    fails, not_measured = [], []

    def item(name, ok, detail=""):
        print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
        if not ok:
            fails.append(name)

    if a.file:
        p = pathlib.Path(a.file)
        if not p.exists():
            print(f"cannot run: {a.file} missing"); return 2
        data = p.read_bytes()
        print(f"INFO sha256 {hashlib.sha256(data).hexdigest()} bytes {len(data)}")
        info = probe(p)
        if info is None:
            print("cannot run: ffprobe failed (tool missing or unreadable file)")
            return 2
        streams = info.get("streams", [])
        v = next((s for s in streams if s["codec_type"] == "video"), None)
        au = next((s for s in streams if s["codec_type"] == "audio"), None)
        item("video-stream", v is not None)
        item("audio-stream", au is not None, "(no audio = FAIL, never silent pass)")
        if v:
            got = f"{v['width']}x{v['height']}"
            item("resolution", got == a.expect, f"{got} expect {a.expect}")
            num, den = (v.get("r_frame_rate", "0/1").split("/") + ["1"])[:2]
            fps = float(num) / float(den or 1)
            item("fps", abs(fps - a.fps) < 0.01, f"{fps:.3f} expect {a.fps}")
            item("pix_fmt", v.get("pix_fmt") == "yuv420p", v.get("pix_fmt", "?"))
            prim = v.get("color_primaries")
            if prim:
                item("color-primaries", prim == "bt709", prim)
            else:
                not_measured.append("color-primaries (untagged)")
                print("NOT MEASURED color-primaries (untagged stream)")
        if v and au and "duration" in v and "duration" in au:
            diff = abs(float(v["duration"]) - float(au["duration"]))
            item("av-duration-diff", diff <= 1.0 / a.fps + 0.05,
                 f"{diff:.3f}s (1 frame + AAC priming allowance)")
        else:
            not_measured.append("av-duration-diff")
            print("NOT MEASURED av-duration-diff (stream durations absent)")
        if au:
            loud = loudness(p)
            if loud is None:
                not_measured.append("loudness")
                print("NOT MEASURED loudness (ebur128 parse failed)")
            else:
                i, tp = loud
                item("loudness-I", abs(i - TARGET_I) <= TOL_I,
                     f"{i:.1f} LUFS target {TARGET_I}±{TOL_I}")
                item("true-peak", tp <= MAX_TP, f"{tp:.1f} dBTP max {MAX_TP}")
        if a.detect:
            for filt, label in (("blackdetect=d=0.1:pix_th=0.10", "black"),
                                ("freezedetect=n=-60dB:d=6", "freeze")):
                hits = detect(p, filt, label)
                if hits is None:
                    not_measured.append(label)
                    print(f"NOT MEASURED {label}detect")
                else:
                    item(f"{label}detect", not hits,
                         f"starts at {hits}" if hits else "none")
            hits = detect(p, "silencedetect=n=-50dB:d=3.5", "silence")
            if hits is None:
                not_measured.append("silence")
                print("NOT MEASURED silencedetect")
            else:
                # designed 3 s silences exist; longer ones need a written reason
                item("silencedetect>3.5s", not hits,
                     f"starts at {hits} (justify vs Rel phases)" if hits else "none")
    if a.srt:
        if not pathlib.Path(a.srt).exists():
            print(f"cannot run: {a.srt} missing"); return 2
        problems = check_srt(a.srt, a.manifest)
        item("srt-cues", not problems, "; ".join(problems[:5]))
    if not_measured:
        print("NOT MEASURED items:", ", ".join(not_measured),
              "— gate cannot fully pass on these")
    print("RESULT", "FAIL" if fails else "PASS (measured items)",
          ("fails: " + ", ".join(fails)) if fails else "")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
