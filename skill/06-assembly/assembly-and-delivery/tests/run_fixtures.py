#!/usr/bin/env python3
"""Fixtures for build_subtitles.py, chapters.py, assembly_qc.py.

Generates a tiny synthetic media file with the external ffmpeg binary
when present (no download/install); media checks are reported
NOT MEASURED when ffmpeg/ffprobe are absent. Exit 1 on any mismatch.
"""
import json, pathlib, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent


def run(script, *args):
    r = subprocess.run([sys.executable, "-I", str(ROOT / script), *args],
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def manifest():
    return {"schema": "assembly-manifest/1", "episode": "fixture",
            "output": {"width": 1920, "height": 1080, "fps": 30},
            "acts": [{"id": "act-1", "title": "Act One",
                      "chapter_title": "The Fixture Opens (1251)",
                      "blocks": [{"id": "B01", "heading": "Opening",
                                  "onset_s": 0.0,
                                  "lines": [
                                      {"id": "B01-01",
                                       "text": "Baghdad was the centre of learning — and of wealth.",
                                       "onset_s": 0.0, "duration_s": 4.0},
                                      {"id": "B01-02",
                                       "text": "In the west, a king taxed his own barons, "
                                               "because the crusade had emptied his treasury.",
                                       "onset_s": 4.5, "duration_s": 5.0}]}]},
                     {"id": "act-2", "title": "Act Two",
                      "chapter_title": "The Fixture Closes (1264)",
                      "blocks": [{"id": "B02", "heading": "Closing",
                                  "onset_s": 60.0, "lines": []}]}]}


def main():
    ok = True
    with tempfile.TemporaryDirectory() as td:
        td = pathlib.Path(td)
        man = td / "assembly-manifest.json"
        man.write_text(json.dumps(manifest()))
        code, out = run("creator/scripts/build_subtitles.py", "--manifest", str(man),
                        "--ass", str(td / "subs.ass"), "--srt", str(td / "subs.srt"))
        print("build_subtitles exit", code); ok &= code == 0
        ok &= (td / "subs.ass").exists() and "Dialogue:" in (td / "subs.ass").read_text()
        code, out = run("creator/scripts/chapters.py", "--manifest", str(man))
        print("chapters exit", code, out.strip().splitlines()[:2])
        ok &= code == 0 and out.startswith("00:00")
        bad = manifest(); bad["acts"][0]["blocks"][0]["onset_s"] = 5.0
        badp = td / "bad.json"; badp.write_text(json.dumps(bad))
        code, _ = run("creator/scripts/chapters.py", "--manifest", str(badp))
        print("chapters bad-onset exit", code); ok &= code == 1
        code, out = run("review-qc/scripts/assembly_qc.py", "--srt", str(td / "subs.srt"),
                        "--manifest", str(man))
        print("assembly_qc srt exit", code); ok &= code == 0
        if shutil.which("ffmpeg") and shutil.which("ffprobe"):
            media = td / "fixture.mp4"
            r = subprocess.run(
                ["ffmpeg", "-nostdin", "-v", "error",
                 "-f", "lavfi", "-i", "color=c=0xE8DCC0:s=1920x1080:r=30:d=2",
                 "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:d=2",
                 "-af", "volume=-23dB", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                 "-color_primaries", "bt709", "-c:a", "aac", "-shortest", str(media)],
                capture_output=True, text=True)
            if r.returncode != 0:
                print("NOT MEASURED media fixture (ffmpeg generate failed)")
            else:
                code, out = run("review-qc/scripts/assembly_qc.py", "--file", str(media),
                                "--expect", "1920x1080", "--detect")
                print(out)
                # synthetic tone is not at -16 LUFS: loudness must FAIL honestly,
                # blackdetect must catch the solid colour only if near-black (it is not)
                ok &= "PASS resolution" in out and "sha256" in out
                ok &= code == 1 and "FAIL loudness-I" in out
        else:
            print("NOT MEASURED media fixture (ffmpeg/ffprobe absent)")
    print("PASS" if ok else "FAIL", "fixtures")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
