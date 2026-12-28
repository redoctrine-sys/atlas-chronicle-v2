#!/usr/bin/env python3
"""Fixture banner_layers: gate layer1/layer2/composite."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]
                       / "creator" / "scripts"))
from PIL import Image, ImageDraw  # noqa: E402
from banner_layers import (BEARER_TOP, check_layers,  # noqa: E402
                           clean_alpha, cloth_bbox,
                           shield_file)

# layer1 sintetis: kain merah + bearer, sisa putih opak
l1 = Image.new("RGBA", (300, 600), (0, 0, 0, 0))
d = ImageDraw.Draw(l1)
d.rectangle([50, 20, 250, 380], fill=(180, 40, 40, 255))
d.rectangle([130, 400, 170, 580], fill=(120, 110, 100, 255))
d.rectangle([0, 590, 40, 599], fill=(250, 250, 250, 255))
cloth = (50, 20, 251, 381)
coa = (110, 160, 191, 241)
l2 = Image.new("RGBA", l1.size, (0, 0, 0, 0))
ImageDraw.Draw(l2).rectangle(
    [coa[0], coa[1], coa[2] - 1, coa[3] - 1],
    fill=(40, 80, 160, 255))
comp = l1.copy()
comp.alpha_composite(l2)

# kotor: sisa putih opak -> FAIL
assert check_layers(l1, l2, comp, cloth, coa), "white lolos"
# bersih sesudah clean_alpha -> PASS
l1c = clean_alpha(l1)
compc = l1c.copy()
compc.alpha_composite(l2)
assert check_layers(l1c, l2, compc, cloth, coa) == []
# CoA geser dari tengah -> FAIL
bad = (70, 160, 151, 241)
l2b = Image.new("RGBA", l1.size, (0, 0, 0, 0))
ImageDraw.Draw(l2b).rectangle(
    [bad[0], bad[1], bad[2] - 1, bad[3] - 1],
    fill=(40, 80, 160, 255))
compb = l1c.copy()
compb.alpha_composite(l2b)
assert check_layers(l1c, l2b, compb, cloth, bad), "geser lolos"
# B2: kain merah + CoA merah signifikan -> FAIL anti-tabrakan
l2r = Image.new("RGBA", l1.size, (0, 0, 0, 0))
ImageDraw.Draw(l2r).rectangle(
    [coa[0], coa[1], coa[2] - 1, coa[3] - 1],
    fill=(170, 45, 45, 255))
compr = l1c.copy()
compr.alpha_composite(l2r)
v = check_layers(l1c, l2r, compr, cloth, coa)
assert any("bertabrakan" in x for x in v), v
print("test_banner_layers PASS")
# B3 review Sonnet 2026-12-28: cloth_bbox kain abu/hitam/
# krem polos dulu crash min() kosong (deteksi saturasi);
# siluet alpha wajib tepat untuk semua warna kain.
for nama, warna in (("abu", (128, 128, 128, 255)),
                    ("hitam", (10, 10, 10, 255)),
                    ("krem", (238, 228, 205, 255)),
                    ("merah", (180, 40, 40, 255))):
    im = Image.new("RGBA", (300, 600), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([50, 20, 249, 339], fill=warna)  # kain
    d.rectangle([130, 400, 169, 579],
                fill=(120, 110, 100, 255))  # bearer di bawah
    assert cloth_bbox(im, "swallowtail") == (50, 20, 249, 339), \
        (nama, cloth_bbox(im, "swallowtail"))
# zona kosong / bentuk asing: ValueError jelas, bukan crash
for buruk in (lambda: cloth_bbox(
        Image.new("RGBA", (300, 600), (0, 0, 0, 0)),
        "swallowtail"),
        lambda: cloth_bbox(l1c, "bentuk-asing")):
    try:
        buruk()
    except ValueError:
        pass
    else:
        raise AssertionError("cloth_bbox buruk harus FAIL")
# aset nyata: base hravenian abu/hitam/krem bbox sama
# persis dengan merah (siluet sama, warna kain beda) dan
# dekat bbox saturasi lama (78,8,336,674) selisih <=6px.
RESULT = (Path(__file__).resolve().parents[2] / "result")
bbox_warna = {}
for warna in ("abu", "hitam", "krem", "merah"):
    f = RESULT / ("20261227-umum-banner-label-banner-"
                  f"hravenian-{warna}-troop-generatif-"
                  "alpha-uji-v0.1.0.png")
    bbox_warna[warna] = cloth_bbox(
        Image.open(f).convert("RGBA"), "hravenian")
assert len(set(bbox_warna.values())) == 1, bbox_warna
lama = (78, 8, 336, 674)
assert all(abs(a - b) <= 6 for a, b in
           zip(bbox_warna["abu"], lama)), bbox_warna
# B6: BEARER_TOP + shield_file rumahnya modul aktif ini;
# script superseded mengimpor dari sini, bukan sebaliknya.
assert BEARER_TOP["hravenian"] == 0.675
assert shield_file("mongol").name == (
    "20261226-baghdad-shield-mongol-flag-coa-alpha.png")
assert shield_file("mongol").is_file()
import banner_coa  # noqa: E402
import banner_gemini_detail  # noqa: E402
assert banner_coa.shield_file is shield_file
assert banner_gemini_detail.BEARER_TOP is BEARER_TOP
print("test_banner_layers PASS (termasuk B3 abu/hitam/krem"
      " + B6 rumah aktif)")
# R2 review ulang Sonnet 2026-12-28: baris sempit
# tiang/finial di atas kain tidak menggeser bbox.
im = Image.new("RGBA", (300, 600), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
d.rectangle([149, 2, 150, 19], fill=(90, 70, 50, 255))  # finial
d.rectangle([50, 20, 249, 339], fill=(180, 40, 40, 255))
assert cloth_bbox(im, "swallowtail") == (50, 20, 249, 339), \
    cloth_bbox(im, "swallowtail")
# R2: check_layers atas 4 composite asli UJI
# 20261227-baghdad-*: centering lulus semua; England
# hanya FAIL tabrakan warna (diklaim), tiga lain bersih.
# PNG wajib termaterialisasi (bukan pointer LFS).
for pihak, bentuk in (("abbasid", "membulat"),
                      ("england", "swallowtail"),
                      ("mamluk", "lancip-v"),
                      ("mongol", "swallowtail")):
    pre = (f"20261227-baghdad-banner-label-banner-{pihak}-"
           f"{bentuk}-")
    l1a = Image.open(
        RESULT / (pre + "layer1-base-alpha-uji-v0.1.0.png")
    ).convert("RGBA")
    l2a = Image.open(
        RESULT / (pre + "layer2-coa-alpha-uji-v0.1.0.png")
    ).convert("RGBA")
    compa = Image.open(
        RESULT / (pre + "composite-uji-v0.1.0.png")
    ).convert("RGBA")
    v = check_layers(l1a, l2a, compa,
                     cloth_bbox(l1a, bentuk),
                     l2a.getchannel("A").getbbox())
    assert not any("centered" in x for x in v), (pihak, v)
    if pihak == "england":
        assert v and all("bertabrakan" in x for x in v), v
    else:
        assert v == [], (pihak, v)
print("test_banner_layers PASS (R2 finial + 4 composite "
      "asli: centering lulus, England tabrakan saja)")
