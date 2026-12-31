#!/usr/bin/env python3
"""Base family tree parch style — [LOCKED Skipper 2026-12-26 23:02 WIB], rules §10.

HANYA base yang diganti: parchment polos lama -> parchment bertekstur gaya
klasik Atlas memakai aset parchment terkunci Rel Thumbnail satu lembar utuh
(2048x1152, sha256 d9bf14a4...), di-resize ke kanvas 1920x1080 (rasio sama
16:9, tanpa crop/patch). Judul teks digambar ulang persis posisi/font/warna
buat-layer.py. Layer border/tree/portrait/name-border tidak diubah sama
sekali (hash dicetak untuk bukti).

Hasil (nama aturan repo, di result/ data-sheets):
  family-tree/20261226-baghdad-data-sheets-family-tree-layer-base-parch.png
  family-tree/20261226-baghdad-data-sheets-family-tree-hasil-akhir.png (komposit)
  contact-sheet/20261226-umum-data-sheets-contact-sheet-family-tree-base-parch.png
Base polos lama hanya dibaca dari luar repo (~/workspace/your_files/
family-tree-layer/result/base.png) untuk panel perbandingan sheet; ia
superseded dan tidak masuk repo sebagai model terkunci.
Urutan tumpuk tetap: base-parch -> border -> tree -> portrait -> name-border.

KHUSUS EPISODE 2 (silsilah Mongol 1257 tertanam): --episode/--plan episode
lain ditolak. Episode lain: pohon_keluarga.py + JSON.
"""
import hashlib, os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

from khusus_episode2 import tolak_episode_lain
tolak_episode_lain()

W, H = 1920, 1080
REPO = Path(__file__).resolve().parents[5]
DATA_SHEETS = REPO / "skill/03-raw-asset/data-sheets"
PARCH = REPO / "skill/03-raw-asset/rel-thumbnail/result/background/20261226-umum-rel-thumbnail-background-parchment-polos.webp"
LAYERDIR = DATA_SHEETS / "result/family-tree"
PREFIX = "20261226-baghdad-data-sheets-family-tree"
SHEET = DATA_SHEETS / "result/family-tree/20261226-umum-data-sheets-contact-sheet-family-tree-base-parch.png"
FONTDIR = REPO / "skill/03-raw-asset/typography/result/font"
OLD_BASE = Path(os.environ.get("ATLAS_FAMILY_TREE_SRC",
                Path.home() / "workspace/your_files")) / "family-tree-layer/result/base.png"

INK = (92, 66, 40)
SEPIA = (122, 90, 52)
GOLD_D = (146, 106, 46)

def font(name, size):
    return ImageFont.truetype(f"{FONTDIR}/{name}", size)

def corm(size, weight="SemiBold"):
    return font(f"cormorant-sc/CormorantSC-{weight}.ttf", size)

def ital(size):
    return font("italianno/Italianno-Regular.ttf", size)

def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:12]

# ---------- jaga aset: semua masukan ada dan keluaran belum ada ----------
KELUARAN = (LAYERDIR / f"{PREFIX}-layer-base-parch.png",
            LAYERDIR / f"{PREFIX}-hasil-akhir.png", SHEET)
MASUKAN = [PARCH, OLD_BASE] + [LAYERDIR / f"{PREFIX}-layer-{n}.png"
                              for n in ("border", "tree", "portrait", "name-border")]
hilang = [str(p) for p in MASUKAN if not p.is_file()]
if hilang:
    raise SystemExit("masukan tidak ada, tidak menulis apa pun: " + ", ".join(hilang))
ada = [p.name for p in KELUARAN if p.exists()]
if ada and "--timpa" not in sys.argv:
    raise SystemExit("keluaran sudah ada (bisa terkunci), tidak ditimpa: %s. "
                     "Pakai --timpa hanya bila user memintanya." % ", ".join(ada))

# ---------- base parch: satu lembar utuh, resize saja ----------
parch = Image.open(PARCH).convert("RGB")
print("parchment sumber:", parch.size, "sha256", sha(PARCH))
base = parch.resize((W, H), Image.LANCZOS).convert("RGBA")

# ---------- judul: persis buat-layer.py ----------
d = ImageDraw.Draw(base, "RGBA")
cx = W // 2

def text_center(x, y, s, f, fill=INK, spacing=0):
    if spacing == 0:
        d.text((x, y), s, font=f, fill=fill, anchor="ma")
        return
    widths = [d.textlength(ch, font=f) for ch in s]
    total = sum(widths) + spacing * (len(s) - 1)
    cur = x - total / 2
    for ch, wch in zip(s, widths):
        d.text((cur, y), ch, font=f, fill=fill, anchor="la")
        cur += wch + spacing

text_center(cx, 110, "GENEALOGICAL TREE OF", corm(25, "Medium"), SEPIA, spacing=10)
text_center(cx, 130, "THE MONGOL FAMILY", corm(54, "Bold"), INK, spacing=4)
text_center(cx, 176, "one family, one empire — 1257", ital(38), SEPIA)

base.save(LAYERDIR / f"{PREFIX}-layer-base-parch.png")
print("base-parch:", base.size, base.mode, "sha256", sha(LAYERDIR / f"{PREFIX}-layer-base-parch.png"))

# ---------- komposit dengan 4 layer lama (tidak diubah) ----------
comp = base.copy()
for name in ("border", "tree", "portrait", "name-border"):
    p = LAYERDIR / f"{PREFIX}-layer-{name}.png"
    print(f"layer {name}: sha256 {sha(p)}")
    comp.alpha_composite(Image.open(p).convert("RGBA"))
comp.save(LAYERDIR / f"{PREFIX}-hasil-akhir.png")
comp_rgb = comp.convert("RGB")

# ---------- sheet bukti: hasil akhir + base lama vs base parch ----------
old_base = Image.open(OLD_BASE).convert("RGB")
MARGIN, GAP, LABEL_H = 24, 18, 46
main_w = 1920 - MARGIN * 2
main_h = round(main_w * H / W)
half_w = (main_w - GAP) // 2
half_h = round(half_w * H / W)
sheet_h = MARGIN * 2 + LABEL_H + main_h + GAP + LABEL_H + half_h
sheet = Image.new("RGB", (1920, sheet_h), (250, 246, 236))
sd = ImageDraw.Draw(sheet)

sd.text((MARGIN + 2, MARGIN + 4), "HASIL AKHIR  base parch > border > tree > portrait > name-border",
        font=corm(32, "Bold"), fill=INK)
sheet.paste(comp_rgb.resize((main_w, main_h), Image.LANCZOS), (MARGIN, MARGIN + LABEL_H))
sd.rectangle([MARGIN, MARGIN + LABEL_H, MARGIN + main_w - 1, MARGIN + LABEL_H + main_h - 1],
             outline=GOLD_D, width=2)

y2 = MARGIN + LABEL_H + main_h + GAP
sd.text((MARGIN + 2, y2 + 4), "BASE LAMA  parchment polos", font=corm(30, "Bold"), fill=INK)
x2 = MARGIN + half_w + GAP
sd.text((x2 + 2, y2 + 4), "BASE PARCH  parchment bertekstur terkunci Rel Thumbnail",
        font=corm(30, "Bold"), fill=INK)
sheet.paste(old_base.resize((half_w, half_h), Image.LANCZOS), (MARGIN, y2 + LABEL_H))
sheet.paste(base.convert("RGB").resize((half_w, half_h), Image.LANCZOS), (x2, y2 + LABEL_H))
for x in (MARGIN, x2):
    sd.rectangle([x, y2 + LABEL_H, x + half_w - 1, y2 + LABEL_H + half_h - 1],
                 outline=GOLD_D, width=2)

sheet.save(SHEET)
print("saved", SHEET, sheet.size)
