#!/usr/bin/env python3
"""JN di pembuka blok dan durasi beat ikut suara (keputusan
Skipper 2026-12-29 10:37 WIB)."""
import copy
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
sys.path.insert(0, str(HERE))
import shotplan_check as sc  # noqa: E402
from run_fixtures import load  # noqa: E402


def cek(m, stage="render", **durasi):
    units = {u["id_baris"]: u["teks_kanon"]
             for u in load("fixture-vo-manifest.json")["unit"]}
    f, w, _h, _i = sc.check(m, stage, None, units, None, durasi)
    return f, w


def main():
    good = load("fixture-good.json")
    b0, b1 = good["beats"][0], good["beats"][1]
    # JN di pembuka
    m = copy.deepcopy(good)
    m["blok"] = "B2"
    m["beats"][0]["baris"] = ["B9-01"]
    assert any("tanpa baris JN" in x for x in cek(m)[1])
    m["beats"][0]["baris"] = ["JN3"]
    assert not any("tanpa baris JN" in x for x in cek(m)[1])
    # durasi beat mengikuti suara, tanpa batas 1,4 detik ke peta
    kode, dur = b1["baris"][0], b1["durasi_detik"]
    for lebih, stage, kena in ((0.0, "render", 0), (1.0, "render", 1),
                               (1.0, "sheet", 2)):
        f, w = cek(good, stage, **{kode: dur + lebih})
        ada = [any("lebih panjang dari" in x and b1["kode"] in x
                   for x in y) for y in (f, w)]
        assert ada == [kena == 1, kena == 2], (lebih, stage, ada)
    f, w = cek(good)
    assert not any("1.4" in x and b0["kode"] in x for x in f + w)
    print("PASS test_suara_pembuka")


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
