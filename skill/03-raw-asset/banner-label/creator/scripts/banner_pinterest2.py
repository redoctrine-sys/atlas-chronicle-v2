#!/usr/bin/env python3
"""Banner gonfalon vintage heraldik gaya pin baru: base
generatif + CoA nyata.

Skipper 2026-12-26 11:29 WIB: pin
https://id.pinterest.com/pin/610519293262255902/
"pakai ini aja" [LOCKED 2026-12-26] (pin 614319205478651557
sebelumnya dibatalkan stop). Gaya referensi: ilustrasi
heraldik vintage gambar tangan, banner gantung vertikal
fantasi-medieval gonfalon, menggantung dari palang
horizontal berfinial/hiasan di atas, tiang vertikal tipis
dari ujung lancip banner ke bawah, tepi kain bertrim
emas/gelap, pita samping/tassel, warna muted aged seperti
plat manuskrip/katalog lama, outline tinta tipis,
pewarnaan flat bertekstur ringan, atas membulat bawah
lancip panjang.

Yang generatif hanya base bannernya (kain polos satu warna
muted tanpa emblem/teks/figur pembawa); CoA nyata dari set
terkunci ditumpuk di tengah kain, bukan digambar generator.
Set base 10 warna kain dari base generatif yang sama:
piksel kain merah muted diwarnai ulang menjaga tekstur
ringannya (hue/saturasi target, value relatif
dipertahankan), tinggal pilih base yang tidak bertabrakan
dengan CoA lalu tumpuk. Warna kain contoh tumpukan
mengikuti aturan anti-tabrakan CoA terkunci 11:08 WIB
(banner_coa.cloth_colour). Generator tidak mengeluarkan
alpha; latar putih diangkat flood-fill dari tepi (bukan
patch isi banner).

Base generatif: result/20261226-umum-banner-label-banner-
base-pinterest2-generatif.webp (media.image_gen, prompt di
MANIFEST). Model ini menggantikan gonfalon pin pertama
(1147925392571646656) sebagai model banner; aset lama
tidak dihapus.

Usage (from banner-label/):
  python3 creator/scripts/banner_pinterest2.py --alpha-dir result
"""
import argparse
import colorsys
import hashlib
import json
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from banner_coa import EU4, LIC, PARTIES, SRC_PAGE, cloth_colour, shield_file
from banner_generatif import BASE_COLOURS, lift_white

ROOT = Path(__file__).resolve().parents[2]          # banner-label/
BASE = (ROOT / "result" /
        "20261226-umum-banner-label-banner-base-pinterest2-generatif.webp")
OUT_H = 700
PROMPT = ("single vintage hand-drawn heraldic illustration of one "
          "medieval fantasy gonfalon hanging banner, tall narrow "
          "vertical banner in the style of an old manuscript plate "
          "and antique heraldry catalogue, muted aged colours, "
          "thin ink outlines, lightly textured flat colouring, "
          "rounded top edge, straight sides tapering down to a "
          "long sharp pointed bottom tip like a shield shape, "
          "hanging from a short horizontal crossbar at the top "
          "with small ornate gold finials at both ends, a thin "
          "vertical pole continuing from the pointed bottom tip "
          "straight down below the banner, plain solid muted "
          "crimson red cloth with absolutely no emblem, no "
          "symbol, no coat of arms, no text, no letters, no "
          "person, no figure, narrow gold trim along the cloth "
          "edges, small side ribbons and a small tassel, "
          "symmetrical, front view, centred, isolated on pure "
          "plain white background, clean edges")


def is_cloth(r, g, b, a):
    """Piksel kain merah muted base generatif (+ pita samping)."""
    return a > 128 and r > 80 and r > g + 55 and r > b + 45


def recolour(img, target, bbox=None):
    """Warnai kain ke target, tekstur ringan dipertahankan."""
    img = img.copy()
    w, h = img.size
    px = img.load()
    th, ts, tv = colorsys.rgb_to_hsv(*(c / 255 for c in target))
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if bbox and not (bbox[0] <= x <= bbox[2]):
                continue
            if not is_cloth(r, g, b, a):
                continue
            _, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            # value relatif terhadap merah muted base (~0.72)
            # diskala ke value target, tekstur tetap terbaca
            nv = min(1.0, v * (tv / 0.72))
            ns = min(1.0, s * (ts / 0.62)) if ts > 0.05 else s * 0.12
            nr, ng, nb = colorsys.hsv_to_rgb(th, ns, nv)
            px[x, y] = (round(nr * 255), round(ng * 255),
                        round(nb * 255), a)
    return img


def cloth_bbox(img):
    # batas x kain dari baris tengah (finial/pita di luar kain
    # tidak ikut), batas y dari seluruh piksel kain
    w, h = img.size
    px = img.load()
    ys = [y for y in range(h) for x in range(w) if is_cloth(*px[x, y])]
    mid = [x for x in range(w) if is_cloth(*px[x, h // 2])]
    return min(mid), min(ys), max(mid), max(ys)


def finish(img):
    scale = OUT_H / img.height
    return img.resize((round(img.width * scale), OUT_H), Image.LANCZOS)


def render(party, base, bbox):
    shield = Image.open(shield_file(party)).convert("RGBA")
    cloth, info = cloth_colour(party, shield)
    img = recolour(base, cloth)
    # CoA nyata ditumpuk simetris di tengah kain
    cw = bbox[2] - bbox[0]
    sw = round(cw * 0.92)
    sh = round(shield.height * sw / shield.width)
    token = shield.resize((sw, sh), Image.LANCZOS)
    cx = (bbox[0] + bbox[2]) // 2
    top = bbox[1] + round((bbox[3] - bbox[1]) * 0.36) - sh // 2
    img.alpha_composite(token, (cx - sw // 2, top))
    return finish(img), info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--alpha-dir", default="result")
    args = ap.parse_args()
    alpha_dir = Path(args.alpha_dir)
    base = lift_white(Image.open(BASE))
    bbox = cloth_bbox(base)
    entries = []
    for party in PARTIES:
        game = "eu4" if party in EU4 else "ck3"
        image, info = render(party, base, bbox)
        name = f"20261226-baghdad-banner-label-banner-{party}-pinterest2-alpha.png"
        dest = alpha_dir / name
        image.save(dest)
        data = dest.read_bytes()
        entries.append({
            "name": name, "size": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "licence": ("Base banner generative vintage heraldic "
                        "gonfalon (media.image_gen, own prompt, no "
                        "emblem); " + LIC[game]),
            "status": ("[LOCKED Skipper 2026-12-26] banner gonfalon "
                       "vintage heraldik gaya pin 610519293262255902: "
                       "base generatif atas membulat bawah lancip "
                       "panjang, palang berfinial, tiang tipis ke "
                       "bawah, trim emas, pita/tassel; CoA nyata "
                       "ditumpuk di tengah kain; banner hanya "
                       "penanda unit pasukan di world/regional/"
                       "tactical (zoom jauh-menengah), war/micro "
                       "pakai troop + leader shield CoA; warna kain "
                       "anti-tabrakan CoA; kredit web fan + "
                       "mentioning Paradox wajib"),
            "source": (f"base {BASE.name} (generative); shield token "
                       f"{shield_file(party).name} via {SRC_PAGE[game]}; "
                       "rendered by creator/scripts/banner_pinterest2.py "
                       "--alpha-dir result"),
            "party": party, "game": game, **info,
        })
        print("alpha", party, game, file=sys.stderr)
    for colour_name, rgb in BASE_COLOURS.items():
        img = finish(recolour(base, rgb))
        name = (f"20261226-umum-banner-label-banner-base-{colour_name}"
                "-pinterest2-alpha.png")
        dest = alpha_dir / name
        img.save(dest)
        data = dest.read_bytes()
        entries.append({
            "name": name, "size": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "licence": ("Base banner generative vintage heraldic "
                        "gonfalon (media.image_gen, own prompt, no "
                        "emblem); cloth recoloured by code keeping "
                        "light texture. No third-party art."),
            "status": ("[LOCKED Skipper 2026-12-26] set base banner "
                       "gonfalon vintage warna berbeda-beda; pilih "
                       "base yang tidak bertabrakan dengan CoA lalu "
                       "tumpuk CoA nyata di tengah kain"),
            "source": (f"base {BASE.name} (generative); rendered by "
                       "creator/scripts/banner_pinterest2.py "
                       "--alpha-dir result"),
            "cloth": list(rgb), "colour": colour_name,
        })
        print("base", colour_name, file=sys.stderr)
    data = BASE.read_bytes()
    entries.append({
        "name": BASE.name, "size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "licence": ("Generative image (media.image_gen) from own "
                    "prompt; no emblem, no third-party art. Style "
                    "reference pin "
                    "https://id.pinterest.com/pin/610519293262255902/ "
                    "named by Skipper, not copied."),
        "status": ("[LOCKED Skipper 2026-12-26] base banner "
                   "gonfalon vintage heraldik generatif asli"),
        "source": f"media.image_gen 768x1344, prompt: {PROMPT}",
        "model": "media.image_gen (Muse image model)",
        "log_usage": "1 generate, 2026-12-26 11:29 WIB, hasil dipakai",
    })
    manifest = alpha_dir / "MANIFEST.json"
    old = json.loads(manifest.read_text()) if manifest.exists() else []
    names = {e["name"] for e in entries}
    merged = [e for e in old if e["name"] not in names] + entries
    manifest.write_text(json.dumps(merged, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
