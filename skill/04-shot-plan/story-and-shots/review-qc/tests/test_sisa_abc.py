#!/usr/bin/env python3
"""Sisa audit B6, B10, C5, C13, C15, E11, E25, E26, napas."""
import ast
import json
import pathlib
import re
import sys
import tempfile

SK = pathlib.Path(__file__).resolve().parents[4]
STORY = SK / "04-shot-plan/story-and-shots"
for d in (STORY / "review-qc/scripts", STORY / "creator/scripts",
          SK / "08-qc/video-qa/creator/scripts", SK / "03-raw-asset/troop/creator/scripts",
          SK / "03-raw-asset/data-sheets/creator/scripts"):
    sys.path.insert(0, str(d))
import aturan_episode as ae  # noqa: E402
import audit_shotplan_qc as aq  # noqa: E402
import gerak_pakai as gp  # noqa: E402
import pohon_keluarga as pk  # noqa: E402
import shotplan_check as sc  # noqa: E402

# buat_blok.py skrip tanpa main: ambil fungsi yang diuji saja
BB = ast.parse((STORY / "creator/scripts/buat_blok.py").read_text(encoding="utf-8"))


def ambil(nama, ns):
    f = next(n for n in ast.walk(BB) if isinstance(n, ast.FunctionDef) and n.name == nama)
    exec(compile(ast.Module([f], []), nama, "exec"), ns)
    return ns[nama]


# C15
ns = {"re": re}
ns["kalimat"] = ambil("kalimat", ns)
teks = "The great observatory at Maragha was run for many years by Nasir al-Din Tusi."
assert any("Nasir al-Din Tusi" in c for c in ambil("potongan", ns)(teks)), ns["potongan"](teks)
# C5
th = ambil("tahun_beat", {"re": re, "json": json, "TAHUN_BARIS": {}, "ROW": {"x": {}},
                          "state": {"tahun": None}, "P": {"tahun_baku": 1}})
assert th({"tahun": "sekitar 1492"}, "x") == 1492
# E11
KURANG = []
saat = ambil("saat", {"re": re, "KURANG": KURANG, "kode": "A", "lid": "L",
                      "UNIT": {"L": {"durasi_dtk": 4.0}}, "T": {"L": "the Khan's army marched"}})
assert saat("khan's army") == 1.0 and not KURANG
assert saat("fleet") == 0.0 and len(KURANG) == 1
# napas episode 2
assert ae.profil_episode({"episode": 2})["napas_dtk"] == 1.8
# C13: tanpa profil = {} (dengan WARN)
assert ae.profil_episode({"episode": 999}) == {}
# B6
t = []
aq._temuan(t, "ERROR", "layer_peta", None, "A", "x", "?", terkunci=True)
assert t[0]["level"] == "ERROR" and t[0]["status"] == "LOCKED"
# B10
with tempfile.TemporaryDirectory() as d:
    p = pathlib.Path(d) / "l.png"
    p.write_bytes(b"version https://git-lfs.github.com/spec/v1\n")
    held, warns = [], []
    sc._cek_tabrakan_banner_gate04("A", "x", {"layer1_ref": str(p), "layer2_ref": str(p)},
                                   {}, [], warns, "render", held)
    assert held and not warns, (held, warns)
# E25
assert gp.waktu_dari_kartu({"vo": "they march", "durasi_detik": 2}, " march ") > 0
# E26
data = json.loads((SK / "03-raw-asset/data-sheets/creator/support/contoh-pohon-keluarga.json").read_text(encoding="utf-8"))
assert pk.validasi(data) == []
del data["kartu"]["a"]["warna"], data["relasi"]["r-ab"]["tebal"]
assert len(pk.validasi(data)) == 2, pk.validasi(data)
# E30
sys.path.insert(0, str(SK / "03-raw-asset"))
import argparse  # noqa: E402
import asset_manifest as am  # noqa: E402
g = am.daftar(argparse.Namespace(manifest=str(SK / "x/MANIFEST.json"), daftar=str(SK / "y\\z.png")))
assert "harus di dalam folder" in g[0], g
print("PASS test_sisa_abc")
