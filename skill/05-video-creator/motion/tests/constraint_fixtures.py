#!/usr/bin/env python3
"""Fixtures for constraint_check.py: clean pass + each locked
violation FAILs + broken input exit 2."""
import copy
import json
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = (Path(__file__).resolve().parent.parent
          / "review-qc/scripts/constraint_check.py")
def party(name, **kw):
    base = {k: False for k in ("drawn", "acting", "contact", "garrison",
            "vassal", "vo_named", "labelled", "exits_castle",
            "script_exit")}
    base.update(kw, name=name)
    return base


CLEAN = {"shots": [{"id": "S1", "has_legend": True,
                    "legend": ["Mongols", "Georgian vassals"],
                    "siege": True, "encircled": True,
                    "contact_shot": True, "contact_visible": True,
                    "route": True, "route_source": "fact sheet",
                    "schematic": False,
                    "parties": [
                        party("Mongols", drawn=True, acting=True,
                              color="#a8342a"),
                        party("Georgian vassals", drawn=True, acting=True,
                              vassal=True, vo_named=True, labelled=True,
                              color=[70, 110, 180]),
                        party("Garrison", garrison=True)]}]}


def variant(mutator):
    data = copy.deepcopy(CLEAN)
    mutator(data["shots"][0])
    return data


CASES = [
    ("clean", CLEAN, 0),
    ("idle-garrison", variant(lambda s: s["parties"][2].update(drawn=True)), 1),
    ("garrison-contact-ok", variant(lambda s: (
        s["parties"][2].update(drawn=True, contact=True, color="#555555"),
        s["legend"].append("Garrison"))), 0),
    ("vassal-unlabelled", variant(
        lambda s: s["parties"][1].update(labelled=False)), 1),
    ("legend-absent", variant(lambda s: s["legend"].append("Franks")), 1),
    ("legend-missing", variant(lambda s: s["legend"].pop()), 1),
    ("open-siege", variant(lambda s: s.update(encircled=False)), 1),
    ("contact-invisible", variant(
        lambda s: s.update(contact_visible=False)), 1),
    ("castle-exit", variant(lambda s: s["parties"][2].update(
        exits_castle=True)), 1),
    ("route-unsourced", variant(lambda s: s.update(route_source=None)), 1),
    ("route-schematic-ok", variant(lambda s: s.update(
        route_source=None, schematic=True)), 0),
    ("missing-flag", variant(lambda s: s.pop("siege")), 1),
    ("string-flag", variant(
        lambda s: s["parties"][0].update(acting="false")), 1),
    ("empty-parties", variant(lambda s: s.update(parties=[])), 1),
    ("legend-without-flag", variant(
        lambda s: s.update(has_legend=False)), 1),
    ("flood-legend-ok", variant(lambda s: s.update(
        legend=["Mongols", "Georgian vassals", "Flood"],
        legend_symbols=["Flood"])), 0),
    ("garrison-contact-undrawn", variant(
        lambda s: s["parties"][2].update(contact=True)), 1),
    ("vassal-not-acting", variant(
        lambda s: s["parties"][1].update(acting=False)), 1),
    ("vassal-same-colour-as-overlord", variant(
        lambda s: s["parties"][1].update(color="#A8342A")), 1),
    ("vassal-colour-missing", variant(
        lambda s: s["parties"][1].pop("color")), 1),
    ("overlord-colour-missing", variant(
        lambda s: s["parties"][0].pop("color")), 1),
    ("vassal-colour-unreadable", variant(
        lambda s: s["parties"][1].update(color="blue-ish")), 1),
    # 05-B probes: legend_symbols is a closed enum, never party names
    ("franks-as-symbol", variant(lambda s: s.update(
        legend=["Mongols", "Georgian vassals", "Franks"],
        legend_symbols=["Franks"])), 1),
    ("unknown-symbol", variant(lambda s: s.update(
        legend=["Mongols", "Georgian vassals", "Dragon"],
        legend_symbols=["Dragon"])), 1),
    ("party-as-symbol", variant(lambda s: s.update(
        legend_symbols=["Mongols"])), 1),
    ("symbol-not-in-legend", variant(lambda s: s.update(
        legend_symbols=["Flood"])), 1),
    ("flood-symbol-case-ok", variant(lambda s: s.update(
        legend=["Mongols", "Georgian vassals", "Flood"],
        legend_symbols=[" flood "])), 0),
    # fire/api dihapus semua [LOCKED Skipper 2026-12-27]: legend
    # symbol Fire is outside the closed enum and FAILs.
    ("fire-legend-rejected", variant(lambda s: s.update(
        legend=["Mongols", "Georgian vassals", "Fire"],
        legend_symbols=["Fire"])), 1),
]


def main() -> int:
    bad = 0
    with tempfile.TemporaryDirectory() as tmp:
        for name, data, want in CASES:
            p = Path(tmp) / f"{name}.json"
            p.write_text(json.dumps(data), encoding="utf-8", newline="\n")
            got = subprocess.run([sys.executable, "-X", "utf8", "-I", str(SCRIPT),
                                  "--shots", str(p)],
                                 capture_output=True, text=True, encoding="utf-8").returncode
            print(f"{name}: exit {got} want {want} "
                  f"{'ok' if got == want else 'MISMATCH'}")
            bad += got != want
        p = Path(tmp) / "broken.json"
        p.write_text("[]", encoding="utf-8", newline="\n")
        got = subprocess.run([sys.executable, "-X", "utf8", "-I", str(SCRIPT),
                              "--shots", str(p)],
                             capture_output=True, text=True, encoding="utf-8").returncode
        print(f"broken: exit {got} want 2 {'ok' if got == 2 else 'MISMATCH'}")
        bad += got != 2
    print("ALL PASS" if not bad else f"{bad} MISMATCH")
    return 1 if bad else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
