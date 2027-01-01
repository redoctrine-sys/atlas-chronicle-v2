#!/usr/bin/env python3
"""Templat kontrak netral: dimuat dengan jalur buat_blok.py, tanpa klaim lulus."""
import glob
import json
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parents[2]
REPO = S.parents[2]
sys.path.insert(0, str(REPO / "skill/03-raw-asset/environment/creator/scripts"))
from model_30s import cek_deklarasi_model_30s

src = (S / "creator/scripts/buat_blok.py").read_text(encoding="utf-8")
blok = src[src.index('_acuan = P["acuan_kontrak"]'):src.index("CAT = sorted(")]
SM = S / "result/shot-manifest"
for manifest, beat in (("skill/04-shot-plan/story-and-shots/creator/support/kontrak-beat-templat.json", "CONTOH"),
                       ("*blok05-v1.6.0.json", "B5-10")):
    ns = {"P": {"acuan_kontrak": {"manifest": manifest, "beat": beat}}, "REPO": REPO,
          "SM": SM, "glob": glob, "json": json}
    exec(blok, ns)
    m = ns["MAP5"]
    assert m["deklarasi_layer"] and m["inventaris_aset"] and ns["ref5"]["aset_manifest"]
    if beat == "CONTOH":
        assert cek_deklarasi_model_30s(m["deklarasi_model_30s"], 2000) == []
        assert "pass" not in ns["ref5"]["rel_checklist"].values()
        assert "baghdad" not in json.dumps(ns["ref5"]["beats"]).lower()
print("OK")
