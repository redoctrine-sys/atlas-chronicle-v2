#!/usr/bin/env python3
"""Banner generatif: base banner generatif + CoA nyata ditumpuk.

Skipper 2026-12-26 11:17 WIB: "buat dengan generatif aja";
11:18 WIB: "base bannernya, lalu ditumpuk dengan COA"
[LOCKED 2026-12-26] — yang generatif hanya base bannernya
(kain polos varian 3, tiang+palang, finial emas, tanpa
emblem); CoA nyata dari set terkunci ../coa/ (token shield
flag/coa di ../../shield/result/, Mamluk/Teutonic dari flag
EU4) ditumpuk di atas kain, bukan digambar generator, jadi
tidak ada emblem karangan. Warna kain base mengikuti aturan
anti-tabrakan CoA terkunci 11:08 WIB (banner_coa.cloth_colour):
kain base merah polos hasil generate diwarnai ulang rata ke
warna kain pihak yang lolos cek, tanpa efek tekukan
[LOCKED 11:12 WIB]. Generator tidak mengeluarkan alpha;
latar putih base diangkat jadi transparan dengan flood-fill
dari tepi (bukan patch isi banner).

Base generatif: result/20261226-umum-banner-label-banner-
base-generatif.webp (media.image_gen, prompt di MANIFEST).

Usage: SUPERSEDED set render, guarded — running this script
refuses and writes nothing (generative-base banner set deleted
2026-12-26; banner-nama locked + banner kain UJI are the live
sets, banner-label-rules). Helpers lift_white/BASE_COLOURS stay
importable (banner_gemini_detail.py uses them).
"""
import argparse
import hashlib
import json
import sys
from collections import deque
from pathlib import Path

from PIL import Image, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from banner_coa import EU4, LIC, PARTIES, SRC_PAGE, cloth_colour, shield_file

ROOT = Path(__file__).resolve().parents[2]          # banner-label/
BASE = ROOT / "result" / "20261226-umum-banner-label-banner-base-generatif.webp"
OUT_H = 560
# Set base warna [LOCKED Skipper 2026-12-26 11:18 WIB]:
# "buat beberapa banner dengan colour berbeda, sehingga
# mudah menumpuknya nanti" — base generatif yang sama
# diwarnai rata per warna kain, tinggal pilih base yang
# tidak bertabrakan dengan CoA lalu tumpuk CoA-nya.
BASE_COLOURS = {
    "merah": (150, 35, 35), "biru": (45, 105, 185),
    "hijau": (52, 120, 90), "hitam": (35, 32, 30),
    "krem": (240, 232, 210), "emas": (196, 150, 44),
    "ungu": (104, 62, 128), "cokelat": (110, 72, 44),
    "abu": (128, 128, 128), "turkuois": (64, 150, 150),
}


def lift_white(img):
    """Flood-fill latar putih dari tepi -> alpha 0, tepi dihaluskan."""
    img = img.convert("RGBA")
    w, h = img.size
    px = img.load()
    seen = bytearray(w * h)
    q = deque()
    for x in range(w):
        q += [(x, 0), (x, h - 1)]
    for y in range(h):
        q += [(0, y), (w - 1, y)]
    while q:
        x, y = q.popleft()
        if seen[y * w + x]:
            continue
        seen[y * w + x] = 1
        r, g, b, _ = px[x, y]
        if r > 240 and g > 240 and b > 240:
            px[x, y] = (r, g, b, 0)
            for nx, ny in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
                if 0 <= nx < w and 0 <= ny < h and not seen[ny * w + nx]:
                    q.append((nx, ny))
    alpha = img.getchannel("A").filter(ImageFilter.GaussianBlur(0.7))
    img.putalpha(alpha)
    return img.crop(img.getchannel("A").getbbox())


def cloth_mask(img):
    """Piksel kain merah polos base generatif."""
    w, h = img.size
    px = img.load()
    mask = Image.new("L", (w, h), 0)
    mp = mask.load()
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if y > h * 0.12 and a > 128 and r > 90 and r > g + 50 and r > b + 40:
                mp[x, y] = 255
    return mask


def render(party, base):
    raise RuntimeError(
        "banner_generatif.py render superseded: generative-base "
        "banner set deleted 2026-12-26 and must not be revived; "
        "live sets are banner-nama (locked) and banner kain UJI "
        "(banner-label-rules). lift_white/BASE_COLOURS helpers "
        "stay importable.")
    shield = Image.open(shield_file(party)).convert("RGBA")
    cloth, info = cloth_colour(party, shield)
    img = base.copy()
    mask = cloth_mask(img)
    flat = Image.new("RGBA", img.size, cloth + (255,))
    img.paste(flat, (0, 0), mask)
    # CoA nyata ditumpuk di tengah kain
    bbox = mask.getbbox()
    cw = bbox[2] - bbox[0]
    sw = round(cw * 0.68)
    sh = round(shield.height * sw / shield.width)
    token = shield.resize((sw, sh), Image.LANCZOS)
    img.alpha_composite(token, (bbox[0] + (cw - sw) // 2,
                                bbox[1] + round((bbox[3] - bbox[1]) * 0.07)))
    scale = OUT_H / img.height
    img = img.resize((round(img.width * scale), OUT_H), Image.LANCZOS)
    return img, info


def out_name(party):
    return f"20261226-baghdad-banner-label-banner-{party}-generatif-alpha.png"


def main():
    raise SystemExit(
        "banner_generatif.py: SUPERSEDED set render refused, "
        "nothing written — generative-base banner set deleted "
        "2026-12-26; live sets are banner-nama (locked) and "
        "banner kain UJI (banner-label-rules).")
    ap = argparse.ArgumentParser()
    ap.add_argument("--alpha-dir", default="result")
    args = ap.parse_args()
    alpha_dir = Path(args.alpha_dir)
    base = lift_white(Image.open(BASE))
    entries = []
    for party in PARTIES:
        game = "eu4" if party in EU4 else "ck3"
        image, info = render(party, base)
        dest = alpha_dir / out_name(party)
        image.save(dest)
        data = dest.read_bytes()
        entries.append({
            "name": out_name(party), "size": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "licence": ("Base banner generative (media.image_gen, own "
                        "prompt, no emblem); " + LIC[game]),
            "status": ("[LOCKED Skipper 2026-12-26] banner generatif: "
                       "base banner generatif kain polos varian 3, CoA "
                       "nyata ditumpuk di atasnya; banner hanya penanda "
                       "unit pasukan di world/regional/tactical (zoom "
                       "jauh-menengah), war/micro pakai troop + leader "
                       "shield CoA; warna kain mengikuti aturan "
                       "anti-tabrakan CoA; kredit web fan + mentioning "
                       "Paradox wajib"),
            "source": (f"base {BASE.name} (generative); shield token "
                       f"{shield_file(party).name} via {SRC_PAGE[game]}; "
                       "rendered by creator/scripts/banner_generatif.py "
                       "--alpha-dir result"),
            "party": party, "game": game, **info,
        })
        print("alpha", party, game, file=sys.stderr)
    for colour_name, rgb in BASE_COLOURS.items():
        img = base.copy()
        mask = cloth_mask(img)
        img.paste(Image.new("RGBA", img.size, rgb + (255,)), (0, 0), mask)
        scale = OUT_H / img.height
        img = img.resize((round(img.width * scale), OUT_H), Image.LANCZOS)
        name = (f"20261226-umum-banner-label-banner-base-{colour_name}"
                "-generatif-alpha.png")
        dest = alpha_dir / name
        img.save(dest)
        data = dest.read_bytes()
        entries.append({
            "name": name, "size": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "licence": ("Base banner generative (media.image_gen, own "
                        "prompt, no emblem); cloth recoloured flat by "
                        "code. No third-party art."),
            "status": ("[LOCKED Skipper 2026-12-26] set base banner "
                       "generatif warna berbeda-beda; pilih base yang "
                       "tidak bertabrakan dengan CoA lalu tumpuk CoA "
                       "nyata di atasnya"),
            "source": (f"base {BASE.name} (generative); rendered by "
                       "creator/scripts/banner_generatif.py --alpha-dir result"),
            "cloth": list(rgb), "colour": colour_name,
        })
        print("base", colour_name, file=sys.stderr)
    # entri base generatif asli
    data = BASE.read_bytes()
    entries.append({
        "name": BASE.name, "size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "licence": ("Generative image (media.image_gen) from own prompt; "
                    "no emblem, no third-party art."),
        "status": "[LOCKED Skipper 2026-12-26] base banner generatif asli",
        "source": ("media.image_gen 768x1344, prompt: single medieval "
                   "upright war banner, pole+crossbar+gold finial, "
                   "swallowtail plain flat crimson cloth, no emblem/"
                   "text/folds, pure white background"),
        "model": "media.image_gen (Muse image model)",
        "log_usage": "1 generate, 2026-12-26 11:17 WIB, hasil dipakai",
    })
    manifest = alpha_dir / "MANIFEST.json"
    old = json.loads(manifest.read_text(encoding="utf-8")) if manifest.exists() else []
    names = {e["name"] for e in entries}
    merged = [e for e in old if e["name"] not in names] + entries
    manifest.write_text(json.dumps(merged, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
