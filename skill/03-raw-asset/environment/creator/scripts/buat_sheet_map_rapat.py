#!/usr/bin/env python3
"""[Divonis Skipper 2026-12-26 21:38 WIB "Nah iya ini. Bagus."]
map rapat bertekstur; riwayat §1F di support/superseded.md, jalan §1G di environment-rules.
Sigma 0,9 + tekstur 2,1x di script ini SUPERSEDED oleh base opsi B
§1E (sigma 1,8, tex 1,0x) — jangan pakai angka lama itu lagi.

Road dashed (reference Skipper 2026-12-26) region & tactical di atas
base yang DIRENDER dari sumber pada skala panel — bukan crop-zoom PNG
world map terkunci (itu pecah: crop region native hanya ~260x138 px).

Sumber render (di luar repo; plain tier di repo BELUM ADA, tier_render
menolak render — lihat laporan):
  - DEM Terrarium cache produksi-1258 (z8 region / z9 tactical,
    tile lengkap, tidak unduh)
  - Cliopatria geojson produksi-1258, irisan 1258 (CC BY 4.0)
  - Natural Earth rivers shapefile produksi-1204 (public domain)
  - Engine/kit dari clone bersih atlas-v2 (HEAD 4ab9ccb):
    skill/05-video-creator/scene/creator/scripts/{engine,kit}.py,
    sea_region.py (environment), regrading_war_micro.py (effects)
  - Pin kota terkunci city-pin (besar ring emas/sedang/kecil) dan
    font Cormorant SC + Italianno dari clone (typography)
  - Data kota terkunci environment/result/kota/...json (87 entri)

Koreksi wash mengikuti render world 1258: entri nominal "(...)"
dibuang; Mamluk dipotong di Suriah (lat>31,6 & lon>33,5, wilayah itu
Ayyubid s.d. 1260, dibiarkan netral tanpa label); Zengid hanya
komponen utama (override Mosul mosul-1250.json tidak ada di clone).
Rute skematik antar kota, BUKAN klaim jalur historis persis.

Jalankan dengan venv engine:
  ~/workspace/tes-engine-blok1-20261216/venv/bin/python buat-sheet.py
"""
import json, math, os, struct, subprocess, sys, zipfile

HOME = os.path.expanduser("~")
CLONE = f"{HOME}/workspace/atlas-v2-clone-bersih"
SKILL = f"{CLONE}/skill"
KOTA = f"{SKILL}/03-raw-asset/environment/result/kota/20261226-umum-environment-kota-koordinat-zoom-kontinu.json"
PIN = {  # peran kota -> pin terkunci city-pin
    "penting": f"{SKILL}/03-raw-asset/city-pin/result/20261226-umum-city-pin-pin-kota-bulat-generatif-alpha-besar.png",
    "cerita": f"{SKILL}/03-raw-asset/city-pin/result/20261226-umum-city-pin-pin-kota-bulat-generatif-alpha-sedang.png",
    "tambahan": f"{SKILL}/03-raw-asset/city-pin/result/20261226-umum-city-pin-pin-kota-bulat-generatif-alpha-kecil.png",
}
FONT_SC = f"{SKILL}/03-raw-asset/typography/result/font/cormorant-sc/CormorantSC-SemiBold.ttf"
FONT_IT = f"{SKILL}/03-raw-asset/typography/result/font/italianno/Italianno-Regular.ttf"
TILES = f"{HOME}/workspace/produksi-1258/assets-ep2-20261223/terrarium"
CLIO = f"{HOME}/workspace/produksi-1258/assets-ep2-20261223/peta/cliopatria.geojson"
RIVERS_ZIP = f"{HOME}/workspace/produksi-1204/peta/regional/ne_10m_rivers_lake_centerlines.zip"
OUT = f"{HOME}/workspace/your_files/environment-map-rapat/result"
SHEET = f"{HOME}/workspace/your_files/20261226-environment-map-rapat.png"
PANEL_W = 1840

ROADS = {
    "region": {
        "main": [("Aleppo", "Mosul"), ("Mosul", "Baghdad"), ("Baghdad", "Basra")],
        "secondary": [
            ("Damascus", "Aleppo"), ("Aleppo", "Edessa"), ("Edessa", "Mosul"),
            ("Damascus", "Jerusalem"), ("Mosul", "Maragheh"),
            ("Baghdad", "Kermanshah"), ("Kermanshah", "Isfahan"),
            ("Isfahan", "Shiraz"), ("Basra", "Shiraz"),
        ],
    },
    "tactical": {
        "main": [("Kirkuk", "Tikrit"), ("Tikrit", "Samarra"),
                 ("Samarra", "Baghdad"), ("Baghdad", "Kut"),
                 ("Kut", "Wasit"), ("Wasit", "Amarah")],
        "secondary": [
            ("Baghdad", "Hillah"), ("Hillah", "Karbala"), ("Hillah", "Kufa"),
            ("Kufa", "Najaf"), ("Baghdad", "Ilam"), ("Ilam", "Kermanshah"),
            ("Amarah", "Ahvaz"), ("Ahvaz", "Shushtar"), ("Shushtar", "Dezful"),
            ("Dezful", "Ilam"),
        ],
    },
}
# dx, dy, anchor label (relatif pin)
LABEL_OFF = {
    "Baghdad": (46, -6, "lm"), "Mosul": (34, -10, "lm"), "Aleppo": (-30, -14, "rm"),
    "Damascus": (-30, 2, "rm"), "Basra": (34, 6, "lm"), "Isfahan": (34, -10, "lm"),
    "Jerusalem": (30, 10, "lm"), "Edessa": (0, -34, "mm"), "Maragheh": (30, -16, "lm"),
    "Kermanshah": (34, -8, "lm"), "Shiraz": (30, 8, "lm"),
    "Kirkuk": (32, -12, "lm"), "Tikrit": (-32, -10, "rm"), "Samarra": (-32, 6, "rm"),
    "Kut": (32, 12, "lm"), "Wasit": (32, 14, "lm"), "Amarah": (32, 10, "lm"),
    "Hillah": (32, 2, "lm"), "Karbala": (-32, -18, "rm"), "Kufa": (32, 4, "lm"),
    "Najaf": (-30, 28, "rm"), "Ilam": (32, -16, "lm"), "Ahvaz": (32, 14, "lm"),
    "Shushtar": (-32, -8, "rm"), "Dezful": (32, -20, "lm"),
}
PIN_PX = {  # diameter tampil pin per level/peran
    "region": {"penting": 76, "cerita": 50, "tambahan": 36},
    "tactical": {"penting": 72, "cerita": 46, "tambahan": 34},
}
SEPIA = (74, 55, 35, 255)
SEPIA_SOFT = (96, 72, 44, 235)
GLOW = (250, 226, 140, 170)
INK = (62, 44, 28, 255)
HALO = (246, 236, 212, 215)


def merc(lat):
    return math.asinh(math.tan(math.radians(lat)))


def panel_h(bbox):
    lon0, lat0, lon1, lat1 = bbox
    return round(PANEL_W * (merc(lat1) - merc(lat0)) / math.radians(lon1 - lon0))


def px_of(bbox, h, lon, lat):
    lon0, lat0, lon1, lat1 = bbox
    return ((lon - lon0) / (lon1 - lon0) * PANEL_W,
            (merc(lat1) - merc(lat)) / (merc(lat1) - merc(lat0)) * h)


# ---------------------------------------------------------------- panel base
def render_panel(level):
    """Subprocess: env MAP_W/H sudah diset parent. Render base dari
    DEM+vector, tulis base PNG + meta json (cek proj sudut/Baghdad)."""
    for p in (f"{SKILL}/05-video-creator/scene/creator/scripts",
              f"{SKILL}/03-raw-asset/environment/creator/scripts",
              f"{SKILL}/05-video-creator/effects/creator/scripts"):
        sys.path.insert(0, p)
    import numpy as np
    from PIL import Image, ImageDraw
    from shapely.geometry import shape, box
    import engine as E
    import types
    _ksrc = open(f"{SKILL}/05-video-creator/scene/creator/scripts/kit.py", encoding="utf-8").read()
    assert "(_d <= 10)" in _ksrc
    _ksrc = _ksrc.replace("(_d <= 10)", "(_d <= 6)")  # wash rapat: celah ditutup maks 3px
    K = types.ModuleType("kit_rapat"); K.__file__ = "kit.py (salinan memori, celah 6px)"
    sys.modules["kit_rapat"] = K
    exec(compile(_ksrc, "kit.py", "exec"), K.__dict__)
    from sea_region import SEA_WASH_EP2

    kota = json.load(open(KOTA, encoding="utf-8"))
    bbox = kota[level]["mesopotamia"]["bbox"]
    lon0, lat0, lon1, lat1 = bbox
    z = 8 if level == "region" else 9
    crop_w = (lon1 - lon0) / 360 * (2 ** z) * 256
    clat = math.degrees(math.atan(math.sinh((merc(lat0) + merc(lat1)) / 2)))
    clon = (lon0 + lon1) / 2
    n = 2 ** z
    tx0 = int((lon0 + 180) / 360 * n) - 1
    tx1 = int((lon1 + 180) / 360 * n) + 1
    ty = lambda la: int((1 - merc(la) / math.pi) / 2 * n)
    ty0, ty1 = ty(lat1) - 1, ty(lat0) + 1
    mosaic = E.load_mosaic(z, tx0, tx1, ty0, ty1)
    view = E.View(z, tx0, ty0, mosaic, (clon, clat), crop_w)

    # wash cliopatria irisan 1258
    palette = {
        "Abbasid Caliphate": ((104, 162, 172), 0.68),
        "Mongol Empire": ((206, 152, 112), 0.45),
        "Zengid Dynasty": ((205, 140, 140), 0.65),   # wash Mosul (komponen utama saja)
        "Mamluk Sultanate": ((150, 160, 110), 0.50),
        "Sultanate of Rum": ((140, 150, 170), 0.50),
        "Armenian Kingdom of Cilicia": ((170, 140, 180), 0.50),
        "Principality of Antioch": ((190, 130, 150), 0.55),
        "County of Tripoli": ((190, 150, 130), 0.55),
        "Kingdom of Jerusalem": ((180, 160, 110), 0.55),
        "Kingdom of Cyprus": ((150, 170, 160), 0.50),
    }
    bb = box(lon0, lat0, lon1, lat1)
    washes = []
    for f in json.load(open(CLIO, encoding="utf-8"))["features"]:
        p = f["properties"]
        if p["Name"] not in palette:
            continue
        if not (p["FromYear"] <= 1258 <= p["ToYear"]):
            continue
        g = shape(f["geometry"])
        if p["Name"] == "Zengid Dynasty":
            g = max(g.geoms, key=lambda c: c.area)
        if p["Name"] == "Mamluk Sultanate":
            g = g.difference(box(33.5, 31.6, 60, 45))  # Suriah netral (Ayyubid)
        g = g.intersection(bb)
        g = g.buffer(-(0.025 if level == "region" else 0.013))
        if g.is_empty or g.area < 1e-4:
            continue
        col, dens = palette[p["Name"]]
        washes.append(dict(name=p["Name"], geom=g, color=col, dens=dens))
    seeds = ([(38, 34), (44, 34), (50, 33), (36, 32), (52, 30), (40, 37)]
             if level == "region" else [(44, 33), (46, 32), (48, 32), (42, 35)])
    feel = dict(K.FEEL_EP2)
    img, land, rel, fac = K.render_base(
        view, seeds, washes, gain=0.72, palette="beige", tint=0.85, sigma=0.9,
        contour=250, contour_alpha=0.52, coast_alpha=0.62,
        gradasi=dict(K.GRADASI_EP2, lebar_px=9.0, fill_tengah=0.20), feel=dict(feel, mott=0.26, tex=2.1, tint=0.22), sea_wash=dict(SEA_WASH_EP2))
    base = K.to_rgba(img)

    # sungai Natural Earth (shapefile polyline, parse manual)
    rivers = read_rivers(bbox)
    rl = Image.new("RGBA", base.size, (0, 0, 0, 0))
    rd = ImageDraw.Draw(rl)
    drawn = []
    for name, pts in rivers:
        px = [view.proj(lo, la) for lo, la in pts]
        px = [(float(x), float(y)) for x, y in px]
        if len(px) > 2:
            rd.line(px, fill=(74, 110, 140, 215), width=4, joint="curve")
            drawn.append(name)
    base.alpha_composite(rl)
    base.convert("RGB").save(f"{OUT}/base-{level}.png")
    meta = dict(level=level, bbox=bbox, z=z, crop_w_mosaic_px=round(crop_w, 1),
                k_downscale=round(view.k, 3), panel=[E.W, E.H],
                proj_sudut={k: [round(float(a), 2) for a in view.proj(*v)]
                            for k, v in {"NW": (lon0, lat1), "SE": (lon1, lat0)}.items()},
                proj_baghdad=[round(float(a), 2) for a in view.proj(44.36, 33.31)],
                washes=[w["name"] for w in washes], rivers=sorted(set(drawn)),
                relief=round(float(rel), 3))
    json.dump(meta, open(f"{OUT}/base-{level}.json", "w", encoding="utf-8"), indent=1)
    print(json.dumps(meta))


def read_rivers(bbox):
    """NE rivers shapefile -> [(name, [(lon,lat),...])] dalam bbox,
    sungai besar saja (scalerank<=6 atau nama kunci Mesopotamia)."""
    lon0, lat0, lon1, lat1 = bbox
    keep_names = {"Tigris", "Euphrates", "Karun", "Karkheh", "Orontes",
                  "Jordan", "Diyala", "Greater Zab", "Lesser Zab",
                  "Khabur", "Litani", "Ceyhan", "Seyhan"}
    with zipfile.ZipFile(RIVERS_ZIP) as zf:
        shp = zf.read("ne_10m_rivers_lake_centerlines.shp")
        dbf = zf.read("ne_10m_rivers_lake_centerlines.dbf")
    # dbf: header + field descriptors
    nrec = struct.unpack("<I", dbf[4:8])[0]
    hlen = struct.unpack("<H", dbf[8:10])[0]
    rlen = struct.unpack("<H", dbf[10:12])[0]
    fields, off = [], 32
    while dbf[off] != 0x0D:
        name = dbf[off:off + 11].split(b"\0")[0].decode()
        fields.append((name, dbf[off + 16]))
        off += 32
    recs = []
    for i in range(nrec):
        r = dbf[hlen + i * rlen: hlen + (i + 1) * rlen]
        vals, o = {}, 1
        for name, ln in fields:
            vals[name] = r[o:o + ln].decode("utf-8", "replace").split("\0")[0].strip()
            o += ln
        recs.append(vals)
    # shp: record polyline (type 3 / 13 / 23)
    out, pos, idx = [], 100, 0
    while pos < len(shp):
        rec_len = struct.unpack(">I", shp[pos + 4:pos + 8])[0] * 2
        body = shp[pos + 8: pos + 8 + rec_len]
        pos += 8 + rec_len
        vals = recs[idx] if idx < len(recs) else {}
        idx += 1
        if len(body) < 44:
            continue
        xmin, ymin, xmax, ymax = struct.unpack("<4d", body[4:36])
        if xmax < lon0 or xmin > lon1 or ymax < lat0 or ymin > lat1:
            continue
        name = vals.get("name") or vals.get("name_en") or ""
        try:
            rank = float(vals.get("scalerank") or 99)
        except ValueError:
            rank = 99
        if name not in keep_names and rank > 7:
            continue
        nparts, npts = struct.unpack("<2i", body[36:44])
        parts = struct.unpack(f"<{nparts}i", body[44:44 + 4 * nparts])
        poff = 44 + 4 * nparts
        pts = [struct.unpack("<2d", body[poff + 16 * i: poff + 16 * i + 16])
               for i in range(npts)]
        for j, s in enumerate(parts):
            e = parts[j + 1] if j + 1 < nparts else npts
            seg = pts[s:e]
            if len(seg) > 1:
                out.append((name, seg))
    return out


# ---------------------------------------------------------------- road layer
def bezier(p0, p1, bend, n=120):
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy) or 1
    cx, cy = mx - dy / L * bend * L, my + dx / L * bend * L
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * cx + t ** 2 * p1[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * cy + t ** 2 * p1[1])
            for t in (i / n for i in range(n + 1))]


def dashed(draw, pts, dash=16, gap=11, width=5, fill=SEPIA):
    dist_on, seg_left, prev, cur = True, dash, pts[0], pts[0]
    for p in pts[1:]:
        d = math.hypot(p[0] - prev[0], p[1] - prev[1])
        cur = prev
        while d > 0:
            step = min(d, seg_left)
            t = step / d
            nxt = (cur[0] + (p[0] - cur[0]) * t, cur[1] + (p[1] - cur[1]) * t)
            if dist_on:
                draw.line([cur, nxt], fill=fill, width=width)
                r = width / 2
                for q in (cur, nxt):
                    draw.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=fill)
            cur, d, seg_left = nxt, d - step, seg_left - step
            if seg_left <= 0:
                dist_on = not dist_on
                seg_left = dash if dist_on else gap
        prev = p


def road_layer(level, bbox, h, cities):
    from PIL import Image, ImageDraw, ImageFilter
    pos = {n: px_of(bbox, h, c[1], c[2]) for n, c in cities.items()}
    glow = Image.new("RGBA", (PANEL_W, h), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    paths = {}
    for kind in ("secondary", "main"):
        for i, (a, b) in enumerate(ROADS[level][kind]):
            bend = 0.09 if i % 2 == 0 else -0.07
            pts = bezier(pos[a], pos[b], bend)
            paths[(a, b)] = pts
            if kind == "main":
                gd.line(pts, fill=GLOW, width=22, joint="curve")
    road = Image.new("RGBA", (PANEL_W, h), (0, 0, 0, 0))
    road.alpha_composite(glow.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(road)
    for (a, b), pts in paths.items():
        main = (a, b) in ROADS[level]["main"]
        dashed(d, pts, dash=17 if main else 14, gap=11,
               width=5 if main else 4, fill=SEPIA if main else SEPIA_SOFT)
    # pin kota terkunci di node (pengganti lingkaran karangan)
    pins = {}
    for role, path in PIN.items():
        im = Image.open(path).convert("RGBA")
        bb = im.getchannel("A").getbbox()
        pins[role] = im.crop(bb)  # anchor = pusat disc
    used = {n for pair in ROADS[level]["main"] + ROADS[level]["secondary"] for n in pair}
    for name in used:
        role = cities[name][3]
        dia = PIN_PX[level][role]
        pin = pins[role].resize((dia, dia), Image.LANCZOS)
        x, y = pos[name]
        road.alpha_composite(pin, (round(x - dia / 2), round(y - dia / 2)))
    return road, pos, used


def labels(comp, level, pos, used, cities):
    from PIL import ImageDraw, ImageFont
    d = ImageDraw.Draw(comp)
    f_penting = ImageFont.truetype(FONT_SC, 44)
    f_cerita = ImageFont.truetype(FONT_IT, 52)
    f_tambahan = ImageFont.truetype(FONT_IT, 46)
    for name in used:
        role = cities[name][3]
        x, y = pos[name]
        dx, dy, anch = LABEL_OFF.get(name, (34, -8, "lm"))
        if role == "penting":
            d.text((x + dx, y + dy), name.upper(), font=f_penting, fill=INK,
                   anchor=anch, stroke_width=4, stroke_fill=HALO)
        else:
            d.text((x + dx, y + dy), name, font=f_cerita if role == "cerita" else f_tambahan,
                   fill=INK, anchor=anch, stroke_width=4, stroke_fill=HALO)



GEO = {
 "region": [("ANATOLIA",41.8,38.15,36),("SYRIA",38.6,34.6,40),("MESOPOTAMIA",43.2,32.2,44),
   ("PERSIA",50.5,35.6,44),("ARABIA",41.5,29.6,44),("ZAGROS MTS",48.6,33.9,30),
   ("TAURUS MTS",35.9,37.9,26),("Mediterranean Sea",34.6,35.2,34),("Caspian Sea",52.3,38.0,32),
   ("Persian Gulf",50.6,28.9,32),("Tigris",44.9,35.3,34),("Euphrates",41.2,35.0,34)],
 "tactical": [("MESOPOTAMIA",41.6,34.9,46),("SYRIAN DESERT",40.6,32.2,38),("ZAGROS MTS",47.8,34.6,34),
   ("KHUZESTAN",47.9,30.75,30),("Tigris",45.3,34.9,38),("Euphrates",43.4,33.4,38),
   ("Persian Gulf",49.2,30.4,34)],
}
def geo_labels(comp, level, bbox, h):
    from PIL import ImageDraw, ImageFont
    d = ImageDraw.Draw(comp)
    for txt, lon, lat, sz in GEO[level]:
        x, y = px_of(bbox, h, lon, lat)
        f = ImageFont.truetype(FONT_SC if txt.isupper() else FONT_IT, sz if txt.isupper() else sz+18)
        spaced = " ".join(txt) if txt.isupper() else txt
        d.text((x, y), spaced, font=f, fill=(96,72,44,185), anchor="mm",
               stroke_width=3, stroke_fill=(246,236,212,160))

def main():
    from PIL import Image, ImageDraw, ImageFont
    os.makedirs(OUT, exist_ok=True)
    kota = json.load(open(KOTA, encoding="utf-8"))
    panels = {}
    for level in ("region", "tactical"):
        bbox = kota[level]["mesopotamia"]["bbox"]
        h = panel_h(bbox)
        env = dict(os.environ, MAP_W=str(PANEL_W), MAP_H=str(h), MAP_S="1",
                   MAP_TILES=TILES, MAP_DATA="/tmp", MAP_OUT="/tmp/road-out")
        cmd = [sys.executable, "-X", "utf8", os.path.abspath(__file__), "--panel", level] if not os.path.exists(f"{OUT}/base-{level}.png") else [sys.executable, "-X", "utf8", "-c", "pass"]
        r = subprocess.run(cmd, env=env, capture_output=True, text=True, encoding="utf-8")
        print(level, r.stdout.strip()[-600:])
        if r.returncode != 0:
            print(r.stderr[-3000:]); sys.exit(1)
        cities = {c[0]: c for c in kota[level]["mesopotamia"]["kota"]}
        base = Image.open(f"{OUT}/base-{level}.png").convert("RGBA")
        assert base.size == (PANEL_W, h), (base.size, h)
        road, pos, used = road_layer(level, bbox, h, cities)
        road.save(f"{OUT}/road-{level}-alpha.png")
        print(level, "alpha sudut", [road.getpixel(p)[3] for p in
              [(0, 0), (road.width - 1, 0), (0, road.height - 1),
               (road.width - 1, road.height - 1)]],
              "Baghdad px", [round(v, 1) for v in pos["Baghdad"]])
        comp = base.copy()
        comp.alpha_composite(road)
        geo_labels(comp, level, bbox, h)
        labels(comp, level, pos, used, cities)
        panels[level] = comp.convert("RGB")

    pad, head, gap, leg = 40, 134, 84, 214
    W = PANEL_W + 2 * pad
    H = head + panels["region"].height + gap + panels["tactical"].height + leg + pad
    sheet = Image.new("RGB", (W, H), (243, 233, 211))
    d = ImageDraw.Draw(sheet)
    d.text((pad, 26), "ENVIRONMENT MAP — LEBIH RAPAT & BERTEKSTUR (REGION & TACTICAL)",
           font=ImageFont.truetype(FONT_SC, 52), fill=INK[:3])
    d.text((pad, 84), "Relief, kontur, mottling & tekstur kertas dikuatkan; sungai anak ditambah; label wilayah, laut, sungai & pegunungan mengisi ruang kosong",
           font=ImageFont.truetype(FONT_IT, 40), fill=(96, 72, 44))
    y = head
    for level, title in (("region", "A · REGION — RAPAT BERTEKSTUR"), ("tactical", "B · TACTICAL — RAPAT BERTEKSTUR")):
        sheet.paste(panels[level], (pad, y))
        d.rectangle([pad, y, pad + PANEL_W - 1, y + panels[level].height - 1],
                    outline=(120, 92, 58), width=3)
        d.text((pad + 20, y + 16), title, font=ImageFont.truetype(FONT_SC, 42),
               fill=INK[:3], stroke_width=5, stroke_fill=HALO[:3])
        y += panels[level].height + gap
    ly = y - gap + 36
    f = ImageFont.truetype(FONT_SC, 34)
    d.line([(pad, ly + 22), (pad + 200, ly + 22)], fill=(246, 220, 130), width=15)
    dashed(d, [(pad, ly + 22), (pad + 200, ly + 22)], dash=17, gap=11, width=5)
    d.text((pad + 226, ly), "RUTE UTAMA — GLOW KUNING PUCAT", font=f, fill=INK[:3])
    dashed(d, [(pad + 1020, ly + 22), (pad + 1220, ly + 22)], dash=14, gap=11, width=4,
           fill=SEPIA_SOFT)
    d.text((pad + 1246, ly), "ROAD SEKUNDER", font=f, fill=INK[:3])
    # legenda pin terkunci
    py = ly + 78
    for i, (role, txt) in enumerate((("penting", "PIN BESAR RING EMAS — KOTA PENTING"),
                                      ("cerita", "PIN SEDANG — KOTA CERITA"),
                                      ("tambahan", "PIN KECIL — KOTA TAMBAHAN"))):
        x = pad + i * 620
        pin = Image.open(PIN[role]).convert("RGBA")
        pin = pin.crop(pin.getchannel("A").getbbox()).resize((44, 44), Image.LANCZOS)
        sheet.paste(pin, (x, py), pin)
        d.text((x + 58, py + 6), txt, font=ImageFont.truetype(FONT_SC, 28), fill=INK[:3])
    d.text((pad, py + 66),
           "Pin kota terkunci city-pin · label Cormorant SC (penting) + Italianno (cerita/tambahan) · "
           "layer road alpha pisah · rute skematik antar kota terkunci, bukan klaim jalur historis persis",
           font=ImageFont.truetype(FONT_IT, 34), fill=(96, 72, 44))
    sheet.save(SHEET)
    print(SHEET, sheet.size)


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) > 2 and sys.argv[1] == "--panel":
        render_panel(sys.argv[2])
    else:
        main()
