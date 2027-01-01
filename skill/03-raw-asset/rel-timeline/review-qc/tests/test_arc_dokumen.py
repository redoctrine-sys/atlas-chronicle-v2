"""Aturan menunjuk tempat pengelompokan arc yang benar (data episode)."""
import json
import pathlib

REL = pathlib.Path(__file__).resolve().parents[2]
teks = (REL / "creator/rel-timeline-rules.md").read_text(encoding="utf-8")
butir = " ".join(teks.split("- Arc grouping for Baghdad")[1]
                 .split("\n- ")[0].split())
assert "support/data-episode/episode-*.json" in butir, butir
data = list((REL / "creator/support/data-episode").glob("episode-*.json"))
assert data and all(json.loads(p.read_text(encoding="utf-8"))["arcs"]
                    for p in data)
print("PASS test_arc_dokumen")
