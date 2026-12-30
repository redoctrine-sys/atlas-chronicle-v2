#!/usr/bin/env python3
"""G-LAYOUT rect proof: label overlap and out-of-frame are FAIL.

Input JSON: {"frame": [w, h], "safe_margin": px (optional),
"level": "world|war|micro" (wajib; region/tactical superseded),
"rects": [{"id": str, "kind": "label|inset|legend|title|panel|other|banner|troop|compass|scale-bar|subtitle|date-card",
"x": n, "y": n, "w": n, "h": n}, ...]}
Exit 0 pass (WARN allowed), 1 FAIL, 2 cannot run, 3 NOT MEASURED
(level tidak dideklarasikan). Furniture [LOCKED 2026-12-26]:
scale-bar terlarang; compass world saja + alpha fade wajib
terdeklarasi; banner bukan war/micro & tidak bersama troop;
date-card (chip tahun merah) semua level, maks satu (tidak dobel).
[TEST] safe-area violations WARN only; overlap/out-of-frame FAIL.
"""
import argparse
import json
import math
import sys


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rects", required=True)
    args = ap.parse_args()
    try:
        with open(args.rects, encoding="utf-8") as fh:
            data = json.load(fh)
        fw, fhgt = data["frame"]
        rects = data["rects"]
        margin = data.get("safe_margin", 0)
        if not isinstance(margin, (int, float)) or isinstance(margin, bool):
            raise ValueError("bad safe_margin")
        if not (isinstance(fw, (int, float)) and isinstance(fhgt, (int, float))
                and fw > 0 and fhgt > 0 and isinstance(rects, list)
                and rects):
            raise ValueError("bad frame/rects (non-empty required)")
    except Exception as exc:  # noqa: BLE001 - report, exit 2
        print(f"ERROR cannot read rects: {exc}")
        return 2

    level = data.get("level")
    fails, warns = [], []
    if level in ("region", "tactical"):
        fails.append(f"level {level!r} superseded: zoom kontinu [LOCKED 2026-12-25]")
    elif level not in ("world", "war", "micro"):
        print(f"NOT MEASURED level {level!r} tidak dideklarasikan/dikenal")
        return 3
    seen = set()
    clean = []
    for r in rects:
        try:
            rid, kind = str(r["id"]), str(r["kind"])
            x, y, w, h = (float(r[k]) for k in ("x", "y", "w", "h"))
        except Exception:  # noqa: BLE001
            fails.append(f"unreadable rect: {r!r}")
            continue
        if not all(math.isfinite(v) for v in (x, y, w, h)) or w <= 0 or h <= 0:
            fails.append(f"{rid}: non-finite or empty rect")
            continue
        if kind not in ("label", "inset", "legend", "title", "panel",
                        "other", "banner", "troop", "compass",
                        "scale-bar", "subtitle", "date-card"):
            fails.append(f"{rid}: unknown kind {kind!r}: NOT MEASURED")
            continue
        if rid in seen:
            fails.append(f"{rid}: duplicate id")
        seen.add(rid)
        if x < 0 or y < 0 or x + w > fw or y + h > fhgt:
            fails.append(f"{rid}: outside frame")
        if margin and (x < margin or y < margin
                       or x + w > fw - margin or y + h > fhgt - margin):
            warns.append(f"{rid}: outside safe margin {margin} [TEST]")
        if kind == "scale-bar":
            fails.append(f"{rid}: scale-bar DICABUT [LOCKED 2026-12-26]")
        if kind == "compass" and level != "world":
            fails.append(f"{rid}: compass di {level} [LOCKED: world saja]")
        if kind == "compass":
            alpha = r.get("alpha")
            if not isinstance(alpha, (int, float)) or \
                    isinstance(alpha, bool) or not 0 < alpha <= 1:
                fails.append(f"{rid}: compass tanpa alpha fade "
                             "terdeklarasi 0<alpha<=1 [LOCKED: world "
                             "saja lalu fade]")
        if kind == "banner" and level in ("war", "micro"):
            fails.append(f"{rid}: banner di {level} [LOCKED: world-theatre saja]")
        # date-card = chip tahun merah pop-up: sah di world juga
        # (tahun berganti), bukan hanya war/micro.
        clean.append((rid, kind, x, y, w, h))

    kinds = {r[1] for r in clean}
    if sum(1 for r in clean if r[1] == "date-card") > 1:
        fails.append("date-card dobel: chip tahun hanya satu pemilik")
    if "banner" in kinds and "troop" in kinds:
        fails.append("banner bersama troop [LOCKED 2026-12-26]")
    labels = [r for r in clean if r[1] == "label"]
    furniture = [r for r in clean if r[1] in
                 ("inset", "legend", "title", "panel", "subtitle",
                  "date-card", "banner", "compass")]
    for a in labels:
        for b in furniture:
            if (a[2] < b[2] + b[4] and b[2] < a[2] + a[4]
                    and a[3] < b[3] + b[5] and b[3] < a[3] + a[5]):
                fails.append(f"label over furniture: {a[0]} x {b[0]}")
    for i, a in enumerate(furniture):
        for b in furniture[i + 1:]:
            if (a[2] < b[2] + b[4] and b[2] < a[2] + a[4]
                    and a[3] < b[3] + b[5] and b[3] < a[3] + a[5]):
                fails.append(f"furniture overlap: {a[0]} x {b[0]}")
    for i, a in enumerate(labels):
        for b in labels[i + 1:]:
            if (a[2] < b[2] + b[4] and b[2] < a[2] + a[4]
                    and a[3] < b[3] + b[5] and b[3] < a[3] + a[5]):
                fails.append(f"label overlap: {a[0]} x {b[0]}")

    for msg in warns:
        print(f"WARN {msg}")
    for msg in fails:
        print(f"FAIL {msg}")
    print(f"{'FAIL' if fails else 'PASS'} rects={len(clean)} "
          f"labels={len(labels)} warns={len(warns)}")
    return 1 if fails else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
