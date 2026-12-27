#!/usr/bin/env python3
"""Fixture banner_layers: gate layer1/layer2/composite."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]
                       / "creator" / "scripts"))
from PIL import Image, ImageDraw  # noqa: E402
from banner_layers import check_layers, clean_alpha  # noqa: E402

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
print("test_banner_layers PASS")
