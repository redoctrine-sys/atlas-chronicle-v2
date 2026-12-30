#!/usr/bin/env python3
"""Render tidak boleh macet saat log ffmpeg banyak.

ffmpeg diganti tiruan yang menulis 1 MB ke stderr SEBELUM membaca
stdin: lebih besar dari pipa di OS mana pun, jadi pola lama
(stderr=PIPE dibaca sesudah semua frame) macet di Windows dan Linux.
Tiap kasus jalan di proses anak ber-batas waktu.
"""
import ast
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
SCRIPTS = os.path.join(HERE, "..", "creator", "scripts")

TIRUAN = '''
import sys, time
kode = int(sys.argv[1])
if kode == 99:  # hidup tapi tidak pernah membaca stdin
    sys.stderr.write("SEBAB-ASLI-FFMPEG\\n")
    sys.stderr.flush()
    time.sleep(120)
sys.stderr.write("baris log\\n" * 100000)
sys.stderr.write("SEBAB-ASLI-FFMPEG\\n")
sys.stderr.flush()
if kode == 0:
    while sys.stdin.buffer.read(1 << 20):
        pass
sys.exit(kode)
'''
ANAK = '''
import subprocess, sys
sys.path.insert(0, sys.argv[1])
import numpy as np
asli = subprocess.Popen
def palsu(cmd, *a, **k):
    return asli([sys.executable, sys.argv[2], sys.argv[3]], *a, **k)
subprocess.Popen = palsu
import render_frame_peta as R
frame = np.zeros((1080, 1920, 3), np.uint8)
try:
    R._tulis_mp4((frame for _ in range(12)), "x.mp4", "uji")
    print("SELESAI")
except ValueError as e:
    print("GALAT", e)
'''


def jalankan(kode, **env):
    with tempfile.TemporaryDirectory() as d:
        t, a = os.path.join(d, "t.py"), os.path.join(d, "a.py")
        open(t, "w", encoding="utf-8").write(TIRUAN)
        open(a, "w", encoding="utf-8").write(ANAK)
        p = subprocess.Popen(
            [sys.executable, "-X", "utf8", a, SCRIPTS, t, str(kode)],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            env=dict(os.environ, **env))
        try:
            return p.communicate(timeout=40)[0].decode()
        except subprocess.TimeoutExpired:
            p.kill()
            return "MACET"


def tes_tidak_macet():
    h = jalankan(0)
    assert "SELESAI" in h, h[-500:]


def tes_sebab_gagal_tampil():
    h = jalankan(3)
    assert "GALAT" in h and "SEBAB-ASLI-FFMPEG" in h, h[-500:]


def tes_batas_macet():
    """ffmpeg yang diam dihentikan dengan sebab, bukan ditunggu."""
    h = jalankan(99, ATLAS_FFMPEG_BATAS_DETIK="2")
    assert "MACET: tidak maju 2 detik" in h \
        and "SEBAB-ASLI-FFMPEG" in h, h[-500:]


def tes_frame_lambat_bukan_macet():
    """Waktu membuat frame tidak dihitung batas."""
    kode = ANAK.replace(
        "(frame for _ in range(12))",
        "((__import__('time').sleep(1.5), frame)[1] for _ in range(3))")
    assert kode != ANAK
    globals()["ANAK"], asli = kode, ANAK
    try:
        h = jalankan(0, ATLAS_FFMPEG_BATAS_DETIK="1")
    finally:
        globals()["ANAK"] = asli
    assert "SELESAI" in h, h[-500:]


def tes_batas_salah_ditolak():
    for v in ("abc", "-1", "nan", "inf"):
        h = jalankan(0, ATLAS_FFMPEG_BATAS_DETIK=v)
        assert "GALAT ATLAS_FFMPEG_BATAS_DETIK" in h, (v, h[-300:])


# Engine riwayat ep1 / bukti lama ber-path mesin lama: tidak dipakai
# ep2+, stderr-nya DEVNULL jadi tidak bisa macet.
RIWAYAT = {"rel_timeline_zoom_ke_world.py"}


def _pipe(node):
    return (isinstance(node, ast.Attribute) and node.attr == "PIPE") \
        or (isinstance(node, ast.Name) and node.id == "PIPE")


def popen_berstdin(sumber):
    """[(baris, stderr juga PIPE)] tiap Popen dengan stdin=PIPE."""
    keluar = []
    for n in ast.walk(ast.parse(sumber)):
        if isinstance(n, ast.Call) and getattr(
                n.func, "attr", getattr(n.func, "id", "")) == "Popen":
            k = {x.arg: x.value for x in n.keywords}
            if _pipe(k.get("stdin")):
                keluar.append((n.lineno, _pipe(k.get("stderr"))))
    return keluar


def tes_frame_hanya_lewat_helper():
    assert popen_berstdin(
        "import subprocess as s\n"
        "s.Popen([], stdin=s.PIPE, stderr=s.PIPE)") == [(2, True)]
    temuan, dibaca = [], 0
    for base in ("skill", "scripts", "reference"):
        for d, _, files in os.walk(os.path.join(ROOT, base)):
            for f in files:
                if f.endswith(".py") and f != "ffmpeg_pipa.py":
                    p = os.path.join(d, f)
                    dibaca += 1
                    temuan += ["%s:%d" % (os.path.relpath(p, ROOT), n)
                               for n, macet in popen_berstdin(
                                   open(p, encoding="utf8").read())
                               if macet or f not in RIWAYAT]
    assert dibaca > 100, dibaca
    assert not temuan, "pakai ffmpeg_pipa.tulis_ke_ffmpeg: %r" % temuan


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    gagal = 0
    for nama, fn in sorted(globals().copy().items()):
        if nama.startswith("tes_"):
            try:
                fn()
                print("[PASS]", nama)
            except AssertionError as e:
                gagal += 1
                print("[FAIL]", nama, str(e)[:400])
    print("FAILURES", gagal)
    sys.exit(1 if gagal else 0)
