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

Warna kain [LOCKED Skipper 2026-12-26 11:08 WIB]: "buat
aturan banner agar warna bendera di modifikasi agar tidak
bertabrakan dengan COA nya, mungkin dominan colournya
dirubah" — kain tidak boleh bertabrakan dengan CoA-nya;
bila warna pihak bertabrakan dengan warna dominan/besar
CoA, warna dominan itu diubah untuk kain (hue identitas
dipertahankan, lightness digeser gelap, lalu terang, lalu
warna pendamping netral) sampai CoA terbaca di atas kain.
Ceknya di cloth_colour()/collides() di bawah.

Kain polos [LOCKED Skipper 2026-12-26 11:12 WIB]: "kok
efek tekukan bannernya jadi jelek? atau benderanya polos
aja coloringnya langsung ada COA diatasnya" — kain satu
warna rata hasil aturan anti-tabrakan di atas, tanpa
garis lipatan/tekukan/shading, CoA langsung di atasnya.
Bentuk varian 3 (takik ekor burung, tiang+palang, finial
emas) tetap.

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
import colorsys
import hashlib
import json
import math
import sys
from collections import Counter
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from banner_layers import shield_file  # noqa: F401  (rumah aktif B6; re-export nama lama)
from banner_troop import draw_banner
from coa_placement import place_coa
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "shield" / "creator" / "scripts"))
from pihak_data import muat  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]          # banner-label/
RAW = ROOT.parent                                    # 03-raw-asset/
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
# aset yang terlanjur bernama "baghdad"; pihak dari data bernama umum
ASAL_BAGHDAD = frozenset(PARTIES)
for _p, _e in muat(PARTIES).items():
    PARTIES[_p] = tuple(_e["field"])
    if _e["game"] == "eu4":
        EU4.add(_p)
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


# --- Warna kain tidak bertabrakan dengan CoA [LOCKED 2026-12-26] ---
# Palet CoA: piksel opak crop interior token (20-80% lebar,
# 15-85% tinggi, menghindari bingkai logam), kanal dikuantisasi
# //32*32+16. Warna signifikan = klaster >= 15% piksel interior;
# dominan = klaster terbesar. Kain bertabrakan dengan warna
# signifikan bila jarak RGB < 55, atau keduanya jenuh
# (saturasi HLS >= 0,25) dengan selisih hue <= 30 derajat dan
# selisih lightness < 0,12, atau keduanya nyaris netral
# (saturasi < 0,25) dengan selisih lightness < 0,25.
# Tangga kain: warna pihak apa adanya bila lolos; bila
# bertabrakan, warna dominan diubah — hue/saturasi warna pihak
# dipertahankan, lightness diturunkan ke 0,11 (kain gelap),
# lalu dinaikkan ke 0,82 (kain terang), lalu warna pendamping
# netral gelap/terang. Kandidat pertama yang lolos cek lawan
# semua warna signifikan yang dipakai; tidak ada yang lolos =
# error, bukan kain bertabrakan diam-diam.
SIGNIFICANT_SHARE = 0.15
CLOTH_DARK_L, CLOTH_LIGHT_L = 0.11, 0.82
NEUTRAL_COMPANIONS = ((58, 46, 34), (240, 232, 210))


def coa_palette(shield):
    w, h = shield.size
    interior = shield.crop((int(w * 0.2), int(h * 0.15),
                            int(w * 0.8), int(h * 0.85)))
    counts = Counter()
    for r, g, b, a in interior.getdata():
        if a > 128:
            counts[(r // 32 * 32 + 16, g // 32 * 32 + 16,
                    b // 32 * 32 + 16)] += 1
    total = sum(counts.values())
    if not total:
        raise ValueError("CoA token has no opaque interior pixels")
    palette = [(colour, n / total)
               for colour, n in counts.most_common()]
    significant = [c for c, share in palette
                   if share >= SIGNIFICANT_SHARE]
    return palette[0][0], significant


def _hls(colour):
    return colorsys.rgb_to_hls(*(c / 255 for c in colour))


def collides(cloth, colour):
    if math.dist(cloth, colour) < 55:
        return True
    h1, l1, s1 = _hls(cloth)
    h2, l2, s2 = _hls(colour)
    hue_diff = min(abs(h1 - h2), 1 - abs(h1 - h2)) * 360
    if s1 >= 0.25 and s2 >= 0.25:
        return hue_diff <= 30 and abs(l1 - l2) < 0.12
    if s1 < 0.25 and s2 < 0.25:
        return abs(l1 - l2) < 0.25
    return False


def _with_lightness(colour, lightness):
    h, _, s = _hls(colour)
    return tuple(round(c * 255)
                 for c in colorsys.hls_to_rgb(h, lightness, s))


def cloth_colour(party, shield):
    """(kain, info) — kain lolos cek tabrakan lawan CoA."""
    dominant, significant = coa_palette(shield)
    base = PARTIES[party]
    candidates = [(base, "party colour unchanged"),
                  (_with_lightness(base, CLOTH_DARK_L),
                   "dominant colour darkened"),
                  (_with_lightness(base, CLOTH_LIGHT_L),
                   "dominant colour lightened")]
    candidates += [(c, "neutral companion")
                   for c in NEUTRAL_COMPANIONS]
    for cloth, how in candidates:
        if not any(collides(cloth, c) for c in significant):
            return cloth, {"coa_dominant": list(dominant),
                           "coa_significant": [list(c)
                                               for c in significant],
                           "cloth": list(cloth),
                           "cloth_modified": cloth != base,
                           "cloth_how": how}
    raise ValueError(f"{party}: no cloth colour passes the "
                     f"CoA collision check vs {significant}")


def render(party):
    return render_info(party)[0]


def render_info(party):
    src = shield_file(party)
    if not src.is_file():
        raise FileNotFoundError(f"{party}: missing shield {src}")
    shield = Image.open(src).convert("RGBA")
    cloth, info = cloth_colour(party, shield)
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)
    draw_banner(d, POLE_X, BASE_Y, cloth,
                BANNER_W, BANNER_H, charge="coa")
    # CoA centered di kain + margin >=8px dari border bendera
    # [LOCKED Skipper 2026-12-27 19:23, coa_placement.py].
    sx, sy = BANNER_W / 38.0, BANNER_H / 104.0
    top = BASE_Y - BANNER_H
    cloth_bbox = (round(POLE_X + 3 * sx), round(top + 6 * sy),
                  round(POLE_X + 3 * sx + BANNER_W),
                  round(top + BANNER_H - 8 * sy))
    info["coa_bbox"] = list(place_coa(canvas, cloth_bbox, shield))
    info["cloth_bbox"] = list(cloth_bbox)
    return canvas, info


def out_name(party):
    if party not in ASAL_BAGHDAD:
        return f"20261229-umum-banner-label-banner-{party}-coa-alpha.png"
    return f"20261226-baghdad-banner-label-banner-{party}-coa-alpha.png"


def write_alpha(alpha_dir):
    alpha_dir = Path(alpha_dir)
    alpha_dir.mkdir(parents=True, exist_ok=True)
    entries = []
    for party in PARTIES:
        game = "eu4" if party in EU4 else "ck3"
        dest = alpha_dir / out_name(party)
        image, info = render_info(party)
        image.save(dest, "PNG")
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
                       "+ leader shield CoA; kain polos satu "
                       "warna rata tanpa efek tekukan/lipatan/"
                       "shading, CoA langsung di atasnya; "
                       "warna kain dimodifikasi agar tidak "
                       "bertabrakan dengan CoA (dominan "
                       "diubah); kredit "
                       "web fan + mentioning Paradox wajib"),
            "source": (f"shield token {shield_file(party).name} "
                       f"via {SRC_PAGE[game]}; rendered by "
                       "creator/scripts/banner_coa.py "
                       "--alpha-dir result"),
            "party": party, "game": game, **info,
        })
        print("alpha", party, game, file=sys.stderr)
    return entries


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    raise SystemExit(
        "SUPERSEDED 2026-12-27: banner varian lama baked "
        "dihapus; aktif dua layer banner_layers.py")
    ap = argparse.ArgumentParser()
    ap.add_argument("--alpha-dir", required=True)
    args = ap.parse_args()
    print(json.dumps(write_alpha(args.alpha_dir), indent=1))
