#!/usr/bin/env python3
"""Audit B13, B20, F3, A1."""
import json
import pathlib
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

AKAR = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(AKAR / "review-qc/scripts"))
sys.path.insert(0, str(AKAR / "creator/scripts"))
import aturan_episode as ae  # noqa: E402
import cek_model_blok as cm  # noqa: E402
from fakta_kota import tambah_kota  # noqa: E402


def peta(kode, base, alasan=None):
    b = {"kode": kode, "peran": "peta", "panel": [{"base_ref": base}]}
    if alasan:
        b["pengecualian_model"] = {"transisi": alasan}
    return b


def transisi(a, b):
    return [x for x in cm.periksa({"beats": [a, b]}) if x[1] == "transisi"]


# B13: pengecualian buatan builder hanya sah bila base berganti
auto = cm.ALASAN_TRANSISI_OTOMATIS
assert not transisi(peta("A", "x"), peta("B", "y", auto))
assert transisi(peta("A", "x"), peta("B", "x", auto))
assert not transisi(peta("A", "x"), peta("B", "x", "diminta user"))

# B20: ref flag sesudah batas daftar = TIDAK DIUKUR
ref = {"aset_ref": "ENG-england.png"}
assert "TIDAK DIUKUR" in ae.flag_tak_terukur(dict(ref, tahun_layar=1400), {})
assert ae.flag_tak_terukur(ref, {"tahun_episode": [1390, 1405]})
assert ae.flag_tak_terukur(dict(ref, tahun_layar=1258), {}) is None
assert ae.flag_tak_terukur({"tahun_layar": 1400}, {}) is None

# F3
w = ae.cek_tag_vo([{"kode": "A", "tag_vo": "GERAK"},
                   {"kode": "B", "tag_vo": ["X"]}, {"kode": "C"}])
assert len(w) == 2 and "'X'" in w[0] and "1 dari 3" in w[1], w

# A1: tulis serentak tidak saling menimpa
with tempfile.TemporaryDirectory() as t:
    fp = pathlib.Path(t) / "fakta.json"
    fp.write_text('{"kota": {}}', encoding="utf-8")
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(lambda i: tambah_kota(fp, "k%d" % i, {}), range(24)))
    assert len(json.loads(fp.read_text(encoding="utf-8"))["kota"]) == 24
    assert [p.name for p in pathlib.Path(t).iterdir()] == ["fakta.json"]
print("PASS test_audit_sisa")
