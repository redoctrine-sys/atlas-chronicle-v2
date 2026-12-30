"""Tes render_panel_dem + palet_v4_grade (Lane A paket 1).

Jalan: venv atlas-visual (PIL/numpy/scipy/cv2/shapely)
  ~/workspace/tools/atlas-visual-venv/bin/python test_render_panel_dem.py
Fixture tile sintetis: tanpa cache asli, tanpa jaringan. Tanpa cv2/
shapely tes integrasi di-SKIP terang-terangan (bukan PASS diam-diam),
tes murni tetap jalan.
"""
import hashlib, json, math, os, struct, subprocess, sys, tempfile, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.join(HERE, "..", "..", "creator", "scripts")
ENV = os.path.abspath(os.path.join(HERE, "..", ".."))
SKILL = os.path.abspath(os.path.join(ENV, "..", ".."))
sys.path.insert(0, SCRIPTS)
import render_panel_dem as R
from sea_region import PALET_V4

# --- murni: rumus zoom densitas (rencana: 24->z8, 12->z9, 6->z10 @2560)
assert R.zoom_tile(24, 2560) == 8
assert R.zoom_tile(12, 2560) == 9
assert R.zoom_tile(6, 2560) == 10
# bbox pusat+span+aspek: span lon persis, aspek merc persis
bb = R.bbox_dari_pusat_span([44.36, 33.31], 12, (16, 9))
assert abs((bb[2] - bb[0]) - 12) < 1e-9
assert abs(R.aspek_bbox(bb) - 16 / 9) < 1e-9
assert abs((bb[0] + bb[2]) / 2 - 44.36) < 1e-9
# xy pin: pusat bbox -> pusat panel
x, y = R.xy_dari_lonlat(44.36, 33.31, bb, (2560, 1440))
assert abs(x - 1280) < 1 and abs(y - 720) < 2, (x, y)
# world Mercator: lon1=180 tidak menghasilkan x=16 invalid di z4;
# rentang persis x0-15,y2-11 = 160 tile; lat kutub ter-clamp
bbw = [-180.0, -58.0, 180.0, 78.37908294932043]
assert R.zoom_tile(360, 2560) == 4
assert R.rentang_tile(bbw, 4) == (0, 15, 2, 11), R.rentang_tile(bbw, 4)
assert len(R.daftar_tile(bbw, 4)) == 160
assert R.rentang_tile([-180, -85, 180, 85], 2) == (0, 3, 0, 3)
assert abs(R.aspek_bbox(bbw) - 16 / 9) < 1e-9

# --- konstanta grade == sea_region == asal-aset sheet terkunci
import palet_v4_grade as G
asal = json.load(open(os.path.join(
    ENV, "result/base-map/"
    "20261227-baghdad-environment-base-map-palet-v4-asal-aset.json"), encoding="utf-8"))
resep = asal["resep"]
assert [list(map(float, c)) for c in PALET_V4["ramp_rgb"]] == resep["ramp_rgb"]
assert list(map(float, PALET_V4["sea"])) == resep["sea"]
assert list(map(float, PALET_V4["inti_sungai"])) == resep["inti_sungai"]
assert list(map(float, PALET_V4["tepi_sungai"])) == resep["tepi_sungai"]
assert list(map(float, PALET_V4["tinta_pantai"])) == resep["tinta_pantai"]
assert G.LS == list(resep["ramp_lum"])
assert G.LC.tolist() == resep["ramp_rgb"]
assert G.SEA.tolist() == resep["sea"] and G.RIVER.tolist() == resep["inti_sungai"]

# --- pin lon/lat cocok cek_georeferensi_beat (grammar 05, baca saja)
sys.path.insert(0, os.path.join(
    SKILL, "05-video-creator/motion/creator/scripts"))
from grammar_temporal_30s import cek_georeferensi_beat, xy_dari_lonlat as xy_g
xy = R.xy_dari_lonlat(44.36, 33.31, bb, (1920, 1080))
assert math.hypot(xy[0] - xy_g(44.36, 33.31, bb, (1920, 1080))[0],
                  xy[1] - xy_g(44.36, 33.31, bb, (1920, 1080))[1]) < 1e-6
beat = {"panel": [{"bbox": bb}],
        "pin": [{"teks": "Baghdad", "lonlat": [44.36, 33.31],
                 "xy_panel": [list(xy)]}]}
assert cek_georeferensi_beat(beat) == [], cek_georeferensi_beat(beat)

# --- gate 04: polos ber-manifest lolos, tanpa manifest tetap FAIL
sys.path.insert(0, os.path.join(
    SKILL, "04-shot-plan/story-and-shots/review-qc/scripts"))
import shotplan_check as SC
beat04 = {"peran": "peta", "negara_vo": [], "mask": [],
          "zoom": {"jenis": "kontinu"}, "jenis_base": "polos",
          "resep_base": "palet-v4", "vo": ""}
sha = "a" * 64
assets = {"panel-uji": {"kind": "base-map-panel-dem",
                        "jenis_base": "polos", "sha256": sha}}
fails, warns, held = [], [], []
SC.check_mask_dan_base("B1", beat04, assets, "render",
                       fails, warns, held, refs=["panel-uji"])
assert not [f for f in fails if "polos" in f or "komposit" in f
            or "composite" in f], fails
fails2, warns2, held2 = [], [], []
SC.check_mask_dan_base("B1", beat04, {}, "render",
                       fails2, warns2, held2, refs=[])
assert any("polos" in f for f in fails2), fails2

# --- integrasi fixture sintetis (butuh cv2/shapely engine/kit)
try:
    import cv2, shapely  # noqa: F401
    from PIL import Image
    import numpy as np
except ImportError as e:
    print(f"SKIP integrasi panel sintetis: dependensi venv kurang ({e})")
    print("PASS tes murni render_panel_dem (integrasi SKIP)")
    sys.exit(0)


def tulis_tile(tiles_dir, z, x, y, elev_fn):
    """Tile Terrarium sintetis 256x256; elev_fn(lon,lat)->meter."""
    n = 2 ** z
    lons = (x + np.arange(256) / 256) / n * 360 - 180
    merc_y = math.pi * (1 - 2 * (y + np.arange(256) / 256) / n)
    lats = np.degrees(np.arctan(np.sinh(merc_y)))
    lon_g, lat_g = np.meshgrid(lons, lats)
    elev = elev_fn(lon_g, lat_g).astype(np.float64)
    v = np.clip(elev + 32768, 0, 65535.99)
    rgb = np.stack([np.floor(v / 256), np.floor(v % 256),
                    np.floor((v % 1) * 256)], -1).astype(np.uint8)
    p = os.path.join(tiles_dir, str(z), str(x), f"{y}.png")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    Image.fromarray(rgb).save(p)


def zip_sungai_sintetis(path):
    """Shapefile NE mini: satu garis Tigris scalerank 1."""
    pts = [(43.0, 35.0), (44.36, 33.31), (47.0, 31.0)]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    body = struct.pack("<i", 3) + struct.pack(
        "<4d", min(xs), min(ys), max(xs), max(ys))
    body += struct.pack("<2i", 1, len(pts)) + struct.pack("<i", 0)
    body += b"".join(struct.pack("<2d", *p) for p in pts)
    shp = bytearray(100)
    struct.pack_into(">i", shp, 0, 9994)
    struct.pack_into(">i", shp, 24, (100 + 8 + len(body)) // 2)
    struct.pack_into("<i", shp, 28, 1000)
    struct.pack_into("<i", shp, 32, 3)
    struct.pack_into("<4d", shp, 36, min(xs), min(ys), max(xs), max(ys))
    shp += struct.pack(">2i", 1, len(body) // 2) + body
    fields = [("name", 20), ("scalerank", 10)]
    hlen = 32 + 32 * len(fields) + 1
    rlen = 1 + sum(ln for _n, ln in fields)
    dbf = bytearray(hlen)
    dbf[0] = 0x03
    struct.pack_into("<I", dbf, 4, 1)
    struct.pack_into("<H", dbf, 8, hlen)
    struct.pack_into("<H", dbf, 10, rlen)
    for i, (name, ln) in enumerate(fields):
        off = 32 + 32 * i
        dbf[off:off + len(name)] = name.encode()
        dbf[off + 11] = ord("C")
        dbf[off + 16] = ln
    dbf[hlen - 1] = 0x0D
    rec = b" " + b"Tigris".ljust(20) + b"1".ljust(10)
    with zipfile.ZipFile(path, "w") as zf:
        zf.writestr("ne_10m_rivers_lake_centerlines.shp", bytes(shp))
        zf.writestr("ne_10m_rivers_lake_centerlines.dbf",
                    bytes(dbf) + rec + b"\x1a")


def jalankan_cli(args):
    return subprocess.run(
        [sys.executable, "-X", "utf8", os.path.join(SCRIPTS, "render_panel_dem.py")]
        + args, capture_output=True, text=True, encoding="utf-8")


with tempfile.TemporaryDirectory() as td:
    tiles_dir = os.path.join(td, "terrarium")
    rivers = os.path.join(td, "rivers.zip")
    zip_sungai_sintetis(rivers)
    # Panel sintetis: laut barat (elev -100), darat timur berelief.
    bbox = R.bbox_dari_pusat_span([44.36, 33.31], 12, (16, 9))
    z = R.zoom_tile(12, 512)
    for x, y in R.daftar_tile(bbox, z):
        tulis_tile(tiles_dir, z, x, y, lambda lo, la: np.where(
            lo < 42, -100.0, 300 + 400 * np.sin(lo) * np.cos(la * 2)))
    out = os.path.join(td, "panel-uji.png")
    args = ["--pusat", "44.36,33.31", "--span-deg", "12",
            "--nama", "sintetis-uji", "--out", out, "--lebar", "512",
            "--tiles-dir", tiles_dir, "--rivers-zip", rivers]
    r = jalankan_cli(args)
    assert r.returncode == 0, r.stderr + r.stdout
    meta = json.load(open(os.path.join(td, "panel-uji.meta.json"), encoding="utf-8"))
    assert meta["skema"] == "panel-dem/1" and meta["status"] == "UJI"
    assert meta["jenis_base"] == "polos" and meta["resep"] == "palet-v4"
    assert meta["frame_km_panel"] == 12 * 93 and meta["panel_px"] == [512, 288]
    assert meta["terrarium"]["z"] == z
    assert meta["terrarium"]["unduh_diizinkan"] is False
    assert "Mapzen" in meta["terrarium"]["atribusi"]
    for i in range(4):  # bbox aktual == diminta (toleransi 1,5 px panel)
        assert abs(meta["bbox_aktual"][i] - meta["bbox_diminta"][i]) < 0.05
    im = np.asarray(Image.open(out)).astype(int)
    assert im.shape == (288, 512, 3)
    # sea terukur ~ (204,195,169), nol piksel biru-dominan
    sea_med = meta["statistik"]["sea_q10_median_q90"][1]
    assert all(abs(sea_med[i] - [204, 195, 169][i]) <= 12
               for i in range(3)), sea_med
    assert meta["statistik"]["biru_dominan_frac"] == 0.0
    assert 0.15 < meta["statistik"]["sea_frac"] < 0.45
    # sungai alpha terpisah, ada piksel sungai, warna inti v4
    sg = np.asarray(Image.open(
        os.path.join(td, "panel-uji-sungai-alpha.png")))
    assert sg.shape == (288, 512, 4) and (sg[..., 3] > 200).sum() > 50
    inti = sg[sg[..., 3] > 220][:, :3].astype(int)
    assert np.abs(np.median(inti, axis=0) - [194, 184, 157]).max() <= 25
    assert meta["sungai"]["nama"] == ["Tigris"]
    # determinisme: run kedua sha panel sama
    out2 = os.path.join(td, "panel-uji-2.png")
    r2 = jalankan_cli([a if a != out else out2 for a in args])
    assert r2.returncode == 0, r2.stderr
    sha1 = hashlib.sha256(open(out, "rb").read()).hexdigest()
    sha2 = hashlib.sha256(open(out2, "rb").read()).hexdigest()
    assert sha1 == sha2 == meta["keluaran"]["panel"]["sha256"]
    # satu tile dihapus -> exit 2 BELUM ADA, nol file keluaran
    x0, y0 = R.daftar_tile(bbox, z)[0]
    os.remove(os.path.join(tiles_dir, str(z), str(x0), f"{y0}.png"))
    out3 = os.path.join(td, "panel-hilang.png")
    r3 = jalankan_cli([a if a != out else out3 for a in args])
    assert r3.returncode == 2 and "BELUM ADA" in r3.stderr, (
        r3.returncode, r3.stderr)
    assert not os.path.exists(out3)
    assert not os.path.exists(os.path.join(td, "panel-hilang.meta.json"))
    # mode bbox aspek menyimpang >1% ditolak exit 1
    r4 = jalankan_cli(["--bbox", "38,30,50,36", "--nama", "x",
                       "--out", os.path.join(td, "x.png"),
                       "--tiles-dir", tiles_dir, "--rivers-zip", rivers])
    assert r4.returncode == 1 and "aspek" in r4.stderr, r4.stderr

    # Lokasi asing wajib: Kaspia tertutup (permukaan -28 m) terbaca laut
    # lewat seed laut tertutup, bukan darat.
    tiles2 = os.path.join(td, "terrarium-kaspia")
    bbox_k = R.bbox_dari_pusat_span([50.5, 42.5], 12, (16, 9))
    zk = R.zoom_tile(12, 512)
    for x, y in R.daftar_tile(bbox_k, zk):
        tulis_tile(tiles2, zk, x, y, lambda lo, la: np.where(
            ((lo - 50.5) / 3.0) ** 2 + ((la - 42.5) / 2.2) ** 2 < 1,
            -28.0, 600.0))
    outk = os.path.join(td, "kaspia-uji.png")
    rk = jalankan_cli(["--pusat", "50.5,42.5", "--span-deg", "12",
                       "--nama", "kaspia-sintetis-uji", "--out", outk,
                       "--lebar", "512", "--tiles-dir", tiles2,
                       "--rivers-zip", rivers])
    assert rk.returncode == 0, rk.stderr + rk.stdout
    metak = json.load(open(os.path.join(td, "kaspia-uji.meta.json"), encoding="utf-8"))
    assert metak["statistik"]["sea_frac"] > 0.05, metak["statistik"]
    pusat_px = np.asarray(Image.open(outk)).astype(int)[144, 256]
    assert all(abs(int(pusat_px[i]) - [204, 195, 169][i]) <= 16
               for i in range(3)), pusat_px

    # World sintetis lebar 512 (z2): meta kompat konsumen lama +
    # jumlah_tile_diunduh tercatat 0 (cache fixture, nol jaringan)
    tiles3 = os.path.join(td, "terrarium-world")
    zw = R.zoom_tile(360, 512)
    for x, y in R.daftar_tile(bbw, zw):
        tulis_tile(tiles3, zw, x, y, lambda lo, la: np.where(
            lo < 0, -500.0, 400 + 300 * np.sin(lo / 9) * np.cos(la / 7)))
    outw = os.path.join(td, "world-uji.png")
    rw = jalankan_cli(
        ["--bbox=-180,-58,180,78.37908294932043",
         "--nama", "world-sintetis-uji", "--out", outw,
         "--lebar", "512", "--tiles-dir", tiles3,
         "--rivers-zip", rivers, "--kompat-world-mercator",
         "--vonis", "vonis uji sintetis"])
    assert rw.returncode == 0, rw.stderr + rw.stdout
    metaw = json.load(open(os.path.join(td, "world-uji.meta.json"), encoding="utf-8"))
    assert metaw["skema"] == "panel-world-mercator/1"
    assert metaw["skema_panel_dem"] == "panel-dem/1"
    assert metaw["status"] == "UJI" and metaw["span_deg"] == 360.0
    assert metaw["panel_px"] == [512, 288]
    assert metaw["proyeksi"] == "mercator" and metaw["resep"] == "palet-v4"
    assert metaw["sha256"] == metaw["keluaran"]["panel"]["sha256"]
    assert metaw["sha256"] == hashlib.sha256(
        open(outw, "rb").read()).hexdigest()
    ax, ay = metaw["anchor_baghdad_xy"]
    ex, ey = R.xy_dari_lonlat(44.36, 33.31, metaw["bbox_aktual"],
                              (512, 288))
    assert abs(ax - ex) < 1e-6 and abs(ay - ey) < 1e-6
    assert metaw["terrarium"]["z"] == zw
    assert metaw["terrarium"]["jumlah_tile_diunduh"] == 0
    assert metaw["terrarium"]["rentang_tile"]["x"] == [0, 2 ** zw - 1]
    assert "DEM Terrarium murni" in metaw["sumber"]
    assert "reproyeksi" in metaw["sumber"]  # dinyatakan BUKAN reproyeksi
    assert metaw["vonis"] == "vonis uji sintetis"
    assert os.path.exists(os.path.join(td, "world-uji-sungai-alpha.png"))

print("PASS test_render_panel_dem (murni + fixture sintetis + Kaspia "
      "+ gate 04 + georeferensi)")
