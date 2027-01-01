#!/usr/bin/env python3
"""B16, B17, E30: cakupan diukur dari isi, bukti burn-in diukur, bab tidak
dobel. Exit 0 lulus, 3 ffmpeg absen."""
import json, pathlib, shutil, subprocess, sys, tempfile

A = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(A / "creator/scripts"), str(A / "review-qc/scripts")]
import assemble_ep2 as asm  # noqa: E402
import assembly_qc as qc  # noqa: E402

NASKAH = """### Blok 1 — A
- **B1-01** [TAHUN: 1251] — One.
### Blok 2 — B
- **B2-01** [TAHUN: 1251] — Two.
"""


def main():
    if not shutil.which("ffmpeg"):
        print("NOT MEASURED: ffmpeg absen")
        return 3
    with tempfile.TemporaryDirectory() as t:
        td = pathlib.Path(t)
        (td / "n.md").write_text(NASKAH, encoding="utf-8")
        blok = lambda n: {"id": "B%d" % n, "heading": "Blok %d — %s"
                          % (n, "AB"[n - 1]), "lines": [
                              {"id": "B%d-01" % n, "onset_s": 0.0,
                               "duration_s": 1.0}]}
        man = lambda *n: {"acts": [{"blocks": [blok(i) for i in n]}]}
        assert asm.seluruh_naskah(man(1), td / "n.md") is False
        assert asm.seluruh_naskah(man(1, 2), td / "n.md") is True
        assert asm.seluruh_naskah(man(1), td / "tidak-ada.md") is None

        def video(nama, vf):
            subprocess.run(
                ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i",
                 "color=c=0x204060:size=320x180:rate=24:duration=1", "-vf",
                 vf, "-pix_fmt", "yuv420p", str(td / nama)], check=True)
            return td / nama

        plak = video("plak.mp4", "drawbox=x=60:y=140:w=200:h=24:"
                     "color=0xE8DCC0:t=fill")
        polos = video("polos.mp4", "null")
        (td / "f.json").write_text(json.dumps(
            {"subtitles": {"plaque_color": "#E8DCC0"}}), encoding="utf-8")
        m = dict(man(1), format_file="f.json")
        ev = td / "ev"
        ev.mkdir()
        cek = lambda v: qc.cek_bukti_frame(v, ev, m, td)
        (ev / "B1.png").write_bytes(b"x")
        assert "bukan gambar" in cek(plak)[0][0]
        for v, lulus in ((plak, True), (polos, False)):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0.5",
                            "-i", str(v), "-frames:v", "1",
                            str(ev / "B1.png")], check=True)
            assert (cek(v) == ([], [])) is lulus, cek(v)
        assert cek(plak)[0], "frame dari file lain harus ditolak"

        bab = {"acts": [{"id": "a", "blocks": [{"onset_s": 0}]},
                        {"id": "b", "blocks": [{"onset_s": 1.6}]},
                        {"id": "c", "blocks": [{"onset_s": 2.4}]}]}
        (td / "m.json").write_text(json.dumps(bab), encoding="utf-8")
        r = subprocess.run(
            [sys.executable, "-X", "utf8", "-I",
             str(A / "creator/scripts/chapters.py"), "--manifest",
             str(td / "m.json")], capture_output=True, text=True,
            encoding="utf-8")
        assert r.returncode == 1 and "same second" in r.stdout, r.stdout
    print("PASS test_sisa_audit")
    return 0


if __name__ == "__main__":
    sys.exit(main())
