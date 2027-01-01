"""Data luas perkiraan dipilih per episode. Data uji sintetis."""
import json
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]
                       / "creator/scripts"))
import wilayah_perkiraan as wp  # noqa: E402

ep2 = wp.pilih({"episode": 2})
assert [d["slug"] for d in ep2] == ["baghdad"]
assert wp.fitur("nizari", 1256, ep2)
assert wp.potong("mamluk", 1258, ep2) == (33.5, 31.6)
# episode tanpa data tidak meminjam luas episode lain
lain = wp.pilih({"episode_id": "uji-tanpa-data"})
assert lain == [] and wp.fitur("nizari", 1256, lain) is None
assert wp.potong("mamluk", 1258, lain) is None

# file episode baru terbaca tanpa mengubah kode
with tempfile.TemporaryDirectory() as d:
    isi = {"episode_id": "uji", "episode": 99, "perkiraan": {"uji": {
        "tahun": [1000, 1001], "rujukan": "sintetis",
        "cincin": [[["a", 0, 0], ["b", 1, 0], ["c", 1, 1]]]}}}
    p = pathlib.Path(d) / "episode-99-uji.json"
    p.write_text(json.dumps(isi), encoding="utf-8")
    data = wp.pilih(berkas=p)
    assert wp.fitur("uji", 1000, data)["properties"]["jangkar"] == ["a", "b", "c"]
    del isi["perkiraan"]["uji"]["rujukan"]
    p.write_text(json.dumps(isi), encoding="utf-8")
    try:
        wp.muat(p)
        raise AssertionError("data tanpa rujukan diterima")
    except ValueError:
        pass

# seed laut tertutup dan anchor panel DEM dari data episode
import render_panel_dem as R  # noqa: E402
assert R.seed_laut_tertutup() == [(50.5, 42.5)]
assert R.anchor_peta(2) == {"baghdad": (44.36, 33.31)}
assert R.seed_laut_tertutup([]) == []
for arg in ({"episode": 98}, {"data": [
        {"anchor_peta": {"x": [1, 1]}}, {"anchor_peta": {"x": [2, 2]}}]}):
    try:
        R.anchor_peta(**arg)
        raise AssertionError("anchor tanpa data / bertentangan diterima")
    except ValueError:
        pass
print("PASS test_wilayah_per_episode")
