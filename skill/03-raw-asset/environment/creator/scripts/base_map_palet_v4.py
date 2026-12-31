#!/usr/bin/env python3
# PROVENANCE sheet palet v4: wash biru Abbasid di script ini SUPERSEDED §1M opsi C (bukan biru laut); jangan rerun untuk produksi wash.
"""Base map palet v4 — TERKUNCI Skipper 2026-12-27 15:03 WIB
("Oke nice. Kunci. Terus map yang lama hapus.") atas sheet v4.
Aturan kanonik: environment-rules.md \u00a71L (menggantikan \u00a71E opsi B
+ \u00a71K TEST; keduanya superseded, jangan dua aktif).

v4: revisi v3 Opus, biru dikurangi atas vonis Skipper.

Skipper 2026-12-27 15:01 WIB soal v3: "Kurangin birunya".
Opus nyata (~/.local/bin/claude --print --model opus) menilai v2 dan
memberi angka resep; laporan utuh di
20261227-opus-perbaikan-palet-micro-war-v3.md. Script ini menerapkan
angka Opus persis:
- ramp darat 3 stop -> 6 stop np.interp dari luminansi sumber,
  dark-line global dibuang;
- sea v3 (192,195,182) netral-dingin -> (204,195,169) hangat,
  mendekati abu hangat sungai war/micro (206,191,161) tanpa
  menyalin mentah ke sea seluas frame;
- tekstur: relief sumber dihaluskan blur (1.2,0.6) + detail 0.25,
  serat kertas 4 oktaf seed tetap menempel layar, noda kertas;
- pantai: garis tinta (124,84,34) alpha 0.62 + bayangan gradasi
  sisi darat/laut; sungai inti v3 (176,181,170) -> (194,184,157)
  hangat + tepi tinta;
- label sungai/laut v3 (84,98,96) -> (92,96,82) hangat, diganti
  SEBELUM digambar (blok
  recolor biru sesudah furniture v2 dibuang);
- wash zoom dekat: dekat.png digeser -10 px (bbox beda dari
  dekat-nonwash), alpha diisi di sungai, hanya komponen terbesar,
  alpha x (1-0.6*rv) agar sungai terbaca di dalam wash;
- Kaspia dilubangi dari hole poligon NE 110m land yang sama dengan
  renderer world (holes=False penyebabnya), proyeksi Robinson sama;
- caption sheet tidak terpotong.
Satu resep semua zoom, render sumber, wash hanya Abbasid,
kota/penamaan/jalan saat zoom, tanpa api.
Status TERKUNCI 2026-12-27 15:03 WIB. Sheet hasil script ini
byte-identik dengan sheet yang divonis (label UJI di sheet adalah
label saat vonis, dipertahankan apa adanya sebagai bukti).
Dependensi di luar repo (jujur): frame sumber /tmp/prolog-gerak,
script furniture your_files/20261227-prolog-gerak-zoom-kontinu.py,
NE land produksi-1204; acuan war/micro terkunci environment."""
import importlib.util, json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

HOME = os.path.expanduser("~")
TMP = "/tmp/prolog-gerak"
REPO = f"{HOME}/workspace/atlas-v2-clone-bersih/skill/03-raw-asset/environment/result/base-map"
OUT = f"{REPO}/20261227-baghdad-environment-base-map-palet-v4-sheet.png"
WORLD_OUT = f"{REPO}/20261227-baghdad-environment-base-map-palet-v4-world.png"
JSON_OUT = f"{REPO}/20261227-baghdad-environment-base-map-palet-v4-asal-aset.json"
ada = [os.path.basename(p) for p in (OUT, WORLD_OUT, JSON_OUT) if os.path.exists(p)]
if ada and "--timpa" not in sys.argv:
    raise SystemExit("keluaran sudah ada (terkunci), tidak ditimpa: %s. "
                     "Pakai --timpa hanya bila user memintanya." % ", ".join(ada))
WAR = f"{HOME}/workspace/your_files/20261225-baghdad-environment-war-micro-terrain-base-war-350-baghdad.webp"
MICRO = f"{HOME}/workspace/your_files/20261225-baghdad-environment-war-micro-terrain-base-micro-20-denah-baghdad.webp"
NE_LAND = f"{HOME}/workspace/produksi-1204/peta/ne_110m_land.geojson"

A = lambda *v: np.array(v, np.float32)
G = lambda x, s: ndimage.gaussian_filter(x, s, mode="reflect")
LS = [.50, .60, .68, .78, .85, .91]
LC = np.array([(176,136,78),(194,156,95),(214,180,120),
               (238,208,157),(247,223,175),(252,229,182)], np.float32)
SEA, RIVER, BANK = A(204,195,169), A(194,184,157), A(116,92,58)
INK, STAIN = A(124,84,34), A(226,186,124)
WASH_ABBASID = A(45,105,185)

def nz(seed, s, shape, an=1.):
    k = max(1, int(s//4)); r = np.random.default_rng(seed)
    n = ndimage.gaussian_filter(r.standard_normal(
        (shape[0]//k+2, shape[1]//k+2)).astype(np.float32), (s/k, s/k*an))
    if k > 1: n = ndimage.zoom(n, k, order=1)
    n = n[:shape[0], :shape[1]]
    return (n-n.mean())/n.std()

def mix(x, col, k): return x*(1-k[...,None]) + col*k[...,None]

def grade(im, mask):
    """Resep Opus v3 persis laporan 20261227-opus-perbaikan-*.md."""
    a = np.asarray(im.convert("RGB")).astype(np.float32); sh = a.shape[:2]
    lum = a @ A(.299,.587,.114) / 255
    rv = np.clip((a[...,2]-a[...,0]+5)/50, 0, 1)*mask*(lum < .68)
    w = (mask & (ndimage.maximum_filter(rv,5) < .05)).astype(np.float32)
    l = np.where(w > 0, lum, G(lum*w,4)/np.maximum(G(w,4),1e-3))
    l = np.where(mask, l, .78)
    ls = G(l, (1.2,.6)); l2 = ls + .25*(ls-G(ls,8))
    tex = (6.0*nz(11,.7,sh,1.6) + 2.2*nz(12,2.5,sh)
           + 1.5*nz(13,7,sh) + 1.8*nz(14,22,sh))
    land = np.stack([np.interp(l2,LS,LC[:,i]) for i in range(3)], -1)
    land = mix(land, STAIN, .28*np.clip(.5*nz(15,55,sh)+.35*nz(16,24,sh)-.25,0,1))
    land = land + tex[...,None]*A(.9,1.,1.15)
    di = ndimage.distance_transform_edt(mask)
    do = ndimage.distance_transform_edt(~mask)
    if not mask.all(): land = mix(land, A(196,156,96), .22*np.exp(-di/9))
    s = SEA*(1+(.9*nz(21,2.5,sh)+1.0*nz(22,9,sh)+1.6*nz(23,40,sh)
                +2.2*nz(24,.7,sh,1.6))/200)[...,None]
    s = mix(s, A(210,197,166), .35*np.clip(.45*nz(25,30,sh)-.1,0,1))
    s = mix(s, A(162,154,132), .42*np.exp(-do/7))
    s = mix(s, A(98,96,78), .8*np.clip((G(lum,6)-lum-.05)/.30,0,1)*(do > 4))
    out = np.where(mask[...,None], land, s)
    if not mask.all():
        sd = np.where(mask, di-.5, -(do-.5))
        out = mix(out, INK, .62*np.clip(1.5-np.abs(sd),0,1))
    core = G(ndimage.maximum_filter(rv,3), .6)
    bank = .80*np.clip(G(ndimage.maximum_filter(rv,5),.6)-core, 0, 1)
    out = mix(out, BANK, bank)
    out = out*(1-core[...,None]) + (RIVER+.6*tex[...,None])*core[...,None]
    return (Image.fromarray(np.clip(out,0,255).astype(np.uint8)),
            float((~mask).mean()), float((rv > .5).mean()), rv)

def stats_land(img, mask, rv):
    a = np.asarray(img).astype(np.float32)
    sel = mask & (rv <= .5)
    q = np.percentile(a[sel], [10, 50, 90], axis=0)
    return [[round(float(v)) for v in row] for row in q]

spec = importlib.util.spec_from_file_location(
    "zk", f"{HOME}/workspace/your_files/20261227-prolog-gerak-zoom-kontinu.py")
zk = importlib.util.module_from_spec(spec); spec.loader.exec_module(zk)

_tl = zk.text_layer; WI = (92,96,82)
def text_layer(text, fp, size, fill, *r, **k):
    if fill[2]-fill[0] <= 35: return _tl(text, fp, size, fill, *r, **k)
    y = np.array(_tl(text, fp, size, WI+(fill[3],), *r, **k))
    q = np.abs(y[...,:3].astype(int)-[70,105,125]).max(-1) < 12
    y[q,:3] = WI
    return Image.fromarray(y, "RGBA")
zk.text_layer = text_layer

RX = np.array([1.0000,0.9986,0.9954,0.9900,0.9822,0.9730,0.9600,0.9427,
               0.9216,0.8962,0.8679,0.8350,0.7986,0.7597,0.7186,0.6732,
               0.6213,0.5722,0.5322])
RY = np.array([0.0000,0.0620,0.1240,0.1860,0.2480,0.3100,0.3720,0.4340,
               0.4958,0.5571,0.6176,0.6769,0.7346,0.7903,0.8435,0.8936,
               0.9394,0.9761,1.0000])
def robinson1920(lon, lat):
    a = abs(lat); i = min(int(a//5), 17); f = (a-i*5)/5
    rx = RX[i]*(1-f)+RX[i+1]*f; ry = RY[i]*(1-f)+RY[i+1]*f
    scale = 2440*1.5/(2*0.8487*math.pi)*2
    x = (7680/2 + 0.8487*math.radians(lon)*rx*scale)/4
    y = (4320/2 - 1.3523*ry*(1 if lat >= 0 else -1)*scale)/4
    return x, y

world_mask = np.asarray(Image.open(f"{TMP}/world-land.png").convert("L")) > 127
geo = json.load(open(NE_LAND, encoding="utf-8"))
caspian_px = 0
for feat in geo["features"]:
    geom = feat["geometry"]
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    for poly in polys:
        for ring in poly[1:]:
            xs = [c[0] for c in ring]; ys = [c[1] for c in ring]
            if 40 < sum(xs)/len(xs) < 60 and 30 < sum(ys)/len(ys) < 55:
                hole = Image.new("L", (1920, 1080), 0)
                ImageDraw.Draw(hole).polygon(
                    [robinson1920(c[0], c[1]) for c in ring], fill=255)
                hm = np.asarray(hole) > 127
                caspian_px = int((world_mask & hm).sum())
                world_mask = world_mask & ~hm
print("kaspia dilubangi px:", caspian_px)

panels, meta = [], []
for name, path, wash_path, span, clon, latc, mask, wash_shift in [
    ("WORLD - non-wash", f"{TMP}/world-nonwash-graded.png", None, None, None, None, world_mask, 0),
    ("ZOOM MENENGAH - wash Abbasid saja", f"{TMP}/menengah-nonwash.png", f"{TMP}/menengah.png", 24.0, 44.0, 33.8, np.load(f"{TMP}/menengah-nonwash.png.land.npy"), 0),
    ("ZOOM DEKAT - wash Abbasid saja", f"{TMP}/dekat-nonwash.png", f"{TMP}/dekat.png", 12.0, 44.5, 33.55, np.load(f"{TMP}/dekat-nonwash.png.land.npy"), -10),
]:
    base = Image.open(path).convert("RGB")
    if mask.shape != (base.height, base.width):
        mask = np.asarray(Image.fromarray((mask*255).astype(np.uint8)).resize(base.size)) > 127
    mask = mask.astype(bool)
    graded, sea_frac, river_frac, rv = grade(base, mask)
    st = stats_land(graded, mask, rv)
    wash_frac = 0.0
    if wash_path:
        w = np.asarray(Image.open(wash_path).convert("RGB")).astype(np.float32)
        if wash_shift:
            w = np.roll(w, wash_shift, axis=0)
        n = np.asarray(base).astype(np.float32)
        alpha = np.clip(((w[...,2]-w[...,0]) - (n[...,2]-n[...,0])) / 70.0, 0, 1)
        if wash_shift: alpha[:12] = 0
        keep = (rv <= .5).astype(np.float32)
        alpha = np.where(keep > 0, alpha,
                         G(alpha*keep, 4)/np.maximum(G(keep, 4), 1e-3))
        lab, nlab = ndimage.label(alpha > 0.05)
        if nlab > 1:
            sizes = ndimage.sum(alpha > 0.05, lab, range(1, nlab+1))
            alpha = np.where(lab == (1+int(np.argmax(sizes))), alpha, 0)
        alpha = ndimage.gaussian_filter(alpha, 2)[...,None] * 0.55
        alpha = alpha * (1 - 0.6*rv[...,None])
        g = np.asarray(graded).astype(np.float32)
        graded = Image.fromarray(np.clip(
            g*(1-alpha) + WASH_ABBASID*alpha, 0, 255).astype(np.uint8))
        wash_frac = float((alpha[...,0] > 0.05).mean())
    furn = None
    if span:
        graded, furn = zk.draw_furniture(graded, zk.merc_proj_fn(span, clon, latc), span)
        ga = np.asarray(graded).astype(np.float32)
        blue = (ga[...,2]-ga[...,0] > 35) & (ga[...,2] > 100)
        if wash_path:
            blue &= alpha[...,0] <= 0.05
        ga[blue] = ga[blue]*0.35 + np.array([128,124,104], np.float32)*0.65
        graded = Image.fromarray(np.clip(ga,0,255).astype(np.uint8))
    panels.append((name, graded))
    meta.append(dict(panel=name, sumber=path, sea_frac=round(sea_frac,4),
                     river_frac=round(river_frac,4), wash_frac=round(wash_frac,4),
                     darat_q10_median_q90=st,
                     furniture=(furn and {k: furn[k] for k in furn if k != "shown"})))
    print(name, "sea", round(sea_frac,3), "river", round(river_frac,4),
          "wash", round(wash_frac,3), "darat q10/med/q90", st,
          furn and furn.get("label_footprint_pct"))

war = Image.open(WAR).convert("RGB")
micro = Image.open(MICRO).convert("RGB")
PW, PH = 960, 540
sheet = Image.new("RGB", (PW*2, PH*3), (248, 235, 203))
d = ImageDraw.Draw(sheet)
try:
    f_title = ImageFont.truetype(f"{zk.FONT}/CormorantSC-SemiBold.ttf", 30)
    f_cap = ImageFont.truetype(f"{zk.FONT}/CormorantSC-Medium.ttf", 25)
except Exception:
    f_title = f_cap = ImageFont.load_default()

def paste(im, col, row, label, uji=True):
    x, y = col*PW, row*PH
    sheet.paste(im.resize((PW, PH), Image.LANCZOS), (x, y))
    tag = f"UJI v4 KURANG BIRU - {label}" if uji else label
    w = int(d.textlength(tag, font=f_title)) + 28
    d.rectangle([x, y, x+w, y+44], fill=(179,38,30) if uji else (62,44,28))
    d.text((x+14, y+8), tag, font=f_title, fill=(248,235,203))

paste(panels[0][1], 0, 0, panels[0][0])
paste(war,          1, 0, "ACUAN WAR MAP 350 km - terkunci", uji=False)
paste(panels[1][1], 0, 1, panels[1][0])
paste(micro,        1, 1, "ACUAN MICRO MAP 20 km - terkunci", uji=False)
paste(panels[2][1], 0, 2, panels[2][0])

x, y = PW, PH*2
swatches = [("ramp darat 0,50", LC[0]), ("ramp darat 0,68", LC[2]),
            ("ramp darat 0,78 median", LC[3]), ("ramp darat 0,91", LC[5]),
            ("sea hangat kurang biru", SEA),
            ("inti sungai", RIVER), ("wash Abbasid", WASH_ABBASID)]
sy = y + 24
for label, col in swatches:
    d.rectangle([x+30, sy, x+110, sy+30], fill=tuple(col.astype(int)), outline=(62,44,28))
    d.text((x+126, sy+3), f"{label}  {tuple(int(v) for v in col)}", font=f_cap, fill=(62,44,28))
    sy += 40
cap = ("v4 kurang biru: sea/sungai digeser hangat mendekati abu "
       "sungai war/micro (206,191,161), ramp darat 6 stop Opus, pantai "
       "bergradasi, sungai inti+tepi tinta, Kaspia dilubangi. Satu resep "
       "semua zoom, wash hanya Abbasid, tanpa api. Belum dikunci - "
       "menunggu vonis Skipper.")
sy += 6
words, line = cap.split(), ""
for wd in words:
    if d.textlength(line + " " + wd, font=f_cap) > PW - 60 and line:
        d.text((x+30, sy), line, font=f_cap, fill=(62,44,28)); sy += 33; line = wd
    else:
        line = (line + " " + wd).strip()
if line:
    d.text((x+30, sy), line, font=f_cap, fill=(62,44,28)); sy += 33
print("caption berakhir y", sy, "batas", PH*3)

panels[0][1].save(WORLD_OUT)
sheet.save(OUT)
json.dump(dict(status="terkunci",
               kunci_skipper="Skipper 2026-12-27 15:03 WIB: Oke nice. Kunci. Terus map yang lama hapus.",
               izin_skipper="Skipper 2026-12-27 15:01 WIB: Kurangin birunya",
               perbaikan_opus="20261227-opus-perbaikan-palet-micro-war-v3.md",
               resep=dict(ramp_lum=LS, ramp_rgb=LC.tolist(),
                          sea=SEA.tolist(), inti_sungai=RIVER.tolist(),
                          tepi_sungai=BANK.tolist(), tinta_pantai=INK.tolist(),
                          label_sungai_laut=list(WI)),
               kaspia_dilubangi_px=caspian_px,
               acuan=[WAR, MICRO], panel=meta),
          open(JSON_OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False, default=str)
print("saved", OUT, sheet.size)
