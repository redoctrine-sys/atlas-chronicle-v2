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
               "exits_castle": bool, "script_exit": bool,
               "color": "#rrggbb" or [r, g, b]}]}]}
A VO-named vassal must declare `color`, different from the
declared colour of every other drawn party in the shot
[LOCKED 2026-12-24: own labelled block, different colour from
its overlord]. A missing/unreadable colour on the vassal or on
any other drawn party FAILs as NOT MEASURED — the difference
is never taken on trust. Exact equality FAILs; near-identical
but distinct colours are the MANUAL frame item (no threshold
is invented here).
Every flag above is required and must be a real boolean; a missing
or mistyped flag FAILs as NOT MEASURED, never defaults to false.
Exit 0 pass, 1 FAIL, 2 cannot run.

legend_symbols is a closed enum of drawn map symbols (normalised
case/space-insensitively): flood, attack, flank, retreat,
rout, route, sea-route, contact, siege, castle, port, capital,
pin, ship, banner. Fire/api is deleted everywhere [LOCKED
Skipper 2026-12-27] and shield carries no legend entry, so
neither is in the enum. Anything else FAILs, and a party name
in legend_symbols FAILs even if it matches an enum word: symbols
declare drawn marks, never parties, so an absent party cannot be
smuggled into the legend as a "symbol" (e.g. "Franks").
"""
import argparse
import json
import sys

SHOT_FLAGS = ["has_legend", "siege", "encircled", "contact_shot",
              "contact_visible", "route", "schematic"]
PARTY_FLAGS = ["drawn", "acting", "contact", "garrison", "vassal",
               "vo_named", "labelled", "exits_castle", "script_exit"]
LEGEND_SYMBOLS = {"flood", "attack", "flank", "retreat",
                  "rout", "route", "sea-route", "contact", "siege",
                  "castle", "port", "capital", "pin", "ship",
                  "banner"}  # no Shield legend entry [LOCKED layout]


def norm_color(v):
    """'#rrggbb' / 'rrggbb' / [r,g,b] -> (r,g,b) ints, else None."""
    if isinstance(v, str):
        s = v.strip().lstrip("#")
        if len(s) == 6 and all(c in "0123456789abcdefABCDEF"
                               for c in s):
            return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
        return None
    if isinstance(v, list) and len(v) == 3 and all(
            isinstance(x, int) and not isinstance(x, bool)
            and 0 <= x <= 255 for x in v):
        return tuple(v)
    return None


def norm_symbol(v):
    return " ".join(str(v).strip().lower().split())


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
    for p in parties:
        if not (isinstance(p, dict) and p.get("name")
                and p.get("vassal") is True
                and p.get("vo_named") is True):
            continue
        name = p["name"]
        own = norm_color(p.get("color"))
        if own is None:
            fails.append(f"{sid}: VO-named vassal {name} without a "
                         "readable declared color (#rrggbb or "
                         "[r,g,b]): different-colour rule NOT "
                         "MEASURED")
            continue
        for q in parties:
            if q is p or not isinstance(q, dict) \
                    or q.get("drawn") is not True:
                continue
            other = norm_color(q.get("color"))
            if other is None:
                fails.append(
                    f"{sid}: drawn party {q.get('name')} without a "
                    f"readable declared color: vassal {name} "
                    "different-colour rule NOT MEASURED")
            elif other == own:
                fails.append(
                    f"{sid}: VO-named vassal {name} colour "
                    f"{own} equals drawn party {q.get('name')} "
                    "colour: vassal must differ from its overlord")
    legend = shot.get("legend")
    symbols = shot.get("legend_symbols", [])
    if not isinstance(symbols, list):
        fails.append(f"{sid}: legend_symbols not a list: NOT MEASURED")
        symbols = []
    party_names = {norm_symbol(p["name"]) for p in parties
                   if isinstance(p, dict) and p.get("name")}
    declared_symbols = set()
    for sym in symbols:
        if not isinstance(sym, str) or not norm_symbol(sym):
            fails.append(f"{sid}: legend symbol not a name: {sym!r} "
                         "NOT MEASURED")
            continue
        n = norm_symbol(sym)
        if n in party_names:
            fails.append(f"{sid}: party name in legend_symbols: {sym} "
                         "(symbols are drawn marks, never parties)")
        elif n not in LEGEND_SYMBOLS:
            fails.append(f"{sid}: legend symbol outside closed enum: "
                         f"{sym}")
        elif n in declared_symbols:
            fails.append(f"{sid}: duplicate legend symbol: {sym}")
        declared_symbols.add(n)
    if shot["has_legend"]:
        if not isinstance(legend, list):
            fails.append(f"{sid}: has_legend but legend list missing")
            legend = []
        legend_norm = {norm_symbol(e) for e in legend
                       if isinstance(e, str)}
        for entry in legend:
            if entry not in drawn and norm_symbol(entry) not in declared_symbols:
                fails.append(f"{sid}: legend lists absent party: {entry}")
        for name in drawn:
            if name not in legend:
                fails.append(f"{sid}: appearing party missing from legend: {name}")
        for n in sorted(declared_symbols):
            if n not in legend_norm:
                fails.append(f"{sid}: declared legend symbol missing "
                             f"from legend: {n}")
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
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
