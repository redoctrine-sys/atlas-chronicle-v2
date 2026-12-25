#!/usr/bin/env python3
"""Measure a reference image: palette+share, histogram, metadata, OCR if present.
Tools: Pillow (MIT-CMU); tesseract (Apache-2.0) optional external."""
import argparse, json, shutil, subprocess, sys
from PIL import Image

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("image"); ap.add_argument("--colors", type=int, default=6)
    a = ap.parse_args()
    im = Image.open(a.image); rgb = im.convert("RGB")
    small = rgb.resize((200, max(1, int(200*rgb.height/rgb.width))))
    q = small.quantize(colors=a.colors); pal = q.getpalette(); counts = sorted(q.getcolors(), reverse=True)
    total = sum(c for c,_ in counts)
    palette = [{"hex":"#%02x%02x%02x" % tuple(pal[i*3:i*3+3]), "share":round(c/total,4)} for c,i in counts]
    hist = rgb.convert("L").histogram(); px = sum(hist)
    mean_lum = round(sum(i*h for i,h in enumerate(hist))/px,2)
    dark = round(sum(hist[:64])/px,4); bright = round(sum(hist[192:])/px,4)
    ocr = {"status":"NOT MEASURED","reason":"tesseract not installed"}
    if shutil.which("tesseract"):
        r = subprocess.run(["tesseract",a.image,"stdout"],capture_output=True,text=True)
        ocr = {"status":"MEASURED","text":r.stdout.strip()[:2000]} if r.returncode==0 else {"status":"NOT MEASURED","reason":"tesseract failed"}
    print(json.dumps({"mode":"image","file":a.image,"format":im.format,
      "width":im.width,"height":im.height,"aspect":round(im.width/im.height,3),
      "palette":palette,"mean_luminance_0_255":mean_lum,
      "dark_share":dark,"bright_share":bright,
      "metadata_keys":sorted(str(k) for k in im.info.keys()),"ocr":ocr}, indent=2))
    return 0
if __name__ == "__main__": sys.exit(main())
