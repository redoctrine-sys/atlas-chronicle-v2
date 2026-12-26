#!/usr/bin/env python3
"""Banner varian 3 dengan shield/logo bersumber CoA, alpha PNG.

Skipper 2026-12-26 11:04 WIB: "banner ini nanti logo dan
shieldnya pakai yang bersumber dari COA"; 11:06 WIB: "banner
ini hanya menunjukan unit pasukan di peta world map, regional
dan tactical, kalau di micro dan war udah ada unit troop
dengan leader bershield COA itu"; 11:07 WIB: "banner ini
tidak usah di fill 2 kali dengan shield lalu COA, langsung
COA aja" [LOCKED 2026-12-26] — di kain tidak ada shield
kosong lalu CoA di dalamnya, CoA langsung terpasang di kain
(charge='coa' melewati shield kertas code).
Padanan zoom kontinu (region/tactical bukan lagi kategori
frame sejak 2026-12-25): banner = penanda unit pasukan di
zoom jauh-menengah world map; zoom dekat war/micro memakai
unit troop dengan leader bershield CoA, tanpa banner.

Bentuk banner varian 3 terkunci Skipper 2026-12-21
(banner_troop.draw_banner). Shield di kain ditempel dari
token shield flag/coa terkunci di ../../shield/result/
(sumber CoA CK3, Mamluk/Teutonic dari flag EU4); kredit
wajib mengikuti aturan terkunci di ../../flag/creator/
flag-rules.md (lampirkan web fan + mentioning Paradox).

Usage (from banner-label/):
  python3 creator/scripts/banner_coa.py --alpha-dir result
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from banner_troop import draw_banner

ROOT = Path(__file__).resolve().parents[2]          # banner-label/
RAW = ROOT.parent                                    # 03-raw-asset/
SHIELD = RAW / "shield" / "result"
W, H = 240, 560
BANNER_W, BANNER_H = 152, 416                        # 4x acuan 38x104
POLE_X, BASE_Y = 40, 520

# Contoh 8 pihak; warna kain = warna pihak proyek
# (shield/creator/scripts/shield.py PARTIES field).
PARTIES = {
    "mongol": (168, 52, 42),
    "abbasid": (45, 105, 185),
    "byzantium": (150, 35, 35),
    "england": (160, 40, 40),
    "castile": (160, 40, 40),
    "teutonic": (245, 240, 228),
    "mamluk": (52, 120, 90),
    "rum": (80, 130, 110),
}
# Pihak yang shield-nya dari flag EU4, sisanya CoA CK3
# (pemetaan kanonik: shield/creator/scripts/shield_flag_coa.py).
EU4 = {"mamluk", "teutonic"}
LIC = {
    "ck3": ("Banner cloth/pole own work (PIL); shield art "
            "(c) Paradox Interactive, copied from ck3db.com "
            "(unofficial fan reference; site terms: free to "
            "read and quote with a link to the page). No "
            "licence beyond that is claimed."),
    "eu4": ("Banner cloth/pole own work (PIL); shield art "
            "(c) Paradox Interactive, copied from eu4db.com "
            "(unofficial; creators page allows reuse in "
            "guide/video/wiki/blog with the page named as "
            "source). No licence beyond that is claimed."),
}
SRC_PAGE = {"ck3": "https://ck3db.com/coat-of-arms",
            "eu4": "https://eu4db.com/country-tags/"}


def shield_file(party):
    return SHIELD / (f"20261226-baghdad-icons-tokens-shield-"
                     f"{party}-flag-coa-alpha.png")


def render(party):
    src = shield_file(party)
    if not src.is_file():
        raise FileNotFoundError(f"{party}: missing shield {src}")
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)
    draw_banner(d, POLE_X, BASE_Y, PARTIES[party],
                BANNER_W, BANNER_H, charge="coa")
    # Shield CoA di kain: pusat sama dengan shield kertas lama
    # di draw_banner (cx = x + 3sx + w/2, cy = top + 0.42h).
    sx = BANNER_W / 38.0
    cx = POLE_X + 3 * sx + BANNER_W / 2
    cy = (BASE_Y - BANNER_H) + BANNER_H * 0.42
    shield = Image.open(src).convert("RGBA")
    bbox = shield.getchannel("A").getbbox()
    if bbox:
        shield = shield.crop(bbox)
    shield.thumbnail((int(BANNER_W * 0.62), int(BANNER_H * 0.38)),
                     Image.LANCZOS)
    canvas.alpha_composite(
        shield, (round(cx - shield.width / 2),
                 round(cy - shield.height / 2)))
    return canvas


def out_name(party):
    return f"20261226-baghdad-banner-label-banner-{party}-coa-alpha.png"


def write_alpha(alpha_dir):
    alpha_dir = Path(alpha_dir)
    alpha_dir.mkdir(parents=True, exist_ok=True)
    entries = []
    for party in PARTIES:
        game = "eu4" if party in EU4 else "ck3"
        dest = alpha_dir / out_name(party)
        render(party).save(dest, "PNG")
        data = dest.read_bytes()
        entries.append({
            "name": out_name(party),
            "size": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "licence": LIC[game],
            "status": ("[LOCKED Skipper 2026-12-26] banner "
                       "varian 3, shield/logo bersumber CoA; "
                       "banner hanya penanda unit pasukan di "
                       "world/regional/tactical (zoom "
                       "jauh-menengah), war/micro pakai troop "
                       "+ leader shield CoA; kredit web fan + "
                       "mentioning Paradox wajib"),
            "source": (f"shield token {shield_file(party).name} "
                       f"via {SRC_PAGE[game]}; rendered by "
                       "creator/scripts/banner_coa.py "
                       "--alpha-dir result"),
            "party": party, "game": game,
        })
        print("alpha", party, game, file=sys.stderr)
    return entries


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--alpha-dir", required=True)
    args = ap.parse_args()
    print(json.dumps(write_alpha(args.alpha_dir), indent=1))
