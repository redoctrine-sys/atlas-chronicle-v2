#!/usr/bin/env python3
# SUPERSEDED-UNTUK-BASE (Lane A paket 1 2026-12-28, §1D): panel polos
# kini render_panel_dem.py + palet_v4_grade.py (grade v4 penuh, sungai
# alpha terpisah). Script ini hanya sea v4 di atas kit lama + wash/
# sungai biru lama; jangan pakai untuk base baru. Riwayat [TEST] di
# bawah dipertahankan apa adanya.
"""Plain base tier renderer (lane E, Skipper 2026-12-26 malam).

Renders a PLAIN map base from source at panel scale — never a
crop-zoom of the locked composite world PNG. Layers stay separate
(environment-rules section 1D): plain base (terrain+sea, no wash,
no label, no compass) / wash-alpha (Cliopatria polities) /
rivers-alpha / labels.json (city lon/lat -> panel px). The block
renderer composites them per beat; wash is only shown for polities
named in that beat's VO (mask gate, tier_render.check_mask_gate).

Sources (outside repo, paths recorded in meta.json, no download):
  DEM Terrarium cache  TERRARIUM_TILES_DIR
      default ~/workspace/produksi-1258/assets-ep2-20261223/terrarium
      (AWS Terrain Tiles / Terrarium; attribution in meta)
  Cliopatria geojson   CLIOPATRIA_GEOJSON (CC BY 4.0)
      default ~/workspace/produksi-1258/assets-ep2-20261223/peta/cliopatria.geojson
  Natural Earth rivers NATURAL_EARTH_RIVERS_ZIP (public domain)
      default ~/workspace/produksi-1204/peta/regional/ne_10m_rivers_lake_centerlines.zip
Engine/kit: skill/05-video-creator/scene/creator/scripts/{engine,kit}.py
(recipe sea = palet v4 terkunci §1L; wash 9px/0.20/6px
for the composite look; here wash is its own alpha layer).
City data: environment/result/kota/...region-tactical.json (locked).

Usage (venv with PIL/numpy/shapely):
  plain_tier.py --preset mesopotamia-region --year 1258 --out DIR
  plain_tier.py --bbox ... --sea palet-v4 --out DIR
    [LOCKED Skipper 2026-12-27 15:03, environment-rules §1L]
    sea palet-v4 = sea hangat (204,195,169) satu resep semua
    zoom (default). Resep lama opsi-b (sea biru 172,199,217)
    dan acuan-terkunci (§1K TEST, support/superseded.md) SUPERSEDED dan ditolak
    argparse. Catatan jujur: jalur ini menerapkan warna sea
    v4 di atas base kit lama; grade penuh palet v4 (ramp darat
    6 stop + sungai + pantai) ada di base_map_palet_v4.py.
    Plain tier resmi §1D tetap BELUM ADA.
  plain_tier.py --bbox 33,29.5,42,37.5 --name ain-jalut --year 1260 --out DIR
Presets: mesopotamia-region, mesopotamia-tactical (locked kota bbox).
Writes plain.png wash-alpha.png rivers-alpha.png labels.json meta.json
Status: [TEST pending Skipper] — built and proven lane E, not locked.
"""
import argparse, hashlib, json, math, os, struct, subprocess, sys, zipfile

HOME = os.path.expanduser("~")
HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
KOTA = os.path.join(SKILL, "03-raw-asset/environment/result/kota/"
                    "20261226-umum-environment-kota-koordinat-zoom-kontinu.json")
TILES = os.environ.get("TERRARIUM_TILES_DIR",
    f"{HOME}/workspace/produksi-1258/assets-ep2-20261223/terrarium")
CLIO = os.environ.get("CLIOPATRIA_GEOJSON",
    f"{HOME}/workspace/produksi-1258/assets-ep2-20261223/peta/cliopatria.geojson")
RIVERS_ZIP = os.environ.get("NATURAL_EARTH_RIVERS_ZIP",
    f"{HOME}/workspace/produksi-1204/peta/regional/ne_10m_rivers_lake_centerlines.zip")
PANEL_W = 2560
# wash palette = locked composite recipe (buat-sheet map rapat 2026-12-26)
PALETTE = {
    "Abbasid Caliphate": ((104, 162, 172), 0.68),
    "Mongol Empire": ((206, 152, 112), 0.45),
    "Zengid Dynasty": ((205, 140, 140), 0.65),
    "Mamluk Sultanate": ((150, 160, 110), 0.50),
    "Sultanate of Rum": ((140, 150, 170), 0.50),
    "Armenian Kingdom of Cilicia": ((170, 140, 180), 0.50),
    "Principality of Antioch": ((190, 130, 150), 0.55),
    "County of Tripoli": ((190, 150, 130), 0.55),
    "Kingdom of Jerusalem": ((180, 160, 110), 0.55),
    "Kingdom of Cyprus": ((150, 170, 160), 0.50),
    "Kingdom of Georgia": ((160, 130, 170), 0.50),
    "Ayyubid Sultanate": ((170, 165, 105), 0.50),
}

def merc(lat): return math.asinh(math.tan(math.radians(lat)))
def panel_h(bbox):
    lon0, lat0, lon1, lat1 = bbox
    return round(PANEL_W * (merc(lat1) - merc(lat0)) / math.radians(lon1 - lon0))
def px_of(bbox, h, lon, lat):
    lon0, lat0, lon1, lat1 = bbox
    return ((lon - lon0) / (lon1 - lon0) * PANEL_W,
            (merc(lat1) - merc(lat)) / (merc(lat1) - merc(lat0)) * h)

def read_rivers(bbox):
    """NE rivers shapefile -> [(name, [(lon,lat),...])] (from buat-sheet)."""
    lon0, lat0, lon1, lat1 = bbox
    keep = {"Tigris","Euphrates","Karun","Karkheh","Orontes","Jordan",
            "Diyala","Greater Zab","Lesser Zab","Khabur","Litani",
            "Ceyhan","Seyhan","Nile"}
    with zipfile.ZipFile(RIVERS_ZIP) as zf:
        shp = zf.read("ne_10m_rivers_lake_centerlines.shp")
        dbf = zf.read("ne_10m_rivers_lake_centerlines.dbf")
    nrec = struct.unpack("<I", dbf[4:8])[0]
    hlen = struct.unpack("<H", dbf[8:10])[0]
    rlen = struct.unpack("<H", dbf[10:12])[0]
    fields, off = [], 32
    while dbf[off] != 0x0D:
        fields.append((dbf[off:off+11].split(b"\0")[0].decode(), dbf[off+16]))
        off += 32
    recs = []
    for i in range(nrec):
        r = dbf[hlen+i*rlen: hlen+(i+1)*rlen]; vals, o = {}, 1
        for name, ln in fields:
            vals[name] = r[o:o+ln].decode("utf-8","replace").split("\0")[0].strip()
            o += ln
        recs.append(vals)
    out, pos, idx = [], 100, 0
    while pos < len(shp):
        rec_len = struct.unpack(">I", shp[pos+4:pos+8])[0]*2
        body = shp[pos+8: pos+8+rec_len]; pos += 8+rec_len
        vals = recs[idx] if idx < len(recs) else {}; idx += 1
        if len(body) < 44: continue
        xmin, ymin, xmax, ymax = struct.unpack("<4d", body[4:36])
        if xmax < lon0 or xmin > lon1 or ymax < lat0 or ymin > lat1: continue
        name = vals.get("name") or vals.get("name_en") or ""
        try: rank = float(vals.get("scalerank") or 99)
        except ValueError: rank = 99
        if name not in keep and rank > 7: continue
        nparts, npts = struct.unpack("<2i", body[36:44])
        parts = struct.unpack(f"<{nparts}i", body[44:44+4*nparts])
        poff = 44+4*nparts
        pts = [struct.unpack("<2d", body[poff+16*i:poff+16*i+16]) for i in range(npts)]
        for j, s in enumerate(parts):
            e = parts[j+1] if j+1 < nparts else npts
            if e-s > 1: out.append((name, pts[s:e]))
    return out

def render(bbox, year, out, name, sea='palet-v4'):
    if sea != 'palet-v4':
        sys.exit(f'resep sea {sea!r} superseded oleh palet v4 (§1L); pakai --sea palet-v4')
    for p in (f"{SKILL}/05-video-creator/scene/creator/scripts",
              f"{SKILL}/03-raw-asset/environment/creator/scripts",
              f"{SKILL}/05-video-creator/effects/creator/scripts"):
        sys.path.insert(0, p)
    from PIL import Image, ImageDraw, ImageFilter
    from shapely.geometry import shape, box
    import engine as E, types
    _ksrc = open(f"{SKILL}/05-video-creator/scene/creator/scripts/kit.py", encoding="utf-8").read()
    assert "(_d <= 10)" in _ksrc
    _ksrc = _ksrc.replace("(_d <= 10)", "(_d <= 6)")  # wash rapat celah 6px
    K = types.ModuleType("kit_rapat"); sys.modules["kit_rapat"] = K
    exec(compile(_ksrc, "kit.py", "exec"), K.__dict__)
    from sea_region import SEA_PALET_V4
    lon0, lat0, lon1, lat1 = bbox; h = panel_h(bbox)
    assert (E.W, E.H) == (PANEL_W, h), (E.W, E.H, PANEL_W, h)
    span_deg = lon1-lon0
    # tile zoom: prefer denser, but NEVER download (engine fetch_tile
    # would); fall back to a cached zoom, else refuse honestly.
    z = None
    for cand in ((8,) if span_deg > 14 else (9, 8)):
        n = 2**cand
        tx0 = int((lon0+180)/360*n)-1; tx1 = int((lon1+180)/360*n)+1
        ty = lambda la, n=n: int((1-merc(la)/math.pi)/2*n)
        missing = [f"{cand}/{x}/{y}.png"
                   for x in range(tx0, tx1+1) for y in range(ty(lat1)-1, ty(lat0)+2)
                   if not os.path.exists(f"{TILES}/{cand}/{x}/{y}.png")]
        if not missing:
            z = cand; break
        print(f"z{cand}: {len(missing)} DEM tile BELUM ADA di cache, "
              f"tidak unduh: {missing[:4]}")
    if z is None:
        sys.exit("BELUM ADA: DEM tile cache tidak lengkap untuk bbox ini")
    crop_w = span_deg/360*(2**z)*256
    clat = math.degrees(math.atan(math.sinh((merc(lat0)+merc(lat1))/2)))
    clon = (lon0+lon1)/2; n = 2**z
    tx0 = int((lon0+180)/360*n)-1; tx1 = int((lon1+180)/360*n)+1
    ty = lambda la: int((1-merc(la)/math.pi)/2*n)
    mosaic = E.load_mosaic(z, tx0, tx1, ty(lat1)-1, ty(lat0)+1)
    view = E.View(z, tx0, ty(lat1)-1, mosaic, (clon, clat), crop_w)
    # polities for wash layer (separate; plain base gets washes=[])
    bb = box(lon0, lat0, lon1, lat1); washes = []
    for f in json.load(open(CLIO, encoding="utf-8"))["features"]:
        p = f["properties"]
        if p["Name"] not in PALETTE: continue
        if not (p["FromYear"] <= year <= p["ToYear"]): continue
        g = shape(f["geometry"])
        if p["Name"] == "Zengid Dynasty" and hasattr(g, "geoms"):
            g = max(g.geoms, key=lambda c: c.area)
        if p["Name"] == "Mamluk Sultanate" and year < 1260:
            g = g.difference(box(33.5, 31.6, 60, 45))  # Syria Ayyubid s.d.1260
        g = g.intersection(bb)
        if g.is_empty or g.area < 1e-4: continue
        col, dens = PALETTE[p["Name"]]
        washes.append(dict(name=p["Name"], geom=g, color=col, dens=dens))
    seeds = [(38,34),(44,34),(50,33),(36,32),(52,30),(40,37),(35,31),(40,30)]
    feel = dict(K.FEEL_EP2)
    img, land, rel, fac = K.render_base(
        view, seeds, [], gain=0.72, palette="beige", tint=0.85, sigma=0.9,
        contour=250, contour_alpha=0.52, coast_alpha=0.62,
        gradasi=dict(K.GRADASI_EP2, lebar_px=9.0, fill_tengah=0.20),
        feel=dict(feel, mott=0.26, tex=2.1, tint=0.22),
        sea_wash=dict(SEA_PALET_V4))
    plain = K.to_rgba(img).convert("RGB")
    os.makedirs(out, exist_ok=True)
    plain.save(f"{out}/plain.png")
    # wash alpha layer: fill dens*0.42, edge stronger (9px/0.20 spirit)
    wash = Image.new("RGBA", (PANEL_W, h), (0,0,0,0))
    wd = ImageDraw.Draw(wash)
    for w in washes:
        geoms = w["geom"].geoms if hasattr(w["geom"], "geoms") else [w["geom"]]
        for g in geoms:
            if g.geom_type != "Polygon": continue
            pts = [px_of(bbox, h, x, y) for x, y in g.exterior.coords]
            wd.polygon(pts, fill=w["color"]+(round(255*w["dens"]*0.42),))
            wd.line(pts+[pts[0]], fill=w["color"]+(200,), width=5, joint="curve")
    wash = wash.filter(ImageFilter.GaussianBlur(2))
    wash.save(f"{out}/wash-alpha.png")
    # rivers alpha layer
    rl = Image.new("RGBA", (PANEL_W, h), (0,0,0,0)); rd = ImageDraw.Draw(rl)
    drawn = []
    for rname, pts in read_rivers(bbox):
        px = [px_of(bbox, h, lo, la) for lo, la in pts]
        if len(px) > 2:
            rd.line(px, fill=(74,110,140,215), width=5, joint="curve")
            drawn.append(rname)
    rl.save(f"{out}/rivers-alpha.png")
    # labels.json from locked kota data (both levels, inside bbox)
    kota = json.load(open(KOTA, encoding="utf-8")); cities = {}
    for level in ("region", "tactical"):
        for area in kota[level].values():
            if not isinstance(area, dict) or "kota" not in area: continue
            for c in area["kota"]:
                if lon0 <= c[1] <= lon1 and lat0 <= c[2] <= lat1:
                    cities.setdefault(c[0], dict(lon=c[1], lat=c[2], peran=c[3],
                        px=[round(v,1) for v in px_of(bbox, h, c[1], c[2])]))
    json.dump(cities, open(f"{out}/labels.json","w", encoding="utf-8"), indent=1)
    meta = dict(name=name, bbox=bbox, year=year, panel=[PANEL_W, h],
        terrarium_z=z, crop_w_mosaic_px=round(crop_w,1),
        k_downscale=round(float(view.k),3),
        proj_baghdad=[round(float(a),2) for a in view.proj(44.36,33.31)],
        washes=[w["name"] for w in washes], rivers=sorted(set(drawn)),
        cities=len(cities), relief=round(float(rel),3),
        layers=["plain.png (no wash/label/compass)","wash-alpha.png",
                "rivers-alpha.png","labels.json"],
        sources=dict(
          dem=f"Terrarium tiles {TILES} z{z} (AWS Terrain Tiles, "
              "attribution: Mapzen/Terrarium, data SRTM/GMTED/ETOPO1)",
          borders=f"Cliopatria {CLIO} slice {year} (CC BY 4.0)",
          rivers=f"Natural Earth rivers {RIVERS_ZIP} (public domain)",
          cities=KOTA),
        sea=sea,
        status="[TEST pending Skipper] plain tier lane E, not locked")
    for fn in ("plain.png","wash-alpha.png","rivers-alpha.png"):
        meta[fn+"_sha256"] = hashlib.sha256(open(f"{out}/{fn}","rb").read()).hexdigest()
    json.dump(meta, open(f"{out}/meta.json","w", encoding="utf-8"), indent=1)
    print(json.dumps(meta))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--preset"); ap.add_argument("--bbox")
    ap.add_argument("--name", default="plain"); ap.add_argument("--year", type=int, default=1258)
    ap.add_argument("--out", required=True)
    ap.add_argument("--sea", choices=("palet-v4",),
                    default="palet-v4",
                    help="resep sea; opsi-b/acuan-terkunci superseded §1L")
    a = ap.parse_args()
    if a.preset:
        level = a.preset.split("-")[-1]
        kota = json.load(open(KOTA, encoding="utf-8"))
        bbox = kota[level]["mesopotamia"]["bbox"]; name = a.preset
    else:
        bbox = [float(x) for x in a.bbox.split(",")]; name = a.name
    h = panel_h(bbox)
    if os.environ.get("MAP_W") != str(PANEL_W):
        env = dict(os.environ, MAP_W=str(PANEL_W), MAP_H=str(h), MAP_S="1",
                   MAP_TILES=TILES, MAP_DATA="/tmp", MAP_OUT="/tmp/plain-out")
        r = subprocess.run([sys.executable, "-X", "utf8", os.path.abspath(__file__)]+sys.argv[1:],
                           env=env)
        sys.exit(r.returncode)
    render(bbox, a.year, a.out, name, sea=a.sea)

if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
