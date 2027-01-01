#!/usr/bin/env python3
"""Mask wilayah (soft alpha) pihak yang disebut VO, irisan 1258 & 1264.

Perintah Skipper 2026-12-26 22:04 WIB: mask wilayah masuk repo.
Status hasil: status_kunci TEST — keputusan terkunci [LOCKED
Skipper 2026-12-28 07:03 vonis 5], aset belum dikunci; masuk
repo bukan vonis kunci aset; mask hanya untuk polity yang disebut VO beat itu
(environment-rules §1D/§3).

Sumber poligon: Cliopatria (Seshat Global History Databank),
CC BY 4.0, atribusi wajib. File dataset TIDAK ada di repo; path
diberikan lewat argumen atau env CLIOPATRIA_GEOJSON. Irisan tahun:
Type == POLITY, FromYear <= tahun <= ToYear, entri nominal "(...)"
dibuang (koreksi render world 1258, render_peta_dunia_1258.py).

Pemetaan id kanonik (tier_render.NEGARA_ALIAS, 18 pihak Baghdad)
ke Name Cliopatria ada di PETA_NAMA di bawah. Pihak tanpa poligon
pada irisan itu TIDAK dibuatkan mask dan dicatat BELUM ADA di
metadata. Skrip ini hanya memakai poligon Cliopatria; pihak yang
belum ada diberi area PERKIRAAN oleh wilayah_perkiraan.py lewat
buat_mask_panel.py (keputusan user 2026-12-31, mengganti "jangan
karang poligon"):
- byzantium: "Byzantine Empire" tidak ada 1227-1278 di Cliopatria;
  "Nicaean Empire" adalah polity terpisah dan render world 1258
  melarang label Byzantine tampil 1258, jadi tidak diganti nama.
- georgia: "Kingdom of Georgia" terakhir 1236-1240.
- nizari: tidak ada nama Nizari/Ismaili/Assassin di dataset.
- novgorod: "Novgorod Republic" kosong 1241-1284.
- abbasid/dali/goryeo/rum: poligon ada di irisan 1258, tidak ada
  lagi di irisan 1264 (snapshot dataset 1250-1259 / 1260-1271).
- delhi = "Mamluk Dynasty" (dinasti Mamluk Delhi; duplikat nominal
  "(Delhi Sultanate)" tersaring) — bukti render_peta_dunia_1258.py.

Koreksi tertulis yang diterapkan (selain itu poligon apa adanya):
- mamluk 1258: bagian Suriah dipotong (lat>31,6 & lon>33,5;
  wilayah itu Ayyubid s.d. 1260, dibiarkan netral) mengikuti
  render_peta_dunia_1258.py (persegi px dari proj1(33.5, 31.6))
  dan buat-sheet map rapat 2026-12-26. mamluk 1264 tidak dipotong.
- dali 1258: poligon snapshot 1056-1259 dibuat apa adanya, tetapi
  Dali jatuh 1253-54; render world 1258 me-wash wilayahnya warna
  Mongol TANPA label Dali — mask ini bukan klaim Dali berkuasa
  pada 1258, hanya untuk beat sebelum kejatuhannya.
- latin 1264: poligon Cliopatria 1250-1271 bertahan melewati
  kejatuhan Latin Empire 1261 (catatan metadata mask paket A v1:
  padamkan manual, urusan plan) — bukan klaim batas/kuasa 1264.

Metode soft alpha setara mask v1 (buat-mask-paket-a.py): isian
poligon pada kanvas 2x (7680x4320) proyeksi Robinson yang sama
dengan base world (konstanta RX/RY + proj() render_peta_dunia_
1204_v4.py, disalin di bawah), ∩ outline globe, turun ke 1x
3840x2160 (BOX), wash() watercolour renderer (EVENT_DENS 0,92,
seed crc32 id kanonik seperti paket A), lalu mask = alpha/0,05
dijepit 0..1, mode L. Beda dari v1: tanpa ∩ darat Natural Earth
(file NE tidak ada di repo dan bukan masukan skrip ini); poligon
Cliopatria apa adanya. Snapshot dataset bukan batas persis tahun
irisan; rentang FromYear-ToYear dicatat per mask.

Keluaran (result/mask/):
  20261226-baghdad-environment-mask-<id>-<tahun>.png  (per mask)
  20261226-baghdad-environment-mask-poligon-sumber.geojson
  20261226-baghdad-environment-mask-metadata.json

Jalankan:
  CLIOPATRIA_GEOJSON=/path/cliopatria.geojson \
    python3 buat_mask_wilayah.py [--sheet /path/sheet-bukti.png]
Butuh numpy + PIL saja.

Reproduce byte-identik (selidik 2026-12-28, vonis Skipper 19:52
"Selidik dan perbaiki dong"): mask repo dibuat numpy 1.26.4 +
Pillow 10.2.0 (python sistem mesin ini) dan dengan versi itu
24/24 PNG identik oid LFS repo. Dengan numpy 2.5.5 + Pillow
13.0.0 (venv tools) 6 mask beda (latin/mongol/teutonic
1258/1264): koordinat px_parts, outline globe, dan stream RNG
identik, tetapi rasterisasi ImageDraw.polygon Pillow beda 1 px
di kanvas 2x untuk ketiga polity itu. Jadi versi dipin di
VERSI_REPRODUCE dan skrip menolak jalan (exit 2) bila versi
berbeda, kecuali --izinkan-versi-beda dinyatakan eksplisit;
versi yang dipakai selalu dicatat di metadata. Jangan bangun
mask dengan venv panel (OpenCV) — mask tidak butuh cv2.
"""
import argparse
import hashlib
import json
import math
import os
import sys
import unicodedata
import zlib

import numpy as np
import PIL
from PIL import Image, ImageChops, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wilayah_perkiraan  # noqa: E402

# Pin reproduce byte-identik mask repo (lihat docstring).
VERSI_REPRODUCE = {"numpy": "1.26.4", "Pillow": "10.2.0"}

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.normpath(os.path.join(HERE, "..", "..", "result", "mask"))
PREFIX = "20261226-baghdad-environment-mask"
TAHUN = (1258, 1264)
LICENCE = ("Derived from Cliopatria (Seshat Global History Databank), "
           "CC BY 4.0; attribution required: \"Map data: Cliopatria "
           "(Seshat Global History Databank), CC BY 4.0 — borders "
           "approximate\"")

# id kanonik tier_render.NEGARA_ALIAS -> Name Cliopatria (None = tidak
# ada poligonnya pada kedua irisan; lihat docstring). Tuple = nama
# berganti zaman, dicoba berurutan (episode 3 Konstantinopel
# 2027-01-01: byzantium/georgia poligonnya ada di 1198-1215 walau
# tidak di 1258; castile "Kingdom" sebelum "Crown"; england komposit
# Angevin "(Kingdom of England)" mencakup tanah John di Prancis,
# nama polos baru 1210+).
PETA_NAMA = {
    "hre": "Holy Roman Empire",
    "morocco": "Marinid Sultanate",
    "sicily": "Kingdom of Sicily",
    "venice": "Republic of Venice",
    "genoa": "Republic of Genoa",
    "abbasid": "Abbasid Caliphate",
    "byzantium": "Byzantine Empire",
    "castile": ("Kingdom of Castile", "Crown of Castile"),
    "dai-viet": "Đại Việt",
    "dali": "Kingdom of Dali",
    "delhi": "Mamluk Dynasty",
    "england": ("(Kingdom of England)", "Kingdom of England"),
    "georgia": "Kingdom of Georgia",
    "goryeo": "Goryeo",
    "iceland": "Icelandic Commonwealth",
    "latin": "Latin Empire",
    "mamluk": "Mamluk Sultanate",
    "mongol": "Mongol Empire",
    "nizari": None,
    "novgorod": None,
    "rum": "Sultanate of Rum",
    "song": "Southern Song",
    "teutonic": "Teutonic Order",
    "antioch": "Principality of Antioch",
    "cilicia": "Armenian Kingdom of Cilicia",
    "lithuania": "Grand Duchy of Lithuania",
    "nicaea": "Nicaean Empire",
    "norway": "Old Kingdom of Norway",
}
for _ep, _isi in wilayah_perkiraan.tambahan("peta_nama"):
    for _c, _n in _isi.items():
        if PETA_NAMA.setdefault(_c, _n) != _n:
            raise ValueError("data wilayah %s: peta_nama %r bertentangan "
                             "dengan %r" % (_ep, _c, PETA_NAMA[_c]))
BELUM_ADA_ALASAN = {
    # byzantium/georgia: alasan irisan Baghdad 1258/1264 saja;
    # poligonnya ada di zaman episode 3 (1198-1215), PETA_NAMA kini
    # memuat namanya dan tahun tanpa poligon tetap galat/belum-ada.
    "byzantium": "\"Byzantine Empire\" absent 1227-1278 in Cliopatria; "
                 "\"Nicaean Empire\" is a separate polity and the 1258 "
                 "world render forbids a Byzantine label in 1258, so it "
                 "is not renamed",
    "georgia": "\"Kingdom of Georgia\" last polygon 1236-1240",
    "nizari": "no Nizari/Ismaili/Assassin polity name in Cliopatria",
    "novgorod": "\"Novgorod Republic\" gap 1241-1284 in Cliopatria",
}
KOREKSI = {
    ("mamluk", 1258): "Syria cut (lat>31.6 & lon>33.5 removed; that "
                      "territory was Ayyubid until 1260, left neutral) "
                      "per render_peta_dunia_1258.py; GeoJSON keeps the "
                      "source polygon, the cut is applied to the mask",
    ("dali", 1258): "polygon snapshot 1056-1259 as-is, but Dali fell "
                    "1253-54; the 1258 world render washes this area in "
                    "Mongol colour with no Dali label — not a claim Dali "
                    "ruled in 1258",
    ("latin", 1264): "Cliopatria polygon 1250-1271 outlives the Latin "
                     "Empire's fall in 1261 (v1 mask paket A metadata: "
                     "extinguish manually, plan's job) — not a 1264 "
                     "ruling/border claim",
    ("delhi", 1258): "Cliopatria name \"Mamluk Dynasty\" = Delhi Mamluk "
                     "dynasty; nominal duplicate \"(Delhi Sultanate)\" "
                     "filtered out (render_peta_dunia_1258.py)",
    ("delhi", 1264): "Cliopatria name \"Mamluk Dynasty\" = Delhi Mamluk "
                     "dynasty; nominal duplicate \"(Delhi Sultanate)\" "
                     "filtered out (render_peta_dunia_1258.py)",
}

# --- Robinson + wash: disalin dari render_peta_dunia_1204_v4.py ---
W, H = 3840, 2160
SS = 2
K = W / 2560.0
CW, CH = W * SS, H * SS
RX = np.array([1.0000, 0.9986, 0.9954, 0.9900, 0.9822, 0.9730, 0.9600,
               0.9427, 0.9216, 0.8962, 0.8679, 0.8350, 0.7986, 0.7597,
               0.7186, 0.6732, 0.6213, 0.5722, 0.5322])
RY = np.array([0.0000, 0.0620, 0.1240, 0.1860, 0.2480, 0.3100, 0.3720,
               0.4340, 0.4958, 0.5571, 0.6176, 0.6769, 0.7346, 0.7903,
               0.8435, 0.8936, 0.9394, 0.9761, 1.0000])
MAP_W_FINAL = 2440.0 * K
SCALE = MAP_W_FINAL / (2 * 0.8487 * math.pi) * SS
EVENT_DENS = 0.92
WC_EDGE_SIGMA = 3.0 * K
WC_WOBBLE = ((18 * K, 0.30), (5 * K, 0.15), (1.5 * K, 0.08))
WC_WOBBLE_K = 0.55
WC_SOFT = 0.10
WC_BLOOM = ((60 * K, 0.16), (20 * K, 0.10), (6 * K, 0.06), (0.8 * K, 0.05))
WC_POOL_SIGMA, WC_POOL = 3.0 * K, 0.22
WC_FRINGE = 0.25


def proj(lons, lats):
    lons = np.asarray(lons, dtype=np.float64)
    lats = np.clip(np.asarray(lats, dtype=np.float64), -90, 90)
    a = np.abs(lats)
    i = np.minimum((a // 5).astype(int), 17)
    f = (a - i * 5) / 5.0
    rx = RX[i] * (1 - f) + RX[i + 1] * f
    ry = RY[i] * (1 - f) + RY[i + 1] * f
    x = 0.8487 * np.radians(lons) * rx
    y = 1.3523 * ry * np.sign(lats)
    return np.column_stack([CW / 2 + x * SCALE, CH / 2 - y * SCALE])


def proj1(lon, lat):
    p = proj([lon], [lat])[0]
    return float(p[0]), float(p[1])


def fix_ring(ring):
    pts = [(float(p[0]), float(p[1])) for p in ring]
    if len(pts) > 1 and pts[0] == pts[-1]:
        pts = pts[:-1]
    jumps = [i for i in range(len(pts)) if abs(pts[i][0] - pts[i - 1][0]) > 180]
    polar = len(jumps) % 2 == 1
    if polar:
        k = jumps[0]
        pts = pts[k:] + pts[:k]
    out = [pts[0]]
    off, prev = 0.0, pts[0][0]
    for lon, lat in pts[1:]:
        dl = lon - prev
        if dl > 180:
            off -= 360
        elif dl < -180:
            off += 360
        out.append((lon + off, lat))
        prev = lon
    if polar:
        pole = -90.0 if sum(p[1] for p in pts) < 0 else 90.0
        e_end = 180.0 if out[-1][0] > out[0][0] else -180.0
        out += [(e_end, out[-1][1]), (e_end, pole), (-e_end, pole),
                (-e_end, out[0][1])]
    return out


def ll_parts(geom):
    polys = []
    if geom["type"] == "Polygon":
        polys = [geom["coordinates"]]
    elif geom["type"] == "MultiPolygon":
        polys = geom["coordinates"]
    out = []
    for poly in polys:
        if not poly or len(poly[0]) < 3:
            continue
        ext = np.array(fix_ring(poly[0]), dtype=np.float64)
        holes = [np.array(fix_ring(h), dtype=np.float64)
                 for h in poly[1:] if len(h) >= 3]
        out.append((ext, holes))
    return out


def px_parts(llparts):
    out = []
    for ext, holes in llparts:
        shifts = [0.0]
        if ext[:, 0].max() > 180:
            shifts.append(-360.0)
        if ext[:, 0].min() < -180:
            shifts.append(360.0)
        for sh in shifts:
            out.append((proj(ext[:, 0] + sh, ext[:, 1]),
                        [proj(h[:, 0] + sh, h[:, 1]) for h in holes]))
    return out


def fill_part(mask, e, hs):
    if len(e) < 3:
        return
    hs = [h for h in hs if len(h) >= 3]
    if not hs:
        ImageDraw.Draw(mask).polygon(e.ravel().tolist(), fill=255)
        return
    mw, mh = mask.size
    x0 = max(0, int(math.floor(e[:, 0].min())))
    y0 = max(0, int(math.floor(e[:, 1].min())))
    x1 = min(mw, int(math.ceil(e[:, 0].max())) + 1)
    y1 = min(mh, int(math.ceil(e[:, 1].max())) + 1)
    if x1 <= x0 or y1 <= y0:
        return
    tmp = Image.new("L", (x1 - x0, y1 - y0), 0)
    td = ImageDraw.Draw(tmp)
    o2 = np.array([x0, y0], dtype=np.float64)
    td.polygon((e - o2).ravel().tolist(), fill=255)
    for h in hs:
        td.polygon((h - o2).ravel().tolist(), fill=0)
    mask.paste(ImageChops.lighter(mask.crop((x0, y0, x1, y1)), tmp),
               (x0, y0))


def fblur(a, s):
    p = int(3 * s) + 2
    ap = np.pad(a, p)
    ky = np.fft.fftfreq(ap.shape[0])[:, None]
    kx = np.fft.rfftfreq(ap.shape[1])[None, :]
    return np.fft.irfft2(
        np.fft.rfft2(ap) * np.exp(-2 * (np.pi * s) ** 2 *
                                  (ky ** 2 + kx ** 2)),
        s=ap.shape)[p:-p, p:-p]


def noise(shape, sigma, rng):
    n = fblur(rng.normal(0, 1, shape), sigma)
    return n / (n.std() + 1e-9)


def wash(m1, seed, density):
    """m1 cakupan 0..1 (H,W) -> alpha wash (renderer v4, apa adanya)."""
    A = np.zeros((H, W), np.float32)
    ys, xs = np.nonzero(m1 > 0.02)
    if len(xs) == 0:
        return A
    pad = int(48 * K)
    y0, y1 = max(0, ys.min() - pad), min(H, ys.max() + pad + 1)
    x0, x1 = max(0, xs.min() - pad), min(W, xs.max() + pad + 1)
    m = m1[y0:y1, x0:x1].astype(np.float64)
    sh = m.shape
    rng = np.random.default_rng(seed)
    soft = fblur(m, WC_EDGE_SIGMA)
    wob = sum(w * noise(sh, s, rng) for s, w in WC_WOBBLE)
    band = 4 * soft * (1 - soft)
    cov = np.clip((soft - 0.5 + WC_WOBBLE_K * wob * band) / WC_SOFT + 0.5,
                  0, 1)
    small = np.clip((0.5 - fblur(m, 6 * K)) / 0.25, 0, 1)
    cov = np.maximum(cov, m * small)
    cov = np.maximum(cov, WC_FRINGE * fblur(cov, 1.5 * K))
    dens = density * (1 + sum(w * noise(sh, s, rng) for s, w in WC_BLOOM))
    edge = np.clip((1 - fblur(cov, WC_POOL_SIGMA)) / 0.5, 0, 1) * cov
    A[y0:y1, x0:x1] = np.clip(cov * (dens + WC_POOL * edge), 0, 1)
    return A


def globe_mask():
    lats = np.linspace(-90, 90, 361)
    globe = np.vstack([proj(np.full_like(lats, -180.0), lats),
                       proj(np.full_like(lats, 180.0), lats[::-1])])
    m = Image.new("L", (CW, CH), 0)
    ImageDraw.Draw(m).polygon(globe.ravel().tolist(), fill=255)
    return m


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--cliopatria",
                    default=os.environ.get("CLIOPATRIA_GEOJSON"),
                    help="path cliopatria.geojson (atau env "
                         "CLIOPATRIA_GEOJSON)")
    ap.add_argument("--out-dir", default=OUT_DIR)
    ap.add_argument("--sheet", default=None,
                    help="tulis sheet bukti grid mask 1258 ke path ini "
                         "(di luar repo, untuk mata Skipper)")
    ap.add_argument("--izinkan-versi-beda", action="store_true",
                    help="jalan walau numpy/Pillow beda dari pin "
                         "reproduce; hasil TIDAK byte-identik mask "
                         "repo (6 mask latin/mongol/teutonic beda "
                         "rasterisasi poligon Pillow)")
    args = ap.parse_args()
    versi_dipakai = {"numpy": np.__version__, "Pillow": PIL.__version__}
    if versi_dipakai != VERSI_REPRODUCE and not args.izinkan_versi_beda:
        print(f"VERSI BEDA: numpy/Pillow {versi_dipakai} != pin "
              f"reproduce {VERSI_REPRODUCE}; mask tidak akan "
              f"byte-identik repo (rasterisasi poligon Pillow "
              f"beda). Pakai python dengan versi pin, atau "
              f"nyatakan --izinkan-versi-beda eksplisit.",
              file=sys.stderr)
        return 2
    if not args.cliopatria or not os.path.exists(args.cliopatria):
        print("BELUM ADA: cliopatria.geojson tidak ditemukan; beri "
              "--cliopatria / env CLIOPATRIA_GEOJSON", file=sys.stderr)
        return 2
    with open(args.cliopatria, encoding="utf-8") as f:
        features = json.load(f)["features"]
    os.makedirs(args.out_dir, exist_ok=True)
    globe = globe_mask()

    meta = {
        "status_kunci": "TEST",
        "status": "TEST, keputusan terkunci 2026-12-28 vonis 5, "
                  "aset belum dikunci awaiting his eye; entered "
                  "on his order 2026-12-26; mask only for "
                  "VO-named polities; not locked",
        "sumber": "Cliopatria cliopatria.geojson (dataset tidak di repo; "
                  "path via --cliopatria/CLIOPATRIA_GEOJSON)",
        "licence": LICENCE,
        "proyeksi": "Robinson base world (proj() render_peta_dunia_"
                    "1204_v4.py), mask 3840x2160 mode L",
        "metode_mask": "isian poligon snapshot (POLITY, nominal \"(...)\" "
                       "dibuang) ∩ outline globe pada kanvas 2x, turun "
                       "1x BOX, wash() renderer EVENT_DENS 0,92, mask = "
                       "alpha/0,05 seperti ekspor mask v4; tanpa ∩ darat "
                       "Natural Earth (bukan masukan skrip ini)",
        "catatan_snapshot": "snapshot dataset 1250-1259 untuk irisan "
                            "1258 dan 1260-1271 untuk irisan 1264; "
                            "poligon bukan batas persis tahun irisan, "
                            "rentang FromYear-ToYear per mask di bawah",
        "lingkungan_reproduce": {
            "pin": VERSI_REPRODUCE,
            "dipakai": versi_dipakai,
            "python": sys.version.split()[0],
            "byte_identik_repo": versi_dipakai == VERSI_REPRODUCE,
        },
        "pemetaan_id_ke_cliopatria": PETA_NAMA,
        "mask": {},
        "belum_ada": {},
    }
    geo_features = []
    sheet_masks = []
    for cid, name in PETA_NAMA.items():
        for year in TAHUN:
            key = f"{cid}-{year}"
            if name is None:
                meta["belum_ada"][key] = BELUM_ADA_ALASAN[cid]
                print(key, "BELUM ADA:", BELUM_ADA_ALASAN[cid])
                continue
            nama_coba = name if isinstance(name, tuple) else (name,)
            feats = [ft for nm in nama_coba for ft in features
                     if ft["properties"]["Name"] == nm
                     and ft["properties"].get("Type") == "POLITY"
                     and not nm.startswith("(")
                     and ft["properties"]["FromYear"] <= year
                     <= ft["properties"]["ToYear"]][:1]
            if not feats:
                alasan = (f"no \"{name}\" POLITY polygon covering {year} "
                          f"in Cliopatria slice")
                meta["belum_ada"][key] = alasan
                print(key, "BELUM ADA:", alasan)
                continue
            assert len(feats) == 1, (cid, year, len(feats))
            ft = feats[0]
            p = ft["properties"]
            fill = Image.new("L", (CW, CH), 0)
            for e, hs in px_parts(ll_parts(ft["geometry"])):
                fill_part(fill, e, hs)
            koreksi = KOREKSI.get((cid, year), "")
            if (cid, year) == ("mamluk", 1258):
                mx, my = proj1(33.5, 31.6)
                ImageDraw.Draw(fill).rectangle([mx, 0, CW, my], fill=0)
            fill = ImageChops.multiply(fill, globe)
            m1 = np.asarray(fill.resize((W, H), Image.BOX),
                            np.float32) / 255
            seed = 3000 + (zlib.crc32(cid.encode()) % 900) + (year % 100)
            alpha = wash(m1, seed, EVENT_DENS)
            mask = (np.clip(alpha / 0.05, 0, 1) * 255).astype(np.uint8)
            fname = f"{PREFIX}-{cid}-{year}.png"
            path = os.path.join(args.out_dir, fname)
            Image.fromarray(mask, "L").save(path, optimize=True)
            ys, xs = np.nonzero(mask > 0)
            assert len(xs) > 0, (cid, year, "mask kosong")
            wgt = mask.astype(np.float64)
            entry = {
                "id_kanonik": cid,
                "nama_cliopatria": name,
                "tahun_irisan": year,
                "from_year": p["FromYear"],
                "to_year": p["ToYear"],
                "area_km2_cliopatria": p.get("Area"),
                "file": f"mask/{fname}",
                "ukuran_px": [W, H],
                "mode": "L",
                "bbox_px_nonzero": [int(xs.min()), int(ys.min()),
                                    int(xs.max()), int(ys.max())],
                "px_nonzero": int((mask > 0).sum()),
                "px_penuh": int((mask == 255).sum()),
                "centroid_px": [round(float((wgt.sum(0) *
                                             np.arange(W)).sum()
                                            / wgt.sum()), 1),
                                round(float((wgt.sum(1) *
                                             np.arange(H)).sum()
                                            / wgt.sum()), 1)],
                "sha256": hashlib.sha256(open(path, "rb").read()).hexdigest(),
                "koreksi": koreksi,
                "licence": LICENCE,
            }
            meta["mask"][key] = entry
            geo_features.append({
                "type": "Feature",
                "properties": {
                    "id_kanonik": cid,
                    "nama_cliopatria": name,
                    "from_year": p["FromYear"],
                    "to_year": p["ToYear"],
                    "tahun_irisan": year,
                    "area_km2_cliopatria": p.get("Area"),
                    "koreksi": koreksi,
                    "mask_file": f"mask/{fname}",
                    "licence": LICENCE,
                },
                "geometry": ft["geometry"],
            })
            if year == 1258:
                sheet_masks.append((cid, mask))
            print(key, fname, "nonzero", entry["px_nonzero"],
                  "bbox", entry["bbox_px_nonzero"],
                  "centroid", entry["centroid_px"])

    geo = {"type": "FeatureCollection",
           "name": "mask wilayah Baghdad 1258/1264 — subset poligon "
                   "sumber Cliopatria (CC BY 4.0, atribusi wajib)",
           "features": geo_features}
    geo_path = os.path.join(args.out_dir,
                            f"{PREFIX}-poligon-sumber.geojson")
    with open(geo_path, "w", encoding="utf-8") as f:
        json.dump(geo, f, ensure_ascii=False)
    meta_path = os.path.join(args.out_dir, f"{PREFIX}-metadata.json")
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=1, ensure_ascii=False)
    print("mask dibuat:", len(meta["mask"]),
          "| BELUM ADA:", len(meta["belum_ada"]))
    print("geojson:", geo_path)
    print("metadata:", meta_path)

    if args.sheet:
        cols, cw, chh, lbl = 3, 640, 360, 28
        rows = (len(sheet_masks) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * cw, rows * (chh + lbl)),
                          (245, 240, 228))
        d = ImageDraw.Draw(sheet)
        try:
            font = ImageFont.truetype(
                "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
        except OSError:
            print("PERINGATAN: font DejaVuSans-Bold.ttf tidak ada; "
                  "label sheet memakai font bawaan PIL", file=sys.stderr)
            font = ImageFont.load_default()
        for i, (cid, mask) in enumerate(sheet_masks):
            # panel = crop bbox mask (+pad), skala dunia terlalu kecil
            ys, xs = np.nonzero(mask > 0)
            pad = 60
            box = (max(0, xs.min() - pad), max(0, ys.min() - pad),
                   min(W, xs.max() + pad), min(H, ys.max() + pad))
            crop = Image.fromarray(mask, "L").crop(box)
            crop.thumbnail((cw, chh), Image.LANCZOS)
            small = Image.new("L", (cw, chh), 0)
            small.paste(crop, ((cw - crop.width) // 2,
                               (chh - crop.height) // 2))
            panel = Image.new("RGB", (cw, chh), (255, 255, 255))
            red = Image.new("RGB", (cw, chh), (180, 40, 40))
            panel.paste(red, (0, 0), small)
            x, y = (i % cols) * cw, (i // cols) * (chh + lbl)
            sheet.paste(panel, (x, y + lbl))
            d.text((x + 8, y + 4), f"{cid} 1258", fill=(40, 30, 20),
                   font=font)
        sheet.save(args.sheet, optimize=True)
        print("sheet bukti:", args.sheet, sheet.size)
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
