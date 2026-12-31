#!/usr/bin/env python3
"""Family tree dibagi 5 layer selaras 1920x1080 RGBA — model [LOCKED Skipper 2026-12-26 23:02 WIB], rules §10.

CATATAN REPO: base parchment POLOS yang dibuat script ini SUPERSEDED oleh
base-parch (buat_family_tree_base_parch.py, parchment terkunci Rel Thumbnail)
dan TIDAK disimpan ke repo sebagai model terkunci; script ini menyimpan
empat layer alpha (border/tree/portrait/name-border) ke result/family-tree/
dengan nama aturan repo. Aset bust/crown/corner sumber generatif TIDAK ada
di repo (di luar repo, ~/workspace/your_files/family-tree-*/); tanpa aset itu
script tidak bisa jalan dari clone bersih — layer terkunci di result/ adalah
aset produksinya. Font dari typography/result/font di repo ini.

Diturunkan dari family-tree-revisi2/creator/buat-sheet.py: kode gambar, aset,
posisi, nama, dan urutan relatif di dalam tiap kelompok TIDAK diubah; yang
berubah hanya kanvas tujuan tiap kelompok elemen:

  1. base.png        parchment polos + teks judul (GENEALOGICAL TREE OF /
                     THE MONGOL FAMILY / one family, one empire — 1257)
  2. border.png      bingkai emas dobel + filigree barok empat pojok +
                     crown emas tengah atas (alpha, tengah transparan)
  3. tree.png        garis genealogis siku + garis putus-putus cousins dan
                     his-princes + titik ujung (alpha saja)
  4. portrait.png    medali oval semua tokoh: clip bust + cincin emas +
                     manik (alpha, tanpa plakat nama)
  5. name-border.png plakat nama semua tokoh (termasuk simpul teks JOCHI dan
                     plakat HIS PRINCES yang tanpa foto) + pill label relasi
                     (his sons / of Jochi's house / sons of Tolui — brothers /
                     cousins) + plakat penutup kutipan Berke/Möngke (alpha)

Keputusan eksplisit: judul = teks di base; crown ikut border; plakat penutup
ikut name-border (bukan base) karena bentuknya plakat dan di sheet asli ia
digambar paling akhir di atas filigree pojok kanan bawah — menaruhnya di base
akan membuatnya tertimpa border. Tidak ada elemen hilang/dobel.

Urutan tumpuk: base -> border -> tree -> portrait -> name-border
(sama dengan urutan gambar sheet asli antar-kelompok).

Bukti: script mengomposit kelima layer dalam urutan itu dan membandingkannya
piksel-per-piksel dengan sheet revisi2 asli, lalu membuat contact sheet
20261226-family-tree-layer.png (komposit + tiap layer di atas checker).

KHUSUS EPISODE 2 (silsilah Mongol 1257 tertanam): --episode/--plan episode
lain ditolak. Episode lain: pohon_keluarga.py + JSON.
"""
import math, os, random, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

from khusus_episode2 import tolak_episode_lain
tolak_episode_lain()

W, H = 1920, 1080
REPO = Path(__file__).resolve().parents[5]
DATA_SHEETS = REPO / "skill/03-raw-asset/data-sheets"
# Aset sumber generatif di luar repo (lihat docstring); override bila dipindah.
SRC = Path(os.environ.get("ATLAS_FAMILY_TREE_SRC",
                          Path.home() / "workspace/your_files"))
SHEET = SRC / "family-tree-card/result/media-generation-create-a-clean-4-column-by-2-r-0-89b87178-3898-4845-bfda-f1268bf1b179.webp"
REF = SRC / "20261226-family-tree-revisi2.png"
OUTDIR = DATA_SHEETS / "result/family-tree"
CONTACT = DATA_SHEETS / "result/family-tree/20261226-umum-data-sheets-contact-sheet-family-tree-layer.png"
CROWN_ASSET = SRC / "family-tree-crown-border/result/media-generation-single-ornate-antique-gold-roy-0-b8d96b16-2cdf-4359-b7e9-a98c521c808d.webp"
CORNER_ASSET = SRC / "family-tree-crown-border/result/media-generation-single-ornate-baroque-corner-o-0-49f3a682-b71b-4a22-98be-399f76e26ffb.webp"
FONTDIR = REPO / "skill/03-raw-asset/typography/result/font"

# ---------- jaga aset: keluaran yang sudah ada (terkunci) tidak ditimpa ----------
KELUARAN = [OUTDIR / f"20261226-baghdad-data-sheets-family-tree-layer-{n}.png"
            for n in ("border", "tree", "portrait", "name-border")] + [CONTACT]
ada = [p.name for p in KELUARAN if p.exists()]
if ada and "--timpa" not in sys.argv:
    raise SystemExit("keluaran sudah ada (bisa terkunci), tidak ditimpa: %s. "
                     "Pakai --timpa hanya bila user memintanya." % ", ".join(ada))

CREAM = (244, 235, 216)
INK = (92, 66, 40)
SEPIA = (122, 90, 52)
GOLD = (176, 132, 62)
GOLD_D = (146, 106, 46)
PLAQUE = (250, 244, 228)
HOUSE = {"jochi": (96, 124, 84), "tolui": (176, 132, 62), "chagatai": (112, 96, 140)}

def font(name, size):
    return ImageFont.truetype(f"{FONTDIR}/{name}", size)

def corm(size, weight="SemiBold"):
    return font(f"cormorant-sc/CormorantSC-{weight}.ttf", size)

def ital(size):
    return font("italianno/Italianno-Regular.ttf", size)

# ---------- kanvas layer ----------
def blank():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))

# ---------- 1. BASE: background parchment (identik script asli) ----------
random.seed(1257)
bg = Image.new("RGB", (W, H), CREAM)
px = bg.load()
for y in range(H):
    for x in range(0, W, 2):
        n = random.randint(-7, 7)
        d_ = math.hypot(x - W/2, y - H/2) / (W * 0.72)
        v = int(n - 26 * d_ * d_)
        c = tuple(max(0, min(255, ch + v)) for ch in CREAM)
        px[x, y] = c
        if x + 1 < W:
            px[x + 1, y] = c
blotch = Image.new("RGB", (W, H), (0, 0, 0))
bd = ImageDraw.Draw(blotch)
for _ in range(90):
    cx, cy = random.randint(0, W), random.randint(0, H)
    r = random.randint(60, 300)
    tone = random.choice([(238, 224, 196), (250, 242, 224), (233, 216, 186)])
    bd.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], fill=tone)
blotch = blotch.filter(ImageFilter.GaussianBlur(90))
base = Image.blend(bg, blotch, 0.35).convert("RGBA")

border = blank()
tree = blank()
portrait = blank()
name_border = blank()

# d = draw aktif; diganti per fase sesuai layer tujuan (kode gambar sama persis)
d = ImageDraw.Draw(base, "RGBA")

# ---------- ornamen generatif: key magenta + redam ke sepia contoh ----------
def load_ornament(path, opacity=0.92, desat=0.42):
    a = np.asarray(Image.open(path).convert("RGB")).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = np.minimum(r, b) - g                      # magenta: m besar
    alpha = np.clip(255 - (m - 25) * 255 / 90, 0, 255)
    excess = np.clip(m - 8, 0, None)              # despill magenta di tepi
    r = r - excess * 0.65
    b = b - excess * 0.95
    gray = 0.299 * r + 0.587 * g + 0.114 * b
    r = r * (1 - desat) + gray * desat
    g = g * (1 - desat) + gray * desat
    b = b * (1 - desat) + gray * desat
    out = np.dstack([np.clip(r * 1.05, 0, 255), np.clip(g * 0.95, 0, 255),
                     np.clip(b * 0.76, 0, 255), alpha * opacity]).astype(np.uint8)
    im = Image.fromarray(out, "RGBA")
    return im.crop(im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox())

# ---------- text helpers (sama persis; menggambar ke d aktif) ----------
def text_center(x, y, s, f, fill=INK, spacing=0):
    if spacing == 0:
        d.text((x, y), s, font=f, fill=fill, anchor="ma")
        return
    widths = [d.textlength(ch, font=f) for ch in s]
    total = sum(widths) + spacing * (len(s) - 1)
    cx = x - total / 2
    for ch, wch in zip(s, widths):
        d.text((cx, y), ch, font=f, fill=fill, anchor="la")
        cx += wch + spacing

def label(x, y, s, size=30):
    # Di script asli pill digambar fill alpha 242 + garis dalam alpha 180,
    # tetapi PIL ImageDraw mengganti piksel apa adanya (tidak mem-blend) dan
    # convert("RGB") akhir membuang alpha itu — di sheet revisi2 pill tampil
    # OPAQUE penuh (pikselnya = warna tinta persis). Di layer pill karena itu
    # dibuat opaque dengan RGB sama, dibangun sebagai overlay lalu
    # di-alpha_composite ke name-border, supaya tumpukan = sheet asli.
    # Geometri/warna/teks sama persis.
    f = ital(size)
    bbox = d.textbbox((0, 0), s, font=f)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    pad_x, pad_y = 16, 5
    box = [x - tw/2 - pad_x, y - pad_y, x + tw/2 + pad_x, y + th + pad_y]
    ov = blank()
    ImageDraw.Draw(ov).rounded_rectangle(
        box, radius=12, fill=PLAQUE + (255,), outline=GOLD_D + (255,), width=1)
    inner = blank()
    ImageDraw.Draw(inner).rounded_rectangle(
        [box[0]+3, box[1]+3, box[2]-3, box[3]-3], radius=9,
        outline=GOLD + (255,), width=1)
    ov.alpha_composite(inner)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).text((x - bbox[0] - tw/2, y - bbox[1]), s,
                              font=f, fill=255, anchor="la")
    text_im = Image.new("RGBA", (W, H), SEPIA + (255,))
    text_im.putalpha(mask)
    ov.alpha_composite(text_im)
    name_border.alpha_composite(ov)
    return box

# ---------- 2. BORDER: bingkai emas dobel + filigree empat pojok + crown ----------
# Di script asli garis bingkai digambar alpha 225/200, tetapi PIL ImageDraw
# mengganti piksel apa adanya (tidak mem-blend ke parchment) dan
# convert("RGB") akhir membuang alpha itu — di sheet revisi2 bingkai tampil
# OPAQUE penuh (pikselnya = GOLD_D/GOLD persis), termasuk di bawah filigree
# pojok yang di-composite di atasnya. Di layer: bingkai digambar dengan alpha
# aslinya, filigree + crown di-composite di atasnya persis seperti asli, lalu
# piksel bekas bingkai di-opaque-kan (RGB hasil komposit dipertahankan)
# supaya tumpukan = sheet asli.
d = ImageDraw.Draw(border)
for inset, wd, col, al in [(20, 3, GOLD_D, 225), (31, 1, GOLD, 200)]:
    d.rectangle([inset, inset, W - inset, H - inset], outline=col + (al,), width=wd)
frame_mask = np.asarray(border)[..., 3] > 0

corner_im = load_ornament(CORNER_ASSET, opacity=0.90, desat=0.45)
CS = 348
corner_im = corner_im.resize((CS, CS), Image.LANCZOS)
for flip_x, flip_y, x, y in [(False, False, 9, 9), (True, False, W - CS - 9, 9),
                             (False, True, 9, H - CS - 9), (True, True, W - CS - 9, H - CS - 9)]:
    c = corner_im
    if flip_x:
        c = c.transpose(Image.FLIP_LEFT_RIGHT)
    if flip_y:
        c = c.transpose(Image.FLIP_TOP_BOTTOM)
    border.alpha_composite(c, (x, y))

cx = W // 2
crown_im = load_ornament(CROWN_ASSET, opacity=0.97, desat=0.34)
CW = 142
crown_im = crown_im.resize((CW, round(CW * crown_im.height / crown_im.width)), Image.LANCZOS)
# crown utuh DI DALAM border (seperti contoh), judul digeser turun
border.alpha_composite(crown_im, (cx - CW // 2, 38))
_arr = np.asarray(border).copy()
_arr[frame_mask, 3] = 255
border = Image.fromarray(_arr, "RGBA")
print("crown box:", cx - CW // 2, 38, cx - CW // 2 + crown_im.width, 38 + crown_im.height)

# ---------- 1. BASE (lanjutan): teks judul di atas parchment ----------
d = ImageDraw.Draw(base, "RGBA")
text_center(cx, 110, "GENEALOGICAL TREE OF", corm(25, "Medium"), SEPIA, spacing=10)
text_center(cx, 130, "THE MONGOL FAMILY", corm(54, "Bold"), INK, spacing=4)
text_center(cx, 176, "one family, one empire — 1257", ital(38), SEPIA)

# ---------- bust clips (di memori saja; script asli juga menyimpan bust-*.png,
# di sini tidak ditulis ulang supaya folder revisi2/card tidak tersentuh) ----------
sheet = Image.open(SHEET).convert("RGB")
order = ["genghis", "tolui", "chagatai", "berke", "mongke", "kublai", "hulagu", "ariq"]
crops = {}
for i, name in enumerate(order):
    col, row = i % 4, i // 4
    x0, y0 = col * 512, row * 576
    box = (x0 + 30, y0 + 2, x0 + 442, y0 + 530)
    crops[name] = sheet.crop(box)

# Chagatai: bust revisi topi Mongol runcing berbulu (bukan topi koboi)
_ch = Image.open(SRC / "family-tree-revisi2/result/media-generation-edit-the-first-image-keep-the-0-a3d2d0ca-2910-47cd-97b4-96f2597b5f53.webp").convert("RGB")
_ch = _ch.crop((70, 0, 1170, 1342))  # rasio sama medali 118x144
_ch = Image.blend(_ch, Image.new("RGB", _ch.size, CREAM), 0.20).filter(ImageFilter.GaussianBlur(0.6))
crops["chagatai"] = _ch

# ---------- medali (portrait) + plakat (name-border) ----------
def medallion(name, cx, top, w, h, house=None):
    SS = 4
    clip = crops[name].resize((w * SS, h * SS), Image.LANCZOS)
    mask = Image.new("L", (w * SS, h * SS), 0)
    ImageDraw.Draw(mask).ellipse([SS, SS, w * SS - SS - 1, h * SS - SS - 1], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(SS * 0.7))
    layer = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    layer.paste(clip, (0, 0), mask)
    portrait.alpha_composite(layer.resize((w, h), Image.LANCZOS), (cx - w // 2, top))
    ring = HOUSE.get(house, GOLD)
    pad = 18
    ov = Image.new("RGBA", ((w + pad * 2) * SS, (h + pad * 2) * SS), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    def ell(off, col, wd):
        od.ellipse([(pad - off) * SS, (pad - off) * SS,
                    (pad + w + off) * SS - 1, (pad + h + off) * SS - 1],
                   outline=col + (255,), width=wd * SS)
    ell(4, GOLD_D, 2)
    ell(9, ring, 1)
    for ang in range(0, 360, 15):
        a = math.radians(ang)
        x = (pad + w/2) * SS + (w/2 + 9) * SS * math.cos(a)
        y = (pad + h/2) * SS + (h/2 + 9) * SS * math.sin(a)
        r = 2 * SS
        od.ellipse([x - r, y - r, x + r, y + r], fill=GOLD + (255,))
    portrait.alpha_composite(ov.resize((w + pad * 2, h + pad * 2), Image.LANCZOS),
                             (cx - w // 2 - pad, top - pad))
    return top + h

def plaque(cx, y, name, sub, w=208, house=None):
    accent = HOUSE.get(house, GOLD)
    d.rounded_rectangle([cx - w/2, y, cx + w/2, y + 66], radius=12,
                        fill=PLAQUE, outline=GOLD_D, width=2)
    d.rounded_rectangle([cx - w/2 + 5, y + 5, cx + w/2 - 5, y + 61], radius=9,
                        outline=accent, width=1)
    for sx in (-1, 1):
        x = cx + sx * (w/2 + 8)
        d.polygon([(x, y + 33), (x + sx * 12, y + 26), (x + sx * 12, y + 40)], fill=GOLD)
    nf = corm(30, "Bold")
    while d.textlength(name.upper(), font=nf) > w - 26:
        nf = corm(nf.size - 1, "Bold")
    sf = ital(27)
    while d.textlength(sub, font=sf) > w - 22:
        sf = ital(sf.size - 1)
    text_center(cx, y + 2, name.upper(), nf, INK, spacing=1)
    text_center(cx, y + 25, sub, sf, SEPIA)
    return y + 66

def line(points, dashed=False, col=SEPIA, width=2):
    if not dashed:
        d.line(points, fill=col, width=width, joint="curve")
        return
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        dist = math.hypot(x2 - x1, y2 - y1)
        n = max(1, int(dist // 14))
        for i in range(n):
            t0, t1 = i / n, (i + 0.55) / n
            d.line([x1 + (x2 - x1) * t0, y1 + (y2 - y1) * t0,
                    x1 + (x2 - x1) * t1, y1 + (y2 - y1) * t1], fill=col, width=width)

def dot(x, y, r=4):
    d.ellipse([x - r, y - r, x + r, y + r], fill=GOLD_D)

# posisi (sama persis revisi2)
G = (985, 212, 138, 158)                      # genghis cx, top, w, h
ROW2_TOP, ROW3_TOP = 454, 670
MW, MH = 118, 144
JOCHI_X, TOLUI_X, CHAG_X = 300, 1060, 1635
BERKE_X = 300
BRO_X = [640, 905, 1170, 1435]
bar2, bar3 = 432, 656
cy3 = ROW3_TOP + MH // 2

# ---------- 3. TREE: garis dulu (di bawah medali, seperti asli) ----------
d = ImageDraw.Draw(tree, "RGBA")
g_bot = G[1] + G[3] + 66 - 14                 # bawah plakat genghis
line([(985, g_bot), (985, bar2)])
line([(JOCHI_X, bar2), (CHAG_X, bar2)])
for x in (JOCHI_X, TOLUI_X, CHAG_X):
    line([(x, bar2), (x, ROW2_TOP + 30 if x == JOCHI_X else ROW2_TOP - 16)])
    dot(x, bar2)
dot(985, bar2)
# jochi -> berke
line([(JOCHI_X, ROW2_TOP + 92), (JOCHI_X, ROW3_TOP - 16)])
# tolui -> empat bersaudara
tolui_bot = ROW2_TOP + MH + 66 - 14
line([(TOLUI_X, tolui_bot), (TOLUI_X, bar3)])
line([(BRO_X[0], bar3), (BRO_X[-1], bar3)])
for x in BRO_X:
    line([(x, bar3), (x, ROW3_TOP - 16)])
    dot(x, bar3)
dot(TOLUI_X, bar3)
# sepupu berke-mongke putus-putus
line([(BERKE_X + MW//2 + 22, cy3), (BRO_X[0] - MW//2 - 22, cy3)], dashed=True)
dot(BERKE_X + MW//2 + 16, cy3, 3); dot(BRO_X[0] - MW//2 - 16, cy3, 3)
# berke -> his princes
line([(BERKE_X, ROW3_TOP + MH + 46), (BERKE_X, 870)], dashed=True)

# ---------- 4. PORTRAIT: medali semua tokoh (urutan asli) ----------
medallion("genghis", G[0], G[1], G[2], G[3], "tolui")
medallion("tolui", TOLUI_X, ROW2_TOP, MW, MH, "tolui")
medallion("chagatai", CHAG_X, ROW2_TOP, MW, MH, "chagatai")
medallion("berke", BERKE_X, ROW3_TOP, MW, MH, "jochi")
brothers = [("mongke", "Möngke", "Great Khan, 1251"),
            ("kublai", "Kublai", "sent toward Dali"),
            ("hulagu", "Hulagu", "to Persia & Baghdad"),
            ("ariq", "Ariq Böke", "youngest brother")]
for x, (key, nm, sub) in zip(BRO_X, brothers):
    medallion(key, x, ROW3_TOP, MW, MH, "tolui")

# ---------- 5. NAME BORDER: plakat + pill label + plakat penutup ----------
# urutan relatif sama dengan sheet asli: plakat genghis, simpul jochi, plakat
# baris 2, plakat baris 3, label relasi, his princes, plakat penutup
d = ImageDraw.Draw(name_border, "RGBA")
plaque(G[0], G[1] + G[3] - 14, "Genghis Khan", "the founder", w=232, house="tolui")

# simpul teks Jochi (tanpa foto)
d.rounded_rectangle([JOCHI_X - 104, ROW2_TOP + 30, JOCHI_X + 104, ROW2_TOP + 92],
                    radius=14, fill=PLAQUE, outline=GOLD_D, width=2)
d.rounded_rectangle([JOCHI_X - 98, ROW2_TOP + 36, JOCHI_X + 98, ROW2_TOP + 86],
                    radius=11, outline=HOUSE["jochi"], width=1)
text_center(JOCHI_X, ROW2_TOP + 34, "JOCHI", corm(30, "Bold"), INK, spacing=2)
text_center(JOCHI_X, ROW2_TOP + 60, "son of Genghis", ital(29), SEPIA)

plaque(TOLUI_X, ROW2_TOP + MH - 14, "Tolui", "father of the four", house="tolui")
plaque(CHAG_X, ROW2_TOP + MH - 14, "Chagatai", "Central Asia", house="chagatai")
plaque(BERKE_X, ROW3_TOP + MH - 14, "Berke", "western steppe · a Muslim", w=248, house="jochi")
for x, (key, nm, sub) in zip(BRO_X, brothers):
    plaque(x, ROW3_TOP + MH - 14, nm, sub, w=224, house="tolui")

# label relasi
label(560, bar2 - 42, "his sons", 34)
label(JOCHI_X + 96, 572, "of Jochi's house", 32)
label(1365, bar3 - 44, "sons of Tolui — brothers", 34)
label((BERKE_X + BRO_X[0]) // 2, cy3 + 18, "cousins", 34)

# plakat kecil his princes (tanpa foto)
d.rounded_rectangle([BERKE_X - 155, 870, BERKE_X + 155, 942], radius=12,
                    fill=PLAQUE, outline=HOUSE["jochi"], width=2)
text_center(BERKE_X, 876, "HIS PRINCES", corm(25, "Bold"), INK, spacing=1)
text_center(BERKE_X, 902, "serve in cousins' armies", ital(30), SEPIA)

# plakat penutup
px0, py0, px1, py1 = 545, 870, 1685, 942
d.rounded_rectangle([px0, py0, px1, py1], radius=16, fill=PLAQUE, outline=GOLD_D, width=2)
d.rounded_rectangle([px0 + 6, py0 + 6, px1 - 6, py1 - 6], radius=12, outline=GOLD, width=1)
for sx in (-1, 1):
    x = (px0 if sx < 0 else px1) + sx * 10
    d.polygon([(x, 906), (x + sx * 16, 896), (x + sx * 16, 916)], fill=GOLD)
text_center(1115, py0 + 4, "“Berke still acknowledged Möngke.", ital(36), INK)
text_center(1115, py0 + 34, "The family still called itself one empire.”", ital(36), INK)

# ---------- simpan layer ----------
layers = [("base", base), ("border", border), ("tree", tree),
          ("portrait", portrait), ("name-border", name_border)]
for name, im in layers:
    if name != "base":  # base polos superseded base-parch, tidak masuk repo
        im.save(OUTDIR / f"20261226-baghdad-data-sheets-family-tree-layer-{name}.png")
    a = np.asarray(im)[..., 3]
    corners = [int(a[0, 0]), int(a[0, -1]), int(a[-1, 0]), int(a[-1, -1])]
    print(f"{name}: {im.size} {im.mode} alpha sudut TL/TR/BL/BR={corners} "
          f"piksel alpha>0={int((a > 0).sum())} alpha=255={int((a == 255).sum())}")

# ---------- bukti tumpuk vs sheet revisi2 asli ----------
comp = base.copy()
for _, im in layers[1:]:
    comp.alpha_composite(im)
ref = Image.open(REF).convert("RGB")
diff = np.abs(np.asarray(comp.convert("RGB")).astype(np.int16)
              - np.asarray(ref).astype(np.int16))
per_px = diff.max(axis=2)
print(f"komposit vs revisi2: maks={int(diff.max())} rata-rata={diff.mean():.6f} "
      f"piksel beda={int((per_px > 0).sum())}/{W*H} ({(per_px > 0).mean()*100:.4f}%) "
      f"piksel beda>2={int((per_px > 2).sum())} beda>8={int((per_px > 8).sum())}")
ys, xs = np.where(per_px == per_px.max())
print("lokasi selisih maks (maks 10):", [(int(x), int(y)) for x, y in zip(xs[:10], ys[:10])])

# ---------- contact sheet bukti ----------
PW = 940                                  # lebar panel
PH = round(PW * H / W)                    # 529
LABEL_H, GAP, MARGIN, FOOT = 44, 18, 24, 64
checker = Image.new("RGB", (PW, PH), (238, 234, 226))
cd = ImageDraw.Draw(checker)
cs = 24
for yy in range(0, PH, cs):
    for xx in range(0, PW, cs):
        if (xx // cs + yy // cs) % 2:
            cd.rectangle([xx, yy, xx + cs - 1, yy + cs - 1], fill=(203, 199, 190))

panels = [("KOMPOSIT  base > border > tree > portrait > name-border", comp, False),
          ("1  BASE  parchment + judul", base, False),
          ("2  BORDER  bingkai + filigree + crown", border, True),
          ("3  TREE  garis genealogis", tree, True),
          ("4  PORTRAIT  medali oval", portrait, True),
          ("5  NAME BORDER  plakat + label relasi + plakat penutup", name_border, True)]
cols, rows = 2, 3
sheet_w = MARGIN * 2 + cols * PW + (cols - 1) * GAP
sheet_h = MARGIN * 2 + rows * (LABEL_H + PH) + (rows - 1) * GAP + FOOT
contact = Image.new("RGB", (sheet_w, sheet_h), (250, 246, 236))
kd = ImageDraw.Draw(contact)
for i, (title, im, on_checker) in enumerate(panels):
    col, row = i % cols, i // cols
    x = MARGIN + col * (PW + GAP)
    y = MARGIN + row * (LABEL_H + PH + GAP)
    kd.text((x + 2, y + 6), title, font=corm(30, "Bold"), fill=INK)
    small = im.resize((PW, PH), Image.LANCZOS)
    if on_checker:
        panel = checker.copy()
        panel.paste(small, (0, 0), small)
    else:
        panel = small.convert("RGB")
    contact.paste(panel, (x, y + LABEL_H))
    kd.rectangle([x, y + LABEL_H, x + PW - 1, y + LABEL_H + PH - 1],
                 outline=GOLD_D, width=2)
foot = (f"Bukti tumpuk vs 20261226-family-tree-revisi2.png: selisih maks "
        f"{int(diff.max())}/255, rata-rata {diff.mean():.4f}, piksel beda "
        f"{int((per_px > 0).sum())} dari {W*H}. Layer alpha di atas checker.")
kd.text((MARGIN + 2, sheet_h - FOOT + 12), foot, font=corm(27, "SemiBold"), fill=SEPIA)
contact.save(CONTACT)
print("saved", CONTACT, contact.size)
