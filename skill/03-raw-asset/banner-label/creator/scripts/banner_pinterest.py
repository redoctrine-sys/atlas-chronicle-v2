#!/usr/bin/env python3
"""Banner gonfalon gaya Pinterest: base generatif + CoA nyata.

Skipper 2026-12-26 11:21 WIB: pin
https://id.pinterest.com/pin/1147925392571646656/
"buat seperti itu aja" [LOCKED 2026-12-26] — banner gantung
vertikal panjang sempit gaya gonfalon: atas persegi lurus,
sisi lurus, bawah meruncing lancip bentuk V, menggantung
dari batang horizontal pendek kuningan/emas finial belah
ketupat di kedua ujung, kain lewat tiga tab/sleeve lebar
warna kain bertepi emas, kain satin lipatan vertikal
lembut, ujung lancip manik emas kecil + tassel warna
banner, border garis emas tipis, aksen belah ketupat
kecil, emblem simetris di tengah.

Yang generatif hanya base bannernya (kain polos satu warna
tanpa emblem/teks); CoA nyata dari set terkunci ditumpuk
di tengah kain, bukan digambar generator. Set base 10
warna kain dari base generatif yang sama: piksel kain
merah diwarnai ulang menjaga shading satinnya (hue/saturasi
target, value relatif dipertahankan), tinggal pilih base
yang tidak bertabrakan dengan CoA lalu tumpuk. Warna kain
contoh tumpukan mengikuti aturan anti-tabrakan CoA
terkunci 11:08 WIB (banner_coa.cloth_colour). Generator
tidak mengeluarkan alpha; latar putih diangkat flood-fill
dari tepi (bukan patch isi banner).

Base generatif: result/20261226-umum-banner-label-banner-
base-pinterest-generatif.webp (media.image_gen, prompt di
MANIFEST). Bentuk ini menggantikan bentuk varian 3 lama
sebagai model banner; aset varian 3 lama tidak dihapus.

Usage (from banner-label/):
  python3 creator/scripts/banner_pinterest.py --alpha-dir result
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
        "20261226-umum-banner-label-banner-base-pinterest-generatif.webp")
OUT_H = 700
PROMPT = ("single medieval gonfalon hanging banner, tall narrow "
          "vertical banner, straight square top edge, straight "
          "sides, bottom tapering to a sharp pointed V tip, "
          "hanging from a short horizontal brass-gold crossbar "
          "with diamond-shaped finials at both ends, cloth "
          "looped over the bar through three wide fabric sleeve "
          "tabs in the cloth colour with thin gold trim, painted "
          "satin cloth with soft gentle vertical folds, plain "
          "flat solid crimson red cloth with absolutely no "
          "emblem, no symbol, no text, no letters, thin gold "
          "line border along the cloth edges, small gold diamond "
          "accents near the border, a small gold bead and a "
          "crimson tassel hanging from the pointed bottom tip, "
          "symmetrical, front view, centred, isolated on pure "
          "white background, game asset illustration style, "
          "clean edges")


def is_cloth(r, g, b, a):
    """Piksel kain merah base generatif (termasuk tassel)."""
    return a > 128 and r > 70 and r > g + 45 and r > b + 35


def recolour(img, target, bbox=None):
    """Warnai kain ke target, shading satin dipertahankan."""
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
            # value relatif terhadap merah base (~0.78) diskala
            # ke value target, lipatan satin tetap terbaca
            nv = min(1.0, v * (tv / 0.78))
            ns = min(1.0, s * (ts / 0.85)) if ts > 0.05 else s * 0.12
            nr, ng, nb = colorsys.hsv_to_rgb(th, ns, nv)
            px[x, y] = (round(nr * 255), round(ng * 255),
                        round(nb * 255), a)
    return img


def cloth_bbox(img):
    # batas x kain dari baris tengah (finial emas di luar kain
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
    img = recolour(base, cloth, bbox)
    # CoA nyata ditumpuk simetris di tengah kain
    cw = bbox[2] - bbox[0]
    sw = round(cw * 0.78)
    sh = round(shield.height * sw / shield.width)
    token = shield.resize((sw, sh), Image.LANCZOS)
    cx = (bbox[0] + bbox[2]) // 2
    top = bbox[1] + round((bbox[3] - bbox[1]) * 0.38) - sh // 2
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
        name = f"20261226-baghdad-banner-label-banner-{party}-pinterest-alpha.png"
        dest = alpha_dir / name
        image.save(dest)
        data = dest.read_bytes()
        entries.append({
            "name": name, "size": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "licence": ("Base banner generative gonfalon "
                        "(media.image_gen, own prompt, no emblem); "
                        + LIC[game]),
            "status": ("[LOCKED Skipper 2026-12-26] banner gonfalon "
                       "gaya Pinterest: base generatif lancip V, "
                       "batang emas finial belah ketupat, tiga tab, "
                       "tassel; CoA nyata ditumpuk di tengah kain; "
                       "banner hanya penanda unit pasukan di "
                       "world/regional/tactical (zoom jauh-menengah), "
                       "war/micro pakai troop + leader shield CoA; "
                       "warna kain anti-tabrakan CoA; kredit web fan "
                       "+ mentioning Paradox wajib"),
            "source": (f"base {BASE.name} (generative); shield token "
                       f"{shield_file(party).name} via {SRC_PAGE[game]}; "
                       "rendered by creator/scripts/banner_pinterest.py "
                       "--alpha-dir result"),
            "party": party, "game": game, **info,
        })
        print("alpha", party, game, file=sys.stderr)
    for colour_name, rgb in BASE_COLOURS.items():
        img = finish(recolour(base, rgb, bbox))
        name = (f"20261226-umum-banner-label-banner-base-{colour_name}"
                "-pinterest-alpha.png")
        dest = alpha_dir / name
        img.save(dest)
        data = dest.read_bytes()
        entries.append({
            "name": name, "size": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "licence": ("Base banner generative gonfalon "
                        "(media.image_gen, own prompt, no emblem); "
                        "cloth recoloured by code keeping satin "
                        "shading. No third-party art."),
            "status": ("[LOCKED Skipper 2026-12-26] set base banner "
                       "gonfalon warna berbeda-beda; pilih base yang "
                       "tidak bertabrakan dengan CoA lalu tumpuk CoA "
                       "nyata di tengah kain"),
            "source": (f"base {BASE.name} (generative); rendered by "
                       "creator/scripts/banner_pinterest.py "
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
                    "https://id.pinterest.com/pin/1147925392571646656/ "
                    "named by Skipper, not copied."),
        "status": ("[LOCKED Skipper 2026-12-26] base banner "
                   "gonfalon generatif asli"),
        "source": f"media.image_gen 768x1344, prompt: {PROMPT}",
        "model": "media.image_gen (Muse image model)",
        "log_usage": "1 generate, 2026-12-26 11:21 WIB, hasil dipakai",
    })
    manifest = alpha_dir / "MANIFEST.json"
    old = json.loads(manifest.read_text()) if manifest.exists() else []
    names = {e["name"] for e in entries}
    merged = [e for e in old if e["name"] not in names] + entries
    manifest.write_text(json.dumps(merged, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
