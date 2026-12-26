#!/usr/bin/env python3
"""Measure a reference image: palette+share, histogram, metadata, OCR,
edges/texture (OpenCV), precise palette (colorgram), perceptual hash
(ImageHash). Every optional tool degrades to NOT MEASURED, never fake.
Tools: Pillow (MIT-CMU); OpenCV (Apache-2.0); colorgram.py (MIT);
ImageHash (BSD-2-Clause); tesseract (Apache-2.0) external.
Run with the visual venv python where installed (see skill/00-tools)."""
import argparse, json, shutil, subprocess, sys
try:
    from PIL import Image
except ImportError:
    print(json.dumps({"mode": "image", "status": "NOT MEASURED",
                      "reason": "Pillow not installed (use the visual venv python)"}))
    sys.exit(2)

def nm(reason): return {"status": "NOT MEASURED", "reason": reason}

def colorgram_palette(path, n):
    try:
        import colorgram
    except ImportError:
        return nm("colorgram not installed")
    try:
        cols = colorgram.extract(path, n)
        return {"status": "MEASURED", "palette": [
            {"hex": "#%02x%02x%02x" % (c.rgb.r, c.rgb.g, c.rgb.b),
             "share": round(c.proportion, 4),
             "hsl": [c.hsl.h, c.hsl.s, c.hsl.l]} for c in cols]}
    except Exception as e:
        return nm(f"colorgram failed: {e}")

def cv2_edges(path):
    try:
        import cv2, numpy as np
    except ImportError:
        return nm("opencv not installed")
    img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    if img is None: return nm("opencv could not read image")
    small = cv2.resize(img, (640, max(1, int(640 * img.shape[0] / img.shape[1]))))
    edges = cv2.Canny(small, 50, 150)
    lap = cv2.Laplacian(small, cv2.CV_64F)
    gx = cv2.Sobel(small, cv2.CV_64F, 1, 0); gy = cv2.Sobel(small, cv2.CV_64F, 0, 1)
    return {"status": "MEASURED", "opencv_version": cv2.__version__,
      "edge_density": round(float((edges > 0).mean()), 4),
      "laplacian_variance": round(float(lap.var()), 2),
      "gradient_mean": round(float(np.sqrt(gx**2 + gy**2).mean()), 2),
      "texture_std": round(float(small.std()), 2)}

def perceptual_hash(im):
    try:
        import imagehash
    except ImportError:
        return nm("imagehash not installed")
    return {"status": "MEASURED",
      "phash": str(imagehash.phash(im)), "dhash": str(imagehash.dhash(im)),
      "ahash": str(imagehash.average_hash(im))}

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
    ocr = nm("tesseract not installed")
    if shutil.which("tesseract"):
        r = subprocess.run(["tesseract",a.image,"stdout"],capture_output=True,text=True)
        if r.returncode == 0:
            text = r.stdout.strip()
            ocr = {"status":"MEASURED","text":text[:2000],
                   "word_count":len(text.split()),"char_count":len(text)}
        else:
            ocr = nm("tesseract failed")
    print(json.dumps({"mode":"image","file":a.image,"format":im.format,
      "width":im.width,"height":im.height,"aspect":round(im.width/im.height,3),
      "palette":palette,"colorgram":colorgram_palette(a.image, a.colors),
      "mean_luminance_0_255":mean_lum,
      "dark_share":dark,"bright_share":bright,
      "edges_texture":cv2_edges(a.image),
      "perceptual_hash":perceptual_hash(rgb),
      "metadata_keys":sorted(str(k) for k in im.info.keys()),"ocr":ocr,
      "not_measured":["EXIF/IPTC/XMP provenance detail (ExifTool not run)",
        "OCR text positions","small-size legibility","negative-space/hierarchy shares"]}, indent=2))
    return 0
if __name__ == "__main__": sys.exit(main())
