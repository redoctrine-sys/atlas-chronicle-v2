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
ditumpuk di tengah kain contoh pihak, generator tidak
menggambar emblem. Warna kain contoh mengikuti aturan
anti-tabrakan CoA terkunci 11:08 WIB
(banner_coa.cloth_colour). Latar putih diangkat flood-fill
dari tepi, isi banner tidak di-patch.

Alpha bersih pasukan [LOCKED Skipper 2026-12-26 12:02 WIB]:
"fill colournya belum bersih di pasukan, ada warna
putihnya, padahal seharusnya alpha, kecuali bagian
bendera" — fill putih di dalam figur pasukan/pembawa
(tertutup garis tinta, tidak terangkat flood-fill tepi)
diubah jadi alpha transparan oleh clean_bearer_alpha():
di zona pasukan, piksel nyaris putih alpha 0, shading
sketsa alpha sebanding gelapnya, garis tinta tetap opak,
detail berwarna jenuh tetap opak; bagian bendera di atas
zona pasukan tidak disentuh.

Lima bentuk + twist [LOCKED Skipper 2026-12-26 12:03 dan
12:04 WIB]: "seharusnya ada 5 macam flag kan di
referensi" (Esperian, Lormance, Atheluen, Gregonian,
Hravenian) dan "twist sedikit agar tidak mirip 100 persen
dengan referensi". Bentuk kelima gaya Hravenian: palang
panjang finial tombak, atas kain lebar, shield gelap di
tengah atas, belah ketupat, bawah lancip dua warna, pita
merah panjang samping, prajurit berzirah berat. Twist:
shield dan hravenian digenerate ulang Gemini dengan crest/
ornamen berbeda (crest kepala singa bermahkota + trim
tali + fringe lonceng; finial daun + fleur-de-lis tengah
+ roundel/lozenge + chevron dua warna); swallowtail,
membulat, lancip-v di-twist code (proporsi lebar diubah +
pita samping merah jadi emas) karena generate ulang
Gemini kena kuota RESOURCE_EXHAUSTED 429 pada sesi itu —
crest ketiganya belum digenerate ulang, dicatat apa
adanya, bukan diklaim sudah.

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
from coa_placement import place_coa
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
    "hravenian": ("banner-hravenian", (0.38, 0.50),
                  ["mongol", "teutonic"]),
}
# Awal zona pasukan (fraksi tinggi sesudah crop): di bawah
# garis ini fill putih figur jadi alpha, bendera di atasnya
# tidak disentuh. Diukur dari base tiap bentuk: kepala
# pasukan mulai sesudah ujung/tassel bendera.
BEARER_TOP = {"swallowtail": 0.595, "shield": 0.615,
              "membulat": 0.615, "lancip-v": 0.625,
              "hravenian": 0.675}
# Twist proporsi code untuk bentuk yang generate ulangnya
# kena kuota Gemini 429; shield/hravenian twist generatif.
TWIST_SCALE = {"swallowtail": 0.94, "membulat": 0.96,
               "lancip-v": 1.04, "shield": 1.0,
               "hravenian": 1.0}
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
          "Bearer pale grey ink sketch holding pole. "
          "Twist session 12:03-12:04 WIB: fifth Hravenian "
          "form added (long crossbar spear finials, wide "
          "cloth top, dark shield device upper centre, "
          "diamond, two-tone pointed lower cloth, long red "
          "side ribbons, heavily armoured bearer) and all "
          "five twisted slightly from the reference (crest, "
          "ornament, proportions, trim/ribbons changed, "
          "vintage heraldic style kept). Gemini regenerated "
          "shield (crowned lion crest, rope trim, bell "
          "fringe) and hravenian (leaf finials, central "
          "fleur-de-lis, roundel/lozenge, chevron); "
          "swallowtail/rounded/vpoint regeneration hit "
          "RESOURCE_EXHAUSTED 429 quota, so those three are "
          "twisted by code (width proportion + red side "
          "ribbons to gold), crest not yet regenerated.")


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


def cloth_pixels(img, hue_range, shape=None):
    # Hanya zona bendera: piksel hue kain di pasukan
    # (kulit/cokelat) bukan kain, jangan diwarnai ulang.
    w, h = img.size
    px = img.load()
    ymax = int(BEARER_TOP[shape] * h) if shape else h
    return [(x, y) for y in range(ymax) for x in range(w)
            if is_cloth(px[x, y], hue_range)]


def recolour(img, hue_range, target, shape=None):
    img = img.copy()
    px = img.load()
    th, ts, tv = colorsys.rgb_to_hsv(*(c / 255 for c in target))
    pts = cloth_pixels(img, hue_range, shape)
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


def texture(img, hue_range, kind, shape=None):
    """Variasi tekstur kain code di atas mask kain saja."""
    img = img.copy()
    px = img.load()
    rng = random.Random(20261226)
    grain = {}
    for x, y in cloth_pixels(img, hue_range, shape):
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


def clean_bearer_alpha(img, shape):
    """Fill putih pasukan -> alpha bersih, bendera utuh.

    Di zona pasukan (y >= BEARER_TOP): piksel tak jenuh
    alpha-nya sebanding gelapnya (putih 242+ = alpha 0,
    lum <= 187 = opak), RGB digelapkan sebanding supaya
    tidak ada halo putih di latar apa pun; detail
    berwarna jenuh (gagang emas, ikat pinggang) tetap
    opak. Garis tinta sketsa gelap tetap terbaca.
    """
    img = img.copy()
    w, h = img.size
    px = img.load()
    for y in range(int(BEARER_TOP[shape] * h), h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            mx, mn = max(r, g, b), min(r, g, b)
            if mx and (mx - mn) / mx > 0.28:
                continue
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            na = round(a * min(1.0, max(0.0, (242 - lum) / 55)))
            if na < a:
                f = 0.55 + 0.45 * (na / a)
                px[x, y] = (round(r * f), round(g * f),
                            round(b * f), na)
    return img


def twist(img, shape, hue_range):
    """Twist sedikit dari referensi untuk 3 bentuk code.

    Pita samping merah di luar lebar kain jadi emas dan
    proporsi lebar diubah; shield/hravenian sudah twist
    generatif, tidak diubah di sini.
    """
    scale = TWIST_SCALE[shape]
    if scale == 1.0:
        return img
    img = img.copy()
    bbox = cloth_bbox(img, hue_range, shape)
    w, h = img.size
    px = img.load()
    for y in range(int(BEARER_TOP[shape] * h)):
        for x in range(w):
            if bbox[0] - 8 <= x <= bbox[2] + 8:
                continue
            r, g, b, a = px[x, y]
            if a <= 128:
                continue
            hh, ss, vv = colorsys.rgb_to_hsv(r / 255, g / 255,
                                             b / 255)
            if (hh < 0.04 or hh > 0.94) and ss > 0.25:
                nr, ng, nb = colorsys.hsv_to_rgb(0.10, ss * 0.85,
                                                 vv)
                px[x, y] = (round(nr * 255), round(ng * 255),
                            round(nb * 255), a)
    return img.resize((round(w * scale), h), Image.LANCZOS)


def cloth_bbox(img, hue_range, shape=None):
    pts = cloth_pixels(img, hue_range, shape)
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
    raise SystemExit(
        "SUPERSEDED 2026-12-27 19:50: set gemini-detail "
        "dihapus Skipper; banner aktif troop generatif dua "
        "layer (banner_layers.py), script ini provenance saja")
    ap = argparse.ArgumentParser()
    ap.add_argument("--alpha-dir", default="result")
    args = ap.parse_args()
    alpha_dir = Path(args.alpha_dir)
    entries = []
    for shape, (_, hue_range, parties) in SHAPES.items():
        base_file = base_path(shape)
        base = twist(clean_bearer_alpha(
            lift_white(Image.open(base_file)), shape),
            shape, hue_range)
        bbox = cloth_bbox(base, hue_range, shape)
        lic_base = ("Base banner generated by Gemini via "
                    "Antigravity CLI (agy, gemini-helium-high, "
                    "own prompt, no emblem); cloth recoloured/"
                    "textured by code. No third-party art. Style "
                    "reference pin https://id.pinterest.com/pin/"
                    "610519293262255902/ named by Skipper, not copied.")
        for colour_name, rgb in BASE_COLOURS.items():
            img = finish(recolour(base, hue_range, rgb, shape))
            save_entry(
                entries, alpha_dir, img,
                f"20261226-umum-banner-label-banner-base-{shape}-"
                f"{colour_name}-gemini-detail-alpha.png", lic_base,
                (f"[LOCKED Skipper 2026-12-26] base banner Gemini "
                 f"bentuk {shape} warna {colour_name}; tiap bentuk "
                 "variasi warna + tekstur; pilih base tidak "
                 "bertabrakan CoA lalu tumpuk CoA nyata; alpha "
                 "pasukan bersih fill putih jadi alpha kecuali "
                 "bagian bendera; twist sedikit dari referensi"),
                f"base {base_file.name} (Gemini/Antigravity); "
                "creator/scripts/banner_gemini_detail.py --alpha-dir result",
                {"shape": shape, "colour": colour_name,
                 "cloth": list(rgb), "texture": "cat-air"})
        for kind in TEXTURES:
            img = finish(texture(base, hue_range, kind, shape))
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
            img = recolour(base, hue_range, cloth, shape)
            # CoA centered + margin >=8px dari border bendera
            # [LOCKED Skipper 2026-12-27 19:23, coa_placement.py].
            # Margin 8px pada resolusi aset akhir (OUT_H);
            # skala ke resolusi base sebelum finish() resize.
            info["coa_bbox"] = list(place_coa(
                img, bbox, shield,
                min_margin=math.ceil(8 * img.height / OUT_H)))
            info["cloth_bbox"] = list(bbox)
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
            "log_usage": "sesi 11:43 WIB 4 bentuk detail + figur pembawa; sesi 12:03-12:04 WIB bentuk kelima hravenian + twist shield/hravenian berhasil, swallowtail/membulat/lancip-v kena RESOURCE_EXHAUSTED 429 kuota Gemini (twist code), hasil dipakai",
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
