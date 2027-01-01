#!/usr/bin/env python3
"""Panel DEM palet v4 per lokasi, status UJI (Lane A paket 1, 2026-12-28).

Jalur panel polos §1D yang selama ini BELUM ADA: render dari sumber DEM
Terrarium per bbox (bukan crop-zoom PNG komposit, §1L/§1O), grade palet
v4 persis (palet_v4_grade.py), TANPA wash/label/kompas terbakar. Sungai
layer alpha terpisah warna v4 (§1N layer sungai-jalan di atas wash,
digambar renderer, bukan terbakar di panel).

Status UJI sampai vonis mata Skipper; lebar panel 2560 usulan rencana
paket 1, keputusan tertunda Skipper (2560 vs 1920/3840) — dicatat di
meta, bukan diklaim terkunci. `plain_tier.py` superseded-untuk-base
(hanya sea v4 di atas kit lama + wash/sungai biru lama).

Tile: cache saja secara default; tile kurang = exit 2 + daftar BELUM ADA,
nol file ditulis, nol unduhan, nol pengisian median diam-diam (mosaic
dibaca sendiri di sini, BUKAN engine.load_mosaic yang mengunduh +
mengisi median). Unduh hanya dengan --izinkan-unduh eksplisit.

CLI:
  render_panel_dem.py --pusat 44.36,33.31 --span-deg 12 \
      --nama baghdad-dekat --out result/base-map/<panel>.png \
      [--meta <path>] [--lebar 2560] [--aspek 16:9] \
      [--tiles-dir $TERRARIUM_TILES_DIR] \
      [--rivers-zip $NATURAL_EARTH_RIVERS_ZIP] [--izinkan-unduh]
  atau --bbox lon0,lat0,lon1,lat1 (aspek menyimpang >1% ditolak).
  Panel world bbox [-180,-58,180,78.37908294932043] lebar 2560 = z4
  x0-15,y2-11 (160 tile); --kompat-world-mercator mempertahankan
  field meta konsumen lama (skema panel-world-mercator/1,
  proyeksi="mercator", sha256, anchor_baghdad_xy) di atas meta
  panel-dem/1, --vonis mencatat vonis Skipper di meta.

Keluaran: panel PNG polos + <stem>-sungai-alpha.png + meta JSON skema
panel-dem/1. Registrasi MANIFEST environment kind base-map-panel-dem,
jenis_base polos, status uji — dilakukan saat panel masuk result/
(bukan otomatis oleh script ini).

Dependensi: venv dengan PIL/numpy/scipy/cv2/shapely (engine/kit 05);
path tile + sungai di luar repo dicatat persis di meta (jujur: clone
belum bisa recreate panel tanpa cache itu).
"""
import argparse, hashlib, json, math, os, struct, subprocess, sys
import tempfile, zipfile

HOME = os.path.expanduser("~")
HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
from model_30s import (PANEL_DEM_ASPEK_UJI, PANEL_DEM_JENIS_BASE,
                       PANEL_DEM_LEBAR_UJI, PANEL_DEM_RESEP,
                       PANEL_DEM_STATUS, FRAME_KM_PER_SPAN_DEG,
                       TILE_DENSITAS_MIN)
import wilayah_perkiraan as wp

TILES_DEFAULT = os.environ.get(
    "TERRARIUM_TILES_DIR",
    f"{HOME}/workspace/produksi-1258/assets-ep2-20261223/terrarium")
RIVERS_DEFAULT = os.environ.get(
    "NATURAL_EARTH_RIVERS_ZIP",
    f"{HOME}/workspace/produksi-1204/peta/regional/"
    "ne_10m_rivers_lake_centerlines.zip")
ATRIBUSI_TERRARIUM = (
    "Mapzen; Europe terrain data produced using Copernicus data and "
    "information funded by the European Union — EU-DEM layers; United "
    "States 3DEP and global GMTED2010 and SRTM terrain data courtesy "
    "of the U.S. Geological Survey; Global ETOPO1 terrain data U.S. "
    "National Oceanic and Atmospheric Administration.")
# Seed laut tertutup dikenal: komponen elevasi <=0 yang tidak menyentuh
# tepi frame dan lantai > -200 m dibaca darat oleh engine.land_mask
# (depresi darat Qattara); Kaspia permukaan -28 m termasuk kelas itu,
# jadi seed eksplisit di dalam airnya. Laut Mati (-430 m) tertangkap
# aturan deep-sea engine. Danau tawar elevasi >0 (Aral, Van, Great
# Lakes) tetap warna darat — keterbatasan tercatat, bukan dikarang.
# Titik seed dan anchor adalah data: ../support/wilayah/episode-*.json.


def seed_laut_tertutup(data=None):
    """Seed semua file episode (geografi, bukan milik satu episode)."""
    return sorted({tuple(s) for d in (wp.semua() if data is None else data)
                   for s in d.get("laut_tertutup") or []})


def anchor_peta(episode=None, data=None):
    """{nama: (lon, lat)} episode `episode`, atau gabungan semua file."""
    if data is None:
        data = wp.semua() if episode is None else wp.pilih(
            {"episode": episode})
    if episode is not None and not data:
        raise ValueError("tidak ada data episode %s di %s"
                         % (episode, wp.DATA_DIR))
    out = {}
    for d in data:
        for nama, xy in (d.get("anchor_peta") or {}).items():
            if out.setdefault(nama, tuple(xy)) != tuple(xy):
                raise ValueError("anchor %r berbeda antar file episode; "
                                 "pakai --episode" % nama)
    return out
# Parameter render kit basis sheet (plain_tier/§1E basis, contour MATI
# usulan rencana paket 1: kontur kit dobel tekstur grade v4; dibuktikan
# sheet bukti, vonis mata Skipper yang memutuskan).
PARAM_RENDER = dict(gain=0.72, palette="beige", tint=0.85, sigma=0.9,
                    contour=None, contour_alpha=0.52, coast_alpha=0.62,
                    feel=dict(mott=0.26, tex=2.1, tint=0.22),
                    gradasi_lebar_px=9.0, gradasi_fill_tengah=0.20,
                    seed=1258)


def merc(lat):
    return math.asinh(math.tan(math.radians(lat)))


def parse_aspek(s):
    a, b = s.split(":")
    return int(a), int(b)


def bbox_dari_pusat_span(pusat, span_deg, aspek):
    """bbox lon/lat dari pusat+span+aspek (Web-Mercator: rentang merc
    lat = radians(span) * aspek_h/aspek_w, pusat di tengah merc)."""
    clon, clat = pusat
    dmerc = math.radians(span_deg) * aspek[1] / aspek[0]
    mc = merc(clat)
    lat = lambda m: math.degrees(math.atan(math.sinh(m)))
    return [clon - span_deg / 2, lat(mc - dmerc / 2),
            clon + span_deg / 2, lat(mc + dmerc / 2)]


def aspek_bbox(bbox):
    """Aspek px Web-Mercator bbox: lebar merc / tinggi merc."""
    return math.radians(bbox[2] - bbox[0]) / (merc(bbox[3]) - merc(bbox[1]))


def zoom_tile(span_deg, lebar):
    """Zoom tile terkecil dengan densitas >= TILE_DENSITAS_MIN x frame
    (rumus terrarium.py): span 24->z8, 12->z9, 6->z10 pada lebar 2560."""
    need = TILE_DENSITAS_MIN * lebar / span_deg * 360 / 256
    return max(0, math.ceil(math.log2(need)))


def rentang_tile(bbox, z):
    """Rentang tile inklusif, di-clamp 0..2^z-1 kedua sumbu: tepi
    lon1=180 menghasilkan x=2^z invalid (world z4: x16), lat dekat
    kutub menghasilkan y di luar rentang."""
    n = 2 ** z
    clamp = lambda v: min(max(v, 0), n - 1)
    tx0 = clamp(int((bbox[0] + 180) / 360 * n))
    tx1 = clamp(int((bbox[2] + 180) / 360 * n))
    ty = lambda la: clamp(int((1 - merc(la) / math.pi) / 2 * n))
    return tx0, tx1, ty(bbox[3]), ty(bbox[1])


def daftar_tile(bbox, z):
    tx0, tx1, ty0, ty1 = rentang_tile(bbox, z)
    return [(x, y) for x in range(tx0, tx1 + 1)
            for y in range(ty0, ty1 + 1)]


def tile_kurang(tiles_dir, z, tiles):
    return [f"{z}/{x}/{y}.png" for x, y in tiles
            if not (os.path.exists(os.path.join(tiles_dir, str(z), str(x),
                                                f"{y}.png"))
                    and os.path.getsize(os.path.join(
                        tiles_dir, str(z), str(x), f"{y}.png")) > 0)]


def xy_dari_lonlat(lon, lat, bbox, ukuran):
    """Lon/lat -> px panel Web-Mercator (rumus sama grammar_temporal_30s
    xy_dari_lonlat / cek_georeferensi_beat)."""
    w, h = ukuran
    return ((lon - bbox[0]) / (bbox[2] - bbox[0]) * w,
            (merc(bbox[3]) - merc(lat)) / (merc(bbox[3]) - merc(bbox[1])) * h)


def unduh_tile(tiles_dir, z, x, y):
    """Hanya dipanggil dengan --izinkan-unduh eksplisit."""
    import urllib.request
    url = (f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/"
           f"{z}/{x}/{y}.png")
    p = os.path.join(tiles_dir, str(z), str(x), f"{y}.png")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    req = urllib.request.Request(
        url, headers={"User-Agent": "atlas-render-panel-dem"})
    data = urllib.request.urlopen(req, timeout=30).read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise RuntimeError(f"unduhan tile {z}/{x}/{y} bukan PNG")
    # nama sementara unik: dua proses pada tile yang sama tidak bentrok
    fd, tmp = tempfile.mkstemp(suffix=".part", dir=os.path.dirname(p) or ".")
    with os.fdopen(fd, "wb") as f:
        f.write(data)
    os.replace(tmp, p)


def baca_mosaic(tiles_dir, z, tiles):
    """Mosaic elevasi dari cache saja; tile hilang/korup = error keras
    (nol pengisian median). Balikan (mosaic float32, tx0, ty0, sha)."""
    import numpy as np
    from PIL import Image
    tx0 = min(x for x, _ in tiles); tx1 = max(x for x, _ in tiles)
    ty0 = min(y for _, y in tiles); ty1 = max(y for _, y in tiles)
    mos = np.zeros(((ty1 - ty0 + 1) * 256, (tx1 - tx0 + 1) * 256),
                   np.float32)
    h = hashlib.sha256()
    for x, y in sorted(tiles, key=lambda t: (t[1], t[0])):
        p = os.path.join(tiles_dir, str(z), str(x), f"{y}.png")
        data = open(p, "rb").read()
        h.update(f"{z}/{x}/{y}.png\0".encode()); h.update(data)
        im = Image.open(p).convert("RGB")
        if im.size != (256, 256):
            raise RuntimeError(f"tile {z}/{x}/{y}.png ukuran {im.size}")
        a = np.asarray(im).astype(np.float32)
        mos[(y - ty0) * 256:(y - ty0 + 1) * 256,
            (x - tx0) * 256:(x - tx0 + 1) * 256] = (
                a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768)
    return mos, tx0, ty0, h.hexdigest()


def baca_sungai(rivers_zip, bbox):
    """Natural Earth rivers shapefile -> [(nama, scalerank, pts lonlat)].
    Parser shapefile sama plain_tier.py, tanpa daftar nama Mesopotamia:
    saringan scalerank saja supaya lokasi asing tidak kehilangan sungai."""
    lon0, lat0, lon1, lat1 = bbox
    with zipfile.ZipFile(rivers_zip) as zf:
        nama_shp = [n for n in zf.namelist() if n.endswith(".shp")][0]
        shp = zf.read(nama_shp)
        dbf = zf.read(nama_shp[:-4] + ".dbf")
    nrec = struct.unpack("<I", dbf[4:8])[0]
    hlen = struct.unpack("<H", dbf[8:10])[0]
    rlen = struct.unpack("<H", dbf[10:12])[0]
    fields, off = [], 32
    while dbf[off] != 0x0D:
        fields.append((dbf[off:off + 11].split(b"\0")[0].decode(),
                       dbf[off + 16]))
        off += 32
    recs = []
    for i in range(nrec):
        r = dbf[hlen + i * rlen: hlen + (i + 1) * rlen]
        vals, o = {}, 1
        for name, ln in fields:
            vals[name] = r[o:o + ln].decode(
                "utf-8", "replace").split("\0")[0].strip()
            o += ln
        recs.append(vals)
    out, pos, idx = [], 100, 0
    while pos < len(shp):
        rec_len = struct.unpack(">I", shp[pos + 4:pos + 8])[0] * 2
        body = shp[pos + 8: pos + 8 + rec_len]; pos += 8 + rec_len
        vals = recs[idx] if idx < len(recs) else {}; idx += 1
        if len(body) < 44:
            continue
        xmin, ymin, xmax, ymax = struct.unpack("<4d", body[4:36])
        if xmax < lon0 or xmin > lon1 or ymax < lat0 or ymin > lat1:
            continue
        try:
            rank = float(vals.get("scalerank") or 99)
        except ValueError:
            rank = 99
        if rank > 8:
            continue
        name = vals.get("name") or vals.get("name_en") or ""
        nparts, npts = struct.unpack("<2i", body[36:44])
        parts = struct.unpack(f"<{nparts}i", body[44:44 + 4 * nparts])
        poff = 44 + 4 * nparts
        pts = [struct.unpack("<2d", body[poff + 16 * i:poff + 16 * i + 16])
               for i in range(npts)]
        for j, s in enumerate(parts):
            e = parts[j + 1] if j + 1 < nparts else npts
            if e - s > 1:
                out.append((name, rank, pts[s:e]))
    return out


def gambar_sungai_alpha(sungai, bbox, ukuran):
    """Layer alpha sungai warna v4: tepi BANK di bawah, inti RIVER di
    atas (palet_v4_grade). Lebar inti diskala lebar panel."""
    from PIL import Image, ImageDraw, ImageFilter
    from palet_v4_grade import BANK, RIVER
    lebar, tinggi = ukuran
    inti_w = max(2, min(6, round(lebar * 0.0016)))
    layer = Image.new("RGBA", ukuran, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for lebar_garis, warna, alpha in (
            (inti_w + 4, tuple(int(v) for v in BANK), 150),
            (inti_w, tuple(int(v) for v in RIVER), 235)):
        for _nama, _rank, pts in sungai:
            px = [xy_dari_lonlat(lo, la, bbox, ukuran) for lo, la in pts]
            if len(px) > 1:
                d.line(px, fill=warna + (alpha,), width=lebar_garis,
                       joint="curve")
    return layer.filter(ImageFilter.GaussianBlur(0.6)), inti_w


def render(a, bbox, pusat, span_deg, tinggi):
    """Render panel; balikan meta dict. Error = exception, tanpa file."""
    for p in (f"{SKILL}/05-video-creator/scene/creator/scripts",
              f"{SKILL}/05-video-creator/effects/creator/scripts"):
        if p not in sys.path:
            sys.path.insert(0, p)
    import numpy as np
    from PIL import Image
    import engine as E
    import kit as K
    from sea_region import SEA_PALET_V4
    from palet_v4_grade import grade, stats_land, stats_sea
    if (E.W, E.H) != (a.lebar, tinggi):
        raise RuntimeError(
            f"engine W/H {(E.W, E.H)} != panel {(a.lebar, tinggi)}; "
            "re-exec env MAP_W/MAP_H gagal")
    z = zoom_tile(span_deg, a.lebar)
    tiles = daftar_tile(bbox, z)
    kurang = tile_kurang(a.tiles_dir, z, tiles)
    jumlah_tile_diunduh = 0
    if kurang and a.izinkan_unduh:
        for rel in kurang:
            _z, x, y = rel[:-4].split("/")
            unduh_tile(a.tiles_dir, z, int(x), int(y))
            jumlah_tile_diunduh += 1
        kurang = tile_kurang(a.tiles_dir, z, tiles)
    if kurang:
        print(f"BELUM ADA: {len(kurang)} tile DEM z{z} tidak ada di "
              f"cache {a.tiles_dir}, tidak unduh tanpa "
              f"--izinkan-unduh: {kurang}", file=sys.stderr)
        return None, 2
    if not os.path.exists(a.rivers_zip):
        print(f"BELUM ADA: sungai Natural Earth {a.rivers_zip} tidak "
              "ada; layer sungai alpha tidak dikarang", file=sys.stderr)
        return None, 2
    mosaic, tx0, ty0, sha_tile = baca_mosaic(a.tiles_dir, z, tiles)
    crop_w = span_deg / 360 * (2 ** z) * 256
    view = E.View(z, tx0, ty0, mosaic, tuple(pusat), crop_w)
    bbox_aktual = [float(v) for v in view.bbox]
    # Tangkap clamp diam-diam View: bbox aktual wajib sama diminta
    # (toleransi 1,5 px panel; int() View menggeser <1 px mosaic).
    tol_lon = 1.5 * span_deg / a.lebar
    tol_lat = 1.5 * (bbox[3] - bbox[1]) / tinggi
    geser = [abs(bbox_aktual[i] - bbox[i]) for i in range(4)]
    if geser[0] > tol_lon or geser[2] > tol_lon or \
            geser[1] > tol_lat or geser[3] > tol_lat:
        raise RuntimeError(
            f"bbox aktual {bbox_aktual} menyimpang dari diminta {bbox} "
            f"(geser {geser}); clamp View tertangkap, panel ditolak")
    seeds = [(lo, la) for lo, la in seed_laut_tertutup()
             if bbox[0] <= lo <= bbox[2] and bbox[1] <= la <= bbox[3]]
    feel = dict(K.FEEL_EP2, **PARAM_RENDER["feel"])
    img, land, rel, _fac = K.render_base(
        view, seeds, [], gain=PARAM_RENDER["gain"],
        palette=PARAM_RENDER["palette"], tint=PARAM_RENDER["tint"],
        sigma=PARAM_RENDER["sigma"], contour=PARAM_RENDER["contour"],
        contour_alpha=PARAM_RENDER["contour_alpha"],
        coast_alpha=PARAM_RENDER["coast_alpha"],
        gradasi=dict(K.GRADASI_EP2,
                     lebar_px=PARAM_RENDER["gradasi_lebar_px"],
                     fill_tengah=PARAM_RENDER["gradasi_fill_tengah"]),
        feel=feel, sea_wash=dict(SEA_PALET_V4))
    sumber = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    panel, sea_frac, river_frac, rv = grade(sumber, land)
    sungai = baca_sungai(a.rivers_zip, bbox_aktual)
    sungai_im, inti_w = gambar_sungai_alpha(
        sungai, bbox_aktual, (a.lebar, tinggi))
    # Tulis atomik-ish: tmp di folder tujuan lalu rename; gagal tengah
    # tidak meninggalkan panel setengah jadi bernama final.
    out_dir = os.path.dirname(os.path.abspath(a.out))
    os.makedirs(out_dir, exist_ok=True)
    stem = os.path.splitext(os.path.basename(a.out))[0]
    sungai_path = os.path.join(out_dir, stem + "-sungai-alpha.png")
    meta_path = a.meta or os.path.join(out_dir, stem + ".meta.json")
    tmp_panel = os.path.join(out_dir, f".{stem}.tmp.png")
    tmp_sungai = os.path.join(out_dir, f".{stem}-sungai.tmp.png")
    panel.save(tmp_panel)
    sungai_im.save(tmp_sungai)
    sha_panel = hashlib.sha256(open(tmp_panel, "rb").read()).hexdigest()
    sha_sungai = hashlib.sha256(open(tmp_sungai, "rb").read()).hexdigest()
    os.replace(tmp_panel, a.out)
    os.replace(tmp_sungai, sungai_path)
    arr = np.asarray(panel).astype(int)
    biru_dominan = float(((arr[..., 2] - arr[..., 0] > 35)
                          & (arr[..., 2] > 100)).mean())
    meta = dict(
        skema="panel-dem/1",
        nama=a.nama,
        status=PANEL_DEM_STATUS,
        status_kunci=PANEL_DEM_STATUS,
        jenis_base=PANEL_DEM_JENIS_BASE,
        resep=PANEL_DEM_RESEP,
        bbox=bbox_aktual,
        bbox_aktual=bbox_aktual,
        bbox_diminta=bbox,
        bbox_untuk_georeferensi="bbox_aktual",
        pusat=pusat,
        span_deg=span_deg,
        frame_km_panel=span_deg * FRAME_KM_PER_SPAN_DEG,  # geografis aset; frame_km nominal beat di plan
        lebar_km_geografis=round(
            span_deg * 111.32 * math.cos(math.radians(pusat[1])), 1),
        panel_px=[a.lebar, tinggi],
        aspek=f"{a.aspek[0]}:{a.aspek[1]}",
        lebar_panel_keputusan="UJI usulan rencana paket 1 (2560); "
                              "keputusan tertunda Skipper 2560 vs "
                              "1920/3840",
        proyeksi=dict(
            nama="Web-Mercator",
            rumus_px="x=(lon-lon0)/(lon1-lon0)*lebar; "
                     "y=(merc(lat1)-merc(lat))/(merc(lat1)-merc(lat0))"
                     "*tinggi; merc(lat)=asinh(tan(radians(lat)))"),
        terrarium=dict(
            z=z, tiles_dir=a.tiles_dir,
            rentang_tile=dict(x=[min(x for x, _ in tiles),
                                 max(x for x, _ in tiles)],
                              y=[min(y for _, y in tiles),
                                 max(y for _, y in tiles)],
                              jumlah=len(tiles)),
            sha256_gabungan=sha_tile,
            sumber="AWS Terrain Tiles (Terrarium)",
            atribusi=ATRIBUSI_TERRARIUM,
            unduh_diizinkan=bool(a.izinkan_unduh),
            jumlah_tile_diunduh=jumlah_tile_diunduh),
        parameter_render=dict(PARAM_RENDER, relief_metric=round(float(rel), 4),
                              seed_laut_tertutup=seeds,
                              sungai_inti_lebar_px=inti_w),
        keluaran=dict(
            panel=dict(file=os.path.basename(a.out), sha256=sha_panel),
            sungai_alpha=dict(file=os.path.basename(sungai_path),
                              sha256=sha_sungai)),
        statistik=dict(
            sea_frac=round(sea_frac, 4),
            river_frac_grade=round(river_frac, 4),
            darat_q10_median_q90=stats_land(panel, land, rv),
            sea_q10_median_q90=stats_sea(panel, land),
            biru_dominan_frac=round(biru_dominan, 6)),
        sungai=dict(
            sumber_vektor=a.rivers_zip,
            lisensi="Natural Earth public domain",
            jumlah_garis=len(sungai),
            nama=sorted({n for n, _r, _p in sungai if n})),
        izin="Panel UJI paket 1 engine (rencana 2026-12-28 Komponen A); "
             "belum vonis mata Skipper, bukan aset terkunci, bukan "
             "untuk FINAL sebelum dikunci",
    )
    if getattr(a, "vonis", None):
        meta["vonis"] = a.vonis
    if getattr(a, "kompat_world_mercator", False):
        # Konsumen lama panel world (render_world_mercator.py
        # superseded): field skema/status/bbox_aktual/span_deg/
        # panel_px/proyeksi="mercator"/resep/sha256/
        # anchor_baghdad_xy dipertahankan persis; detail DEM
        # panel-dem/1 tetap di field terrarium/statistik/dll.
        meta["skema_panel_dem"] = meta["skema"]
        meta["skema"] = "panel-world-mercator/1"
        meta["proyeksi_detail"] = meta["proyeksi"]
        meta["proyeksi"] = "mercator"
        meta["sha256"] = sha_panel
        for nama, (lon, lat) in anchor_peta(
                getattr(a, "episode", None)).items():
            meta[f"anchor_{nama}_xy"] = list(xy_dari_lonlat(
                lon, lat, bbox_aktual, (a.lebar, tinggi)))
        meta["sumber"] = (
            f"DEM Terrarium murni (AWS Terrain Tiles) z{z} via "
            f"render_panel_dem.py palet v4; {jumlah_tile_diunduh} "
            f"tile diunduh; bukan reproyeksi NE+SR "
            f"(render_world_mercator.py superseded)")
        meta["status"] = "UJI"
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=1, ensure_ascii=False)
        f.write("\n")
    meta["_meta_path"] = meta_path
    meta["_sungai_path"] = sungai_path
    return meta, 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--pusat", help="lon,lat")
    ap.add_argument("--span-deg", type=float)
    ap.add_argument("--bbox", help="lon0,lat0,lon1,lat1")
    ap.add_argument("--nama", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--meta")
    ap.add_argument("--lebar", type=int, default=PANEL_DEM_LEBAR_UJI)
    ap.add_argument("--aspek", default=f"{PANEL_DEM_ASPEK_UJI[0]}:"
                                       f"{PANEL_DEM_ASPEK_UJI[1]}")
    ap.add_argument("--tiles-dir", default=TILES_DEFAULT)
    ap.add_argument("--rivers-zip", default=RIVERS_DEFAULT)
    ap.add_argument("--izinkan-unduh", action="store_true",
                    help="default tidak; tile kurang = exit 2 BELUM ADA")
    ap.add_argument("--kompat-world-mercator", action="store_true",
                    help="meta mempertahankan field konsumen lama "
                         "panel-world-mercator/1 (proyeksi string, "
                         "sha256, anchor_baghdad_xy)")
    ap.add_argument("--vonis", help="teks vonis Skipper dicatat di meta")
    ap.add_argument("--episode", type=int,
                    help="anchor meta diambil dari file episode ini")
    a = ap.parse_args(argv)
    a.aspek = parse_aspek(a.aspek)
    if a.kompat_world_mercator:
        try:  # sebelum render: gagal tanpa berkas setengah jadi
            anchor_peta(a.episode)
        except ValueError as e:
            ap.error(str(e))
    if bool(a.bbox) == bool(a.pusat and a.span_deg):
        ap.error("pilih tepat satu: --bbox atau --pusat + --span-deg")
    if a.bbox:
        bbox = [float(v) for v in a.bbox.split(",")]
        if len(bbox) != 4 or not (bbox[2] > bbox[0] and bbox[3] > bbox[1]):
            ap.error("--bbox tidak sah")
        aspek_diminta = a.aspek[0] / a.aspek[1]
        if abs(aspek_bbox(bbox) / aspek_diminta - 1) > 0.01:
            print(f"aspek bbox {aspek_bbox(bbox):.4f} menyimpang >1% "
                  f"dari aspek diminta {aspek_diminta:.4f}; ditolak",
                  file=sys.stderr)
            return 1
        span_deg = bbox[2] - bbox[0]
        pusat = [(bbox[0] + bbox[2]) / 2,
                 math.degrees(math.atan(math.sinh(
                     (merc(bbox[1]) + merc(bbox[3])) / 2)))]
    else:
        pusat = [float(v) for v in a.pusat.split(",")]
        span_deg = a.span_deg
        bbox = bbox_dari_pusat_span(pusat, span_deg, a.aspek)
    if not (-180 <= bbox[0] < bbox[2] <= 180
            and -85 < bbox[1] < bbox[3] < 85):
        print(f"bbox {bbox} di luar rentang Web-Mercator", file=sys.stderr)
        return 1
    tinggi = round(a.lebar * a.aspek[1] / a.aspek[0])
    # engine membaca MAP_W/MAP_H saat impor; re-exec sekali dengan env
    # panel (pola plain_tier.py), marker mencegah loop.
    if os.environ.get("PANEL_DEM_REEXEC") != "1" and (
            os.environ.get("MAP_W") != str(a.lebar)
            or os.environ.get("MAP_H") != str(tinggi)):
        env = dict(os.environ, MAP_W=str(a.lebar), MAP_H=str(tinggi),
                   MAP_S="1", MAP_TILES=a.tiles_dir,
                   MAP_DATA=tempfile.gettempdir(),
                   MAP_OUT=os.path.join(tempfile.gettempdir(),
                                        "panel-dem-out"),
                   PANEL_DEM_REEXEC="1")
        r = subprocess.run([sys.executable, "-X", "utf8", os.path.abspath(__file__)]
                           + (argv if argv is not None else sys.argv[1:]),
                           env=env)
        return r.returncode
    try:
        meta, kode = render(a, bbox, pusat, span_deg, tinggi)
    except Exception as e:
        print(f"GAGAL render panel {a.nama}: {e}", file=sys.stderr)
        return 1
    if kode != 0:
        return kode
    # konsol Windows cp1252 tidak bisa mencetak nama sungai non-latin
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps({k: meta[k] for k in
                      ("nama", "status", "bbox_aktual", "span_deg",
                       "frame_km_panel", "panel_px", "statistik")},
                     ensure_ascii=False))
    print(f"panel {a.out} sha256 {meta['keluaran']['panel']['sha256']}")
    print(f"sungai {meta['_sungai_path']} meta {meta['_meta_path']}")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
