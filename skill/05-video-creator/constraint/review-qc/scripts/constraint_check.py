#!/usr/bin/env python3
"""G-CONSTRAINT declaration check (locked 2026-12-24 troop rules).

Input JSON: {"shots": [{"id": str, "has_legend": bool,
  "legend": [party names], "siege": bool, "encircled": bool,
  "contact_shot": bool, "contact_visible": bool, "route": bool,
  "route_source": str|null, "schematic": bool,
  "legend_symbols": [drawn symbol names, e.g. "Flood"],
  "parties": [{"name": str, "drawn": bool, "acting": bool,
               "contact": bool, "garrison": bool, "vassal": bool,
               "vo_named": bool, "labelled": bool,
               "exits_castle": bool, "script_exit": bool}]}]}
Every flag above is required and must be a real boolean; a missing
or mistyped flag FAILs as NOT MEASURED, never defaults to false.
Exit 0 pass, 1 FAIL, 2 cannot run.
"""
import argparse
import json
import sys

SHOT_FLAGS = ["has_legend", "siege", "encircled", "contact_shot",
              "contact_visible", "route", "schematic"]
PARTY_FLAGS = ["drawn", "acting", "contact", "garrison", "vassal",
               "vo_named", "labelled", "exits_castle", "script_exit"]


def flags_ok(obj, names, where, fails):
    ok = True
    for n in names:
        if not isinstance(obj.get(n), bool):
            fails.append(f"{where}: flag {n} missing or not boolean: "
                         "NOT MEASURED")
            ok = False
    return ok


def check_shot(shot):
    fails = []
    sid = shot.get("id")
    if not sid:
        return ["shot without id: NOT MEASURED"]
    if not flags_ok(shot, SHOT_FLAGS, sid, fails):
        return fails
    parties = shot.get("parties")
    if not isinstance(parties, list) or not parties:
        return fails + [f"{sid}: parties missing/empty: NOT MEASURED"]
    drawn = []
    for p in parties:
        if not isinstance(p, dict) or not p.get("name"):
            fails.append(f"{sid}: party without name: NOT MEASURED")
            continue
        name = p["name"]
        if not flags_ok(p, PARTY_FLAGS, f"{sid}/{name}", fails):
            continue
        if p["garrison"] and (p["acting"] or p["contact"]) \
                and not p["drawn"]:
            fails.append(f"{sid}: acting/contacted garrison not drawn: {name}")
        if p["drawn"]:
            drawn.append(name)
            if p["garrison"] and not p["acting"] and not p["contact"]:
                fails.append(f"{sid}: idle non-contact garrison drawn: {name}")
            elif not p["acting"] and not p["contact"]:
                fails.append(f"{sid}: non-acting party drawn: {name}")
        if p["vassal"] and p["vo_named"]:
            if not p["acting"]:
                fails.append(f"{sid}: VO-named vassal must be acting "
                             f"(it moves with the force): {name}")
            if not p["drawn"] or not p["labelled"]:
                fails.append(f"{sid}: VO-named vassal without own "
                             f"labelled block: {name}")
        if p["exits_castle"] and not p["script_exit"]:
            fails.append(f"{sid}: castle exit not in script: {name}")
    legend = shot.get("legend")
    symbols = shot.get("legend_symbols", [])
    if not isinstance(symbols, list):
        fails.append(f"{sid}: legend_symbols not a list: NOT MEASURED")
        symbols = []
    if shot["has_legend"]:
        if not isinstance(legend, list):
            fails.append(f"{sid}: has_legend but legend list missing")
            legend = []
        for entry in legend:
            if entry not in drawn and entry not in symbols:
                fails.append(f"{sid}: legend lists absent party: {entry}")
        for name in drawn:
            if name not in legend:
                fails.append(f"{sid}: appearing party missing from legend: {name}")
    elif legend:
        fails.append(f"{sid}: legend entries present but has_legend false")
    if shot["siege"] and not shot["encircled"]:
        fails.append(f"{sid}: siege not encircled")
    if shot["contact_shot"] and not shot["contact_visible"]:
        fails.append(f"{sid}: contact shot without visible contact")
    src = shot.get("route_source")
    if shot["route"] and not (isinstance(src, str) and src.strip()) \
            and not shot["schematic"]:
        fails.append(f"{sid}: route without source or schematic mark")
    return fails


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", required=True)
    args = ap.parse_args()
    try:
        with open(args.shots, encoding="utf-8") as fh:
            shots = json.load(fh)["shots"]
        if not isinstance(shots, list) or not shots:
            raise ValueError("shots must be a non-empty list")
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR cannot read shots: {exc}")
        return 2
    fails = []
    for shot in shots:
        if not isinstance(shot, dict):
            fails.append("unreadable shot: NOT MEASURED")
            continue
        fails.extend(check_shot(shot))
    for msg in fails:
        print(f"FAIL {msg}")
    print(f"{'FAIL' if fails else 'PASS'} shots={len(shots)} "
          f"violations={len(fails)}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
