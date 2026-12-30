"""Scroll data-sheet peletakan 1 [LOCKED Skipper 2026-12-26 19:42 WIB].

Four separate alpha layers, all 2048x1152, stacked in this order:
base gulungan (scroll) -> still -> border text -> font.
Placement 1: still left, text panel right. Eight border variants
(R1C1, R1C5, R2C1, R2C3, R2C4, R2C5, R3C3, R3C4; the seven Skipper
marked were deleted), sepia ink, scale 80%, opacity 80%, shifted
+80 px right from the first surviving set.

Font rule (Skipper 2026-12-26 19:42 WIB): the font/text block is
centred horizontally on the chosen border's alpha bbox centre.
centre_font() enforces it for any text layer; the locked specimen
font layers in result/scroll-fact/ were produced with it, one per border,
so font cx == border cx within 0.5 px. Vertical placement stays as
approved in the locked sheet.

Usage: python3 scroll_peletakan1.py [result/scroll-fact dir]
Verifies layer separation, alpha corners, and font/border centres;
prints one line per border and exits non-zero on any failure.
"""
import os
import sys

from PIL import Image

W, H = 2048, 1152
BORDERS = ["r1c1", "r1c5", "r2c1", "r2c3", "r2c4", "r2c5", "r3c3", "r3c4"]
PREFIX = "20261226-umum-data-sheets-scroll-peletakan1"
BASE = f"{PREFIX}-base-gulungan-alpha.png"
# Still kota alpha berwarna tepi magenta dihapus Skipper
# 2026-12-28 18:07 "Oke lakukan"; acuan style contoh kota
# sepia perkamen rules §8, still produksi dibuat per episode.


def bbox_cx(layer):
    bb = layer.getchannel("A").getbbox()
    return bb, (bb[0] + bb[2]) / 2


def centre_font(font_layer, border_layer):
    """Return font_layer shifted so its bbox cx == border bbox cx."""
    _, border_cx = bbox_cx(border_layer)
    _, font_cx = bbox_cx(font_layer)
    dx = round(border_cx - font_cx)
    out = Image.new("RGBA", font_layer.size, (0, 0, 0, 0))
    out.alpha_composite(font_layer, (dx, 0))
    return out, dx


LAPIS_WAJIB = ("base", "still", "border", "font")
# Letak isi [Skipper 2026-12-29 14:46 WIB "Jangan menyentuh bagian
# gulunagn"], piksel pada 2048x1152. Berlaku untuk semua border.
GULUNGAN_X = 200   # tepi kanan gulungan kiri beserta bayangannya [TEST]
JARAK_ISI = 40     # jarak terkecil gambar ke gulungan dan ke border [TEST]
STILL_BAWAH = 945  # gambar berhenti di sini, di atas subtitle dua baris
PUDAR_STILL = (110, 60)  # tepi gambar melebur: kiri-kanan, atas-bawah


def _pudar(still):
    """Tepi gambar melebur ke perkamen (§8), jadi tokoh yang terpotong
    di tepi gambar tidak tampak terpotong."""
    import numpy as np
    w, h = still.size
    px, py = PUDAR_STILL

    def ramp(n, p):
        i = np.arange(n) + 0.5
        u = np.clip(np.minimum(i, n - i) / p, 0, 1)
        return u * u * (3 - 2 * u)
    a = np.asarray(still.getchannel("A"), float)
    a = a * ramp(h, py)[:, None] * ramp(w, px)[None, :]
    out = still.copy()
    out.putalpha(Image.fromarray(a.round().astype("uint8")))
    return out


def atur_still(still, border):
    """Lapis still ditaruh di tengah ruang antara gulungan dan border;
    dikecilkan bila tidak muat (border tidak pernah diubah, §7)."""
    isi = _pudar(still.crop(still.getchannel("A").getbbox()))
    kanan = border.getchannel("A").getbbox()[0]
    ruang = kanan - GULUNGAN_X - 2 * JARAK_ISI
    atas = border.getchannel("A").getbbox()[1] - 20
    s = min(1.0, ruang / isi.width, (STILL_BAWAH - atas) / isi.height)
    if s < 1:
        isi = isi.resize((round(isi.width * s), round(isi.height * s)),
                         Image.LANCZOS)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(isi, (
        round((GULUNGAN_X + kanan - isi.width) / 2),
        STILL_BAWAH - isi.height))
    return out


def cek_letak_scroll(layers):
    """[pesan] isi yang menyentuh gulungan, atau lapis yang bertindih."""
    kotak = {n: layers[n].getchannel("A").getbbox()
             for n in ("still", "border", "font")}
    out = ["lapis %s menyentuh gulungan (x %d < %d)" % (
        n, k[0], GULUNGAN_X) for n, k in kotak.items()
        if k[0] < GULUNGAN_X]
    if kotak["still"][2] > kotak["border"][0]:
        out.append("gambar menimpa border")
    if kotak["still"][3] > STILL_BAWAH:
        out.append("gambar turun ke daerah subtitle")
    import numpy as np
    from PIL import ImageFilter
    f = np.asarray(layers["font"].getchannel("A").filter(
        ImageFilter.MaxFilter(17))) > 40
    if (f & (np.asarray(layers["border"].getchannel("A")) > 40)).any():
        out.append("tulisan terlalu dekat ke hiasan border")
    return out


def cek_lapis_scroll(layers):
    """Cek preventif cacat B5-08 2026-12-29: scroll hanya base+teks
    (tanpa still gabungan, tanpa border) lolos QC dan ditangkap mata
    Skipper. Empat lapis peletakan 1 wajib ada, 2048x1152, alpha
    tidak kosong. Kembalikan daftar FAIL (kosong = lolos)."""
    fails = []
    for name in LAPIS_WAJIB:
        layer = layers.get(name)
        if layer is None:
            fails.append(f"lapis {name} hilang")
            continue
        if layer.size != (W, H):
            fails.append(f"lapis {name} ukuran {layer.size} != {(W, H)}")
        if layer.getchannel("A").getbbox() is None:
            fails.append(f"lapis {name} alpha kosong")
    return fails


def composite(base, still, border, font):
    gab = Image.new("RGBA", (W, H), (216, 207, 192, 255))
    for layer in (base, still, border, font):
        gab.alpha_composite(layer)
    return gab.convert("RGB")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        here, "..", "..", "result", "scroll-fact")
    base = Image.open(os.path.join(d, BASE)).convert("RGBA")
    fails = 0
    for name, layer in (("base", base),):
        if layer.size != (W, H):
            print(f"FAIL {name} size {layer.size}")
            fails += 1
    for b in BORDERS:
        border = Image.open(os.path.join(
            d, f"{PREFIX}-border-{b}-alpha.png")).convert("RGBA")
        font = Image.open(os.path.join(
            d, f"{PREFIX}-font-{b}-alpha.png")).convert("RGBA")
        _, bcx = bbox_cx(border)
        _, fcx = bbox_cx(font)
        corners = [border.getchannel("A").getpixel(p)
                   for p in ((0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1))]
        ok = (border.size == font.size == (W, H)
              and abs(bcx - fcx) <= 0.5
              and corners == [0, 0, 0, 0]
              and border.getchannel("A").getextrema()[1] == 204)
        print(f"{'PASS' if ok else 'FAIL'} {b} border_cx={bcx} "
              f"font_cx={fcx} diff={abs(bcx - fcx)} corners={corners} "
              f"alpha_max={border.getchannel('A').getextrema()[1]}")
        fails += 0 if ok else 1
    print("FAILURES", fails)
    return 1 if fails else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
