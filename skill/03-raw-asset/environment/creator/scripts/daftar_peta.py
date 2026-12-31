#!/usr/bin/env python3
"""Daftar panel peta yang dipakai plan blok, dengan rentang tile DEM-nya.

  python3 daftar_peta.py --ep 2 --out <folder> PLAN.json [PLAN.json ...]

Menulis daftar-peta-ep<N>.json dan .md. Tidak mengunduh apa pun.
"""
import argparse
import json
import math
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import render_panel_dem as rpd  # noqa: E402

BASE = HERE.parents[1] / "result" / "base-map"


def pusat_dari_bbox(b):
    m = (rpd.merc(b[1]) + rpd.merc(b[3])) / 2
    return [round((b[0] + b[2]) / 2, 2), round(math.degrees(math.atan(math.sinh(m))), 2)]


def jenis(span):
    return "dunia" if span >= 100 else "regional" if span > 24 else "dekat"


def kumpulkan(plans):
    """{(lon, lat, span): {beat...}} dari panel[] semua beat."""
    out = {}
    for f in plans:
        d = json.loads(pathlib.Path(f).read_text(encoding="utf-8"))
        for b in d.get("beats", []):
            for p in b.get("panel") or []:
                if not p.get("bbox") or not p.get("span_deg"):
                    continue
                c = pusat_dari_bbox(p["bbox"])
                out.setdefault((c[0], c[1], p["span_deg"]), set()).add(b["kode"])
    return out


def urut_beat(k):
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", k)]


def blok_dari(kode):
    """B12-03 -> 12; kode lain (prolog) -> 0."""
    m = re.match(r"B(\d+)", kode)
    return int(m.group(1)) if m else 0


def baris(peta):
    rows = []
    for (lon, lat, span), beat in peta.items():
        z = rpd.zoom_tile(span, 2560)
        x0, x1, y0, y1 = rpd.rentang_tile(rpd.bbox_dari_pusat_span((lon, lat), span, (16, 9)), z)
        # ada = panel dengan pusat (toleransi 0,05 derajat) dan span sama di repo
        ada = ""
        for m in sorted(BASE.glob("*panel-dem-span%d-*.meta.json" % span)):
            j = json.loads(m.read_text(encoding="utf-8"))
            c = j.get("pusat")
            if c and abs(c[0] - lon) <= 0.05 and abs(c[1] - lat) <= 0.05:
                ada = "base-map/" + m.name.replace(".meta.json", ".png")
        beat = sorted(beat, key=urut_beat)
        rows.append({"blok": sorted({blok_dari(k) for k in beat}),
                     "jenis": jenis(span), "pusat": [lon, lat], "span_deg": span,
                     "tile": {"z": z, "x": [x0, x1], "y": [y0, y1], "jumlah": (x1 - x0 + 1) * (y1 - y0 + 1)},
                     "beat": beat, "panel_di_repo": ada})
    rows.sort(key=lambda r: (r["blok"][0], -r["span_deg"], r["pusat"]))
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--ep", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("plan", nargs="+")
    a = ap.parse_args(argv)
    rows = baris(kumpulkan(a.plan))
    unik = {(r["tile"]["z"], x, y) for r in rows
            for x in range(r["tile"]["x"][0], r["tile"]["x"][1] + 1)
            for y in range(r["tile"]["y"][0], r["tile"]["y"][1] + 1)}
    belum = sum(not r["panel_di_repo"] for r in rows)
    out = pathlib.Path(a.out)
    nama = "daftar-peta-ep%d" % a.ep
    with open(out / (nama + ".json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump({"episode": a.ep, "panel": rows}, f, ensure_ascii=False, indent=1)
        f.write("\n")
    md = ["# Daftar peta episode %d" % a.ep, "",
          "Dibuat `creator/scripts/daftar_peta.py` dari plan blok; jangan disunting tangan.", "",
          "%d panel, %d belum ada di repo. %d tile DEM berbeda (sekitar %d MB, taksiran 100 KB per tile)."
          % (len(rows), belum, len(unik), round(len(unik) * 0.1)), "",
          "Jenis: dunia = lebar 100 derajat ke atas, regional = di atas 24, dekat = 24 ke bawah.", "",
          "## Izin unduh [LOCKED user 2026-12-31]", "",
          "Tile DEM (AWS Terrain Tiles) untuk baris di daftar ini boleh diunduh agen mana pun,",
          "termasuk Muse, tanpa bertanya lagi. Di luar daftar tetap minta izin user.", "",
          "## Cara membuat", "",
          "Cara biasa: `buat_blok.py <blok> --unduh` mengunduh tile yang kurang lalu merender",
          "panel bloknya sendiri. Satu panel saja:", "", "```text",
          "python3 skill/03-raw-asset/environment/creator/scripts/render_panel_dem.py \\",
          "    --pusat=<lon>,<lat> --span-deg <lebar> --nama <nama>-span<lebar> \\",
          "    --out skill/03-raw-asset/environment/result/base-map/<tanggal>-<nama>-environment-base-map-panel-dem-span<lebar>-uji.png \\",
          "    --tiles-dir <folder tile> --rivers-zip <zip sungai> --izinkan-unduh",
          "```", "",
          "Atribusi dan lisensi: `MANIFEST-DATA-LUAR.md` §1 dan §3.", "",
          "## Panel", "",
          "| Blok | Jenis | Pusat (lon, lat) | Lebar (derajat) | Tile z/x/y | Jumlah | Di repo |",
          "|---|---|---|---|---|---|---|"]
    for r in rows:
        t = r["tile"]
        md.append("| %s | %s | %s, %s | %s | %d/%d-%d/%d-%d | %d | %s |" % (
            ", ".join(str(x or "prolog") for x in r["blok"]), r["jenis"], r["pusat"][0], r["pusat"][1], r["span_deg"],
            t["z"], t["x"][0], t["x"][1], t["y"][0], t["y"][1], t["jumlah"],
            "ada" if r["panel_di_repo"] else "belum"))
    with open(out / (nama + ".md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(md) + "\n")
    print("%d panel, %d belum ada, %d tile unik" % (len(rows), belum, len(unik)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
