#!/usr/bin/env python3
"""Tier render plan + 1,500 km proof still (Skipper 2026-12-26 17:59 WIB).

Decision applied: plain base, separate layers (wash / label / compass),
zoom rendered in tiers from DEM + vector instead of scaling one raster,
masks only for polities named in the VO. Canonical rule:
../environment-rules.md section 1D. Plan: ../support/tier-render-plan.md.

Modes:
  plan            print the tier table + input inventory (BELUM ADA = gap)
  proof1500       SUPERSEDED 2026-12-27 (§1L palet v4): its basis
                  raster (world base-dasar 3840) was deleted from
                  the repo on Skipper's order; the mode refuses
                  honestly instead of cropping a deleted/old map.
                  Historical measurement stays in §1D/tier plan.
  render          refuses (exit 2) while tier inputs are missing; never
                  fabricates DEM/vector data and never downloads tiles.

Tier spans below are [TEST pending Skipper] proposal numbers, not locks.
Only the layer separation, tiered-render direction, VO-only mask rule
and the 1,500 km proof requirement are [LOCKED Skipper 2026-12-26].
"""
import hashlib
import json
import math
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wilayah_perkiraan  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ENV_DIR = os.path.abspath(os.path.join(HERE, "..", ".."))
# Basis proof1500 lama dihapus 2026-12-27 (§1L); acuan world kini
# frame palet v4 result/base-map/20261227-...-palet-v4-world.png.
LOCKED_DASAR = None

# Layers composited over the plain base, in draw order. Nothing in this
# list may be baked into a base tier (environment-rules section 1D).
LAYERS = ["plain-base-tier", "wash-mask (VO-named polities only)",
          "border-line (from mask edge)", "label (territory/city/sea)",
          "banner/troop/shield (per section 1A)",
          "compass (world zoom only, section 1A; scale bar not used)",
          "border-plaque/subtitle/date-card furniture", "credit"]

# [TEST] proposal spans; war 350 km / micro 20 km stay locked generative
# bases (E11), they are not tiers of this renderer.
TIER_SPANS_KM = [12000, 6000, 3000, 1500, 750]
RENDER_W, RENDER_H = 3840, 2160
KM_PER_DEG_LAT = 111.32

# Inputs a real tier render needs. None of these is in this repository
# today; each missing one is reported BELUM ADA, never assumed.
TIER_INPUTS = {
    "cliopatria.geojson (Cliopatria borders, CC BY 4.0)":
        os.environ.get("CLIOPATRIA_GEOJSON", ""),
    "Natural Earth coastline/rivers vector (public domain)":
        os.environ.get("NATURAL_EARTH_DIR", ""),
    "Terrarium DEM tiles (per-tier tile zoom, section 2 E3)":
        os.environ.get("TERRARIUM_TILES_DIR", ""),
    "plain base tiers (parchment+DEM, no wash/label/compass baked)":
        os.environ.get("PLAIN_BASE_TIER_DIR", ""),
    "VO polity list per beat (mask gate input)":
        os.environ.get("VO_POLITY_LIST", ""),
}


def tile_zoom(span_km, lat_deg, frame_w=RENDER_W):
    """Terrarium z from the locked density rule (terrarium.py):
    tile px/deg >= 1.5x frame px/deg."""
    deg_w = span_km / (KM_PER_DEG_LAT * math.cos(math.radians(lat_deg)))
    need = 1.5 * frame_w / deg_w * 360.0 / 256.0
    return max(0, math.ceil(math.log2(need))), deg_w


def tier_table(lat_deg=33.31):
    rows = []
    for span in TIER_SPANS_KM:
        z, deg_w = tile_zoom(span, lat_deg)
        rows.append({"span_km": span, "deg_lon_wide_at_lat": round(deg_w, 2),
                     "render_px": [RENDER_W, RENDER_H],
                     "km_per_px": round(span / RENDER_W, 3),
                     "terrarium_tile_zoom_min": z})
    return rows


# Alias table for the mask gate: canonical polity -> VO evidence
# names for it. Base parties are the 18 locked Baghdad parties
# (shield PARTIES registry, shield_flag_coa.py). 2026-12-26 lane D2
# (Opus gate review, false-FAIL list): ayyubid + france added and
# byzantines/georgians plurals, because a VO naming them could never
# pass; [TEST pending Skipper] which parties outside the 18 are
# official — adding a row here is the recorded way in, never a
# planner assertion in negara_vo[]. Ambiguous bare words are NOT VO
# evidence: "song" (a song), "latin" (the language) and "china"
# (not Song by itself) were removed as evidence aliases; the
# canonical id itself still resolves via _ALIAS_TO_CANON below, so
# mask "song" is a known id whose VO evidence must read e.g.
# "Song dynasty". No territory data is invented here.
NEGARA_ALIAS = {
    "abbasid": ("abbasid", "abbasids", "abbasid caliphate",
                "sunni caliphate", "the caliphate"),
    "ayyubid": ("ayyubid", "ayyubids", "ayyubid dynasty"),
    "byzantium": ("byzantium", "byzantine", "byzantines",
                  "byzantine empire"),
    "castile": ("castile", "castille", "kingdom of castile"),
    "dai-viet": ("dai viet", "dai-viet", "daiviet"),
    "dali": ("dali", "kingdom of dali"),
    "delhi": ("delhi", "delhi sultanate"),
    "england": ("england", "english", "kingdom of england"),
    "france": ("france", "french", "kingdom of france",
               "french kingdom"),
    "genoa": ("genoa", "genoese", "republic of genoa"),
    "hre": ("germany", "holy roman empire"),
    "georgia": ("georgia", "georgian", "georgians",
                "kingdom of georgia"),
    "golden-horde": ("golden horde", "ulus of jochi"),
    "goryeo": ("goryeo", "samhan", "korea", "korean"),
    "iceland": ("iceland", "icelanders"),
    "ilkhanate": ("ilkhanate", "il-khanate", "ilkhan", "ilkhans"),
    "latin": ("latin empire", "latin emperor", "latins"),
    "lithuania": ("lithuania", "lithuanian", "lithuanians"),
    "mamluk": ("mamluk", "mamluks", "mamluk sultanate"),
    "mongol": ("mongol", "mongols", "mongol empire"),
    "morocco": ("morocco",),
    "nizari": ("nizari", "nizari imamate", "nizari ismaili"),
    "norway": ("norway", "norwegian", "norwegians",
               "kingdom of norway"),
    "novgorod": ("novgorod",),
    "rum": ("sultanate of rum", "seljuk rum", "rum sultanate",
            "seljuks of rum"),
    "sicily": ("sicily", "kingdom of sicily"),
    "song": ("song dynasty", "southern song", "song empire", "song china",
             "the song", "song city"),
    "teutonic": ("teutonic", "teutonic order"),
    "venice": ("venice", "venetian", "venetians",
               "republic of venice"),
    # pihak naskah v3 (keputusan pengguna 2026-12-31: wash juga untuk
    # wilayah yang batasnya perkiraan; wilayah_perkiraan.py)
    "antioch": ("antioch", "principality of antioch"),
    "armenia": ("armenia", "armenians"),
    "bengal": ("bengal",),
    "chagatai": ("chagatai", "chagatai khanate"),
    "cilicia": ("cilicia", "cilician armenia",
                "armenian kingdom of cilicia"),
    "galicia": ("galicia", "galicia-volhynia"),
    "kamarupa": ("kamarupa",),
    "nicaea": ("nicaea", "nicaean empire"),
    "poland": ("poland",),
    "samogitia": ("samogitia", "samogitians", "samogitian"),
    "yuan": ("yuan",),
}
# Episode lain menambah alias/penguasa lewat data wilayah (hanya menambah).
for _ep, _isi in wilayah_perkiraan.tambahan("alias"):
    for _c, _n in _isi.items():
        NEGARA_ALIAS[_c] = tuple(dict.fromkeys(
            NEGARA_ALIAS.get(_c, ()) + tuple(x.lower() for x in _n)))
_ALIAS_TO_CANON = {a: canon for canon, names in NEGARA_ALIAS.items()
                   for a in names}
_ALIAS_TO_CANON.update({canon: canon for canon in NEGARA_ALIAS})


# Nama penguasa = menyebut pihaknya (keputusan pengguna 2026-12-31).
# (nama di kalimat, pihak, tahun awal, tahun akhir). Hanya pihak
# penguasa itu sendiri dan hanya pada tahun ia memegangnya; kota dan
# "his army" tidak dihitung.
PENGUASA = (
    ("genghis khan", "mongol", 1206, 1227),
    ("great khan", "mongol", 1206, 1294),
    ("möngke", "mongol", 1251, 1259),
    ("kublai", "mongol", 1251, 1294),
    ("ariq böke", "mongol", 1259, 1264),
    ("hulagu", "mongol", 1251, 1265),
    ("hulagu", "ilkhanate", 1260, 1265),
    ("berke", "golden-horde", 1257, 1266),
    ("alghu", "chagatai", 1260, 1266),
    ("rukn al-din", "nizari", 1255, 1256),
    ("al-musta'sim", "abbasid", 1242, 1258),
    ("the caliph", "abbasid", 1242, 1258),
    ("qutuz", "mamluk", 1259, 1260),
    ("baybars", "mamluk", 1260, 1277),
    ("an-nasir", "ayyubid", 1236, 1260),
    ("henry iii", "england", 1216, 1272),
    ("alfonso", "castile", 1252, 1284),
    ("manfred", "sicily", 1250, 1266),
    ("alexander nevsky", "novgorod", 1252, 1263),
    ("daniel", "galicia", 1238, 1264),
    ("david", "georgia", 1245, 1293),
    ("mindaugas", "lithuania", 1236, 1263),
    ("michael", "nicaea", 1259, 1282),
    ("baldwin", "latin", 1228, 1261),
    ("balban", "delhi", 1249, 1287),
    ("hetum", "cilicia", 1226, 1270),
    ("bohemond", "antioch", 1252, 1275),
    ("yuzbak", "bengal", 1251, 1257),
)
PENGUASA += tuple(tuple(x) for _ep, _isi in wilayah_perkiraan.tambahan(
    "penguasa") for x in _isi)


def _ada(frasa, teks):
    return re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(frasa), teks) is not None


def pemicu_pihak(pihak, teks, tahun=None):
    """Kata di `teks` yang menyebut `pihak` (alias, atau penguasanya
    pada `tahun`); None bila tidak disebut. Tanpa tahun, nama penguasa
    tidak berlaku."""
    t = " ".join(str(teks or "").replace("\u2019", "'").split()).lower()
    if pihak == "yuan" and isinstance(tahun, int) and tahun < 1271:
        return None  # "the lands later called Yuan": belum ada pihaknya
    # "Armenia" milik seorang raja = Armenia Kilikia (Hetum I); tanpa raja =
    # Armenia Raya yang dihitung juru tulis Mongol. Dua wilayah berbeda.
    raja = re.search(r"\bkings? of armenia\b|armenia, whose kings", t)
    if pihak == "armenia" and raja:
        return None
    if pihak == "cilicia" and raja:
        return raja.group(0)
    for a in NEGARA_ALIAS.get(pihak, ()):
        if _ada(a, t):
            return a
    if isinstance(tahun, int):
        for nama, p, a0, a1 in PENGUASA:
            if p == pihak and a0 <= tahun <= a1 and _ada(nama, t):
                return nama
    return None


_GANTI = r"\b(they|them|their|his (?:army|men|troops))\b"


def pemicu_rujukan(pihak, teks, sebelum="", tahun=None):
    """Kata ganti di `teks` yang menunjuk `pihak` (user 2026-12-31): pihaknya
    jelas dari kalimat tepat sebelumnya, hanya satu yang mungkin. None bila tidak."""
    kal = [k for k in re.split(r"(?<=[.!?])\s+", str(teks or "").strip()) if k]
    awal = [k for k in re.split(r"(?<=[.!?])\s+", str(sebelum or "").strip()) if k]
    for i, k in enumerate(kal):
        m = re.search(_GANTI, k.lower())
        if not m:
            continue
        lalu = kal[i - 1] if i else (awal[-1] if awal else "")
        ada = pihak_disebut(lalu, tahun)
        keluarga = {"mongol" if p == "ilkhanate" else p for p in ada}
        if pihak in ada and len(keluarga) == 1:
            return m.group(1)
    return None


def pihak_disebut(teks, tahun=None):
    """Id pihak yang disebut kalimat (nama pihak atau nama penguasanya)."""
    return [c for c in NEGARA_ALIAS if pemicu_pihak(c, teks, tahun)]


def canonical_negara(name):
    """Canonical polity id for a VO/mask name, or None if unknown."""
    if not isinstance(name, str):
        return None
    return _ALIAS_TO_CANON.get(" ".join(name.strip().lower().split()))


def check_mask_gate(vo_polities, mask_polities):
    """[LOCKED 2026-12-26] mask/wash/label only for VO-named polities.
    Alias-aware: 'Mamluks' in the VO covers mask 'mamluk'. Returns
    the offending mask names (unknown polity counts as offending:
    unverifiable wash never passes); empty list = pass."""
    vo = {c for c in (canonical_negara(p) for p in vo_polities) if c}
    return [p for p in mask_polities if canonical_negara(p) not in vo]


def input_inventory():
    inv = {}
    for name, path in TIER_INPUTS.items():
        inv[name] = path if path and os.path.exists(path) else "BELUM ADA"
    return inv


def cmd_plan():
    print("layers (draw order, none baked into base):")
    for i, layer in enumerate(LAYERS):
        print(f"  {i}. {layer}")
    print("tiers [TEST spans, Baghdad lat 33.31]:")
    for row in tier_table():
        print(" ", json.dumps(row))
    print("tier render inputs:")
    for name, state in input_inventory().items():
        print(f"  {state:10s} {name}")
    print("mask gate: wash/mask/label only for polities named in the VO "
          "of that beat (check_mask_gate)")


# --- 1,500 km proof still from the locked composite base -------------
# Robinson constants copied from render_peta_dunia_1204_v4.py (the locked
# base renderer): W=3840 final, MAP_W_FINAL=2440*K, K=W/2560, canvas 2x
# downscaled to final, so final SCALE = MAP_W_FINAL/(2*0.8487*pi).
RX = [1.0000, 0.9986, 0.9954, 0.9900, 0.9822, 0.9730, 0.9600, 0.9427,
      0.9216, 0.8962, 0.8679, 0.8350, 0.7986, 0.7597, 0.7186, 0.6732,
      0.6213, 0.5722, 0.5322]
RY = [0.0000, 0.0620, 0.1240, 0.1860, 0.2480, 0.3100, 0.3720, 0.4340,
      0.4958, 0.5571, 0.6176, 0.6769, 0.7346, 0.7903, 0.8435, 0.8936,
      0.9394, 0.9761, 1.0000]
BAGHDAD = (44.37, 33.31)  # lon, lat (render_peta_dunia_1258.py EVENTS)


def robinson_px(lon, lat, w=3840, h=2160):
    scale = 2440.0 * (w / 2560.0) / (2 * 0.8487 * math.pi)
    a = abs(lat)
    i = min(int(a // 5), 17)
    f = (a - i * 5) / 5.0
    rx = RX[i] * (1 - f) + RX[i + 1] * f
    ry = RY[i] * (1 - f) + RY[i + 1] * f
    x = w / 2 + 0.8487 * math.radians(lon) * rx * scale
    y = h / 2 - 1.3523 * ry * (1 if lat >= 0 else -1) * scale
    # px per degree of longitude at this latitude, final raster
    px_deg = 0.8487 * math.radians(1) * rx * scale
    return x, y, px_deg


def laplacian_variance(gray):
    import numpy as np
    g = gray.astype(np.float64)
    lap = (-4 * g[1:-1, 1:-1] + g[:-2, 1:-1] + g[2:, 1:-1]
           + g[1:-1, :-2] + g[1:-1, 2:])
    return float(lap.var())


def cmd_proof1500(out_base):
    print("SUPERSEDED: proof1500 basis world base-dasar 3840 dihapus "
          "dari repo 2026-12-27 atas perintah Skipper; acuan world "
          "kini frame palet v4 (environment-rules \u00a71L). Angka ukur "
          "historis 156x87 native px / 12,3x upscale tetap di \u00a71D.")
    return 2
def cmd_render():
    missing = [n for n, s in input_inventory().items() if s == "BELUM ADA"]
    if missing:
        print("NOT MEASURED / BELUM ADA: tier render cannot run, inputs "
              "missing:")
        for name in missing:
            print("  BELUM ADA", name)
        print("Set the env paths in TIER_INPUTS once the data exists; "
              "this script never fabricates or downloads it.")
        return 2
    print("inputs present but tier renderer body is plan-only "
          "(tier-render-plan.md step 3); not implemented yet")
    return 2


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    mode = sys.argv[1] if len(sys.argv) > 1 else "plan"
    if mode == "plan":
        cmd_plan()
    elif mode == "proof1500" and len(sys.argv) == 3:
        sys.exit(cmd_proof1500(sys.argv[2]))
    elif mode == "render":
        sys.exit(cmd_render())
    else:
        print(__doc__)
        sys.exit(1)
