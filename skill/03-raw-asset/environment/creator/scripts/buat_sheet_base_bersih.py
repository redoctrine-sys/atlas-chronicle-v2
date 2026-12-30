#!/usr/bin/env python3
# Ukuran pin sheet di script ini (53/25/18, 50/22/17) SUPERSEDED P1/E1 2026-12-28; aktif model_30s.SONNET_PIN_TINGGI 58/30/28/22. Script provenance sheet lama, bukan renderer aktif.
# PROVENANCE sheet opsi B SUPERSEDED §1L palet v4; jangan rerun produksi.
"""[LOCKED Skipper 2026-12-26 22:01 WIB "Opsi B kunci"] atas sheet
20261226-environment-base-bersih.png. Aturan kanonik:
creator/support/superseded.md §1E. Opsi A/C di bawah adalah arah uji
yang TIDAK dipilih (superseded oleh kunci B), dipertahankan di script
ini hanya sebagai provenance perbandingan sheet. Panel B jadi:
result/base-map/20261226-baghdad-environment-base-map-opsi-b-{region,tactical}.png.
Input render (DEM Terrarium, Cliopatria, rivers NE, script road/pin/
label sheet font-pin-kecil) masih di workspace produksi di luar repo;
plain base tier resmi §1D BELUM ADA — script ini bukan jalur tier resmi.

Skipper 2026-12-26: base wash terlalu mengotori map; tiga arah
disetujui dicoba. KOREKSI Skipper: yang dimaksud BASE MAP, bukan base
penanda wilayah. Jadi yang diuji perlakuan wash/tekstur BASE MAP
(tint darat beige, sea wash, tekstur kertas base); wash politik
penanda wilayah TIDAK diubah sama sekali di ketiga versi.

Basis sheet terakhir environment-font-pin-kecil (base dari
environment-wash-world-opacity): tint darat 0,595, sea wash opacity
0,525 (variasi/pooling 0,07, floor 0,385, ceil 0,644), tekstur kertas
tex 2,1x, mott 0,26, relief gain 0,72 sigma 0,9, kontur 250 alpha
0,52, pantai 0,62; wash politik gradasi 9px, fill tengah 0,20, celah
antarwilayah 6px, densitas puncak asli, inset poligon sama.

Tiga versi BASE MAP (usulan uji saat sheet dibuat; B kemudian
dikunci Skipper 2026-12-26 22:01 WIB, A/C tidak dipilih):
  A opacity wash base map turun lagi -30% relatif dari basis:
    tint darat 0,595 -> 0,417; sea wash 0,525 -> 0,368
    (variasi/pooling 0,07 -> 0,049, floor 0,385 -> 0,270,
     ceil 0,644 -> 0,451); tekstur kertas tetap 2,1x.
  B wash base map dirapatkan (pigmen/tekstur rapat terkendali,
    rata-rata sama basis supaya adil lawan A):
    tint 0,595 dan sea wash rata-rata 0,525 TETAP;
    variasi/pooling sea wash 0,07 -> 0,02, floor/ceil
    0,385/0,644 -> 0,46/0,59 (rapat di sekitar rata-rata);
    tekstur kertas 2,1 -> 1,0x; relief sigma 0,9 -> 1,8
    (shading lebih merata/halus, gain tetap 0,72).
  C base map polos: tint darat 0,595 -> 0 (darat = kertas
    parchment feel (244,239,226), ramp hypsometric mati);
    sea wash dimatikan (opacity/variasi/pooling/floor/ceil = 0,
    laut = kertas parchment sea-wash (246,224,182));
    tekstur kertas 2,1 -> 0x (sisa garis laid 0,004 bawaan
    engine tidak diskala amp, tetap ada sangat tipis);
    relief/kontur/sungai/garis pantai tetap sama.
Catatan jujur soal mott: di kit.render_base, mott (0,26) hanya
memodulasi alpha wash POLITIK, bukan tekstur base map; tekstur base
adalah paper_texture (tex). Karena wash politik tidak boleh diubah,
mott tetap 0,26 di A/B/C. Piksel wilayah politik tetap ikut sedikit
berubah karena base di bawahnya (alpha<1) berubah dan paper_texture
menimpa seluruh frame; parameter/alpha wash politiknya identik.

Tidak diubah: render dari sumber pada skala panel (bukan crop-zoom
PNG world map), road putus-putus sepia region/tactical, pin kota
terkunci city-pin ukuran sheet terakhir (region 53/25/18, tactical
50/22/17), font Cormorant SC + Italianno dynamic, label
negara/kota/sungai "Tigris R."/"Euphrates R."/laut berombak/
geografi/pegunungan, posisi kota data koordinat terkunci. Road,
pin, dan label diimpor apa adanya dari script sheet terakhir
(environment-font-pin-kecil/creator/buat-sheet.py) supaya identik.
Panel tactical di sheet = versi B (rekomendasi paling bersih tapi
darat/laut/wilayah tetap terbaca); panel tactical C juga dirender
ke result/ untuk perbandingan.

Sumber render sama pipeline sheet sebelumnya (di luar repo):
DEM Terrarium cache produksi-1258, Cliopatria irisan 1258,
Natural Earth rivers produksi-1204, engine/kit clone bersih
atlas-v2 (celah wash politik 6px lewat salinan memori kit seperti
sheet sebelumnya; repo tidak diubah).

Jalankan dengan venv engine:
  ~/workspace/tes-engine-blok1-20261216/venv/bin/python buat-sheet.py
"""
import importlib.util, json, math, os, struct, subprocess, sys, zipfile

HOME = os.path.expanduser("~")
CLONE = f"{HOME}/workspace/atlas-v2-clone-bersih"
SKILL = f"{CLONE}/skill"
KOTA = f"{SKILL}/03-raw-asset/environment/result/kota/20261226-umum-environment-kota-koordinat-zoom-kontinu.json"
FONT_SC = f"{SKILL}/03-raw-asset/typography/result/font/cormorant-sc/CormorantSC-SemiBold.ttf"
FONT_IT = f"{SKILL}/03-raw-asset/typography/result/font/italianno/Italianno-Regular.ttf"
TILES = f"{HOME}/workspace/produksi-1258/assets-ep2-20261223/terrarium"
CLIO = f"{HOME}/workspace/produksi-1258/assets-ep2-20261223/peta/cliopatria.geojson"
RIVERS_ZIP = f"{HOME}/workspace/produksi-1204/peta/regional/ne_10m_rivers_lake_centerlines.zip"
OUT = f"{HOME}/workspace/your_files/environment-base-bersih/result"
SHEET = f"{HOME}/workspace/your_files/20261226-environment-base-bersih.png"
PANEL_W = 1840
INK = (62, 44, 28, 255)
HALO = (246, 236, 212, 215)

# Parameter BASE MAP per versi; semua parameter lain identik basis.
VARIANTS = {
    "a": dict(tint=0.417, sigma=0.9, tex=2.1,
              sea=dict(opacity=0.368, variasi=0.049, pooling=0.049,
                       floor=0.270, ceil=0.451)),
    "b": dict(tint=0.595, sigma=1.8, tex=1.0,
              sea=dict(opacity=0.525, variasi=0.02, pooling=0.02,
                       floor=0.46, ceil=0.59)),
    "c": dict(tint=0.0, sigma=0.9, tex=0.0,
              sea=dict(opacity=0.0, variasi=0.0, pooling=0.0,
                       floor=0.0, ceil=0.0)),
}
TITLES = {
    "a": ("A · REGION — BASE MAP: OPACITY WASH BASE MAP TURUN LAGI -30%",
          "tint darat 0,595→0,417 · sea wash 0,525→0,368 (variasi/pooling 0,07→0,049, "
          "floor/ceil 0,385/0,644→0,270/0,451) · tekstur kertas tetap 2,1×"),
    "b": ("B · REGION — BASE MAP: WASH BASE MAP DIRAPATKAN",
          "tint 0,595 & sea wash rata-rata 0,525 tetap · variasi/pooling sea 0,07→0,02, "
          "floor/ceil→0,46/0,59 · tekstur kertas 2,1→1,0× · relief sigma 0,9→1,8"),
    "c": ("C · REGION — BASE MAP POLOS",
          "tint darat 0,595→0 · sea wash dimatikan (opacity 0, laut = kertas parchment) · "
          "tekstur kertas 2,1→0× · relief/kontur/sungai/pantai tetap"),
    "b-tactical": ("B · TACTICAL — BASE MAP DIRAPATKAN (VERSI REKOMENDASI, SKALA ~1000 KM)",
                   "parameter base map sama persis panel B region · wash politik tetap tidak diubah"),
}


def merc(lat):
    return math.asinh(math.tan(math.radians(lat)))


def panel_h(bbox):
    lon0, lat0, lon1, lat1 = bbox
    return round(PANEL_W * (merc(lat1) - merc(lat0)) / math.radians(lon1 - lon0))


# ---------------------------------------------------------------- panel base
def render_panel(level, variant):
    """Subprocess: env MAP_W/H sudah diset parent. Render base dari
    DEM+vector; hanya parameter base map VARIANTS yang beda."""
    for p in (f"{SKILL}/05-video-creator/scene/creator/scripts",
              f"{SKILL}/03-raw-asset/environment/creator/scripts",
              f"{SKILL}/05-video-creator/effects/creator/scripts"):
        sys.path.insert(0, p)
    from PIL import Image, ImageDraw
    from shapely.geometry import shape, box
    import engine as E
    import types
    _ksrc = open(f"{SKILL}/05-video-creator/scene/creator/scripts/kit.py", encoding="utf-8").read()
    assert "(_d <= 10)" in _ksrc
    _ksrc = _ksrc.replace("(_d <= 10)", "(_d <= 6)")  # celah wash politik 6px, sama basis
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

    # wash politik: palette/densitas/inset IDENTIK basis sheet terakhir
    palette = {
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
            g = g.difference(box(33.5, 31.6, 60, 45))
        g = g.intersection(bb)
        g = g.buffer(-(0.025 if level == "region" else 0.013))
        if g.is_empty or g.area < 1e-4:
            continue
        col, dens = palette[p["Name"]]
        washes.append(dict(name=p["Name"], geom=g, color=col, dens=dens))
    seeds = ([(38, 34), (44, 34), (50, 33), (36, 32), (52, 30), (40, 37)]
             if level == "region" else [(44, 33), (46, 32), (48, 32), (42, 35)])
    v = VARIANTS[variant]
    feel = dict(K.FEEL_EP2)
    img, land, rel, fac = K.render_base(
        view, seeds, washes, gain=0.72, palette="beige", tint=v["tint"],
        sigma=v["sigma"], contour=250, contour_alpha=0.52, coast_alpha=0.62,
        gradasi=dict(K.GRADASI_EP2, lebar_px=9.0, fill_tengah=0.20),
        feel=dict(feel, mott=0.26, tex=v["tex"], tint=0.22),
        sea_wash=dict(SEA_WASH_EP2, **v["sea"]))
    base = K.to_rgba(img)

    rivers = read_rivers(bbox)
    rl = Image.new("RGBA", base.size, (0, 0, 0, 0))
    rd = ImageDraw.Draw(rl)
    drawn = []
    for name, pts in rivers:
        px = [(float(x), float(y)) for x, y in (view.proj(lo, la) for lo, la in pts)]
        if len(px) > 2:
            rd.line(px, fill=(74, 110, 140, 215), width=4, joint="curve")
            drawn.append(name)
    base.alpha_composite(rl)
    base.convert("RGB").save(f"{OUT}/base-{variant}-{level}.png")
    meta = dict(level=level, variant=variant, bbox=bbox, z=z,
                panel=[E.W, E.H],
                base_map=dict(tint=v["tint"], sigma=v["sigma"], tex=v["tex"],
                              sea_wash=v["sea"], mott=0.26, gain=0.72,
                              contour=250, contour_alpha=0.52, coast_alpha=0.62),
                wash_politik=dict(gradasi_px=9.0, fill_tengah=0.20,
                                  celah_px=6, densitas="asli basis"),
                proj_baghdad=[round(float(a), 2) for a in view.proj(44.36, 33.31)],
                washes=[w["name"] for w in washes],
                rivers=sorted(set(drawn)), relief=round(float(rel), 3))
    json.dump(meta, open(f"{OUT}/base-{variant}-{level}.json", "w", encoding="utf-8"), indent=1)
    print(level, variant, "relief", meta["relief"], "baghdad", meta["proj_baghdad"])


def read_rivers(bbox):
    """NE rivers shapefile -> [(name, [(lon,lat),...])] dalam bbox
    (sama persis pipeline sheet sebelumnya)."""
    lon0, lat0, lon1, lat1 = bbox
    keep_names = {"Tigris", "Euphrates", "Karun", "Karkheh", "Orontes",
                  "Jordan", "Diyala", "Greater Zab", "Lesser Zab",
                  "Khabur", "Litani", "Ceyhan", "Seyhan"}
    with zipfile.ZipFile(RIVERS_ZIP) as zf:
        shp = zf.read("ne_10m_rivers_lake_centerlines.shp")
        dbf = zf.read("ne_10m_rivers_lake_centerlines.dbf")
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


def load_fpk():
    """Road/pin/label sheet terakhir, diimpor apa adanya."""
    path = f"{HOME}/workspace/your_files/environment-font-pin-kecil/creator/buat-sheet.py"
    spec = importlib.util.spec_from_file_location("fpk", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    from PIL import Image, ImageDraw, ImageFont
    os.makedirs(OUT, exist_ok=True)
    kota = json.load(open(KOTA, encoding="utf-8"))
    jobs = [("region", "a"), ("region", "b"), ("region", "c"),
            ("tactical", "b"), ("tactical", "c")]
    for level, variant in jobs:
        bbox = kota[level]["mesopotamia"]["bbox"]
        h = panel_h(bbox)
        env = dict(os.environ, MAP_W=str(PANEL_W), MAP_H=str(h), MAP_S="1",
                   MAP_TILES=TILES, MAP_DATA="/tmp", MAP_OUT="/tmp/road-out")
        r = subprocess.run([sys.executable, "-X", "utf8", os.path.abspath(__file__),
                            "--panel", level, variant],
                           env=env, capture_output=True, text=True, encoding="utf-8")
        print(level, variant, r.stdout.strip()[-300:])
        if r.returncode != 0:
            print(r.stderr[-3000:]); sys.exit(1)

    fpk = load_fpk()
    panels = {}
    for level, variant in jobs:
        bbox = kota[level]["mesopotamia"]["bbox"]
        h = panel_h(bbox)
        cities = {c[0]: c for c in kota[level]["mesopotamia"]["kota"]}
        base = Image.open(f"{OUT}/base-{variant}-{level}.png").convert("RGBA")
        assert base.size == (PANEL_W, h), (base.size, h)
        road, pos, used = fpk.road_layer(level, bbox, h, cities)
        if variant == "b":  # layer road sama untuk semua versi; simpan sekali
            road.save(f"{OUT}/road-{level}-alpha.png")
            print(level, "alpha sudut road", [road.getpixel(p)[3] for p in
                  [(0, 0), (road.width - 1, 0), (0, road.height - 1),
                   (road.width - 1, road.height - 1)]],
                  "Baghdad px", [round(v, 1) for v in pos["Baghdad"]])
        comp = base.copy()
        comp.alpha_composite(road)
        fpk.map_labels(comp, level, bbox, h)
        fpk.city_labels(comp, level, pos, used, cities)
        panels[(level, variant)] = comp.convert("RGB")
        panels[(level, variant)].save(f"{OUT}/panel-{variant}-{level}.png")

    order = [("region", "a", "a"), ("region", "b", "b"),
             ("region", "c", "c"), ("tactical", "b", "b-tactical")]
    pad, head, strip, gap, leg = 40, 196, 96, 40, 330
    W = PANEL_W + 2 * pad
    H = head + sum(strip + panels[(lv, v)].height + gap for lv, v, _ in order) + leg + pad
    sheet = Image.new("RGB", (W, H), (243, 233, 211))
    d = ImageDraw.Draw(sheet)
    d.text((pad, 24), "ENVIRONMENT MAP — BASE MAP BERSIH: TIGA ARAH",
           font=ImageFont.truetype(FONT_SC, 52), fill=INK[:3])
    d.text((pad, 88), "Yang diuji wash/tekstur BASE MAP (tint darat, sea wash, tekstur kertas) — "
                      "wash politik penanda wilayah tidak diubah",
           font=ImageFont.truetype(FONT_IT, 40), fill=(96, 72, 44))
    d.text((pad, 138), "Basis sheet font-pin-kecil: tint darat 0,595 · sea wash 0,525 · tekstur kertas 2,1× · "
                       "frame region yang sama untuk A/B/C",
           font=ImageFont.truetype(FONT_IT, 40), fill=(96, 72, 44))
    y = head
    for level, variant, key in order:
        title, sub = TITLES[key]
        d.text((pad + 4, y + 2), title, font=ImageFont.truetype(FONT_SC, 41), fill=INK[:3])
        d.text((pad + 4, y + 50), sub, font=ImageFont.truetype(FONT_IT, 36), fill=(96, 72, 44))
        y += strip
        sheet.paste(panels[(level, variant)], (pad, y))
        d.rectangle([pad, y, pad + PANEL_W - 1, y + panels[(level, variant)].height - 1],
                    outline=(120, 92, 58), width=3)
        y += panels[(level, variant)].height + gap
    ly = y - gap + 30
    f = ImageFont.truetype(FONT_SC, 34)
    d.line([(pad, ly + 22), (pad + 200, ly + 22)], fill=(246, 220, 130), width=15)
    fpk.dashed(d, [(pad, ly + 22), (pad + 200, ly + 22)], dash=17, gap=11, width=5)
    d.text((pad + 226, ly), "RUTE UTAMA — GLOW KUNING PUCAT", font=f, fill=INK[:3])
    fpk.dashed(d, [(pad + 1020, ly + 22), (pad + 1220, ly + 22)], dash=14, gap=11,
               width=4, fill=fpk.SEPIA_SOFT)
    d.text((pad + 1246, ly), "ROAD SEKUNDER", font=f, fill=INK[:3])
    notes = [
        "Wash politik penanda wilayah TIDAK diubah di A/B/C: gradasi 9px, fill tengah 0,20, celah 6px, densitas puncak asli;",
        "pikselnya ikut berubah hanya karena base map di bawahnya berubah. mott 0,26 tetap: di kit ia hanya memodulasi",
        "alpha wash politik, bukan tekstur base map (tekstur base = paper_texture/tex).",
        "Road putus-putus sepia, pin city-pin terkunci (region 53/25/18, tactical 50/22/17), font Cormorant SC + Italianno,",
        "label negara/kota/sungai/laut/geografi/pegunungan dan posisi kota sama persis sheet font-pin-kecil.",
        "Render dari sumber (DEM+vector) pada skala panel, bukan crop-zoom PNG world map · rute skematik · opsi B dikunci Skipper 2026-12-26 22:01 WIB.",
    ]
    ny = ly + 72
    for line in notes:
        d.text((pad, ny), line, font=ImageFont.truetype(FONT_IT, 35), fill=(96, 72, 44))
        ny += 44
    sheet.save(SHEET)
    print(SHEET, sheet.size)


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) > 3 and sys.argv[1] == "--panel":
        render_panel(sys.argv[2], sys.argv[3])
    else:
        main()
