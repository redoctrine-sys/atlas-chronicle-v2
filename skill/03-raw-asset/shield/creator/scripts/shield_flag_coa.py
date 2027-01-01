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
EU4 flags (square) are clipped into a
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

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pihak_data import muat  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]          # shield/
RAW = ROOT.parent                                    # 03-raw-asset/
COA = RAW / "coa" / "result"
FLAG = RAW / "flag" / "result"
W, H = 200, 244

# party -> (game, file in coa/result/ or flag/result/, note)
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
    # Bentuk shield yang sama, disetujui Skipper 2026-12-29 10:51 WIB
    # ("Setuju semua"); lambang tiap pihak UJI sampai dilihatnya.
    "venice":    ("ck3", "d_venice-venice.png", "CK3 Venice"),
    "genoa":     ("ck3", "k_genoa-genoa.png", "CK3 Genoa"),
    "norway":    ("ck3", "k_norway-norway.png", "CK3 Norway"),
    "lithuania": ("ck3", "k_lithuania-lithuania.png", "CK3 Lithuania"),
    "golden-horde": ("ck3", "e_golden_horde-golden-horde.png",
                     "CK3 Golden Horde"),
    "ilkhanate": ("ck3", "e_ilkhanate-ilkhanate.png", "CK3 Ilkhanate"),
    "ayyubid":   ("ck3", "k_egypt-egypt.png",
                  "CK3 Egypt (gelar Ayyubiyah); Suriah sampai 1260"),
}
# Tujuh pihak tahap kedua (nama berkas bertanggal 20261229). Lambangnya
# dikunci Skipper 2026-12-30 ("lainnya kunci", sesudah melihat lembarnya).
PIHAK_TAHAP2 = {"venice", "genoa", "norway", "lithuania", "golden-horde",
                "ilkhanate", "ayyubid"}
# Pihak yang lambangnya belum dinilai Skipper: status UJI, ditolak mode
# final seperti aset UJI lain.
PIHAK_UJI = set()
# Pihak episode baru dari data (pihak_data.py).
TAMBAHAN = muat(PARTIES)
for _p, _e in TAMBAHAN.items():
    PARTIES[_p] = (_e["game"], _e["file"], _e.get("note") or _p)
    if not _e.get("kunci"):
        PIHAK_UJI.add(_p)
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


def sumber_coa_party(party):
    """Kategori bahan sumber sah party: "coa" (CK3) atau
    "flag" (EU4), None bila party tidak ada di PARTIES."""
    entri = PARTIES.get(str(party or "").strip().lower())
    if entri is None:
        return None
    return "flag" if entri[0] == "eu4" else "coa"


def validasi_tanpa_lambang(banner_nama, teks):
    """None bila plakat netral sah. Pihak yang punya lambang
    wajib memakainya; netral hanya untuk yang tidak ada."""
    for nama in (banner_nama.get("party"), teks):
        slug = str(nama or "").strip().lower().replace(" ", "-")
        slug = next((w for w in [slug, *slug.split("-")] if w in PARTIES), slug)
        if slug in PARTIES:
            return f"tanpa_lambang ditolak: {slug!r} punya lambang di PARTIES"
    lebar = banner_nama.get("lebar_px")
    if not isinstance(lebar, (int, float)) or lebar <= 0:
        return "banner_nama tanpa_lambang wajib lebar_px > 0"
    return None


def coa_id_sah(party):
    """Himpunan coa_id sah banner-nama party: file sumber
    PARTIES, token shield turunannya, dan bentuk pendek
    shield-<party> yang sudah dipakai data shot-plan."""
    party = str(party or "").strip().lower()
    entri = PARTIES.get(party)
    if entri is None:
        return set()
    fname = entri[1]
    token = out_name(party)
    return {fname, fname.rsplit(".", 1)[0], token,
            token.rsplit(".", 1)[0], f"shield-{party}",
            f"shield-{party}-flag-coa"}


def validasi_coa_party(party, coa_id, sumber_coa,
                       coa_id_wajib_cocok=True):
    """None bila cocok PARTIES, selain itu pesan pelanggaran.

    Review Sonnet raw1-5 B4/C1 (vonis Skipper 2026-12-28
    18:42 "Perbaiki"): coa_id+sumber_coa dicocokkan dengan
    PARTIES, bukan cukup tidak kosong / kategori apa pun —
    Mamluk (flag EU4) berlabel sumber_coa "coa" FAIL, begitu
    juga coa_id party lain. coa_id_wajib_cocok=False untuk
    banner kain pasukan: coa_id di sana logo unit (negara
    sama logo wajib beda, vonis 16:44) sehingga tidak harus
    sama file kanonik party, tetapi sumber_coa tetap wajib
    cocok kategori PARTIES party/negara itu. Party di luar
    PARTIES (vassal/pihak baru belum terpetakan) tidak
    diputuskan di sini: banner-nama wajib party terpetakan
    (shield dipilih dari party), banner kain cukup kategori
    coa yang sudah dicek pemanggil; sumber "flag" untuk party
    tak terpetakan ditolak (daftar izin flag)."""
    party_norm = str(party or "").strip().lower()
    sumber_sah = sumber_coa_party(party_norm)
    if sumber_sah is None:
        if coa_id_wajib_cocok:
            return (f"party {party!r} tidak ada di PARTIES "
                    "shield_flag_coa; shield banner-nama "
                    "dipilih dari party, party tak terpetakan "
                    "tidak boleh dikarang")
        if sumber_coa == "flag":
            return (f"party {party!r} tidak ada di PARTIES: sumber_coa "
                    "'flag' hanya sah untuk pihak daftar izin flag "
                    "(flag-rules, vonis Skipper 2026-12-28 20:23)")
        return None
    if sumber_coa != sumber_sah:
        return (f"sumber_coa {sumber_coa!r} tidak cocok "
                f"PARTIES party {party_norm!r}: bahan sumber "
                f"wajib {sumber_sah!r} "
                f"({PARTIES[party_norm][1]}), inventaris "
                "bahan sumber harus jujur")
    if coa_id_wajib_cocok:
        cid = str(coa_id or "").strip()
        cid = cid.replace("\\", "/").rsplit("/", 1)[-1]
        if cid not in coa_id_sah(party_norm):
            return (f"coa_id {coa_id!r} tidak cocok PARTIES "
                    f"party {party_norm!r} (sah: file sumber "
                    f"{PARTIES[party_norm][1]} / token shield "
                    f"{out_name(party_norm)} / "
                    f"shield-{party_norm})")
    return None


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


# aset yang terlanjur bernama "baghdad" (episode 2); pihak baru bernama umum
ASAL_BAGHDAD = frozenset((
    "abbasid",
    "byzantium",
    "castile",
    "dai-viet",
    "dali",
    "delhi",
    "england",
    "georgia",
    "goryeo",
    "iceland",
    "latin",
    "mamluk",
    "mongol",
    "nizari",
    "novgorod",
    "rum",
    "song",
    "teutonic",
))


def out_name(party):
    if party in ASAL_BAGHDAD:
        return f"20261226-baghdad-shield-{party}-flag-coa-alpha.png"
    return f"20261229-umum-shield-{party}-flag-coa-alpha.png"


def write_alpha(alpha_dir, hanya=None):
    alpha_dir = Path(alpha_dir)
    alpha_dir.mkdir(parents=True, exist_ok=True)
    entries = []
    for party in sorted(hanya or PARTIES):
        game, fname, note = PARTIES[party]
        dest = alpha_dir / out_name(party)
        render(party).save(dest, "PNG")
        data = dest.read_bytes()
        entries.append({
            "name": out_name(party),
            "size": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "licence": LIC[game],
            "status": ("UJI pending Skipper: bentuk shield terkunci, "
                       "lambang pihak ini belum dilihat; credit both "
                       "fan source and Paradox mention")
            if party in PIHAK_UJI else
                      TAMBAHAN[party]["kunci"] if party in TAMBAHAN else
                      (("[LOCKED Skipper 2026-12-30]" if party in PIHAK_TAHAP2
                        else "[LOCKED Skipper 2026-12-26]") + " shield = "
                       "flag/coa CK3-EU4 asset; credit both fan "
                       "source and Paradox mention"),
            "source": (f"{note}; asset "
                       f"{'../coa' if game == 'ck3' else '../flag'}"
                       f"/result/{fname} "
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
        print("PERINGATAN: font DejaVuSans(-Bold).ttf tidak ada; "
              "label sheet memakai font bawaan PIL", file=sys.stderr)
        f_big = f_mid = f_sm = ImageFont.load_default()
    d.text((48, 32), f"SHIELD baru — flag/coa CK3-EU4 ({len(parties)} pihak)",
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
    ap.add_argument("--hanya", action="append",
                    help="pihak tertentu saja (boleh diulang)")
    ap.add_argument("--sheet", default="")
    ap.add_argument("--manifest-entries", default="",
                    help="write JSON entries for the alpha files here")
    args = ap.parse_args()
    if not args.alpha_dir and not args.sheet:
        ap.error("give --alpha-dir and/or --sheet")
    if args.alpha_dir:
        entries = write_alpha(args.alpha_dir, args.hanya)
        if args.manifest_entries:
            Path(args.manifest_entries).write_text(
                json.dumps(entries, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if args.sheet:
        sheet(args.sheet)
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
