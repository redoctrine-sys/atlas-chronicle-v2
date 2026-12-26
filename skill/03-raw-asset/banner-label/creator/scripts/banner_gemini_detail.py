#!/usr/bin/env python3
"""Banner gonfalon: base digenerate Gemini via Antigravity,
beberapa variasi bentuk + warna + tekstur, CoA nyata ditumpuk.

Skipper 2026-12-26 11:33 WIB: "lah? minta gemini aja yang
generate via antigravity", "buat berapa variasi bentuk dan
bendera", "sesuai dengan referensi, nanti tiap bentuk
tambahkan variasi warna dan texture benderanya" [LOCKED
2026-12-26]. Referensi pin
https://id.pinterest.com/pin/610519293262255902/ gaya
heraldik vintage gambar tangan, warna muted aged, outline
tinta tipis.

Base digenerate Gemini (Antigravity CLI agy, model
gemini-helium-high, subagent image-generator-nya), BUKAN
media.image_gen; base media.image_gen sebelumnya
digantikan, aset lama tidak dihapus. Empat variasi bentuk:
swallowtail belah, shield meruncing, atas membulat lancip
panjang, persegi lancip V. Tiap bentuk: set 10 warna kain
(code mewarnai ulang menjaga tekstur cat airnya) + variasi
tekstur kain (cat-air asli Gemini, tua berbutir, satin
berkilau vertikal, tenun silang; tiga terakhir code di atas
mask kain, dicatat apa adanya). CoA nyata dari set terkunci
ditumpuk di tengah kain contoh 8 pihak, generator tidak
menggambar emblem. Warna kain contoh mengikuti aturan
anti-tabrakan CoA terkunci 11:08 WIB
(banner_coa.cloth_colour). Latar putih diangkat flood-fill
dari tepi, isi banner tidak di-patch.

Usage (from banner-label/):
  python3 creator/scripts/banner_gemini_detail.py --alpha-dir result
"""
import argparse
import colorsys
import hashlib
import json
import math
import random
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from banner_coa import EU4, LIC, PARTIES, SRC_PAGE, cloth_colour, shield_file
from banner_generatif import BASE_COLOURS, lift_white

ROOT = Path(__file__).resolve().parents[2]          # banner-label/
OUT_H = 1000
SHAPES = {
    # bentuk: (file base Gemini, rentang hue kain, pihak contoh)
    "swallowtail": ("banner-swallowtail", (0.94, 0.06),
                    ["mongol", "england"]),
    "shield": ("banner-shield", (0.58, 0.88),
               ["byzantium", "castile"]),
    "membulat": ("banner-rounded", (0.16, 0.44),
                 ["abbasid", "rum"]),
    "lancip-v": ("banner-vpoint", (0.94, 0.06),
                 ["teutonic", "mamluk"]),
}
TEXTURES = ["tua", "satin", "tenun"]
PROMPT = ("Gemini via Antigravity, reference image "
          "image-cde0d19c.png for ornament detail and pale "
          "ink-sketch bearer style, emblems/labels not "
          "copied: 4 gonfalon banner bases WITH bearer "
          "soldier figure, plain cloth centre empty, no "
          "emblem/text/label. Swallowtail red, gold "
          "scrollwork crest, double trim diamond accents, "
          "side ribbons, gold tip triangle, knight bearer "
          "round shield; shield blue-purple, crowned bust "
          "crest, beaded gold trim, tassels, armoured "
          "bearer; rounded long-point green, red tree "
          "crest, red side ribbons, white interlace tip "
          "band, hooded robed bearer; V-point crimson, "
          "gold crest figures, spear finials, corner "
          "ornaments, dark tassels, armoured bearer. "
          "Bearer pale grey ink sketch holding pole.")


def base_path(shape):
    return (ROOT / "result" /
            f"20261226-umum-banner-label-banner-base-gemini-detail-{shape}.webp")


def is_cloth(px, hue_range):
    r, g, b, a = px
    if a <= 128:
        return False
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    lo, hi = hue_range
    in_hue = (h >= lo or h <= hi) if lo > hi else (lo <= h <= hi)
    return in_hue and s > 0.05 and 0.10 < v < 0.92


def cloth_pixels(img, hue_range):
    w, h = img.size
    px = img.load()
    return [(x, y) for y in range(h) for x in range(w)
            if is_cloth(px[x, y], hue_range)]


def recolour(img, hue_range, target):
    img = img.copy()
    px = img.load()
    th, ts, tv = colorsys.rgb_to_hsv(*(c / 255 for c in target))
    pts = cloth_pixels(img, hue_range)
    vs = sorted(colorsys.rgb_to_hsv(*(c / 255 for c in px[x, y][:3]))[2]
                for x, y in pts)
    med_v = vs[len(vs) // 2] or 0.6
    ss = sorted(colorsys.rgb_to_hsv(*(c / 255 for c in px[x, y][:3]))[1]
                for x, y in pts)
    med_s = ss[len(ss) // 2] or 0.5
    for x, y in pts:
        r, g, b, a = px[x, y]
        _, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        nv = min(1.0, v * (tv / med_v))
        ns = min(0.85, s * (ts / max(med_s,0.18))) if ts > 0.05 else s * 0.12
        nr, ng, nb = colorsys.hsv_to_rgb(th, ns, nv)
        px[x, y] = (round(nr * 255), round(ng * 255),
                    round(nb * 255), a)
    return img


def texture(img, hue_range, kind):
    """Variasi tekstur kain code di atas mask kain saja."""
    img = img.copy()
    px = img.load()
    rng = random.Random(20261226)
    grain = {}
    for x, y in cloth_pixels(img, hue_range):
        r, g, b, a = px[x, y]
        if kind == "tua":          # berbutir + sepia menua
            n = grain.setdefault((x // 3, y // 3), rng.uniform(0.78, 1.05))
            r, g, b = (min(255, r * n * 1.02), min(255, g * n * 0.94),
                       min(255, b * n * 0.80))
        elif kind == "satin":      # kilau lipatan vertikal
            f = 0.88 + 0.24 * (0.5 + 0.5 * math.sin(x / 26.0))
            r, g, b = (min(255, r * f), min(255, g * f), min(255, b * f))
        elif kind == "tenun":      # anyaman silang halus
            f = 0.92 if (x + y) % 4 < 2 else 1.05
            if x % 4 == 0 or y % 4 == 0:
                f *= 0.94
            r, g, b = (min(255, r * f), min(255, g * f), min(255, b * f))
        px[x, y] = (round(r), round(g), round(b), a)
    return img


def cloth_bbox(img, hue_range):
    pts = cloth_pixels(img, hue_range)
    xs = [x for x, _ in pts]
    ys = [y for _, y in pts]
    # lebar kain dari baris tengah supaya pita samping di luar
    mid_y = (min(ys) + max(ys)) // 2
    mid = [x for x, y in pts if abs(y - mid_y) < 6]
    return min(mid), min(ys), max(mid), max(ys)


def finish(img):
    scale = OUT_H / img.height
    return img.resize((round(img.width * scale), OUT_H), Image.LANCZOS)


def save_entry(entries, alpha_dir, img, name, licence, status, source,
               extra=None):
    dest = alpha_dir / name
    img.save(dest)
    data = dest.read_bytes()
    entries.append({"name": name, "size": len(data),
                    "sha256": hashlib.sha256(data).hexdigest(),
                    "licence": licence, "status": status,
                    "source": source, **(extra or {})})
    print(name, file=sys.stderr)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--alpha-dir", default="result")
    args = ap.parse_args()
    alpha_dir = Path(args.alpha_dir)
    entries = []
    for shape, (_, hue_range, parties) in SHAPES.items():
        base_file = base_path(shape)
        base = lift_white(Image.open(base_file))
        bbox = cloth_bbox(base, hue_range)
        lic_base = ("Base banner generated by Gemini via "
                    "Antigravity CLI (agy, gemini-helium-high, "
                    "own prompt, no emblem); cloth recoloured/"
                    "textured by code. No third-party art. Style "
                    "reference pin https://id.pinterest.com/pin/"
                    "610519293262255902/ named by Skipper, not copied.")
        for colour_name, rgb in BASE_COLOURS.items():
            img = finish(recolour(base, hue_range, rgb))
            save_entry(
                entries, alpha_dir, img,
                f"20261226-umum-banner-label-banner-base-{shape}-"
                f"{colour_name}-gemini-detail-alpha.png", lic_base,
                (f"[LOCKED Skipper 2026-12-26] base banner Gemini "
                 f"bentuk {shape} warna {colour_name}; tiap bentuk "
                 "variasi warna + tekstur; pilih base tidak "
                 "bertabrakan CoA lalu tumpuk CoA nyata"),
                f"base {base_file.name} (Gemini/Antigravity); "
                "creator/scripts/banner_gemini_detail.py --alpha-dir result",
                {"shape": shape, "colour": colour_name,
                 "cloth": list(rgb), "texture": "cat-air"})
        for kind in TEXTURES:
            img = finish(texture(base, hue_range, kind))
            save_entry(
                entries, alpha_dir, img,
                f"20261226-umum-banner-label-banner-base-{shape}-"
                f"tekstur-{kind}-gemini-detail-alpha.png", lic_base,
                (f"[LOCKED Skipper 2026-12-26] base banner Gemini "
                 f"bentuk {shape} variasi tekstur {kind} (code di "
                 "atas mask kain, tekstur asli Gemini = cat-air)"),
                f"base {base_file.name} (Gemini/Antigravity); "
                "creator/scripts/banner_gemini_detail.py --alpha-dir result",
                {"shape": shape, "texture": kind})
        for party in parties:
            shield = Image.open(shield_file(party)).convert("RGBA")
            cloth, info = cloth_colour(party, shield)
            img = recolour(base, hue_range, cloth)
            cw = bbox[2] - bbox[0]
            sw = round(cw * 0.92)
            sh = round(shield.height * sw / shield.width)
            token = shield.resize((sw, sh), Image.LANCZOS)
            cx = (bbox[0] + bbox[2]) // 2
            top = bbox[1] + round((bbox[3] - bbox[1]) * 0.36) - sh // 2
            img.alpha_composite(token, (cx - sw // 2, top))
            game = "eu4" if party in EU4 else "ck3"
            save_entry(
                entries, alpha_dir, finish(img),
                f"20261226-baghdad-banner-label-banner-{party}-"
                f"{shape}-gemini-detail-alpha.png",
                "Base banner Gemini via Antigravity; " + LIC[game],
                (f"[LOCKED Skipper 2026-12-26] banner Gemini bentuk "
                 f"{shape}, CoA nyata ditumpuk tengah kain; banner "
                 "hanya penanda unit pasukan world/regional/"
                 "tactical, war/micro troop + leader shield CoA; "
                 "warna kain anti-tabrakan; kredit web fan + "
                 "mentioning Paradox wajib"),
                f"base {base_file.name} (Gemini/Antigravity); shield "
                f"token {shield_file(party).name} via "
                f"{SRC_PAGE[game]}; creator/scripts/banner_gemini_detail.py",
                {"shape": shape, "party": party, "game": game, **info})
        data = base_file.read_bytes()
        entries.append({
            "name": base_file.name, "size": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "licence": lic_base,
            "status": (f"[LOCKED Skipper 2026-12-26] base banner "
                       f"Gemini asli bentuk {shape}"),
            "source": f"Gemini via Antigravity CLI agy, prompt: {PROMPT}",
            "model": "gemini-helium-high (Antigravity CLI agy, "
                     "image-generator subagent)",
            "log_usage": "1 sesi generate ulang 4 bentuk detail + figur pembawa, 2026-12-26 11:43 WIB, hasil dipakai",
            "shape": shape})
    manifest = alpha_dir / "MANIFEST.json"
    old = json.loads(manifest.read_text()) if manifest.exists() else []
    names = {e["name"] for e in entries}
    merged = [e for e in old if e["name"] not in names] + entries
    manifest.write_text(json.dumps(merged, indent=1,
                                   ensure_ascii=False) + "\n")
    print(f"{len(entries)} entries", file=sys.stderr)


if __name__ == "__main__":
    main()
