#!/usr/bin/env python3
"""Filler isi_field_shotplan: derivable fields filled, timing and
planner choices reported BELUM TERISI, never invented."""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "isi_field_shotplan",
    os.path.join(HERE, "..", "..", "creator", "scripts",
                 "isi_field_shotplan.py"))
mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mod)

GAGAL = []


def cek(nama, kondisi, detail=""):
    print(("LOLOS " if kondisi else "GAGAL ") + nama
          + ((" | " + str(detail)) if detail and not kondisi else ""))
    if not kondisi:
        GAGAL.append(nama)


m = {"beats": [
    {"kode": "X-01", "peran": "peta", "vo": "The Mamluks held Egypt.",
     "pusat": "Cairo", "zoom": {"jenis": "kontinu"},
     "aset_ref": "base-map/20261227-baghdad-environment-base-map-palet-v4-world.png",
     "efek": [{"jenis": "highlight", "target": "Cairo"}]},
    {"kode": "X-02", "peran": "data", "vo": "Two counts disagree.",
     "fungsi_kalimat": "angka-diperselisihkan"},
    {"kode": "X-03", "peran": "still", "vo": "The library burned."},
]}
filled, report = mod.isi(m, {}, mask_kosong=True, furniture_baku=True,
                         keadaan_mekanis=True)
b = filled["beats"]
cek("fungsi peta di-mana-ke-mana", b[0]["fungsi_kalimat"] == "di-mana-ke-mana")
cek("negara_vo alias scan Mamluks->mamluk", b[0]["negara_vo"] == ["mamluk"],
    b[0].get("negara_vo"))
cek("mask [] hanya dengan flag", b[0]["mask"] == [])
cek("jenis_base komposit dari nama PNG terkunci",
    b[0]["jenis_base"] == "komposit")
cek("jangkar dari pusat+label-kota",
    b[0]["jangkar_lokasi"]["nama"] == "Cairo")
cek("keadaan_akhir mekanis", "Cairo" in b[0]["efek"][0]["keadaan_akhir"])
cek("keluarga dari fungsi", b[1]["keluarga_data"] == "klaim-banding")
cek("lag still BELUM TERISI, tidak dikarang",
    "lag_detik" not in b[2]
    and any("X-03: lag_detik BELUM TERISI" in r for r in report), report)
cek("lag_cut BELUM TERISI", any("lag_cut_detik BELUM TERISI" in r
                                for r in report))
filled2, report2 = mod.isi(m, {})
cek("tanpa flag mask tidak diisi", "mask" not in filled2["beats"][0]
    and any("mask BELUM TERISI" in r for r in report2))
cek("input tidak dimutasi", "fungsi_kalimat" not in m["beats"][0])
print(f"{'GAGAL ' + str(len(GAGAL)) if GAGAL else 'SEMUA LOLOS'}")
sys.exit(1 if GAGAL else 0)
