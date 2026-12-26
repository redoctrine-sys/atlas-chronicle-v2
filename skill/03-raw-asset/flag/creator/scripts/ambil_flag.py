#!/usr/bin/env python3
"""Fetch every CK3 coat of arms and every EU4 flag into result/.

Skipper, 2026-12-26: "Disalin gapapa. Ambil semua aset
benderanya", expanded "Kok cuma 18 flag. Semua flag aja", own
folder "flag" in raw-asset. Candidate set, awaiting Skipper's
lock verdict; nothing here is locked.

Sources (accessed 2026-12-26):
- CK3: https://ck3db.com/raw/coats-of-arms.json — every title
  with a written coat in game/common/coat_of_arms (patch
  1.21.0), one image per record. Site terms, verbatim in the
  dataset: "Unofficial fan reference. Not affiliated with,
  endorsed or sponsored by Paradox Interactive. Crusader Kings
  is a trademark of Paradox Interactive AB; game data and art
  belong to it. Free to read and quote with a link to the page
  the number came from."
- EU4: https://eu4db.com/country-tags/ — every country tag
  (974, game version 1.37.5) with /img/flags/<TAG>.webp.
  EU4DB creators page: everything on EU4DB can go into a
  guide/video/wiki/blog with the page named as source; the
  underlying game art belongs to Paradox Interactive.

No licence is claimed beyond what those pages state. Game art
(C) Paradox Interactive; these copies are a candidate working
set for Atlas, status UNSELECTED until Skipper verdicts.

Output: result/ck3/<title_id>-<slug>.png (128x128 RGBA as
served), result/eu4/<TAG>-<slug>.png (64x64 as served, no
alpha in source), result/MANIFEST.json with one entry per
file (source URL, licence note, sha256, external-name true),
and a summary sheet (count + examples) when --sheet is given.

Usage (from the flag/ folder):
  python3 creator/scripts/ambil_flag.py [--sheet PATH]
"""
import argparse
import hashlib
import html
import io
import json
import re
import sys
import unicodedata
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
RESULT = ROOT / "result"
UA = {"User-Agent": "Mozilla/5.0 (Atlas Chronicle asset fetch)"}
CK3_JSON = "https://ck3db.com/raw/coats-of-arms.json"
EU4_TAGS = "https://eu4db.com/country-tags/"
LIC_CK3 = ("Game art (c) Paradox Interactive, copied from "
           "ck3db.com (unofficial fan reference; site terms: "
           "free to read and quote with a link to the page). "
           "No licence beyond that is claimed.")
LIC_EU4 = ("Game art (c) Paradox Interactive, copied from "
           "eu4db.com (unofficial; creators page allows reuse "
           "in guide/video/wiki/blog with the page named as "
           "source). No licence beyond that is claimed.")
STATUS = "UNSELECTED candidate — awaiting Skipper lock verdict"


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def slug(name):
    s = unicodedata.normalize("NFKD", name)
    s = s.encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s or "tanpa-nama"


def ck3_records():
    d = json.loads(fetch(CK3_JSON))
    out = []
    for r in d["records"]:
        out.append({
            "game": "ck3", "key": r["key"], "name": r["name"],
            "tier": r["tier"], "url": r["image"],
            "file": f"ck3/{r['key']}-{slug(r['name'])}.png",
            "licence": LIC_CK3,
            "source_page": "https://ck3db.com/coat-of-arms",
        })
    return out


def eu4_records():
    page = fetch(EU4_TAGS).decode("utf-8", "ignore")
    rows = re.findall(
        r"<code>([A-Z0-9]{3})</code></td><th><span[^>]*>"
        r"<img[^>]*src=\"/img/flags/[A-Z0-9]{3}\.webp\"[^>]*>"
        r"(?:<a[^>]*>)?([^<]+)", page)
    out, seen = [], set()
    for tag, name in rows:
        if tag in seen:
            continue
        seen.add(tag)
        name = html.unescape(name).strip()
        out.append({
            "game": "eu4", "key": tag, "name": name, "tier": "",
            "url": f"https://eu4db.com/img/flags/{tag}.webp",
            "file": f"eu4/{tag}-{slug(name)}.png",
            "licence": LIC_EU4, "source_page": EU4_TAGS,
        })
    return out


def grab(rec):
    try:
        dest = RESULT / rec["file"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists() and dest.stat().st_size > 0:
            im = Image.open(dest)
            im.load()
        else:
            raw = fetch(rec["url"])
            im = Image.open(io.BytesIO(raw))
            im.load()
            if im.mode not in ("RGBA", "RGB"):
                im = im.convert("RGBA" if "A" in im.getbands()
                                else "RGB")
            im.save(dest, "PNG")
        data = dest.read_bytes()
        rec.update(size=len(data), width=im.width,
                   height=im.height, mode=im.mode,
                   sha256=hashlib.sha256(data).hexdigest(),
                   ok=True)
    except Exception as e:  # report, never invent
        rec.update(ok=False, error=f"{type(e).__name__}: {e}")
    return rec


def sheet(records, path):
    ok = [r for r in records if r["ok"]]
    ck3 = [r for r in ok if r["game"] == "ck3"]
    eu4 = [r for r in ok if r["game"] == "eu4"]
    contoh_ck3 = ["e_byzantium", "e_mongol_empire", "e_ilkhanate",
                  "e_golden_horde", "k_england", "k_rum",
                  "k_georgia", "k_venice", "e_viet", "k_delhi",
                  "k_jerusalem", "e_latin_empire"]
    contoh_eu4 = ["BYZ", "MAM", "ENG", "CAS", "GEO", "VEN",
                  "PAP", "TUR", "MNG", "DAI", "DEL", "NOV"]
    by = {(r["game"], r["key"]): r for r in ok}
    W, H = 1920, 1180
    img = Image.new("RGB", (W, H), (240, 232, 214))
    d = ImageDraw.Draw(img)
    try:
        f_big = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 44)
        f_mid = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 27)
        f_sm = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 21)
    except OSError:
        f_big = f_mid = f_sm = ImageFont.load_default()
    d.text((48, 36), "Flag CK3 + EU4 — semua aset bendera",
           fill=(40, 30, 20), font=f_big)
    d.text((48, 100),
           f"CK3 coat of arms: {len(ck3)} title  ·  "
           f"EU4 flag: {len(eu4)} tag  ·  total {len(ok)}",
           fill=(70, 55, 35), font=f_mid)
    d.text((48, 142),
           "Calon [UNSELECTED], menunggu vonis kunci Skipper. "
           "Sumber: ck3db.com (1.21.0) + eu4db.com (1.37.5). "
           "Art (c) Paradox Interactive.",
           fill=(70, 55, 35), font=f_sm)

    def blok(y, judul, game, keys):
        d.text((48, y), judul, fill=(40, 30, 20), font=f_mid)
        x = 48
        for k in keys:
            r = by.get((game, k))
            if not r:
                continue
            im = Image.open(RESULT / r["file"]).convert("RGBA")
            im = im.resize((128, 128), Image.NEAREST)
            bg = Image.new("RGBA", (128, 128), (255, 252, 244, 255))
            bg.alpha_composite(im)
            img.paste(bg.convert("RGB"), (x, y + 48))
            d.rectangle([x, y + 48, x + 128, y + 176],
                        outline=(150, 130, 100))
            label = r["name"][:14]
            d.text((x, y + 184), label, fill=(40, 30, 20), font=f_sm)
            d.text((x, y + 210), r["key"][:14],
                   fill=(110, 90, 65), font=f_sm)
            x += 152
        return y + 280

    y = blok(210, "CK3 — contoh (dari %d)" % len(ck3),
             "ck3", contoh_ck3)
    y = blok(y + 30, "EU4 — contoh (dari %d)" % len(eu4),
             "eu4", contoh_eu4)
    gagal = [r for r in records if not r["ok"]]
    d.text((48, y + 40),
           f"Gagal diambil: {len(gagal)}"
           + ("" if not gagal else " — " + ", ".join(
               r["key"] for r in gagal[:12])),
           fill=(120, 50, 40) if gagal else (70, 55, 35),
           font=f_mid)
    img.save(path)
    return path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sheet", default="")
    args = ap.parse_args()
    records = ck3_records() + eu4_records()
    print(f"CK3 records: {sum(r['game']=='ck3' for r in records)}"
          f"  EU4 records: {sum(r['game']=='eu4' for r in records)}")
    with ThreadPoolExecutor(max_workers=12) as ex:
        records = list(ex.map(grab, records))
    ok = [r for r in records if r["ok"]]
    gagal = [r for r in records if not r["ok"]]
    manifest = [{
        "name": r["file"], "size": r["size"],
        "sha256": r["sha256"], "external-name": True,
        "game": r["game"], "key": r["key"],
        "title_name": r["name"], "tier": r["tier"],
        "width": r["width"], "height": r["height"],
        "mode": r["mode"], "source": r["url"],
        "source_page": r["source_page"],
        "licence": r["licence"], "status": STATUS,
    } for r in sorted(ok, key=lambda r: r["file"])]
    (RESULT / "MANIFEST.json").write_text(
        json.dumps(manifest, indent=1, ensure_ascii=False) + "\n")
    print(f"ok {len(ok)}  gagal {len(gagal)}")
    for r in gagal:
        print("GAGAL", r["game"], r["key"], r["error"])
    if args.sheet:
        print("sheet:", sheet(records, args.sheet))
    return 1 if gagal else 0


if __name__ == "__main__":
    sys.exit(main())
