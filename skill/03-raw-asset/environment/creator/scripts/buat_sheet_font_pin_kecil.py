#!/usr/bin/env python3
# Ukuran pin sheet di script ini (53/25/18, 50/22/17) SUPERSEDED P1/E1 2026-12-28; aktif model_30s.SONNET_PIN_TINGGI 58/30/28/22. Script provenance sheet lama, bukan renderer aktif.
"""Skipper 2026-12-26 21:52 WIB menyetujui usulan font style map
("Boleh terapkan") + pin kota SEMUA dikecilkan 30% lagi; 21:53 WIB
label bukit/pegunungan wajib tampil jelas kedua panel searah bentang.

Adaptasi dari environment-wash-world-opacity/creator/buat-sheet.py.
Base PNG hasil render-dari-sumber dipakai ulang APA ADANYA (tidak
render ulang, tidak crop-zoom world map):
  environment-wash-world-opacity/result/base-{region,tactical}.png
(wash base world opacity -30%, wash politik revert, map rapat
bertekstur). Font style dari usulan environment-font-style-map
(dynamic size — diterapkan atas persetujuan Skipper 21:52
"Boleh terapkan"; aturan kanonik environment-rules.md §1H):
  negara   Cormorant SC SemiBold track 18% sepia (74,58,40) a235
           40px region (~2000km) / 44px tactical (~1000km)
  kota besar (Baghdad) Cormorant SC SemiBold ink (62,44,28) halo 3px
           40 / 44
  kota cerita Italianno ink halo 3px 52 / 56
  kota tambahan Italianno sepia (96,72,44) a225 halo 3px 46 / 50
  sungai   Italianno biru (70,110,140) a245 "Nama R." 40 / 46,
           rotasi mengikuti alur, hanya bila garis sungai ada
  laut     Cormorant SC Medium track 35% biru (70,105,125) 32 / 36,
           2 garis ombak a<=150 sejajar, footprint wajib di air
  geografi + pegunungan/bukit Cormorant SC Medium track 25%
           sepia (120,95,60) a185 26 / 30, pegunungan rotasi
           searah sumbu bentang
Pin kota SEMUA -30% dari sheet sebelumnya (aset pin terkunci
city-pin tidak diubah, hanya ukuran tampil):
  region   penting 76->53, cerita 35->25, tambahan 25->18
  tactical penting 72->50, cerita 32->22, tambahan 24->17
Offset label kota didekatkan sebanding pin yang mengecil.
Road dashed region/tactical tetap; layer road alpha pisah di
result/, alpha sudut terverifikasi 0.

Label yang dihilangkan karena tidak muat tanpa tabrakan/keluar
wilayah/air (jujur, bukan lupa): negara minor region (Sultanate of
Rum, Armenian Cilicia, Antioch, Tripoli, Kingdom of Jerusalem,
Cyprus — wilayah tampil terlalu kecil untuk label 40px), Mamluk di
tactical (hanya serpihan sudut SW), MEDITERRANEAN SEA (air tampil
terlalu sempit untuk footprint teks di air), PERSIAN GULF di
tactical (hanya serpihan air sudut SE). MESOPOTAMIA geografi
dibuang kedua panel (dobel label negara Abbasid/Zengid).
"""
import json, math, os, sys

HOME = os.path.expanduser("~")
CLONE = f"{HOME}/workspace/atlas-v2-clone-bersih"
SKILL = f"{CLONE}/skill"
KOTA = f"{SKILL}/03-raw-asset/environment/result/kota/20261226-umum-environment-kota-koordinat-zoom-kontinu.json"
PIN = {
    "penting": f"{SKILL}/03-raw-asset/city-pin/result/20261226-umum-city-pin-pin-kota-bulat-generatif-alpha-besar.png",
    "cerita": f"{SKILL}/03-raw-asset/city-pin/result/20261226-umum-city-pin-pin-kota-bulat-generatif-alpha-sedang.png",
    "tambahan": f"{SKILL}/03-raw-asset/city-pin/result/20261226-umum-city-pin-pin-kota-bulat-generatif-alpha-kecil.png",
}
FONTDIR = f"{SKILL}/03-raw-asset/typography/result/font"
FONT_SC = f"{FONTDIR}/cormorant-sc/CormorantSC-SemiBold.ttf"
FONT_SCM = f"{FONTDIR}/cormorant-sc/CormorantSC-Medium.ttf"
FONT_IT = f"{FONTDIR}/italianno/Italianno-Regular.ttf"
BASE = f"{HOME}/workspace/your_files/environment-wash-world-opacity/result"
OUT = f"{HOME}/workspace/your_files/environment-font-pin-kecil/result"
SHEET = f"{HOME}/workspace/your_files/20261226-environment-font-pin-kecil.png"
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
# dx, dy, anchor label kota — didekatkan sebanding pin -30%
# (jarak tepi pin -> teks ~8px, sebelumnya ~8px dari pin yang lebih besar)
LABEL_OFF = {
    "Baghdad": (34, -4, "lm"), "Mosul": (20, -7, "lm"), "Aleppo": (-16, -9, "rm"),
    "Damascus": (-20, 1, "rm"), "Basra": (20, 4, "lm"), "Isfahan": (20, -7, "lm"),
    "Jerusalem": (16, 7, "lm"), "Edessa": (0, -20, "mm"), "Maragheh": (16, -10, "lm"),
    "Kermanshah": (-16, -5, "rm"), "Shiraz": (16, 5, "lm"),
    "Kirkuk": (20, -8, "lm"), "Tikrit": (-20, -7, "rm"), "Samarra": (-20, 4, "rm"),
    "Kut": (20, 8, "lm"), "Wasit": (20, 9, "lm"), "Amarah": (20, 7, "lm"),
    "Hillah": (20, 1, "lm"), "Karbala": (-20, -12, "rm"), "Kufa": (20, 3, "lm"),
    "Najaf": (-19, 26, "rm"), "Ilam": (20, -10, "lm"), "Ahvaz": (20, 9, "lm"),
    "Shushtar": (-20, -5, "rm"), "Dezful": (20, -13, "lm"),
}
# Kermanshah tactical = kota cerita (pin 22) -> offset cerita
LABEL_OFF_TACTICAL = {"Kermanshah": (20, -5, "lm")}
PIN_PX = {  # SEMUA -30% dari sheet wash-world-opacity
    "region": {"penting": 53, "cerita": 25, "tambahan": 18},    # sebelum 76/35/25
    "tactical": {"penting": 50, "cerita": 22, "tambahan": 17},  # sebelum 72/32/24
}
# ukuran font per level: region ~2000km, tactical ~1000km
FS = {
    "region": dict(negara=40, besar=40, cerita=52, tambahan=46, sungai=40, laut=32, geo=26),
    "tactical": dict(negara=44, besar=44, cerita=56, tambahan=50, sungai=46, laut=36, geo=30),
}
INK = (62, 44, 28, 255)
SEPIA = (74, 55, 35, 255)          # road utama (tetap)
SEPIA_SOFT = (96, 72, 44, 235)     # road sekunder (tetap)
GLOW = (250, 226, 140, 170)
HALO = (246, 236, 212, 215)
C_NEGARA = (74, 58, 40, 235)
C_TAMBAHAN = (96, 72, 44, 225)
C_SUNGAI = (70, 110, 140, 245)
C_LAUT = (70, 105, 125, 255)
C_GEO = (120, 95, 60, 185)


def merc(lat):
    return math.asinh(math.tan(math.radians(lat)))


def panel_h(bbox):
    lon0, lat0, lon1, lat1 = bbox
    return round(PANEL_W * (merc(lat1) - merc(lat0)) / math.radians(lon1 - lon0))


def px_of(bbox, h, lon, lat):
    lon0, lat0, lon1, lat1 = bbox
    return ((lon - lon0) / (lon1 - lon0) * PANEL_W,
            (merc(lat1) - merc(lat)) / (merc(lat1) - merc(lat0)) * h)


# ---------------------------------------------------------------- teks
def tracked_width(draw, text, font, tracking):
    return sum(draw.textlength(c, font=font) for c in text) + tracking * (len(text) - 1)


def text_layer(text, font_path, size, fill, tracking_pct=0.0, halo=0,
               halo_fill=(246, 239, 222, 160), waves=False):
    """Render teks (tracking % ukuran font) ke layer transparan,
    opsional 2 garis ombak sejajar di bawah teks (laut)."""
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.truetype(font_path, size)
    tracking = tracking_pct * size
    probe = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    w = math.ceil(tracked_width(probe, text, font, tracking)) + 2 * (halo + 4)
    h = math.ceil(size * (1.9 if waves else 1.45)) + 2 * (halo + 4)
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x = halo + 4
    y = halo + 4
    for c in text:
        d.text((x, y), c, font=font, fill=fill,
               stroke_width=halo, stroke_fill=halo_fill if halo else None)
        x += d.textlength(c, font=font) + tracking
    if waves:
        tw = w - 2 * (halo + 4)
        for i, dy in enumerate((size * 1.28, size * 1.58)):
            pts = []
            for j in range(61):
                t = j / 60
                pts.append((halo + 4 + tw * (0.14 + 0.72 * t),
                            y + dy + math.sin(t * math.pi * 6 + i * 1.1) * 3.2))
            d.line(pts, fill=C_LAUT[:3] + (150,), width=3, joint="curve")
    return layer


def paste_center(comp, layer, cx, cy, angle=0.0):
    """angle derajat searah jarum jam di layar (positif = teks miring
    turun ke kanan, mengikuti bentang NW->SE). PIL rotate CCW."""
    if angle:
        layer = layer.rotate(-angle, expand=True, resample=3)  # BICUBIC
    comp.alpha_composite(layer, (round(cx - layer.width / 2),
                                 round(cy - layer.height / 2)))


def label_at(comp, bbox, h, text, lon, lat, font_path, size, fill,
             tracking_pct=0.0, halo=0, angle=0.0, waves=False):
    x, y = px_of(bbox, h, lon, lat)
    paste_center(comp, text_layer(text, font_path, size, fill,
                                  tracking_pct, halo, waves=waves), x, y, angle)


# label per panel: (teks, lon, lat, sudut layar derajat)
NEGARA = {
    "region": [("ABBASID CALIPHATE", 45.2, 31.55, 0),
               ("MONGOL EMPIRE", 52.8, 35.25, 0),
               ("MAMLUK SULTANATE", 36.25, 29.25, 0),
               ("ZENGID", 40.7, 35.42, 0)],
    "tactical": [("ABBASID CALIPHATE", 45.0, 31.12, 0),
                 ("MONGOL EMPIRE", 47.95, 36.02, 0),
                 ("ZENGID", 41.3, 35.25, 0)],
}
GEO = {  # geografi umum
    "region": [("ANATOLIA", 41.8, 38.2, 0), ("SYRIA", 38.55, 34.55, 0),
               ("PERSIA", 53.6, 30.85, 0), ("ARABIA", 41.5, 29.55, 0)],
    "tactical": [("SYRIAN DESERT", 40.55, 32.15, 0),
                 ("KHUZESTAN", 47.85, 30.72, 0)],
}
GUNUNG = {  # pegunungan/bukit, rotasi searah sumbu bentang
    "region": [("ZAGROS MTS.", 49.55, 34.05, 38),
               ("TAURUS MTS.", 36.45, 37.85, -6)],
    "tactical": [("ZAGROS MTS.", 48.35, 35.32, 42),
                 ("HAMRIN HILLS", 45.6, 34.72, 45),
                 ("SINJAR MTS.", 41.95, 36.22, 0)],
}
SUNGAI = {  # hanya sungai yang garisnya ada di base
    "region": [("Tigris R.", 45.12, 35.62, 52),
               ("Euphrates R.", 40.85, 34.82, 40)],
    "tactical": [("Tigris R.", 44.12, 34.88, 55),
                 ("Euphrates R.", 43.28, 33.02, 35)],
}
LAUT = {  # footprint wajib di air; Mediterranean & gulf tactical tidak muat
    "region": [("CASPIAN SEA", 53.15, 38.18, 0),
               ("PERSIAN GULF", 50.12, 28.92, 28)],
    "tactical": [],
}


# ---------------------------------------------------------------- road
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
    pins = {}
    for role, path in PIN.items():
        im = Image.open(path).convert("RGBA")
        pins[role] = im.crop(im.getchannel("A").getbbox())
    used = {n for pair in ROADS[level]["main"] + ROADS[level]["secondary"] for n in pair}
    for name in used:
        role = cities[name][3]
        dia = PIN_PX[level][role]
        pin = pins[role].resize((dia, dia), Image.LANCZOS)
        x, y = pos[name]
        road.alpha_composite(pin, (round(x - dia / 2), round(y - dia / 2)))
    return road, pos, used


def city_labels(comp, level, pos, used, cities):
    from PIL import ImageDraw, ImageFont
    d = ImageDraw.Draw(comp)
    fs = FS[level]
    f_besar = ImageFont.truetype(FONT_SC, fs["besar"])
    f_cerita = ImageFont.truetype(FONT_IT, fs["cerita"])
    f_tambahan = ImageFont.truetype(FONT_IT, fs["tambahan"])
    offs = dict(LABEL_OFF)
    if level == "tactical":
        offs.update(LABEL_OFF_TACTICAL)
    for name in used:
        role = cities[name][3]
        x, y = pos[name]
        dx, dy, anch = offs.get(name, (20, -6, "lm"))
        if role == "penting":
            # BAGHDAD tracking 2px (spesimen usulan), halo kertas 3px
            layer = text_layer(name.upper(), FONT_SC, fs["besar"], INK,
                               tracking_pct=2 / fs["besar"], halo=3,
                               halo_fill=HALO)
            # anchor lm: kiri-tengah layer di (x+dx, y+dy)
            comp.alpha_composite(layer, (round(x + dx - 7),
                                         round(y + dy - layer.height / 2)))
        elif role == "cerita":
            d.text((x + dx, y + dy), name, font=f_cerita, fill=INK,
                   anchor=anch, stroke_width=3, stroke_fill=HALO)
        else:
            d.text((x + dx, y + dy), name, font=f_tambahan, fill=C_TAMBAHAN,
                   anchor=anch, stroke_width=3, stroke_fill=HALO)


def map_labels(comp, level, bbox, h):
    fs = FS[level]
    for txt, lon, lat, ang in LAUT[level]:
        label_at(comp, bbox, h, txt, lon, lat, FONT_SCM, fs["laut"],
                 C_LAUT, tracking_pct=0.35, halo=2, angle=ang, waves=True)
    for txt, lon, lat, ang in GEO[level] + GUNUNG[level]:
        label_at(comp, bbox, h, txt, lon, lat, FONT_SCM, fs["geo"],
                 C_GEO, tracking_pct=0.25, halo=2, angle=ang)
    for txt, lon, lat, ang in NEGARA[level]:
        label_at(comp, bbox, h, txt, lon, lat, FONT_SC, fs["negara"],
                 C_NEGARA, tracking_pct=0.18, halo=2, angle=ang)
    for txt, lon, lat, ang in SUNGAI[level]:
        label_at(comp, bbox, h, txt, lon, lat, FONT_IT, fs["sungai"],
                 C_SUNGAI, halo=2, angle=ang)


def main():
    from PIL import Image, ImageDraw, ImageFont
    os.makedirs(OUT, exist_ok=True)
    kota = json.load(open(KOTA, encoding="utf-8"))
    panels = {}
    for level in ("region", "tactical"):
        bbox = kota[level]["mesopotamia"]["bbox"]
        h = panel_h(bbox)
        cities = {c[0]: c for c in kota[level]["mesopotamia"]["kota"]}
        base = Image.open(f"{BASE}/base-{level}.png").convert("RGBA")
        assert base.size == (PANEL_W, h), (base.size, h)
        road, pos, used = road_layer(level, bbox, h, cities)
        road.save(f"{OUT}/road-{level}-alpha.png")
        print(level, "alpha sudut road", [road.getpixel(p)[3] for p in
              [(0, 0), (road.width - 1, 0), (0, road.height - 1),
               (road.width - 1, road.height - 1)]],
              "pin", PIN_PX[level], "font", FS[level])
        comp = base.copy()
        comp.alpha_composite(road)
        map_labels(comp, level, bbox, h)
        city_labels(comp, level, pos, used, cities)
        panels[level] = comp.convert("RGB")
        panels[level].save(f"{OUT}/panel-{level}.png")

    pad, head, gap, leg = 40, 140, 84, 268
    W = PANEL_W + 2 * pad
    H = head + panels["region"].height + gap + panels["tactical"].height + leg + pad
    sheet = Image.new("RGB", (W, H), (243, 233, 211))
    d = ImageDraw.Draw(sheet)
    d.text((pad, 24), "ENVIRONMENT MAP — FONT STYLE DITERAPKAN + PIN KOTA -30%",
           font=ImageFont.truetype(FONT_SC, 50), fill=INK[:3])
    d.text((pad, 86), "Persetujuan Skipper 2026-12-26 21:52 WIB · base wash world opacity -30% apa adanya · "
                      "angka dynamic size usulan yang diterapkan, belum dikunci",
           font=ImageFont.truetype(FONT_IT, 38), fill=(96, 72, 44))
    y = head
    for level, title in (("region", "A · REGION (~2000 KM) — FONT STYLE + PIN -30%"),
                         ("tactical", "B · TACTICAL (~1000 KM) — FONT STYLE + PIN -30%")):
        sheet.paste(panels[level], (pad, y))
        d.rectangle([pad, y, pad + PANEL_W - 1, y + panels[level].height - 1],
                    outline=(120, 92, 58), width=3)
        d.text((pad + 20, y + 16), title, font=ImageFont.truetype(FONT_SC, 42),
               fill=INK[:3], stroke_width=5, stroke_fill=HALO[:3])
        y += panels[level].height + gap
    ly = y - gap + 34
    f = ImageFont.truetype(FONT_SC, 34)
    d.line([(pad, ly + 22), (pad + 200, ly + 22)], fill=(246, 220, 130), width=15)
    dashed(d, [(pad, ly + 22), (pad + 200, ly + 22)], dash=17, gap=11, width=5)
    d.text((pad + 226, ly), "RUTE UTAMA — GLOW KUNING PUCAT", font=f, fill=INK[:3])
    dashed(d, [(pad + 1020, ly + 22), (pad + 1220, ly + 22)], dash=14, gap=11, width=4,
           fill=SEPIA_SOFT)
    d.text((pad + 1246, ly), "ROAD SEKUNDER", font=f, fill=INK[:3])
    # legenda pin: contoh ukuran tampil region; tactical disebut di teks
    py = ly + 72
    for i, (role, txt) in enumerate((
            ("penting", "PIN BESAR — PENTING 53 (TACT. 50)"),
            ("cerita", "PIN SEDANG — CERITA 25 (TACT. 22)"),
            ("tambahan", "PIN KECIL — TAMBAHAN 18 (TACT. 17)"))):
        x = pad + i * 620
        dia = PIN_PX["region"][role]
        pin = Image.open(PIN[role]).convert("RGBA")
        pin = pin.crop(pin.getchannel("A").getbbox()).resize((dia, dia), Image.LANCZOS)
        sheet.paste(pin, (x, py + (53 - dia) // 2), pin)
        d.text((x + 66, py + 12), txt, font=ImageFont.truetype(FONT_SC, 27), fill=INK[:3])
    d.text((pad, py + 72),
           "Negara Cormorant SC SemiBold track 18% · kota besar SC SemiBold halo 3px · cerita/tambahan Italianno · "
           "sungai Italianno biru “Nama R.” · laut SC Medium track 35% + ombak · geografi/pegunungan SC Medium track 25%",
           font=ImageFont.truetype(FONT_IT, 33), fill=(96, 72, 44))
    d.text((pad, py + 116),
           "Pin terkunci city-pin, hanya ukuran tampil -30% · layer road alpha pisah · rute skematik, bukan klaim jalur historis persis · "
           "label minor/laut yang tidak muat di wilayah/air dihilangkan",
           font=ImageFont.truetype(FONT_IT, 33), fill=(96, 72, 44))
    sheet.save(SHEET)
    print(SHEET, sheet.size)


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
