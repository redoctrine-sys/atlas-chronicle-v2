#!/usr/bin/env python3
"""Gate menolak bentuk world_furniture yang tidak bisa dibaca perender."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "creator" / "scripts"))
import model_30s as m  # noqa: E402

DASAR = {"label-samudra": True, "graticule": True, "kompas": True,
         "atribusi": "Cliopatria CC BY 4.0"}


def test_kompas_true_tanpa_berkas_ditolak():
    assert any("kompas_ref" in x for x in m.cek_world_furniture(dict(DASAR)))


def test_bentuk_lengkap_lolos():
    d = dict(DASAR, kompas_ref="furniture/kompas.png",
             label_samudra=[["Atlantic Ocean", -30, 40]])
    assert m.cek_world_furniture(d) == []


def test_label_samudra_salah_bentuk_ditolak():
    d = dict(DASAR, kompas_ref="k.png", label_samudra=["Atlantic Ocean"])
    assert any("label_samudra" in x for x in m.cek_world_furniture(d))


if __name__ == "__main__":
    test_kompas_true_tanpa_berkas_ditolak()
    test_bentuk_lengkap_lolos()
    test_label_samudra_salah_bentuk_ditolak()
    print("PASS test_world_furniture_bentuk")
