"""Render Rel Timeline alpha PNG: arc rails + still cards + leader lines.
Usage: rel_timeline_alpha.py <still-card-dir> <out-alpha.png> [composite-out.png]
Composite needs locked background/wash/font paths via env REL_BG, REL_WASH, REL_FONT.
"""
import os, pathlib, sys
from PIL import Image, ImageChops, ImageDraw

W, H = 2048, 1152
ARCS = [(168,52,42),(45,105,185),(90,130,70),(150,110,40),(110,70,140),(60,140,150)]

def render_alpha(still_dir):
    alpha = Image.new('RGBA', (W, H), (0,0,0,0)); d = ImageDraw.Draw(alpha)
    rail_y = [560 + i*22 for i in range(6)]
    for y, c in zip(rail_y, ARCS):
        d.line([(180, y), (1900, y)], fill=c+(220,), width=3)
    files = sorted(pathlib.Path(still_dir).glob('*.png'))
    for i, p in enumerate(files):
        cw, ch = 130, 73; x = 220 + i*66; top = i % 2 == 0
        cy = (150 if i % 4 == 0 else 320) if top else (760 if i % 4 == 1 else 930)
        if top and x < 850: cy = 430
        alpha.paste(Image.open(p).convert('RGB').resize((cw, ch)), (x, cy))
        d.rectangle([x, cy, x+cw, cy+ch], outline=(90,60,30,255), width=3)
        node_y = rail_y[i % 6]
        d.line([(x+cw//2, cy+ch if top else cy), (x+cw//2, node_y)], fill=ARCS[i % 6]+(200,), width=2)
        d.ellipse([x+cw//2-5, node_y-5, x+cw//2+5, node_y+5], fill=ARCS[i % 6]+(255,))
    return alpha

def composite(alpha):
    bg = Image.open(os.environ['REL_BG']).convert('RGB')
    wash = Image.open(os.environ['REL_WASH']).convert('RGB').resize(bg.size)
    out = ImageChops.multiply(bg, wash)
    font = Image.open(os.environ['REL_FONT']).convert('RGB')
    fw = 700; font = font.resize((fw, int(font.height*fw/font.width)))
    canvas = Image.new('RGB', bg.size, (255,255,255)); canvas.paste(font, (60, 40))
    out = ImageChops.multiply(out, canvas).convert('RGBA'); out.alpha_composite(alpha)
    return out.convert('RGB')

if __name__ == '__main__':
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    alpha = render_alpha(sys.argv[1]); alpha.save(sys.argv[2])
    if len(sys.argv) > 3: composite(alpha).save(sys.argv[3])
    print('ok', sys.argv[2])
