#!/usr/bin/env python3
"""Fixtures: good media must PASS, every bad path must be caught.

Covers video_qc.py under the [TEST pending Skipper] ownership
model: good media + PASS report for this sha256 + whitelist +
subtitle sidecar + declared fps/codec/duration expectations =
exit 0; no report / INCOMPLETE report = WARN pending Skipper,
exit 0 (S3: [TEST] never holds the gate); no whitelist / no
subtitle / undeclared expectations = exit 3 NOT MEASURED; report
sha mismatch or RESULT FAIL = exit 1; full-file black FAIL even
whitelisted, cumulative >= 95% included [LOCKED]; digital silence
FAIL even whitelisted at the aligned 0.5 s threshold (0.7 s gap
FAILs, 0.3 s gap does not) [LOCKED]; short black interval
printed; cream edge margin WARN per edge/pair (left+right-only
and left-only margins WARN) [TEST]; garbage/out-of-file subtitle
sidecar FAIL, also beside a good subtitle stream; bounded memory
on a long sampled margin run (streamed frames, peak RSS asserted);
wrong --expect WARN only; invalid whitelist exit 2; --expect has
no default (missing = exit 2).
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
    r = subprocess.run([sys.executable, "-I", str(ROOT / script), *args],
                       capture_output=True, text=True)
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
    cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30",
            "-c:a", "aac", "-b:a", "192k", str(media)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return media if r.returncode == 0 and media.exists() else None


def report_for(td, name, media, result="PASS"):
    sha = hashlib.sha256(media.read_bytes()).hexdigest()
    p = td / name
    p.write_text(f"INFO sha256 {sha} bytes {media.stat().st_size}\n"
                 f"RESULT {result}\n")
    return p


def main():
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        print("NOT MEASURED media fixtures (ffmpeg/ffprobe absent)")
        return 3
    fonts = sorted(pathlib.Path("/usr/share/fonts").rglob("DejaVuSans.ttf"))
    if not fonts:
        print("NOT MEASURED media fixtures (no DejaVuSans.ttf for "
              "contact-sheet labels)")
        return 3
    font = str(fonts[0])
    with tempfile.TemporaryDirectory() as td_s:
        td = pathlib.Path(td_s)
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
        # 0.2 s black insert inside otherwise good picture
        shortblack = gen(
            td, "shortblack.mp4", "testsrc2=size=1920x1080:rate=30", tone,
            extra_vf="drawbox=x=0:y=0:w=iw:h=ih:color=black:t=fill:"
                     "enable='between(t,2,2.2)'")
        # cream box margin: picture padded with near-cream
        cream = gen(td, "cream.mp4", "testsrc2=size=1824x984:rate=30", tone,
                    extra_vf="pad=1920:1080:48:48:color=0xF2E1B8")
        # 640x360 media for the S5/S6/P2 cases (cheaper detectors)
        good360 = gen(td, "good360.mp4", "testsrc2=size=640x360:rate=30",
                      tone)
        lrcream = gen(td, "lrcream.mp4", "testsrc2=size=592x360:rate=30",
                      tone, extra_vf="pad=640:360:24:0:color=0xF2E1B8")
        leftcream = gen(td, "leftcream.mp4",
                        "testsrc2=size=616x360:rate=30", tone,
                        extra_vf="pad=640:360:24:0:color=0xF2E1B8")
        gap07 = gen(td, "gap07.mp4", "testsrc2=size=640x360:rate=30",
                    tone, extra_af="volume=0:enable='between(t,2,2.7)'")
        gap03 = gen(td, "gap03.mp4", "testsrc2=size=640x360:rate=30",
                    tone, extra_af="volume=0:enable='between(t,2,2.3)'")
        cumblack = gen(
            td, "cumblack.mp4", "color=c=black:size=640x360:rate=30",
            tone, extra_vf="drawbox=x=0:y=0:w=iw:h=ih:color=white:"
                           "t=fill:enable='between(t,2.9,3.1)'")
        long1080 = gen(td, "long1080.mp4",
                       "color=c=0x336699:size=1920x1080:rate=30", tone,
                       dur=12)
        if not (good and black and silent and shortblack and cream
                and good360 and lrcream and leftcream and gap07
                and gap03 and cumblack and long1080):
            print("NOT MEASURED media fixtures (ffmpeg generate failed)")
            return 3
        wl_empty = td / "whitelist.json"
        wl_empty.write_text(json.dumps(
            {"schema": "qc-whitelist/1", "ranges": []}))
        wl_all = td / "whitelist-all.json"
        wl_all.write_text(json.dumps({"schema": "qc-whitelist/1",
            "ranges": [{"start_s": 0, "end_s": 6, "kind": "all",
                        "reason": "fixture: whole file declared"}]}))
        wl_bad = td / "whitelist-bad.json"
        wl_bad.write_text(json.dumps({"schema": "nope", "ranges": []}))
        srt = td / "subs.srt"
        srt.write_text("1\n00:00:00,000 --> 00:00:05,000\n"
                       "Baghdad was the centre of learning.\n")
        rep_good = report_for(td, "report-good.txt", good)
        rep_black = report_for(td, "report-black.txt", black)
        rep_silent = report_for(td, "report-silent.txt", silent)
        rep_short = report_for(td, "report-short.txt", shortblack)
        rep_cream = report_for(td, "report-cream.txt", cream)
        rep_fail = report_for(td, "report-fail.txt", good, result="FAIL")

        qc = "review-qc/scripts/video_qc.py"
        base = ["--expect", "1920x1080", "--expect-fps", "30",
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
        check("good media + 06 PASS report same sha256 PASS",
              code == 0 and "fps 30.000" in out
              and "audio/video duration difference" in out
              and "edge margin" in out, out)
        code, out = q(good)
        check("S3 no 06 report = WARN pending Skipper, exit 0",
              code == 0 and "WARN no 06-assembly" in out
              and "pending Skipper" in out, out)
        rep_inc = report_for(td, "report-inc.txt", good,
                             result="INCOMPLETE")
        code, out = q(good, rep_inc)
        check("S3 06 report INCOMPLETE = WARN pending Skipper, exit 0",
              code == 0 and "RESULT INCOMPLETE" in out
              and "pending Skipper" in out, out)
        code, out = q(good, rep_black)
        check("06 report sha256 mismatch FAIL", code == 1, out)
        code, out = q(good, rep_fail)
        check("06 report RESULT FAIL holds 07 FAIL", code == 1, out)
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
                        "--expect-fps", "30", "--expect-codec", "h264",
                        "--expect-duration-s", "6", "--subtitle", str(srt),
                        "--whitelist", str(wl_empty),
                        "--assembly-report", str(rep_good))
        check("wrong --expect WARN only (06 report governs)",
              code == 0 and "WARN resolution" in out, out)
        code, out = q(good, rep_good, extra=("--whitelist", str(wl_bad)))
        check("invalid whitelist exit 2", code == 2, out)
        code, out = run(qc, "--file", str(good))
        check("--expect has no default (missing = exit 2)", code == 2, out)
        code, out = run(qc, "--file", str(td / "missing.mp4"),
                        "--expect", "1920x1080")
        check("missing file exit 2", code == 2, out)

        base360 = ["--expect", "640x360", "--expect-fps", "30",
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
        check("S5 0.7s digital-silence gap FAIL (aligned 0.5s)",
              code == 1 and "digital silence" in out, out)
        code, out = q360(gap03)
        check("S5 0.3s digital-silence gap does not FAIL",
              code == 0 and "FAIL digital silence" not in out, out)
        code, out = q360(cumblack, extra=("--whitelist", str(wl_all)))
        check("P2 cumulative black >=95% whitelisted still FAIL",
              code == 1 and "whitelist can never whitewash" in out, out)
        bad_srt = td / "bad.srt"
        bad_srt.write_text("not a cue --> not a cue\nhello\n")
        code, out = q360(good360, extra=("--subtitle", str(bad_srt)))
        check("P2 garbage subtitle sidecar FAIL (bare -->)",
              code == 1 and "no well-formed cue" in out, out)
        late_srt = td / "late.srt"
        late_srt.write_text("1\n00:00:30,000 --> 00:00:32,000\n"
                            "Outside the file.\n")
        code, out = q360(good360, extra=("--subtitle", str(late_srt)))
        check("P2 subtitle cue outside file FAIL",
              code == 1 and "outside the" in out, out)
        substream = td / "substream.mp4"
        r = subprocess.run(
            ["ffmpeg", "-nostdin", "-v", "error", "-i", str(good360),
             "-i", str(srt), "-c", "copy", "-c:s", "mov_text",
             str(substream)], capture_output=True, text=True)
        if r.returncode == 0 and substream.exists():
            rep = report_for(td, "report-substream.txt", substream)
            args = ["--file", str(substream), "--expect", "640x360",
                    "--expect-fps", "30", "--expect-codec", "h264",
                    "--expect-duration-s", "6",
                    "--whitelist", str(wl_empty),
                    "--assembly-report", str(rep)]
            code, out = run(qc, *args)
            check("P2 subtitle stream alone measured, exit 0",
                  code == 0 and "subtitle stream" in out, out)
            code, out = run(qc, *args, "--subtitle", str(bad_srt))
            check("P2 garbage sidecar FAIL beside good stream",
                  code == 1 and "no well-formed cue" in out, out)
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
        r = subprocess.run(
            [sys.executable, "-I", "-c", wrapper, sys.executable, "-I",
             str(ROOT / qc), "--file", str(long1080),
             "--expect", "1920x1080", "--expect-fps", "30",
             "--expect-codec", "h264", "--expect-duration-s", "12",
             "--subtitle", str(srt), "--whitelist", str(wl_empty),
             "--assembly-report", str(rep_long),
             "--margin-every-s", "0.25"],
            capture_output=True, text=True)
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
            data = json.loads(sidecar.read_text())
            ok = (len(data["sheets"]) == 3
                  and all((sheets / s).exists() for s in data["sheets"])
                  and [f["time_s"] for f in data["frames"]]
                  == [0.0, 1.0, 2.0, 3.0, 4.0, 5.0]
                  and all(f["label"] for f in data["frames"]))
        check("episode sheet paginated + labelled sidecar", ok, out)

        shots = td / "shots.json"
        shots.write_text(json.dumps(
            [{"id": "B01-01", "start_s": 0, "end_s": 4},
             {"id": "B01-02", "start_s": 4, "end_s": 6}]))
        sheets = td / "sheets-shot"
        code, out = run(cs, "--file", str(good), "--out", str(sheets),
                        "--mode", "shot", "--shots", str(shots),
                        "--font", font)
        ok = code == 0 and (sheets / "frames.json").exists()
        if ok:
            data = json.loads((sheets / "frames.json").read_text())
            roles = [(f["group"], f["role"]) for f in data["frames"]]
            ok = (roles == [("B01-01", "first"), ("B01-01", "tail-2s"),
                            ("B01-01", "last"), ("B01-02", "first"),
                            ("B01-02", "last")]
                  and len(data["sheets"]) == 2)
        check("shot mode first/tail/last per shot", ok, out)

        joins = td / "joins.json"
        joins.write_text(json.dumps([{"id": "join-B01-B02", "at_s": 3}]))
        sheets = td / "sheets-join"
        code, out = run(cs, "--file", str(good), "--out", str(sheets),
                        "--mode", "join", "--joins", str(joins),
                        "--font", font)
        ok = code == 0 and (sheets / "frames.json").exists()
        if ok:
            data = json.loads((sheets / "frames.json").read_text())
            ok = [f["role"] for f in data["frames"]] == \
                ["before-1s", "last-A", "first-B", "after-1s"]
        check("join mode boundary frames labelled", ok, out)

        joins9999 = td / "joins9999.json"
        joins9999.write_text(json.dumps([{"id": "join-x", "at_s": 9999}]))
        code, out = run(cs, "--file", str(good), "--out",
                        str(td / "s-join9999"), "--mode", "join",
                        "--joins", str(joins9999), "--font", font)
        check("P2 join at 9999s refused exit 2, never clamped",
              code == 2 and "never clamped" in out, out)
        shots9999 = td / "shots9999.json"
        shots9999.write_text(json.dumps(
            [{"id": "B99", "start_s": 0, "end_s": 9999}]))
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
        joins_edge.write_text(json.dumps([{"id": "join-e", "at_s": 0.5}]))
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
            r = subprocess.run([sys.executable, "-I", str(ROOT / script),
                                *args], capture_output=True, text=True,
                               env=env)
            check(name, r.returncode == 2
                  and "tool missing" in r.stdout + r.stderr,
                  r.stdout + r.stderr)
    print("FAILURES:", FAILURES or "none")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
