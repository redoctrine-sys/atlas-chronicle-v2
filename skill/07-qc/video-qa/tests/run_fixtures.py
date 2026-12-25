#!/usr/bin/env python3
"""Fixtures: good media must PASS, every bad path must be caught.

Covers video_qc.py (good 1080p at -16 LUFS with whitelist = exit 0,
no whitelist = exit 3 NOT MEASURED, black file FAIL outside whitelist
and PASS whitelisted, digital silence FAIL loudness, wrong --expect
FAIL, invalid whitelist = exit 2) and contact_sheet.py (sheet +
frames.json sidecar with exact timestamps, missing file = exit 2).

Media is generated with the external ffmpeg binary when present
(no download/install). If ffmpeg/ffprobe are absent or generation
fails, media cases are NOT MEASURED and the run exits 3 INCOMPLETE —
never a silent PASS. Exit 0 all pass, 1 mismatch, 3 incomplete.
"""
import json, pathlib, re, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
FAILURES = []


def run(script, *args):
    r = subprocess.run([sys.executable, "-I", str(ROOT / script), *args],
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def check(name, cond, detail=""):
    print(("PASS" if cond else "FAIL"), name, detail if not cond else "")
    if not cond:
        FAILURES.append(name)


def gen(td, name, vsrc, asrc, dur=6):
    media = td / name
    r = subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", vsrc,
         "-f", "lavfi", "-i", asrc, "-t", str(dur),
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
         "-c:a", "aac", "-b:a", "192k", str(media)],
        capture_output=True, text=True)
    return media if r.returncode == 0 and media.exists() else None


def main():
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        print("NOT MEASURED media fixtures (ffmpeg/ffprobe absent)")
        return 3
    with tempfile.TemporaryDirectory() as td_s:
        td = pathlib.Path(td_s)
        # measure a sine, then gain it to -16 LUFS for the good file
        probe_wav = td / "probe.wav"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi",
                        "-i", "sine=frequency=440:sample_rate=48000:d=6",
                        str(probe_wav)], capture_output=True)
        r = subprocess.run(["ffmpeg", "-nostdin", "-i", str(probe_wav),
                            "-af", "ebur128=peak=true", "-f", "null", "-"],
                           capture_output=True, text=True)
        m = re.search(r"I:\s*(-?[\d.]+) LUFS",
                      r.stderr[r.stderr.rfind("Summary:"):])
        if not m:
            print("NOT MEASURED media fixtures (loudness probe failed)")
            return 3
        gain = -16.0 - float(m.group(1))
        tone = f"sine=frequency=440:sample_rate=48000,volume={gain:.2f}dB"
        good = gen(td, "good.mp4", "testsrc2=size=1920x1080:rate=30", tone)
        black = gen(td, "black.mp4", "color=c=black:size=1920x1080:rate=30",
                    tone)
        silent = gen(td, "silent.mp4", "testsrc2=size=1920x1080:rate=30",
                     "anullsrc=channel_layout=stereo:sample_rate=48000")
        if not (good and black and silent):
            print("NOT MEASURED media fixtures (ffmpeg generate failed)")
            return 3
        wl_empty = td / "whitelist.json"
        wl_empty.write_text(json.dumps(
            {"schema": "qc-whitelist/1", "ranges": []}))
        wl_black = td / "whitelist-black.json"
        wl_black.write_text(json.dumps({"schema": "qc-whitelist/1",
            "ranges": [{"start_s": 0, "end_s": 6, "kind": "all",
                        "reason": "fixture: whole file declared"}]}))
        wl_bad = td / "whitelist-bad.json"
        wl_bad.write_text(json.dumps({"schema": "nope", "ranges": []}))

        qc = "review-qc/scripts/video_qc.py"
        code, out = run(qc, "--file", str(good), "--expect", "1920x1080",
                        "--whitelist", str(wl_empty))
        check("good media + whitelist PASS", code == 0, out)
        code, out = run(qc, "--file", str(good), "--expect", "1920x1080")
        check("no whitelist = exit 3 NOT MEASURED", code == 3, out)
        code, out = run(qc, "--file", str(black), "--expect", "1920x1080",
                        "--whitelist", str(wl_empty))
        check("black outside whitelist FAIL", code == 1, out)
        code, out = run(qc, "--file", str(black), "--expect", "1920x1080",
                        "--whitelist", str(wl_black))
        check("black whitelisted PASS", code == 0, out)
        code, out = run(qc, "--file", str(black), "--expect", "1920x1080")
        check("black no whitelist WARN only, exit 3", code == 3, out)
        code, out = run(qc, "--file", str(silent), "--expect", "1920x1080",
                        "--whitelist", str(wl_empty))
        check("digital silence FAIL loudness", code == 1, out)
        code, out = run(qc, "--file", str(good), "--expect", "1280x720",
                        "--whitelist", str(wl_empty))
        check("wrong --expect FAIL", code == 1, out)
        code, out = run(qc, "--file", str(good),
                        "--whitelist", str(wl_bad))
        check("invalid whitelist exit 2", code == 2, out)

        cs = "creator/scripts/contact_sheet.py"
        sheets = td / "sheets"
        code, out = run(cs, "--file", str(good), "--out", str(sheets),
                        "--times", "0,2,4")
        sidecar = sheets / "frames.json"
        ok = code == 0 and (sheets / "contact-sheet.png").exists() \
            and sidecar.exists()
        if ok:
            data = json.loads(sidecar.read_text())
            ok = [f["time_s"] for f in data["frames"]] == [0.0, 2.0, 4.0]
        check("contact sheet + sidecar timestamps", ok, out)
        code, out = run(cs, "--file", str(td / "missing.mp4"),
                        "--out", str(td / "s2"))
        check("contact sheet missing file exit 2", code == 2, out)
    print("FAILURES:", FAILURES or "none")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
