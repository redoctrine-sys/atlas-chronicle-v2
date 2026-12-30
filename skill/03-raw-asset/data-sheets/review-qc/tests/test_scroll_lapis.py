"""Tes negatif cacat B5-08 2026-12-29: scroll base+teks saja
(tanpa still gabungan, tanpa border) wajib FAIL; empat lapis
peletakan 1 wajib lolos. Jalankan: python3 test_scroll_lapis.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "..", "creator", "scripts"))
from PIL import Image
from scroll_peletakan1 import cek_lapis_scroll, W, H


def lapis():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    im.paste((120, 90, 52, 204), (100, 100, 400, 400))
    return im


def main():
    penuh = {n: lapis() for n in ("base", "still", "border", "font")}
    assert cek_lapis_scroll(penuh) == [], cek_lapis_scroll(penuh)
    lama = {"base": lapis(), "font": lapis()}  # kasus B5-08 v1
    fails = cek_lapis_scroll(lama)
    assert any("still" in f for f in fails), fails
    assert any("border" in f for f in fails), fails
    kosong = dict(penuh, still=Image.new("RGBA", (W, H), (0, 0, 0, 0)))
    assert cek_lapis_scroll(kosong), "still alpha kosong harus FAIL"
    print("PASS test_scroll_lapis: base+teks saja FAIL (still+border hilang), empat lapis lolos")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
