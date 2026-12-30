#!/usr/bin/env python3
"""ref.crop tidak boleh gagal karena pembulatan float.

Ditemukan render uji 2026-12-29: still-card 1024x1280 di pembuka
blok 17/18 gagal di tengah match-zoom ("box offset can't be
negative") karena kotak crop mulai di -1e-13 px."""
import pathlib
import sys

from PIL import Image

P = pathlib.Path(__file__).resolve().parents[2] / "creator/scripts/rel_timeline_ref.py"


def muat():
    """Hanya fungsi crop: modulnya membuka font LFS saat diimpor."""
    sumber = P.read_text(encoding="utf8")
    a = sumber.index("def kotak_crop(")
    b = sumber.index("\ndef ", sumber.index("def crop("))
    ruang = {"Image": Image}
    exec(compile(sumber[a:b], str(P), "exec"), ruang)
    return ruang["crop"]


def main():
    crop, n = muat(), 0
    for ukuran in ((1024, 1280), (1920, 1080), (1333, 777)):
        im = Image.new("L", ukuran, 128)
        for w in range(40, 640, 7):
            for h in (w * 3 // 2, w, w * 9 // 16):
                for f in ((0, 0), (0.74, 0.5), (1, 1)):
                    k = crop(im, w, h, f)
                    assert k.size == (w, h) and k.getpixel((0, 0)) == 128
                    n += 1
    print("PASS", n, "crop")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
