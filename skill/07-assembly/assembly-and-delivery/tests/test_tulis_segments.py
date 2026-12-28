#!/usr/bin/env python3
"""tulis_segments.py: dua klip uji + deklarasi -> manifest lolos
manifest_check; PNG (juga PNG diganti nama .mp4) ditolak jelas
(review Opus T5/K2). Exit 3 bila ffmpeg absen (NOT MEASURED)."""
import json
import pathlib
import shutil
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from test_assembly_ep2 import run, write_tree  # noqa: E402

TULIS = "creator/scripts/tulis_segments.py"


def main():
    if not shutil.which("ffmpeg"):
        print("NOT MEASURED: ffmpeg absen")
        return 3
    with tempfile.TemporaryDirectory() as tmp:
        td = pathlib.Path(tmp)
        write_tree(td)
        man = json.loads((td / "assembly-manifest.json").read_text()) \
            if (td / "assembly-manifest.json").exists() else None
        assert man, "fixture tanpa manifest.json"
        lama = man.pop("segments")
        (td / "tanpa.json").write_text(json.dumps(man))
        rc, out = run(TULIS, "--manifest", str(td / "tanpa.json"),
                      "--segmen", str(td / "seg/B01.mp4"),
                      "--segmen", str(td / "seg/B02.mp4"),
                      "--out", str(td / "baru.json"))
        assert rc == 0, out
        baru = json.loads((td / "baru.json").read_text())["segments"]
        for a, b in zip(lama, baru):
            for k in ("sha256", "frames", "durasi_s", "onset_s",
                      "width", "height", "fps"):
                assert a[k] == b[k], (k, a[k], b[k])
            assert b["status"] == "UJI"
        rc, out = run("review-qc/scripts/manifest_check.py",
                      "--manifest", str(td / "baru.json"),
                      "--script", str(td / "script.md"),
                      "--vo-manifest", str(td / "vo-manifest.json"))
        assert rc == 0, out
        # negatif: PNG war/micro, dan PNG yang diganti nama
        (td / "seg/W.png").write_bytes(b"\x89PNG\r\n\x1a\n")
        rc, out = run(TULIS, "--manifest", str(td / "tanpa.json"),
                      "--segmen", str(td / "seg/W.png"),
                      "--out", str(td / "x.json"))
        assert rc == 1 and "PNG war/micro" in out, out
        import subprocess
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi",
                        "-i", "color=s=64x64", "-frames:v", "1",
                        str(td / "seg/G.png")], check=True)
        (td / "seg/G.png").rename(td / "seg/G.mp4")
        (td / "seg/G.deklarasi.json").write_text(
            json.dumps({"subtitle_terbakar": False}))
        rc, out = run(TULIS, "--manifest", str(td / "tanpa.json"),
                      "--segmen", str(td / "seg/G.mp4"),
                      "--out", str(td / "x.json"))
        assert rc == 1 and "FAIL" in out, out
        assert not (td / "x.json").exists()
    print("PASS test_tulis_segments")
    return 0


if __name__ == "__main__":
    sys.exit(main())
