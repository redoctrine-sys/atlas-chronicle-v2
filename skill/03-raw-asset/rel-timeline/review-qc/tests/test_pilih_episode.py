"""Rel Timeline: episode dipilih lewat argumen/plan, bukan saat impor."""
import argparse
import json
import pathlib
import sys
import tempfile

S = pathlib.Path(__file__).resolve().parents[2] / "creator/scripts"
sys.path.insert(0, str(S))
import episode_data as ed  # noqa: E402
import rel_timeline_collage as col  # noqa: E402

ep2 = ed.pilih()
assert ed.bawaan(ep2) and ed.pilih(episode="2")["episode_id"] == ep2["episode_id"]
awal = (col.E, col.TICKS, col.arc.CARDS, col.susun())
assert col.arc.pola_still(3) == "*blok03.png"

# episode sintetis: salinan struktur dengan identitas dan tahun-x lain
mentah = json.loads((ed.DATA_DIR / ed.BAWAAN_CLI).read_text(encoding="utf-8"))
mentah.update(episode_id="uji", episode=99, still_card_mengandung="uji-still",
              tahun_x_collage={k: v + 1 for k, v in mentah["tahun_x_collage"].items()})
with tempfile.TemporaryDirectory() as d:
    p = pathlib.Path(d) / "uji.json"
    p.write_text(json.dumps(mentah), encoding="utf-8")
    uji = ed.pilih(data=p)
    plan = pathlib.Path(d) / "plan.json"
    plan.write_text(json.dumps({"episode": 2}), encoding="utf-8")
    assert ed.pilih(plan=plan)["episode_id"] == ep2["episode_id"]
    plan.write_text(json.dumps({"episode": 99}), encoding="utf-8")
    try:
        ed.pilih(plan=plan)
        raise AssertionError("episode tanpa data diterima")
    except ValueError:
        pass
col.pakai(uji)
assert col.TICKS != awal[1] and col.arc.pola_still(3) == "*uji-still*blok03.png"
try:
    ed.isi_bawaan(argparse.Namespace(alpha=None), uji, {"alpha": "baghdad.png"})
    raise AssertionError("episode lain memakai berkas Baghdad")
except ValueError:
    pass
col.pakai(ep2)
assert (col.E, col.TICKS, col.arc.CARDS, col.susun()) == awal
print("PASS test_pilih_episode")
