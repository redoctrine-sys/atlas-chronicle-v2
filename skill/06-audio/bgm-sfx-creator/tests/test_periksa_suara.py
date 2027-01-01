#!/usr/bin/env python3
"""periksa_suara.py dengan nada sintetis. Butuh ffmpeg + numpy."""
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

SKRIP = pathlib.Path(__file__).resolve().parents[1] / "review-qc/scripts/periksa_suara.py"


def jalan(*arg):
    return subprocess.run([sys.executable, "-X", "utf8", "-I", str(SKRIP), *map(str, arg)],
                          capture_output=True, text=True, encoding="utf-8",
                          stdin=subprocess.DEVNULL, timeout=90)


def rekam(folder, kode, teks, detik):
    p = folder / (kode + ".mp3")
    subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-f", "lavfi", "-i",
                    "sine=frequency=300:sample_rate=24000:duration=%s" % detik,
                    "-af", "adelay=100,apad=pad_dur=0.2", "-ac", "1", str(p)],
                   check=True, stdin=subprocess.DEVNULL, timeout=60)
    return {"kode": kode, "teks_tts": teks, "durasi": detik + 0.3, "file": p.name,
            "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}


def main():
    if not shutil.which("ffmpeg"):
        print("NOT MEASURED: ffmpeg absen")
        return 3
    with tempfile.TemporaryDirectory() as t:
        td = pathlib.Path(t)
        acuan, kiriman = td / "acuan", td / "kiriman"
        acuan.mkdir()
        kiriman.mkdir()
        teks = [" ".join(["kata"] * n) + "." for n in range(3, 9)]
        m = [rekam(acuan, "A%d" % i, x, 0.4 * (i + 3)) for i, x in enumerate(teks)]
        (acuan / "m.json").write_text(json.dumps({"baris": m}), encoding="utf-8")
        baris = [{"blok": 1, "kode": k, "berkas": k + ".mp3", "teks_kanon": teks[0],
                  "teks_tts": teks[0]} for k in ("B1", "B2")]
        (td / "lembar.json").write_text(json.dumps({"baris": baris}), encoding="utf-8")
        (kiriman / "m.json").write_text(json.dumps(
            {"baris": [rekam(kiriman, "B1", teks[0], 1.2)]}), encoding="utf-8")
        out = td / "h.json"
        r = jalan(td / "lembar.json", acuan, kiriman, "--json", out)
        assert r.returncode == 1, r.stdout + r.stderr
        assert "ULANG  B2: berkas tidak ada" in r.stdout, r.stdout
        assert "ULANG  B1" not in r.stdout and "TEST" in r.stdout, r.stdout
        assert "B1" in json.loads(out.read_text(encoding="utf-8"))["kiriman"]
        r = jalan(td / "lembar.json", acuan, kiriman, "--json", out)
        assert r.returncode == 2 and "--timpa" in r.stderr, r.stderr
        r = jalan(td / "tidak-ada.json", acuan, kiriman)
        assert r.returncode == 2 and "lembar rekam tidak ada" in r.stderr, r.stderr
        r = jalan(td / "lembar.json", kiriman, kiriman)
        assert r.returncode == 2 and "minimal 5" in r.stderr, r.stderr
    print("PASS test_periksa_suara")
    return 0


if __name__ == "__main__":
    sys.exit(main())
