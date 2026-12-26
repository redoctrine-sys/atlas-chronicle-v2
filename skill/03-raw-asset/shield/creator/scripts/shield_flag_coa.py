#!/usr/bin/env python3
"""Shield tokens rendered from the copied CK3 coa / EU4 flag assets.

Skipper, 2026-12-26 10:53 WIB: "oke, flag, coa dll ini
difolder sendiri sendiri, shield kita ganti pakai yang ini"
— our shield is replaced by these flag/coa assets. The
letter-emblem schematic shields and the code-redrawn
ck3eu4 shields are superseded (deleted 2026-12-26 cleanup, marked
superseded in MANIFEST, not deleted).

Mapping: each of the 18 Baghdad parties points at one
copied asset in ../coa/result/ (preferred, already
shield-shaped with alpha) or ../flag/result/ (exact
party where CK3 has no such title: Mamluk, Teutonic).
A party with no asset would be reported missing, never
invented; all 18 map. Game art (c) Paradox Interactive;
credit rule [LOCKED Skipper 2026-12-26]: attach both the
fan web source (ck3db.com / eu4db.com) and a Paradox
Interactive mention wherever these shields are used
(template in ../flag/creator/flag-rules.md).

Output: transparent alpha PNG per party, 200x244 canvas.
CK3 coats are trimmed to their alpha bbox and fitted;
EU4 flags (square, no alpha in source) are clipped into a
heater-shield silhouette so the token reads as a shield.

Usage (from shield/):
  python3 creator/scripts/shield_flag_coa.py --alpha-dir result
  python3 creator/scripts/shield_flag_coa.py --sheet PATH
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]          # shield/
RAW = ROOT.parent                                    # 03-raw-asset/
COA = RAW / "coa" / "result"
FLAG = RAW / "flag" / "result"
W, H = 200, 244

# party -> (game, file in coa/result/ck3 or flag/result/eu4, note)
PARTIES = {
    "abbasid":   ("ck3", "d_sunni-sunni-caliphate.png",
                  "CK3 Sunni Caliphate title (Abbasid caliphs)"),
    "byzantium": ("ck3", "e_byzantium-byzantine-empire.png",
                  "CK3 Byzantine Empire"),
    "castile":   ("ck3", "k_castille-castile.png", "CK3 Castile"),
    "dai-viet":  ("ck3", "k_viet-dai-viet.png", "CK3 Dai Viet"),
    "dali":      ("ck3", "k_dali-dali.png", "CK3 Dali"),
    "delhi":     ("ck3", "k_delhi-delhi.png", "CK3 Delhi"),
    "england":   ("ck3", "k_england-england.png", "CK3 England"),
    "georgia":   ("ck3", "k_georgia-georgia.png", "CK3 Georgia"),
    "goryeo":    ("ck3", "e_goryeo-samhan.png", "CK3 Goryeo (Samhan)"),
    "iceland":   ("ck3", "d_iceland-iceland.png", "CK3 Iceland"),
    "latin":     ("ck3", "e_latin_empire-latin-empire.png",
                  "CK3 Latin Empire"),
    "mamluk":    ("eu4", "MAM-mamluks.png",
                  "EU4 Mamluks (no CK3 Mamluk title)"),
    "mongol":    ("ck3", "e_mongol_empire-mongol-empire.png",
                  "CK3 Mongol Empire"),
    "nizari":    ("ck3", "d_nizari-nizari-imamate.png",
                  "CK3 Nizari Imamate"),
    "novgorod":  ("ck3", "k_novgorod-novgorod.png", "CK3 Novgorod"),
    "rum":       ("ck3", "k_rum-rum.png", "CK3 Rum"),
    "song":      ("ck3", "h_china-china.png",
                  "CK3 China hegemony (Song is the Chinese empire)"),
    "teutonic":  ("eu4", "TEU-teutonic-order.png",
                  "EU4 Teutonic Order (no CK3 title coat)"),
}
LIC = {
    "ck3": ("Game art (c) Paradox Interactive, copied from "
            "ck3db.com (unofficial fan reference; site terms: "
            "free to read and quote with a link to the page). "
            "No licence beyond that is claimed."),
    "eu4": ("Game art (c) Paradox Interactive, copied from "
            "eu4db.com (unofficial; creators page allows reuse "
            "in guide/video/wiki/blog with the page named as "
            "source). No licence beyond that is claimed."),
}
SRC_PAGE = {"ck3": "https://ck3db.com/coat-of-arms",
            "eu4": "https://eu4db.com/country-tags/"}


def shield_mask(w, h):
    """Heater-shield silhouette alpha mask."""
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    d.polygon([(0, 0), (w - 1, 0), (w - 1, int(h * 0.52)),
               (w // 2, h - 1), (0, int(h * 0.52))], fill=255)
    return m


def render(party):
    game, fname, _note = PARTIES[party]
    src = (COA if game == "ck3" else FLAG) / fname
    if not src.is_file():
        raise FileNotFoundError(f"{party}: missing asset {src}")
    im = Image.open(src).convert("RGBA")
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if game == "ck3":
        bbox = im.getchannel("A").getbbox()
        if bbox:
            im = im.crop(bbox)
        im.thumbnail((W, H), Image.LANCZOS)
        canvas.alpha_composite(im, ((W - im.width) // 2,
                                    (H - im.height) // 2))
    else:
        fw, fh = 164, 200
        flag = im.resize((fw, fh), Image.LANCZOS)
        flag.putalpha(shield_mask(fw, fh))
        canvas.alpha_composite(flag, ((W - fw) // 2, (H - fh) // 2))
    return canvas


def out_name(party):
    return f"20261226-baghdad-icons-tokens-shield-{party}-flag-coa-alpha.png"


def write_alpha(alpha_dir):
    alpha_dir = Path(alpha_dir)
    alpha_dir.mkdir(parents=True, exist_ok=True)
    entries = []
    for party in sorted(PARTIES):
        game, fname, note = PARTIES[party]
        dest = alpha_dir / out_name(party)
        render(party).save(dest, "PNG")
        data = dest.read_bytes()
        entries.append({
            "name": f"shield/{out_name(party)}",
            "size": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "licence": LIC[game],
            "status": ("[LOCKED Skipper 2026-12-26] shield = "
                       "flag/coa CK3-EU4 asset; credit both fan "
                       "source and Paradox mention"),
            "source": (f"{note}; asset {game}/result/{fname} "
                       f"via {SRC_PAGE[game]}; rendered by "
                       "creator/scripts/shield_flag_coa.py "
                       "--alpha-dir result"),
            "party": party, "game": game, "asset": fname,
        })
        print("alpha", party, game, fname)
    return entries


def sheet(path):
    parties = sorted(PARTIES)
    cols, cw, ch = 6, 300, 360
    rows = (len(parties) + cols - 1) // cols
    img = Image.new("RGB", (cols * cw + 96, rows * ch + 190),
                    (240, 232, 214))
    d = ImageDraw.Draw(img)
    try:
        f_big = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 40)
        f_mid = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
        f_sm = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 19)
    except OSError:
        f_big = f_mid = f_sm = ImageFont.load_default()
    d.text((48, 32), "SHIELD baru — flag/coa CK3-EU4 (18 pihak)",
           fill=(40, 30, 20), font=f_big)
    d.text((48, 88),
           "Shield kita diganti pakai aset flag/coa ini "
           "[LOCKED Skipper 2026-12-26]. Art (c) Paradox "
           "Interactive; kredit ck3db.com + eu4db.com + "
           "mentioning Paradox wajib.",
           fill=(70, 55, 35), font=f_sm)
    for i, party in enumerate(parties):
        x = 48 + (i % cols) * cw
        y = 140 + (i // cols) * ch
        game, fname, _ = PARTIES[party]
        bg = Image.new("RGBA", (W, H), (255, 252, 244, 255))
        bg.alpha_composite(render(party))
        img.paste(bg.convert("RGB"), (x + 40, y))
        d.rectangle([x + 40, y, x + 40 + W, y + H],
                    outline=(150, 130, 100))
        d.text((x + 40, y + H + 10), party,
               fill=(40, 30, 20), font=f_mid)
        d.text((x + 40, y + H + 42), f"{game.upper()} {fname}"[:27],
               fill=(110, 90, 65), font=f_sm)
    img.save(path)
    print("sheet:", path)
    return path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--alpha-dir", default="")
    ap.add_argument("--sheet", default="")
    ap.add_argument("--manifest-entries", default="",
                    help="write JSON entries for the alpha files here")
    args = ap.parse_args()
    if not args.alpha_dir and not args.sheet:
        ap.error("give --alpha-dir and/or --sheet")
    if args.alpha_dir:
        entries = write_alpha(args.alpha_dir)
        if args.manifest_entries:
            Path(args.manifest_entries).write_text(
                json.dumps(entries, indent=1, ensure_ascii=False) + "\n")
    if args.sheet:
        sheet(args.sheet)
    return 0


if __name__ == "__main__":
    sys.exit(main())
