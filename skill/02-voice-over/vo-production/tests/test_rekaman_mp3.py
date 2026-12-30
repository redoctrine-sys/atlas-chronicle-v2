#!/usr/bin/env python3
"""Rekaman sumber .mp3 diterima sama seperti .wav, dan naskah ber-STATUS
bahasa Indonesia yang dikunci Skipper dikenali. Butuh ffmpeg."""
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
VO = HERE.parent
sys.path.insert(0, str(VO / "creator" / "scripts"))
import audio_vo  # noqa: E402
import vo_manifest  # noqa: E402

NASKAH = """STATUS: %s
## BABAK I — uji
- **B1-01** [TAHUN: 1251] — One two three four.
- **B1-02** [TAHUN: 1251] — Five six seven eight.
"""


def nada(path, detik):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i",
                    "sine=frequency=300:sample_rate=24000:duration=%s"
                    % detik, "-ac", "1", str(path)], check=True)


def jalan(td, *extra):
    return subprocess.run(
        [sys.executable, "-X", "utf8", "-I", str(VO / "creator/scripts/vo_manifest.py"),
         "--naskah", str(td / "n.md"), "--vo-dir", str(td / "vo"),
         "--bahasa", "en", "--speed", "100",
         "--keluar", str(td / "m.json"), *extra],
        capture_output=True, text=True, encoding="utf-8")


def main():
    if not shutil.which("ffmpeg"):
        print("NOT MEASURED: ffmpeg absen")
        return 3
    with tempfile.TemporaryDirectory() as t:
        td = pathlib.Path(t)
        (td / "vo").mkdir()
        (td / "n.md").write_text(
            NASKAH % "TERKUNCI v1 — dikunci Skipper 2026-12-29",
            encoding="utf-8", newline="\n")
        nada(td / "vo/B1-01.mp3", 1.5)
        nada(td / "vo/B1-02.wav", 2.0)
        r = jalan(td)
        assert r.returncode == 0, r.stderr
        u = json.loads((td / "m.json").read_text(encoding="utf-8"))["unit"]
        assert [x["berkas"] for x in u] == ["B1-01.mp3", "B1-02.wav"]
        assert u[0]["sha256"] == hashlib.sha256(
            (td / "vo/B1-01.mp3").read_bytes()).hexdigest()
        assert abs(u[0]["durasi_dtk"] - 1.5) < 0.08, u[0]
        assert u[0]["onset_dtk"] is not None
        r = subprocess.run(
            [sys.executable, "-X", "utf8", "-I", str(VO / "review-qc/scripts/gvo_check.py"),
             "--manifest", str(td / "m.json"), "--vo-dir", str(td / "vo")],
            capture_output=True, text=True, encoding="utf-8")
        assert "format seragam: 24000 Hz" in r.stdout, r.stdout + r.stderr
        # dua sumber satu baris, dan MP3 rusak: galat bernama
        shutil.copy(td / "vo/B1-02.wav", td / "vo/B1-01.wav")
        r = jalan(td)
        assert r.returncode != 0 and "dua rekaman" in r.stderr, r.stderr
        (td / "vo/B1-01.wav").unlink()
        (td / "vo/B1-01.mp3").write_bytes(b"bukan audio")
        r = jalan(td)
        assert r.returncode != 0 and "B1-01" in r.stderr, r.stderr
        try:
            audio_vo.buka(td / "vo/B1-01.mp3")
        except ValueError:
            pass
        else:
            raise AssertionError("mp3 rusak terbaca")
        # naskah belum dikunci tetap ditolak
        for s in ("DRAFT", "TERKUNCI menunggu", "belum dikunci Skipper"):
            assert not vo_manifest.naskah_terkunci(s), s
    print("PASS test_rekaman_mp3")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
