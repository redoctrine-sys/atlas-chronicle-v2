#!/usr/bin/env python3
"""Banner-nama (name plaque) — locked model, Skipper 2026-12-26 20:48 WIB.

"Pisah CoA, banner, alpha dan fontnya. Lampirkan gambar jadi sebagai
contoh peletakannya."

Three separate alpha layers, one aligned canvas, stacked in this order:
  1. banner layer  — generative torn-parchment plaque (swallowtail
     V-notch right, double sepia ink-rule, corner diamonds) + its soft
     shadow. Base alone: result/*-banner-nama-base-generatif-alpha.png
     (1999x410, empty: no text, no emblem from the generator).
  2. CoA layer     — the real locked shield token from ../shield/
     (never generator-drawn) + its soft shadow, overlapping the left
     edge of the plaque, vertically centred on it.
  3. font layer    — label in Cormorant SC SemiBold (typography set),
     centred in the text zone right of the CoA and left of the
     swallowtail notch, plus the optional faction line with centre
     diamond under the label.

Locked CoA size (Skipper's sizing sequence 2026-12-26 evening:
+30%, +30% lagi, -10%, -10% lagi): shield height =
plaque height x 1.16 x 1.30 x 1.30 x 0.90 x 0.90 (= x1.5879 plaque
height), width capped at plaque height x 0.95 x 1.3689. The CoA
protrudes above and below the plaque; canvas padding follows it so
nothing is clipped.

Usage:
  banner_name.py --label "ABBASID CALIPHATE" --party abbasid \
      --line 45,105,185 --width 1500 --out-dir <dir>
  banner_name.py --check   # locked layers stack to the locked example
"""
import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve()
BANNER_LABEL = HERE.parents[2]          # skill/03-raw-asset/banner-label
RAW = BANNER_LABEL.parent               # skill/03-raw-asset
RESULT = BANNER_LABEL / "result"
BASE = RESULT / "20261226-umum-banner-label-banner-nama-base-generatif-alpha.png"
FONT = (RAW / "typography/result/font/cormorant-sc"
        / "CormorantSC-SemiBold.ttf")
# Nama token dari pemiliknya: pihak UJI memakai nama file lain.
sys.path.insert(0, str(RAW / "shield/creator/scripts"))
from shield_flag_coa import out_name  # noqa: E402
INK = (62, 45, 28, 255)
COA_FACTOR = 1.30 * 1.30 * 0.90 * 0.90   # 1.3689, locked 2026-12-26
COA_HEIGHT = 1.16 * COA_FACTOR            # x plaque height
COA_WIDTH_CAP = 0.95 * COA_FACTOR         # x plaque height


def _text_w(draw, s, font, track):
    return sum(draw.textlength(c, font=font) + track for c in s) - track


def _draw_track(draw, xy, s, font, fill, track=0):
    x, y = xy
    for c in s:
        draw.text((x, y), c, font=font, fill=fill)
        x += draw.textlength(c, font=font) + track


def layers(label, party=None, line=None, w=1500):
    """Return (banner, coa, font) RGBA layers on one aligned canvas."""
    base = Image.open(BASE).convert("RGBA")
    h = int(w * base.height / base.width)
    plaque = base.resize((w, h), Image.LANCZOS)
    if party:
        pad_l = int(h * COA_WIDTH_CAP) // 2 - 8 + 40
        pad_y = (int(h * COA_HEIGHT) - h) // 2 + 26
    else:
        pad_l, pad_y = int(h * 0.72), int(h * 0.34)
    size = (w + pad_l + 40, h + 2 * pad_y)

    # 1 · banner layer (plaque + soft shadow)
    banner = Image.new("RGBA", size, (0, 0, 0, 0))
    shadow = Image.new("RGBA", size, (0, 0, 0, 0))
    sil = Image.new("RGBA", (w, h), (40, 28, 14, 110))
    sil.putalpha(plaque.split()[3].point(lambda v: int(v * 0.42)))
    shadow.alpha_composite(sil, (pad_l + 6, pad_y + 10))
    banner.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(7)))
    banner.alpha_composite(plaque, (pad_l, pad_y))

    # 2 · CoA layer (locked shield token + soft shadow)
    coa = Image.new("RGBA", size, (0, 0, 0, 0))
    shield_w = 0
    if party:
        sh = Image.open(RAW / "shield/result" / out_name(party)).convert("RGBA")
        sh = sh.crop(sh.getbbox())
        sh_h = int(h * COA_HEIGHT)
        sh_w = int(sh.width * sh_h / sh.height)
        if sh_w > h * COA_WIDTH_CAP:
            sh_w = int(h * COA_WIDTH_CAP)
            sh_h = int(sh.height * sh_w / sh.width)
        sh = sh.resize((sh_w, sh_h), Image.LANCZOS)
        s2 = Image.new("RGBA", size, (0, 0, 0, 0))
        sil2 = Image.new("RGBA", sh.size, (40, 28, 14, 120))
        sil2.putalpha(sh.split()[3].point(lambda v: int(v * 0.45)))
        s2.alpha_composite(
            sil2, (pad_l - sh_w // 2 + 14, pad_y + h // 2 - sh_h // 2 + 8))
        coa.alpha_composite(s2.filter(ImageFilter.GaussianBlur(6)))
        coa.alpha_composite(sh, (pad_l - sh_w // 2 + 8,
                                  pad_y + h // 2 - sh_h // 2))
        shield_w = sh_w

    # 3 · font layer (label + optional faction line/diamond)
    font_layer = Image.new("RGBA", size, (0, 0, 0, 0))
    zone_l = pad_l + (shield_w // 2 + 26 if party else 60)
    zone_r = pad_l + w - int(w * 0.145)   # before the swallowtail notch
    avail = zone_r - zone_l
    d = ImageDraw.Draw(font_layer)
    fsize = int(h * 0.44)
    while True:
        f = ImageFont.truetype(str(FONT), fsize)
        tw = _text_w(d, label, f, fsize * 0.055)
        if tw <= avail or fsize <= 24:
            break
        fsize -= 3
    if tw > avail:
        raise ValueError("label %r tidak muat di banner (%d px, tersedia %d); "
                         "pendekkan atau lebarkan banner" % (label, tw, avail))
    cx = (zone_l + zone_r) / 2
    y = pad_y + h / 2 - fsize * 0.60 - (fsize * 0.16 if line else 0)
    _draw_track(d, (cx - tw / 2, y), label, f, INK, fsize * 0.055)
    if line:
        lw = min(tw * 0.94, avail)
        ly = pad_y + h / 2 + fsize * 0.52
        t = max(3, int(h * 0.022))
        d.rectangle([cx - lw / 2, ly, cx + lw / 2, ly + t],
                    fill=tuple(line) + (255,))
        dr = max(5, int(h * 0.032))
        cy = ly + t / 2
        d.polygon([(cx, cy - dr), (cx + dr, cy), (cx, cy + dr),
                   (cx - dr, cy)], fill=INK)
    return banner, coa, font_layer


def compose(label, party=None, line=None, w=1500):
    banner, coa, font_layer = layers(label, party, line, w)
    out = Image.new("RGBA", banner.size, (0, 0, 0, 0))
    for layer in (banner, coa, font_layer):
        out.alpha_composite(layer)
    return out


LOCKED = {
    "banner": "20261226-umum-banner-label-banner-nama-layer-banner-alpha.png",
    "coa": "20261226-umum-banner-label-banner-nama-layer-coa-abbasid-alpha.png",
    "font": "20261226-umum-banner-label-banner-nama-layer-font-abbasid-alpha.png",
    "example": "20261226-umum-banner-label-banner-nama-contoh-peletakan-abbasid.png",
}


def check():
    """Locked layers are alpha, aligned, and stack to the locked example."""
    imgs = {}
    ok = True
    for kind, name in LOCKED.items():
        im = Image.open(RESULT / name).convert("RGBA")
        imgs[kind] = im
        corners = [im.getpixel(p)[3] for p in
                   [(0, 0), (im.width - 1, 0), (0, im.height - 1),
                    (im.width - 1, im.height - 1)]]
        print(kind, im.size, "alpha sudut", corners)
        ok &= corners == [0, 0, 0, 0]
    sizes = {im.size for im in imgs.values()}
    print("canvas selaras:", len(sizes) == 1, sizes)
    ok &= len(sizes) == 1
    stacked = Image.new("RGBA", imgs["banner"].size, (0, 0, 0, 0))
    for kind in ("banner", "coa", "font"):
        stacked.alpha_composite(imgs[kind])
    # Example is the exact image Skipper judged; stacking the separate
    # layers reproduces it within alpha-compositing rounding (<=1/255).
    diff = max(abs(x - y) for px, py in
               zip(stacked.getdata(), imgs["example"].getdata())
               for x, y in zip(px, py))
    print("tumpukan layer vs contoh peletakan, selisih maks:", diff)
    ok &= diff <= 1
    base = Image.open(BASE).convert("RGBA")
    bc = [base.getpixel(p)[3] for p in
          [(0, 0), (base.width - 1, 0), (0, base.height - 1),
           (base.width - 1, base.height - 1)]]
    print("base", base.size, "alpha sudut", bc)
    ok &= bc == [0, 0, 0, 0]
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--label")
    ap.add_argument("--party")
    ap.add_argument("--line", help="faction line colour R,G,B")
    ap.add_argument("--width", type=int, default=1500)
    ap.add_argument("--out-dir")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    if a.check:
        return check()
    if not (a.label and a.out_dir):
        ap.error("--label and --out-dir required (or --check)")
    line = tuple(int(v) for v in a.line.split(",")) if a.line else None
    banner, coa, font_layer = layers(a.label, a.party, line, a.width)
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    banner.save(out / "layer-banner-alpha.png")
    coa.save(out / "layer-coa-alpha.png")
    font_layer.save(out / "layer-font-alpha.png")
    compose(a.label, a.party, line, a.width).save(out / "contoh-peletakan.png")
    print("layers + contoh ->", out, banner.size)
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
