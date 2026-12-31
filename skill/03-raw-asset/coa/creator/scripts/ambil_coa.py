#!/usr/bin/env python3
"""Fetch every CK3 coat of arms into result/.

Skipper, 2026-12-26: "Disalin gapapa. Ambil semua aset
benderanya", expanded "Kok cuma 18 flag. Semua flag aja",
then split into own folders 10:53 WIB ("flag, coa dll ini
difolder sendiri sendiri"). Set terkunci [LOCKED Skipper 2026-12-26 11:02 WIB].

Source (accessed 2026-12-26): https://ck3db.com/raw/coats-of-arms.json
— every title with a written coat in
game/common/coat_of_arms (patch 1.21.0), one 128x128 RGBA
image per record, alpha preserved. Site terms, verbatim in
the dataset: "Unofficial fan reference. Not affiliated
with, endorsed or sponsored by Paradox Interactive. Crusader
Kings is a trademark of Paradox Interactive AB; game data
and art belong to it. Free to read and quote with a link to
the page the number came from." EU4 flags live in ../flag/.
No licence is claimed beyond what that page states. Game
art (C) Paradox Interactive; copies are the locked Atlas
set [LOCKED Skipper 2026-12-26 11:02 WIB].

Usage (from this folder):
  python3 creator/scripts/ambil_coa.py
"""
import hashlib
import io
import json
import re
import sys
import unicodedata
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
RESULT = ROOT / "result"
UA = {"User-Agent": "Mozilla/5.0 (Atlas Chronicle asset fetch)"}
STATUS = "[LOCKED Skipper 2026-12-26] CK3 coat-of-arms set; credit both fan source (ck3db.com) and Paradox mention"

CK3_JSON = "https://ck3db.com/raw/coats-of-arms.json"
LIC = ("Game art (c) Paradox Interactive, copied from "
       "ck3db.com (unofficial fan reference; site terms: "
       "free to read and quote with a link to the page). "
       "No licence beyond that is claimed.")

def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()

def slug(name):
    s = unicodedata.normalize("NFKD", name)
    s = s.encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s or "tanpa-nama"

def grab(rec):
    try:
        dest = RESULT / rec["file"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists() and dest.stat().st_size > 0:
            im = Image.open(dest); im.load()
        else:
            im = Image.open(io.BytesIO(fetch(rec["url"]))); im.load()
            if im.mode not in ("RGBA", "RGB"):
                im = im.convert("RGBA" if "A" in im.getbands() else "RGB")
            im.save(dest, "PNG")
        data = dest.read_bytes()
        rec.update(size=len(data), width=im.width, height=im.height,
                   mode=im.mode, sha256=hashlib.sha256(data).hexdigest(), ok=True)
    except Exception as e:  # report, never invent
        rec.update(ok=False, error=f"{type(e).__name__}: {e}")
    return rec

def finish(records):
    with ThreadPoolExecutor(max_workers=12) as ex:
        records = list(ex.map(grab, records))
    ok = [r for r in records if r["ok"]]
    gagal = [r for r in records if not r["ok"]]
    manifest = [{
        "name": r["file"], "size": r["size"], "sha256": r["sha256"],
        "external-name": True, "game": r["game"], "key": r["key"],
        "title_name": r["name"], "tier": r["tier"], "width": r["width"],
        "height": r["height"], "mode": r["mode"], "source": r["url"],
        "source_page": r["source_page"], "licence": r["licence"],
        "status": STATUS,
    } for r in sorted(ok, key=lambda r: r["file"])]
    path = RESULT / "MANIFEST.json"
    if not ok:
        print("tidak ada unduhan yang berhasil; MANIFEST tidak diubah")
        return 1
    # entri lama tidak pernah dibuang: yang gagal/hilang di sumber tetap,
    # dan status (mis. locked) entri lama dipertahankan
    lama = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else []
    gabung = {m["name"]: m for m in lama}
    for m in manifest:
        if m["name"] in gabung and gabung[m["name"]].get("status"):
            m["status"] = gabung[m["name"]]["status"]
        gabung[m["name"]] = m
    manifest = [gabung[n] for n in sorted(gabung)]
    path.write_text(
        json.dumps(manifest, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"ok {len(ok)}  gagal {len(gagal)}")
    for r in gagal:
        print("GAGAL", r["game"], r["key"], r["error"])
    return 1 if gagal else 0

def records():
    d = json.loads(fetch(CK3_JSON))
    return [{
        "game": "ck3", "key": r["key"], "name": r["name"],
        "tier": r["tier"], "url": r["image"],
        "file": f"{r['key']}-{slug(r['name'])}.png",
        "licence": LIC,
        "source_page": "https://ck3db.com/coat-of-arms",
    } for r in d["records"]]

def main():
    recs = records()
    print(f"CK3 records: {len(recs)}")
    return finish(recs)

if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
