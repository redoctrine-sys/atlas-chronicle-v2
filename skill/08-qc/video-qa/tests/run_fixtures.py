#!/usr/bin/env python3
"""Fixtures: good media must PASS, every bad path must be caught.

Covers video_qc.py after the Sonnet P0/P1 fix: good media +
realistic PASS report for this sha256/bytes + whitelist +
subtitle sidecar + declared fps/codec/duration expectations =
exit 0. No report / INCOMPLETE report = NOT MEASURED for the
07-report-only items, exit 3, never PASS (07 owns
technical QC, 08 reads its report, Skipper 2026-12-29). Damaged files FAIL in 08
whoever owns technical QC, with no report, an INCOMPLETE
report, or even a PASS report: black 75% of the file,
320x180 against a 1920x1080 lock, audio ending at 2 s of a
6 s video, loudness about -52 LUFS against the -16 lock,
wrong --expect. Defective evidence refuses: a report with
PASS then FAIL RESULT lines, a handwritten two-line report,
a subtitle sidecar with 1 good + 2 broken cue blocks, and a
file truncated to 50% whose faststart header still claims
6 s (full-decode check). Report sha mismatch or RESULT FAIL
= exit 1; no whitelist / no subtitle / undeclared
expectations = exit 3 NOT MEASURED; full/majority black FAIL
even whitelisted [LOCKED]; whole-file digital silence FAIL
even whitelisted (-inf LUFS) [LOCKED], while a 0.7 s digital-
silence gap only WARNs — the 0.5 s threshold is agent-origin
[TEST pending Skipper] and never FAILs on the number alone
(0.3 s gap does not even WARN); short black interval printed;
cream edge margin WARN per edge/pair (left+right-only and
left-only margins WARN) [TEST]; garbage/out-of-file subtitle
sidecar FAIL, also beside a good subtitle stream; bounded
memory on a long sampled margin run (streamed frames, peak
RSS asserted); invalid whitelist exit 2; --expect has no
default (missing = exit 2).
And contact_sheet.py: episode pagination (never one giant PNG),
shot mode (first/tail/last labelled), join mode (before/last-A/
first-B/after labelled), out-of-duration times refused exit 2
(join/shot/--times at 9999, join too close to a file edge),
no --font exit 2, missing file exit 2.

Media is generated with the external ffmpeg binary when present
(no download/install). If ffmpeg/ffprobe/font are absent or
generation fails, media cases are NOT MEASURED and the run exits
3 INCOMPLETE — never a silent PASS. Exit 0 all pass, 1 mismatch,
3 incomplete.
"""
import hashlib, json, os, pathlib, re, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
FAILURES = []


def run(script, *args):
    r = subprocess.run([sys.executable, "-X", "utf8", "-I", str(ROOT / script), *args],
                       capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def check(name, cond, detail=""):
    print(("PASS" if cond else "FAIL"), name, detail if not cond else "")
    if not cond:
        FAILURES.append(name)


def gen(td, name, vsrc, asrc, dur=6, extra_vf=None, extra_af=None):
    media = td / name
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", vsrc,
           "-f", "lavfi", "-i", asrc, "-t", str(dur)]
    if extra_vf:
        cmd += ["-vf", extra_vf]
    if extra_af:
        cmd += ["-af", extra_af]
    cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "24",
            "-c:a", "aac", "-b:a", "192k", str(media)]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    return media if r.returncode == 0 and media.exists() else None


def report_for(td, name, media, result="PASS"):
    """A realistic assembly_qc.py report: sha256+bytes line, item
    lines consistent with the RESULT, RESULT last. A two-line
    handwritten report is a separate refusal fixture below."""
    sha = hashlib.sha256(media.read_bytes()).hexdigest()
    p = td / name
    lines = [f"INFO sha256 {sha} bytes {media.stat().st_size}",
             "INFO burn-in presence not measured by this script; "
             "checklist frame evidence owns it",
             "PASS video-stream", "PASS audio-stream",
             "PASS resolution", "PASS fps", "PASS pix_fmt yuv420p",
             "PASS av-duration-diff",
             "PASS loudness-I -16.0 LUFS target -16.0±0.5",
             "PASS true-peak -1.5 dBTP max -1.0", "PASS blackdetect none",
             "PASS freezedetect none", "PASS digital-silence none"]
    if result == "PASS":
        lines.append("RESULT PASS (all items measured)")
    elif result == "FAIL":
        lines += ["FAIL blackdetect starts at [0.0]",
                  "RESULT FAIL fails: blackdetect"]
    else:
        lines += ["NOT MEASURED subtitles (--srt not given)",
                  "NOT MEASURED items: subtitles — gate cannot "
                  "fully pass on these",
                  "RESULT INCOMPLETE (nothing failed, items not "
                  "measured; gate not passed)"]
    p.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return p


# Windows has no `resource` module. The script runs inside the wrapper
# process and peak working set is read for it and for every process it
# starts (ffmpeg/ffprobe), matching SELF+CHILDREN on Linux. A failed
# read prints no MAXRSS_KB, so the check FAILs.
WINDOWS_PEAK_RSS = """
import ctypes, runpy, subprocess, sys
from ctypes import wintypes
kids = []
class Tracked(subprocess.Popen):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        kids.append(self)
subprocess.Popen = Tracked
class Counters(ctypes.Structure):
    _fields_ = [("cb", wintypes.DWORD), ("faults", wintypes.DWORD)] + [
        (n, ctypes.c_size_t) for n in
        ("peak", "ws", "qpp", "qp", "qpnp", "qnp", "pf", "ppf")]
kernel = ctypes.WinDLL("kernel32")
kernel.GetCurrentProcess.restype = wintypes.HANDLE
info = ctypes.WinDLL("psapi").GetProcessMemoryInfo
info.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.DWORD]
info.restype = wintypes.BOOL
def peak_kb(handle):
    c = Counters()
    c.cb = ctypes.sizeof(c)
    if not info(handle, ctypes.byref(c), c.cb):
        raise OSError("GetProcessMemoryInfo failed")
    return c.peak // 1024
code = 0
sys.argv = sys.argv[1:]
try:
    runpy.run_path(sys.argv[0], run_name="__main__")
except SystemExit as e:
    code = e.code
print("MAXRSS_KB", max([peak_kb(kernel.GetCurrentProcess())]
                       + [peak_kb(int(p._handle)) for p in kids]))
sys.exit(code)
"""


def label_font():
    """Font file for contact-sheet labels in these fixtures only.
    DejaVuSans when installed (Linux), else a sans already present on
    the system (Windows/macOS). None = NOT MEASURED, never a PASS."""
    linux = sorted(pathlib.Path("/usr/share/fonts").rglob("DejaVuSans.ttf"))
    win = pathlib.Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
    other = [win / "DejaVuSans.ttf", win / "arial.ttf",
             pathlib.Path("/System/Library/Fonts/Supplemental/Arial.ttf")]
    found = linux + [p for p in other if p.is_file()]
    return found[0].as_posix() if found else None


def main():
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        print("NOT MEASURED media fixtures (ffmpeg/ffprobe absent)")
        return 3
    font = label_font()
    if font is None:
        print("NOT MEASURED media fixtures (no DejaVuSans.ttf or Arial "
              "for contact-sheet labels)")
        return 3
    with tempfile.TemporaryDirectory() as td_s:
        td = pathlib.Path(td_s)
        probe_wav = td / "probe.wav"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi",
                        "-i", "sine=frequency=440:sample_rate=48000:d=6",
                        str(probe_wav)], capture_output=True)
        r = subprocess.run(["ffmpeg", "-nostdin", "-i", str(probe_wav),
                            "-af", "ebur128=peak=true", "-f", "null", "-"],
                           capture_output=True, text=True, encoding="utf-8")
        m = re.search(r"I:\s*(-?[\d.]+) LUFS",
                      r.stderr[r.stderr.rfind("Summary:"):])
        if not m:
            print("NOT MEASURED media fixtures (loudness probe failed)")
            return 3
        gain = -16.0 - float(m.group(1))
        tone = f"sine=frequency=440:sample_rate=48000,volume={gain:.2f}dB"
        good = gen(td, "good.mp4", "testsrc2=size=1920x1080:rate=24", tone)
        black = gen(td, "black.mp4", "color=c=black:size=1920x1080:rate=24",
                    tone)
        silent = gen(td, "silent.mp4", "testsrc2=size=1920x1080:rate=24",
                     "anullsrc=channel_layout=stereo:sample_rate=48000")
        # 0.2 s black insert inside otherwise good picture
        shortblack = gen(
            td, "shortblack.mp4", "testsrc2=size=1920x1080:rate=24", tone,
            extra_vf="drawbox=x=0:y=0:w=iw:h=ih:color=black:t=fill:"
                     "enable='between(t,2,2.2)'")
        # cream box margin: picture padded with near-cream
        cream = gen(td, "cream.mp4", "testsrc2=size=1824x984:rate=24", tone,
                    extra_vf="pad=1920:1080:48:48:color=0xF2E1B8")
        # 640x360 media for the S5/S6/P2 cases (cheaper detectors)
        good360 = gen(td, "good360.mp4", "testsrc2=size=640x360:rate=24",
                      tone)
        lrcream = gen(td, "lrcream.mp4", "testsrc2=size=592x360:rate=24",
                      tone, extra_vf="pad=640:360:24:0:color=0xF2E1B8")
        leftcream = gen(td, "leftcream.mp4",
                        "testsrc2=size=616x360:rate=24", tone,
                        extra_vf="pad=640:360:24:0:color=0xF2E1B8")
        gap07 = gen(td, "gap07.mp4", "testsrc2=size=640x360:rate=24",
                    tone, extra_af="volume=0:enable='between(t,2,2.7)'")
        gap03 = gen(td, "gap03.mp4", "testsrc2=size=640x360:rate=24",
                    tone, extra_af="volume=0:enable='between(t,2,2.3)'")
        cumblack = gen(
            td, "cumblack.mp4", "color=c=black:size=640x360:rate=24",
            tone, extra_vf="drawbox=x=0:y=0:w=iw:h=ih:color=white:"
                           "t=fill:enable='between(t,2.9,3.1)'")
        # P0 damaged-file probes (640x360 unless the damage is size)
        black75 = gen(
            td, "black75.mp4", "testsrc2=size=640x360:rate=24", tone,
            extra_vf="drawbox=x=0:y=0:w=iw:h=ih:color=black:t=fill:"
                     "enable='lt(t,4.5)'")
        small320 = gen(td, "small320.mp4",
                       "testsrc2=size=320x180:rate=24", tone)
        quiet = gen(td, "quiet.mp4", "testsrc2=size=640x360:rate=24",
                    f"sine=frequency=440:sample_rate=48000,"
                    f"volume={gain - 36:.2f}dB")
        audiostop = td / "audiostop.mp4"
        r = subprocess.run(
            ["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi",
             "-i", "testsrc2=size=640x360:rate=24", "-f", "lavfi",
             "-t", "2", "-i",
             "sine=frequency=440:sample_rate=48000,"
             f"volume={gain:.2f}dB", "-t", "6",
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "24",
             "-c:a", "aac", "-b:a", "192k", str(audiostop)],
            capture_output=True, text=True, encoding="utf-8")
        if r.returncode != 0 or not audiostop.exists():
            audiostop = None
        long1080 = gen(td, "long1080.mp4",
                       "color=c=0x336699:size=1920x1080:rate=24", tone,
                       dur=12)
        if not (good and black and silent and shortblack and cream
                and good360 and lrcream and leftcream and gap07
                and gap03 and cumblack and long1080 and black75
                and small320 and quiet and audiostop):
            print("NOT MEASURED media fixtures (ffmpeg generate failed)")
            return 3
        wl_empty = td / "whitelist.json"
        wl_empty.write_text(json.dumps(
            {"schema": "qc-whitelist/1", "ranges": []}), encoding="utf-8", newline="\n")
        wl_all = td / "whitelist-all.json"
        wl_all.write_text(json.dumps({"schema": "qc-whitelist/1",
            "ranges": [{"start_s": 0, "end_s": 6, "kind": "all",
                        "reason": "fixture: whole file declared"}]}), encoding="utf-8", newline="\n")
        wl_bad = td / "whitelist-bad.json"
        wl_bad.write_text(json.dumps({"schema": "nope", "ranges": []}), encoding="utf-8", newline="\n")
        srt = td / "subs.srt"
        srt.write_text("1\n00:00:00,000 --> 00:00:05,000\n"
                       "Baghdad was the centre of learning.\n", encoding="utf-8", newline="\n")
        rep_good = report_for(td, "report-good.txt", good)
        rep_black = report_for(td, "report-black.txt", black)
        rep_silent = report_for(td, "report-silent.txt", silent)
        rep_short = report_for(td, "report-short.txt", shortblack)
        rep_cream = report_for(td, "report-cream.txt", cream)
        rep_fail = report_for(td, "report-fail.txt", good, result="FAIL")

        qc = "review-qc/scripts/video_qc.py"
        base = ["--expect", "1920x1080", "--expect-fps", "24",
                "--expect-codec", "h264", "--expect-duration-s", "6",
                "--subtitle", str(srt), "--whitelist", str(wl_empty)]

        def q(media, report=None, extra=(), drop=()):
            args = ["--file", str(media)]
            skip = False
            for tok in base:
                if skip:
                    skip = False
                    continue
                if tok in drop:
                    skip = True
                    continue
                args.append(tok)
            if report:
                args += ["--assembly-report", str(report)]
            args += list(extra)
            return run(qc, *args)

        code, out = q(good, rep_good)
        check("good media + 07 PASS report same sha256 PASS",
              code == 0 and "fps 24.000" in out
              and "audio/video duration difference" in out
              and "edge margin" in out, out)
        check("loudness dibaca dari laporan 07, tidak diukur ulang (R-44)",
              "read from the 07 report" in out, out)
        code, out = q(good)
        check("tanpa laporan 07 loudness diukur di sini (R-44)",
              "measured here" in out, out)
        check("P0 no 07 report = NOT MEASURED exit 3, never PASS",
              code == 3 and "NOT MEASURED" in out
              and "07-report-only" in out
              and "07 owns" in out
              and "PASS technical" not in out, out)
        rep_inc = report_for(td, "report-inc.txt", good,
                             result="INCOMPLETE")
        code, out = q(good, rep_inc)
        check("P0 07 report INCOMPLETE = NOT MEASURED exit 3",
              code == 3 and "NOT MEASURED" in out
              and "INCOMPLETE" in out
              and "PASS technical" not in out, out)
        code, out = q(good, rep_black)
        check("07 report sha256 mismatch FAIL", code == 1, out)
        code, out = q(good, rep_fail)
        check("07 report RESULT FAIL holds 08 FAIL", code == 1, out)
        code, out = q(good, rep_good, drop=("--whitelist",))
        check("no whitelist = exit 3 NOT MEASURED", code == 3, out)
        code, out = q(good, rep_good, drop=("--subtitle",))
        check("no subtitle stream/sidecar = exit 3", code == 3, out)
        code, out = q(good, rep_good, drop=("--expect-fps",))
        check("fps expectation undeclared = exit 3", code == 3, out)
        code, out = q(black, rep_black)
        check("full black outside whitelist FAIL", code == 1, out)
        code, out = q(black, rep_black,
                      extra=("--whitelist", str(wl_all)))
        # last --whitelist wins in argparse; whole-file range declared
        check("full black whitelisted still FAIL [LOCKED]",
              code == 1 and "whitelist can never whitewash" in out, out)
        code, out = q(silent, rep_silent,
                      extra=("--whitelist", str(wl_all)))
        check("digital silence whitelisted still FAIL [LOCKED]",
              code == 1 and "digital silence" in out, out)
        code, out = q(shortblack, rep_short)
        check("short black interval printed, WARN-only layer",
              code == 0 and "INFO black interval" in out, out)
        code, out = q(cream, rep_cream)
        check("cream edge margin measured + WARN [TEST]",
              code == 0 and "WARN cream/white box margin" in out
              and "left+right" in out, out)
        code, out = run(qc, "--file", str(good), "--expect", "1280x720",
                        "--expect-fps", "24", "--expect-codec", "h264",
                        "--expect-duration-s", "6", "--subtitle", str(srt),
                        "--whitelist", str(wl_empty),
                        "--assembly-report", str(rep_good))
        check("wrong --expect FAIL [LOCKED resolution in 08]",
              code == 1 and "FAIL resolution" in out, out)
        code, out = q(good, rep_good, extra=("--whitelist", str(wl_bad)))
        check("invalid whitelist exit 2", code == 2, out)
        code, out = run(qc, "--file", str(good))
        check("--expect has no default (missing = exit 2)", code == 2, out)
        code, out = run(qc, "--file", str(td / "missing.mp4"),
                        "--expect", "1920x1080")
        check("missing file exit 2", code == 2, out)

        base360 = ["--expect", "640x360", "--expect-fps", "24",
                   "--expect-codec", "h264", "--expect-duration-s", "6",
                   "--subtitle", str(srt), "--whitelist", str(wl_empty)]

        def q360(media, extra=()):
            rep = report_for(td, f"report-{media.stem}.txt", media)
            return run(qc, "--file", str(media), *base360,
                       "--assembly-report", str(rep), *extra)

        code, out = q360(lrcream)
        check("S6 left+right-only cream margin WARN (combined < 0.45)",
              code == 0 and "WARN cream/white box margin" in out
              and "left+right (cream+white 1.000" in out, out)
        code, out = q360(leftcream)
        check("S6 left-only cream margin WARN per edge",
              code == 0 and "WARN cream/white box margin" in out
              and "left (cream+white 1.000" in out, out)
        code, out = q360(gap07)
        check("P1 0.7s digital-silence gap WARN only [TEST pending]",
              code == 0 and "WARN digital silence" in out
              and "TEST pending Skipper" in out
              and "FAIL digital silence" not in out, out)
        code, out = q360(gap03)
        check("P1 0.3s digital-silence gap does not WARN/FAIL",
              code == 0 and "digital silence" not in out, out)
        code, out = q360(cumblack, extra=("--whitelist", str(wl_all)))
        check("P2 cumulative black >=95% whitelisted still FAIL",
              code == 1 and "whitelist can never whitewash" in out, out)
        # --- P0 break-one-thing probes: damaged file, no report /
        # INCOMPLETE / PASS report must never exit 0 PASS
        def q360_report(media, report):
            args = ["--file", str(media), *base360]
            if report:
                args += ["--assembly-report", str(report)]
            return run(qc, *args)
        code, out = q360_report(black75, None)
        check("P0 black 75% no report FAIL (not exit 0 PASS)",
              code == 1 and "FAIL black intervals total" in out
              and "75%" in out, out)
        rep_b75_inc = report_for(td, "report-b75-inc.txt", black75,
                                 result="INCOMPLETE")
        code, out = q360_report(black75, rep_b75_inc)
        check("P0 black 75% INCOMPLETE report FAIL",
              code == 1 and "FAIL black intervals total" in out, out)
        code, out = q360(black75)
        check("P0 black 75% PASS report still FAIL in 08",
              code == 1 and "FAIL black intervals total" in out, out)
        code, out = run(qc, "--file", str(small320),
                        "--expect", "1920x1080", "--expect-fps", "24",
                        "--expect-codec", "h264",
                        "--expect-duration-s", "6",
                        "--subtitle", str(srt),
                        "--whitelist", str(wl_empty))
        check("P0 320x180 vs 1920x1080 lock no report FAIL",
              code == 1 and "FAIL resolution 320x180" in out, out)
        code, out = q360_report(audiostop, None)
        check("P0 audio stops at 2s of 6s no report FAIL",
              code == 1
              and "FAIL audio/video duration difference" in out, out)
        code, out = q360_report(quiet, None)
        check("P0 loudness ~-52 LUFS no report FAIL [LOCKED]",
              code == 1 and "FAIL loudness" in out, out)
        # --- P1 defective-evidence probes
        sha360 = hashlib.sha256(good360.read_bytes()).hexdigest()
        rep_two = td / "report-two-result.txt"
        rep_two.write_text(
            f"INFO sha256 {sha360} bytes {good360.stat().st_size}\n"
            "PASS resolution\nRESULT PASS (all items measured)\n"
            "FAIL blackdetect\nRESULT FAIL fails: blackdetect\n", encoding="utf-8", newline="\n")
        code, out = q360_report(good360, rep_two)
        check("P1 report PASS then FAIL RESULT refused",
              code == 1 and "defective evidence" in out, out)
        rep_hand = td / "report-handwritten.txt"
        rep_hand.write_text(
            f"INFO sha256 {sha360} bytes {good360.stat().st_size}\n"
            "RESULT PASS\n", encoding="utf-8", newline="\n")
        code, out = q360_report(good360, rep_hand)
        check("P1 handwritten two-line report refused",
              code == 1 and "defective evidence" in out, out)
        broken_srt = td / "broken.srt"
        broken_srt.write_text(
            "1\n00:00:00,000 --> 00:00:01,000\nGood cue.\n\n"
            "2\n00:00:XX,000 --> 00:00:03,000\nBroken cue.\n\n"
            "3\nnot-a-timestamp\nAlso broken.\n", encoding="utf-8", newline="\n")
        code, out = q360(good360,
                         extra=("--subtitle", str(broken_srt)))
        check("P1 sidecar 1 good + 2 broken cues FAIL, none dropped",
              code == 1 and "cue block" in out, out)
        trunc_src = td / "trunc-src.mp4"
        r = subprocess.run(
            ["ffmpeg", "-nostdin", "-v", "error", "-i", str(good360),
             "-c", "copy", "-movflags", "+faststart", str(trunc_src)],
            capture_output=True, text=True, encoding="utf-8")
        trunc = td / "trunc.mp4"
        if r.returncode == 0 and trunc_src.exists():
            data = trunc_src.read_bytes()
            trunc.write_bytes(data[:len(data) // 2])
            code, out = q360(trunc)
            check("P1 file truncated 50% FAIL on full decode",
                  code == 1 and "decode" in out, out)
        else:
            check("P1 truncated fixture generated", False, r.stderr)
        bad_srt = td / "bad.srt"
        bad_srt.write_text("not a cue --> not a cue\nhello\n", encoding="utf-8", newline="\n")
        code, out = q360(good360, extra=("--subtitle", str(bad_srt)))
        check("P2 garbage subtitle sidecar FAIL (bare -->)",
              code == 1 and "timestamp line malformed" in out, out)
        late_srt = td / "late.srt"
        late_srt.write_text("1\n00:00:30,000 --> 00:00:32,000\n"
                            "Outside the file.\n", encoding="utf-8", newline="\n")
        code, out = q360(good360, extra=("--subtitle", str(late_srt)))
        check("P2 subtitle cue outside file FAIL",
              code == 1 and "outside the" in out, out)
        substream = td / "substream.mp4"
        r = subprocess.run(
            ["ffmpeg", "-nostdin", "-v", "error", "-i", str(good360),
             "-i", str(srt), "-c", "copy", "-c:s", "mov_text",
             str(substream)], capture_output=True, text=True, encoding="utf-8")
        if r.returncode == 0 and substream.exists():
            rep = report_for(td, "report-substream.txt", substream)
            args = ["--file", str(substream), "--expect", "640x360",
                    "--expect-fps", "24", "--expect-codec", "h264",
                    "--expect-duration-s", "6",
                    "--whitelist", str(wl_empty),
                    "--assembly-report", str(rep)]
            code, out = run(qc, *args)
            check("P2 subtitle stream alone measured, exit 0",
                  code == 0 and "subtitle stream" in out, out)
            code, out = run(qc, *args, "--subtitle", str(bad_srt))
            check("P2 garbage sidecar FAIL beside good stream",
                  code == 1 and "timestamp line malformed" in out, out)
        else:
            check("P2 subtitle stream fixture generated", False,
                  r.stderr)
        # S8: 48 sampled 1080p collage frames; holding them all
        # would cost ~300 MB on top of the interpreter. Streamed
        # one at a time, peak RSS stays bounded.
        rep_long = report_for(td, "report-long.txt", long1080)
        wrapper = (
            "import resource,subprocess,sys;"
            "r=subprocess.run(sys.argv[1:]);"
            "print('MAXRSS_KB',max("
            "resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,"
            "resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss));"
            "sys.exit(r.returncode)")
        child = [sys.executable, "-I"]
        if os.name == "nt":
            wrapper, child = WINDOWS_PEAK_RSS, []
        r = subprocess.run(
            [sys.executable, "-X", "utf8", "-I", "-c", wrapper, *child,
             str(ROOT / qc), "--file", str(long1080),
             "--expect", "1920x1080", "--expect-fps", "24",
             "--expect-codec", "h264", "--expect-duration-s", "12",
             "--subtitle", str(srt), "--whitelist", str(wl_empty),
             "--assembly-report", str(rep_long),
             "--margin-every-s", "0.25"],
            capture_output=True, text=True, encoding="utf-8")
        m = re.search(r"MAXRSS_KB (\d+)", r.stdout)
        peak_kb = int(m.group(1)) if m else -1
        print(f"INFO S8 peak RSS {peak_kb} KB over 48 sampled frames")
        check("S8 margin frames streamed, peak RSS bounded",
              r.returncode == 0 and 0 < peak_kb < 250000,
              r.stdout + r.stderr)

        cs = "creator/scripts/contact_sheet.py"
        sheets = td / "sheets-episode"
        code, out = run(cs, "--file", str(good), "--out", str(sheets),
                        "--mode", "episode", "--times", "0,1,2,3,4,5",
                        "--cols", "2", "--rows-per-sheet", "1",
                        "--font", font)
        sidecar = sheets / "frames.json"
        ok = code == 0 and sidecar.exists()
        if ok:
            data = json.loads(sidecar.read_text(encoding="utf-8"))
            ok = (len(data["sheets"]) == 3
                  and all((sheets / s).exists() for s in data["sheets"])
                  and [f["time_s"] for f in data["frames"]]
                  == [0.0, 1.0, 2.0, 3.0, 4.0, 5.0]
                  and all(f["label"] for f in data["frames"]))
        check("episode sheet paginated + labelled sidecar", ok, out)

        shots = td / "shots.json"
        shots.write_text(json.dumps(
            [{"id": "B01-01", "start_s": 0, "end_s": 4},
             {"id": "B01-02", "start_s": 4, "end_s": 6}]), encoding="utf-8", newline="\n")
        sheets = td / "sheets-shot"
        code, out = run(cs, "--file", str(good), "--out", str(sheets),
                        "--mode", "shot", "--shots", str(shots),
                        "--font", font)
        ok = code == 0 and (sheets / "frames.json").exists()
        if ok:
            data = json.loads((sheets / "frames.json").read_text(encoding="utf-8"))
            roles = [(f["group"], f["role"]) for f in data["frames"]]
            ok = (roles == [("B01-01", "first"), ("B01-01", "tail-2s"),
                            ("B01-01", "last"), ("B01-02", "first"),
                            ("B01-02", "last")]
                  and len(data["sheets"]) == 2)
        check("shot mode first/tail/last per shot", ok, out)

        joins = td / "joins.json"
        joins.write_text(json.dumps([{"id": "join-B01-B02", "at_s": 3}]), encoding="utf-8", newline="\n")
        sheets = td / "sheets-join"
        code, out = run(cs, "--file", str(good), "--out", str(sheets),
                        "--mode", "join", "--joins", str(joins),
                        "--font", font)
        ok = code == 0 and (sheets / "frames.json").exists()
        if ok:
            data = json.loads((sheets / "frames.json").read_text(encoding="utf-8"))
            ok = [f["role"] for f in data["frames"]] == \
                ["before-1s", "last-A", "first-B", "after-1s"]
        check("join mode boundary frames labelled", ok, out)

        joins9999 = td / "joins9999.json"
        joins9999.write_text(json.dumps([{"id": "join-x", "at_s": 9999}]), encoding="utf-8", newline="\n")
        code, out = run(cs, "--file", str(good), "--out",
                        str(td / "s-join9999"), "--mode", "join",
                        "--joins", str(joins9999), "--font", font)
        check("P2 join at 9999s refused exit 2, never clamped",
              code == 2 and "never clamped" in out, out)
        shots9999 = td / "shots9999.json"
        shots9999.write_text(json.dumps(
            [{"id": "B99", "start_s": 0, "end_s": 9999}]), encoding="utf-8", newline="\n")
        code, out = run(cs, "--file", str(good), "--out",
                        str(td / "s-shot9999"), "--mode", "shot",
                        "--shots", str(shots9999), "--font", font)
        check("P2 shot end 9999s refused exit 2",
              code == 2 and "never clamped" in out, out)
        code, out = run(cs, "--file", str(good), "--out",
                        str(td / "s-times9999"), "--mode", "episode",
                        "--times", "0,9999", "--font", font)
        check("P2 episode --times 9999 refused exit 2",
              code == 2 and "never clamped" in out, out)
        joins_edge = td / "joins-edge.json"
        joins_edge.write_text(json.dumps([{"id": "join-e", "at_s": 0.5}]), encoding="utf-8", newline="\n")
        code, out = run(cs, "--file", str(good), "--out",
                        str(td / "s-joinedge"), "--mode", "join",
                        "--joins", str(joins_edge), "--font", font)
        check("P2 join too close to file edge refused exit 2",
              code == 2 and "never clamped" in out, out)

        code, out = run(cs, "--file", str(good), "--out",
                        str(td / "s-nofont"), "--times", "0")
        check("contact sheet without --font exit 2", code == 2, out)
        code, out = run(cs, "--file", str(td / "missing.mp4"),
                        "--out", str(td / "s2"), "--font", font)
        check("contact sheet missing file exit 2", code == 2, out)
        # missing external tool = exit 2, never a traceback exit 1
        env = dict(os.environ, PATH="/nonexistent")
        for name, script, args in (
                ("video_qc missing ffmpeg/ffprobe exit 2", qc,
                 ["--file", str(good), "--expect", "1920x1080"]),
                ("contact_sheet missing ffmpeg/ffprobe exit 2", cs,
                 ["--file", str(good), "--out", str(td / "s3"),
                  "--font", font])):
            r = subprocess.run([sys.executable, "-X", "utf8", "-I", str(ROOT / script),
                                *args], capture_output=True, text=True,
                               env=env, encoding="utf-8")
            check(name, r.returncode == 2
                  and "tool missing" in r.stdout + r.stderr,
                  r.stdout + r.stderr)
    # Inventory tests needing absent mapstyle: NOT RUN, never PASS
    for _t in ("test_pixel_qc.py",):
        print(_t, "NOT RUN (butuh mapstyle/engine v1; bukan PASS)")
    # Gate aturan terkunci 2026-12-27: fixture FAIL/PASS mandiri
    code, out = run("tests/test_gate_20261227.py")
    check("gate 2026-12-27 fixture FAIL/PASS", code == 0
          and "FAILURES: none" in out, out[-2000:])
    # audit_shotplan_qc: beat lengkap aturan 2026-12-27 lolos,
    # level superseded ERROR
    sys.path.insert(0, str(ROOT / "creator" / "scripts"))
    import gate_aturan as _ga
    _inv = {k: {"status": "tidak-dipakai", "alasan": "fixture"}
            for k in _ga.kategori_raw_asset()}
    _inv["environment"] = {
        "status": "dipakai", "ref": "palet v4 §1L",
        "sublayer": {n: {"status": "dipakai", "ref": "fixture"}
                     for n in ("kota", "label", "jalan")}}
    _beat = {"id": "B1-01", "visual": "peta", "level": "war",
             "frame_km": 350, "resep_base": "palet-v4",
             "negara_vo": [], "mask": [],
             "environment_persen": 2.8,
             "jangkar_lokasi": {"nama": "Tigris", "jenis": "sungai",
                                "cara_baca": "berlabel"},
             "furniture": ["subtitle", "border"],
             # [LOCKED Skipper 2026-12-27 16:31] furniture
             # tunggal + SFX terpasang wajib per beat.
             "furniture_tunggal": {"chip_tahun": 1,
                                   "subtitle": 1},
             "sfx": {"direncanakan": [
                 {"cue": "whoosh-zoom", "detik": 1.2,
                  "file": "sfx/whoosh-zoom.wav"}],
                 "terpasang": True},
             "inventaris_aset": _inv,
             # aturan terkunci §1N dan §1H kini menahan
             "deklarasi_layer": [
                 "base-map", "base-wash", "wash-area-aktif",
                 "sungai-jalan", "pin-kota", "troop-banner", "label",
                 "furniture", "chip-tahun", "subtitle"],
             "deklarasi_label": [
                 {"kelas": "kota-penting", "teks": "Baghdad",
                  "font": "Cormorant SC SemiBold",
                  "ukuran_px": 44, "ref_daftar87": True}]}
    with tempfile.TemporaryDirectory() as td_s:
        td = pathlib.Path(td_s)
        plan = td / "plan.json"
        plan.write_text(json.dumps({"blok": [{"id": "B1", "beats": [
            _beat]}]}), encoding="utf-8", newline="\n")
        code, out = run("creator/scripts/audit_shotplan_qc.py", str(plan))
        check("audit beat sah non-wash exit 0", code == 0, out)
        plan.write_text(json.dumps({"blok": [{"id": "B1", "beats": [
            {"id": "B1-01", "visual": "peta", "level": "tactical",
             "km": 1000}]}]}), encoding="utf-8", newline="\n")
        code, out = run("creator/scripts/audit_shotplan_qc.py", str(plan))
        check("audit tactical superseded exit 1", code == 1
              and "level-superseded" in out, out)
        log = td / "qc-pixel-blok01.json"
        log.write_text(json.dumps({"frames": [
            {"frame": "f1", "temuan": [], "cakupan": {"ketat": True}}]}), encoding="utf-8", newline="\n")
        code, out = run("creator/scripts/cek_qc_log.py",
                        "--qc-pixel", str(log), "--final")
        check("cek_qc_log pixel-only coverage --final NOT MEASURED",
              code == 2 and "NOT MEASURED" in out, out)
    print("FAILURES:", FAILURES or "none")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
