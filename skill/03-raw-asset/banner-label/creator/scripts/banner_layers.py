#!/usr/bin/env python3
"""Struktur banner dua layer [LOCKED Skipper 2026-12-27 19:24 WIB].

Skipper: "Buat ini layer 1 lalu COA adalah layer dua berasal
dari asset COA. Lalu buat pemegang bendera ini alpha".

- Layer 1: base pasukan pemegang bendera + bendera, troop
  generatif fill (warna bendera hanya aksen kecil), kain
  kosong tanpa emblem. Pemegang bendera di atas alpha:
  latar transparan bersih, sudut alpha 0, tanpa sisa
  putih/magenta opak di luar siluet.
- Layer 2: CoA saja di kanvas yang sama persis, berasal dari
  aset CoA terkunci (shield token `../../shield/`, sumber
  `../../coa/` / flag EU4), tidak pernah digambar generator.
  Centered + margin >= 8px dari border bendera
  (coa_placement.py [LOCKED 2026-12-27 19:23]).
- Composite = alpha_composite(layer1, layer2); aset banner
  tidak pernah satu gambar flattened yang CoA-nya baked.
  Ganti pihak = ganti layer 2 saja.

Gate: check_layers() mengembalikan daftar pelanggaran;
kosong = lolos.
"""
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from banner_coa import shield_file          # noqa: E402
from banner_gemini_detail import BEARER_TOP  # noqa: E402
from coa_placement import (check_coa_placement,  # noqa: E402
                           coa_bbox_centered, fit_coa_size)


def cloth_bbox(img, shape):
    """Bbox kain dari piksel jenuh zona bendera (warna apa pun)."""
    w, h = img.size
    px = img.load()
    ymax = int(BEARER_TOP[shape] * h)
    pts = [(x, y) for y in range(ymax) for x in range(w)
           if px[x, y][3] > 128
           and max(px[x, y][:3]) - min(px[x, y][:3]) > 40]
    xs = [x for x, _ in pts]
    ys = [y for _, y in pts]
    mid_y = (min(ys) + max(ys)) // 2
    mid = [x for x, y in pts if abs(y - mid_y) < 6]
    return min(mid), min(ys), max(mid), max(ys)


def clean_alpha(img):
    """Latar pemegang bendera -> alpha bersih.

    Piksel nyaris putih tak jenuh yang opak (sisa latar
    generator) di seluruh kanvas dibuat alpha 0; siluet
    pasukan/bendera yang berwarna/gelap tidak disentuh.
    Sudut dipaksa alpha 0.
    """
    img = img.convert("RGBA").copy()
    px = img.load()
    w, h = img.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if 0 < a <= 24:
                px[x, y] = (r, g, b, 0)
            elif a > 0 and min(r, g, b) >= 242 and \
                    max(r, g, b) - min(r, g, b) <= 12:
                px[x, y] = (r, g, b, 0)
    for c in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
        r, g, b, _ = px[c]
        px[c] = (r, g, b, 0)
    return img


def opaque_near_white(img):
    px = img.load()
    w, h = img.size
    return sum(1 for y in range(h) for x in range(w)
               if px[x, y][3] > 128 and min(px[x, y][:3]) >= 242
               and max(px[x, y][:3]) - min(px[x, y][:3]) <= 12)


def build_layers(base, shape, party):
    """(layer1, layer2, composite, info) dari base + CoA aset."""
    layer1 = clean_alpha(base)
    bbox = cloth_bbox(layer1, shape)
    shield = Image.open(shield_file(party)).convert("RGBA")
    sb = shield.getchannel("A").getbbox()
    if sb:
        shield = shield.crop(sb)
    size = fit_coa_size(bbox, shield.size)
    placed = coa_bbox_centered(bbox, size)
    layer2 = Image.new("RGBA", layer1.size, (0, 0, 0, 0))
    layer2.alpha_composite(shield.resize(size, Image.LANCZOS),
                           (placed[0], placed[1]))
    composite = layer1.copy()
    composite.alpha_composite(layer2)
    info = {"cloth_bbox": list(bbox), "coa_bbox": list(placed),
            "coa_source": shield_file(party).name}
    violations = check_layers(layer1, layer2, composite, bbox,
                              placed)
    if violations:
        raise ValueError("banner layers gate FAIL: "
                         + "; ".join(violations))
    return layer1, layer2, composite, info


def check_layers(layer1, layer2, composite, cloth_bbox_,
                 coa_bbox):
    v = []
    if layer1.size != layer2.size or \
            layer1.size != composite.size:
        v.append("kanvas layer tidak sama persis")
    w, h = layer1.size
    for name, img in [("layer1", layer1), ("layer2", layer2)]:
        corners = [img.getpixel(c)[3] for c in
                   [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]]
        if any(corners):
            v.append(f"{name} sudut alpha bukan 0: {corners}")
    n = opaque_near_white(layer1)
    if n:
        v.append(f"layer1 sisa putih opak {n}px "
                 "(pemegang bendera belum alpha bersih)")
    lb = layer2.getchannel("A").getbbox()
    if not lb or lb[0] < coa_bbox[0] or lb[1] < coa_bbox[1] \
            or lb[2] > coa_bbox[2] or lb[3] > coa_bbox[3]:
        v.append(f"layer2 bbox {lb} di luar CoA terpasang "
                 f"{tuple(coa_bbox)} (layer2 bukan CoA saja)")
    v += check_coa_placement(cloth_bbox_, coa_bbox)
    expect = layer1.copy()
    expect.alpha_composite(layer2)
    if expect.tobytes() != composite.tobytes():
        v.append("composite != alpha_composite(layer1, layer2)")
    return v
