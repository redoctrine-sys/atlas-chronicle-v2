#!/usr/bin/env python3
"""Shield tokens enriched with CK3/EU4-referenced heraldic data.

Hanya catatan verified-charge. Shield gambar code dari modul ini SUPERSEDED 2026-12-26; jangan dirender ke result/.
Skipper order: "Shield ini. Coba kamu perkaya dengan menggunakan
ck3 atau eu4 data shield".

Licence discipline (synced 2026-12-26): Paradox CK3 CoA / EU4 flag
assets ARE locked and copied (full sets in ../../coa and ../../flag,
[LOCKED Skipper 2026-12-26 11:02]; shield tokens are rendered from
them by shield_flag_coa.py) with mandatory dual credit — fan source
(ck3db.com/eu4db.com) + Paradox Interactive mention (flag-rules
template). Game art remains (c) Paradox Interactive; no licence
beyond the fan-source statement is claimed. This module itself
copies no game image: it is the verified-charge record (heraldic
facts cross-checked for 1251-1264, BELUM VERIFIED where unchecked),
kept as data; its code-redrawn shields are superseded, not
production (shield-rules).

Render: SUPERSEDED, guarded — running this script refuses and
writes nothing (code-redrawn ck3eu4 set deleted 2026-12-26;
production shields are the locked flag/CoA assets rendered by
shield_flag_coa.py). Importing PARTIES (verified-charge record)
stays allowed.
"""
import argparse
import math
import os

from PIL import Image, ImageDraw

W, H = 200, 244
OUTLINE = (74, 52, 32, 255)
CREAM = (246, 232, 200, 255)
GOLD = (212, 168, 60, 255)
WHITE = (245, 240, 228, 255)
RED = (160, 40, 40, 255)
BLACK = (35, 32, 30, 255)
PURPLE = (110, 60, 130, 255)

# party: field, charge, verified (charge, period), source note.
# Plain parties keep the existing project party colour.
PARTIES = {
    "abbasid": dict(field=(45, 105, 185), charge="plain", verified=False,
                    source="CK3 Abbasid; black banner documented, token keeps locked Abbasid blue, no charge"),
    "byzantium": dict(field=(150, 35, 35), charge="tetragrammatic", verified=True,
                      source="CK3 e_byzantium / EU4 BYZ; Palaiologos gold cross + 4 firesteels on red, adopted 1261, Wijnbergen Armorial"),
    "castile": dict(field=(160, 40, 40), charge="castile-leon", verified=True,
                    source="EU4 CAS / CK3 Castile; quarterly gold castle on red + purple lion on silver (Castile-Leon from 1230)"),
    "dai-viet": dict(field=(70, 140, 120), charge="plain", verified=False,
                     source="no CK3/EU4 shield for Tran Dai Viet; no verified charge, plain"),
    "dali": dict(field=(140, 110, 70), charge="plain", verified=False,
                 source="no verified Duan Dali charge, plain"),
    "delhi": dict(field=(190, 110, 50), charge="plain", verified=False,
                  source="EU4 Delhi flag is later; no verified 1250s Delhi charge, plain"),
    "england": dict(field=(160, 40, 40), charge="three-lions", verified=True,
                    source="EU4 ENG / CK3 England; gules, three lions passant guardant or, borne by 1198"),
    "georgia": dict(field=(245, 240, 228), charge="five-cross", verified=True,
                    source="EU4 GEO / CK3 Georgia; five red crosses on white, David IV coin + 14th-c. charts (roots disputed)"),
    "goryeo": dict(field=(90, 90, 160), charge="plain", verified=False,
                   source="CK3 e_goryeo CoA is game invention; no verified Goryeo charge, plain"),
    "iceland": dict(field=(110, 140, 170), charge="plain", verified=False,
                    source="Commonwealth Iceland had no arms (stockfish is 16th c.), plain"),
    "latin": dict(field=(160, 40, 40), charge="latin-cross", verified=True,
                  source="CK3 Latin Empire; gules, cross or between four crosslets in annulets or (Gelre Armorial)"),
    "mamluk": dict(field=(52, 120, 90), charge="panther", verified=True,
                   source="EU4 Mamluks; Baybars panther/lion passant blazon on coins from 1260"),
    "mongol": dict(field=(168, 52, 42), charge="plain", verified=False,
                   source="CK3 e_mongol_empire CoA is game invention; soyombo is 1686, plain project red"),
    "nizari": dict(field=(70, 70, 90), charge="plain", verified=False,
                   source="no verified Nizari charge, plain"),
    "novgorod": dict(field=(100, 150, 190), charge="plain", verified=False,
                     source="EU4 NOV arms are later (throne/bears post-1478); republic seals vary, plain"),
    "rum": dict(field=(80, 130, 110), charge="double-eagle", verified=True,
                source="CK3 k_rum; Seljuk double-headed eagle used by Kayqubad I (Ince Minare sculpture)"),
    "song": dict(field=(200, 160, 60), charge="plain", verified=False,
                 source="no Song heraldic charge, plain"),
    "teutonic": dict(field=(245, 240, 228), charge="black-cross", verified=True,
                     source="EU4 TEU / CK3 Teutonic Order; black cross on white from 12th c."),
}
# Pihak episode baru dari data (pihak_data.py); polos, tanpa charge.
import sys  # noqa: E402
from pathlib import Path  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pihak_data import muat  # noqa: E402

for _p, _e in muat(PARTIES).items():
    PARTIES[_p] = dict(field=tuple(_e["field"]), charge="plain",
                       verified=False, source=_e.get("note") or _p)


def shield_mask(scale=4):
    """Heater shield outline mask at supersample scale."""
    w, h = W * scale, H * scale
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    pts = []
    # top edge, sides curving to bottom point
    pts += [(10 * scale, 8 * scale), (190 * scale, 8 * scale),
            (190 * scale, 110 * scale)]
    for i in range(21):
        t = i / 20
        x = 190 - 90 * (t ** 1.6)
        y = 110 + 126 * t
        pts.append((x * scale, y * scale))
    for i in range(20, -1, -1):
        t = i / 20
        x = 10 + 90 * (t ** 1.6)
        y = 110 + 126 * t
        pts.append((x * scale, y * scale))
    d.polygon(pts, fill=255)
    return m


def lion(d, cx, cy, s, colour, flip=False):
    """Simplified lion passant silhouette, s = half-length px."""
    f = -1 if flip else 1
    # tail
    d.line([(cx - f * s * 0.95, cy - s * 0.1), (cx - f * s * 1.25, cy - s * 0.75),
            (cx - f * s * 1.05, cy - s * 0.95)], fill=colour, width=max(3, int(s * 0.16)))
    # body
    d.ellipse([cx - s, cy - s * 0.34, cx + s * 0.72, cy + s * 0.30], fill=colour)
    # head + mane
    hx = cx + f * s * 0.85
    d.ellipse([hx - s * 0.30, cy - s * 0.58, hx + s * 0.30, cy + s * 0.02], fill=colour)
    d.polygon([(hx + f * s * 0.3, cy - s * 0.45), (hx + f * s * 0.72, cy - s * 0.28),
               (hx + f * s * 0.3, cy - s * 0.05)], fill=colour)
    # legs: front raised, others down
    w = max(4, int(s * 0.22))
    d.line([(cx + f * s * 0.55, cy + s * 0.25), (cx + f * s * 1.0, cy + s * 0.55)], fill=colour, width=w)
    d.line([(cx + f * s * 0.35, cy + s * 0.3), (cx + f * s * 0.35, cy + s * 0.78)], fill=colour, width=w)
    d.line([(cx - f * s * 0.65, cy + s * 0.3), (cx - f * s * 0.85, cy + s * 0.78)], fill=colour, width=w)
    d.line([(cx - f * s * 0.35, cy + s * 0.32), (cx - f * s * 0.2, cy + s * 0.78)], fill=colour, width=w)


def castle(d, cx, cy, s, colour, door):
    w = s * 0.62
    d.rectangle([cx - w, cy - s * 0.25, cx + w, cy + s], fill=colour)
    for tx in (-w, 0, w):
        th = s * 1.05 if tx == 0 else s * 0.8
        d.rectangle([cx + tx - s * 0.24, cy - th, cx + tx + s * 0.24, cy + s * 0.1], fill=colour)
        for bx in (-0.24, 0, 0.24):
            d.rectangle([cx + tx + bx * s - s * 0.07, cy - th - s * 0.16,
                         cx + tx + bx * s + s * 0.07, cy - th], fill=colour)
    d.pieslice([cx - s * 0.2, cy + s * 0.35, cx + s * 0.2, cy + s * 0.85], 180, 360, fill=door)
    d.rectangle([cx - s * 0.2, cy + s * 0.6, cx + s * 0.2, cy + s], fill=door)


def cross(d, cx, cy, arm, thick, colour, pattee=False):
    if pattee:
        for ang in (0, 90, 180, 270):
            a = math.radians(ang)
            dx, dy = math.sin(a), -math.cos(a)
            px, py = math.cos(a), math.sin(a)
            d.polygon([(cx + px * thick * 0.35, cy + py * thick * 0.35),
                       (cx + dx * arm + px * thick, cy + dy * arm + py * thick),
                       (cx + dx * arm - px * thick, cy + dy * arm - py * thick),
                       (cx - px * thick * 0.35, cy - py * thick * 0.35)], fill=colour)
    else:
        d.rectangle([cx - thick, cy - arm, cx + thick, cy + arm], fill=colour)
        d.rectangle([cx - arm, cy - thick, cx + arm, cy + thick], fill=colour)


def firesteel(d, cx, cy, s, colour, mirror=False):
    """B-shaped firesteel: stem + two bowls."""
    f = -1 if mirror else 1
    w = max(3, int(s * 0.28))
    d.line([(cx - f * s * 0.45, cy - s), (cx - f * s * 0.45, cy + s)], fill=colour, width=w)
    for yy in (-s * 0.5, s * 0.5):
        box = [min(cx - f * s * 0.45, cx + f * s * 0.55), cy + yy - s * 0.5,
               max(cx - f * s * 0.45, cx + f * s * 0.55), cy + yy + s * 0.5]
        d.arc(box, -90 if f > 0 else 90, 90 if f > 0 else 270, fill=colour, width=w)


def double_eagle(d, cx, cy, s, colour):
    for f in (-1, 1):
        # wing
        d.polygon([(cx, cy - s * 0.3), (cx + f * s * 1.25, cy - s * 1.05),
                   (cx + f * s * 1.35, cy - s * 0.25), (cx + f * s * 0.95, cy + s * 0.35),
                   (cx + f * s * 0.35, cy + s * 0.25)], fill=colour)
        # head + beak
        hx, hy = cx + f * s * 0.42, cy - s * 0.95
        d.ellipse([hx - s * 0.26, hy - s * 0.26, hx + s * 0.26, hy + s * 0.26], fill=colour)
        d.polygon([(hx + f * s * 0.2, hy - s * 0.12), (hx + f * s * 0.58, hy + s * 0.02),
                   (hx + f * s * 0.18, hy + s * 0.16)], fill=colour)
        # leg
        d.line([(cx + f * s * 0.3, cy + s * 0.75), (cx + f * s * 0.75, cy + s * 1.15)],
               fill=colour, width=max(3, int(s * 0.14)))
    d.polygon([(cx - s * 0.38, cy - s * 0.75), (cx + s * 0.38, cy - s * 0.75),
               (cx + s * 0.3, cy + s * 0.8), (cx, cy + s * 1.25),
               (cx - s * 0.3, cy + s * 0.8)], fill=colour)


def draw_charge(d, party, scale):
    s = scale
    charge = PARTIES[party]["charge"]
    cx, cy = 100 * s, 112 * s
    if charge == "plain":
        return
    if charge == "tetragrammatic":
        cross(d, cx, cy, 78 * s, 11 * s, GOLD)
        for qx, qy, mir in ((-48, -48, False), (48, -48, True), (-48, 48, False), (48, 48, True)):
            firesteel(d, cx + qx * s, cy + qy * s, 24 * s, GOLD, mirror=mir)
    elif charge == "castile-leon":
        # quarters drawn in field step; charges here
        castle(d, 58 * s, 72 * s, 34 * s, GOLD, RED)
        lion(d, 140 * s, 70 * s, 30 * s, PURPLE)
        lion(d, 58 * s, 158 * s, 30 * s, PURPLE)
        castle(d, 140 * s, 158 * s, 34 * s, GOLD, RED)
    elif charge == "three-lions":
        for yy in (58, 112, 166):
            lion(d, cx, yy * s, 52 * s, GOLD)
    elif charge == "five-cross":
        cross(d, cx, cy, 88 * s, 13 * s, RED)
        for qx, qy in ((-52, -52), (52, -52), (-52, 52), (52, 52)):
            cross(d, cx + qx * s, cy + qy * s, 22 * s, 9 * s, RED, pattee=True)
    elif charge == "latin-cross":
        cross(d, cx, cy, 80 * s, 10 * s, GOLD)
        for qx, qy in ((-50, -50), (50, -50), (-50, 50), (50, 50)):
            d.ellipse([cx + (qx - 17) * s, cy + (qy - 17) * s,
                       cx + (qx + 17) * s, cy + (qy + 17) * s], outline=GOLD, width=5 * s)
            cross(d, cx + qx * s, cy + qy * s, 11 * s, 4 * s, GOLD)
    elif charge == "panther":
        lion(d, cx, cy, 58 * s, GOLD, flip=True)
    elif charge == "double-eagle":
        double_eagle(d, cx, cy, 52 * s, GOLD)
    elif charge == "black-cross":
        cross(d, cx, cy, 82 * s, 15 * s, BLACK, pattee=True)


def render_shield(party):
    raise RuntimeError(
        "shield.py render superseded 2026-12-26: code-redrawn "
        "ck3eu4 shields were deleted and must not be revived; "
        "use the locked flag/CoA assets via shield_flag_coa.py "
        "(shield-rules). PARTIES stays importable as the "
        "verified-charge record.")
    scale = 4
    img = Image.new("RGBA", (W * scale, H * scale), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    field = PARTIES[party]["field"] + (255,)
    d.rectangle([0, 0, W * scale, H * scale], fill=field)
    if PARTIES[party]["charge"] == "castile-leon":
        d.rectangle([100 * scale, 0, W * scale, 122 * scale], fill=WHITE)
        d.rectangle([0, 122 * scale, 100 * scale, H * scale], fill=WHITE)
    draw_charge(d, party, scale)
    mask = shield_mask(scale)
    img.putalpha(mask)
    # outline + inner line
    d = ImageDraw.Draw(img)
    inner = shield_mask(scale).resize((W * scale, H * scale))
    edge = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ed = ImageDraw.Draw(edge)
    # stroke by drawing mask outline points
    pts = [(10, 8), (190, 8), (190, 110)]
    for i in range(21):
        t = i / 20
        pts.append((190 - 90 * t ** 1.6, 110 + 126 * t))
    for i in range(20, -1, -1):
        t = i / 20
        pts.append((10 + 90 * t ** 1.6, 110 + 126 * t))
    ed.line([(x * scale, y * scale) for x, y in pts] + [(10 * scale, 8 * scale)],
            fill=OUTLINE, width=6 * scale, joint="curve")
    img.alpha_composite(edge)
    return img.resize((W, H), Image.LANCZOS)


def main():
    raise SystemExit(
        "shield.py: SUPERSEDED render refused, nothing written — "
        "code-redrawn ck3eu4 shield set deleted 2026-12-26; "
        "production shield = locked flag/CoA asset via "
        "shield_flag_coa.py (shield-rules).")


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
