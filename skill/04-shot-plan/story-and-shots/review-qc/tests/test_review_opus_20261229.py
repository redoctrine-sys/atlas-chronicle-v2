#!/usr/bin/env python3
"""Tes negatif review Opus 2026-12-29 pada gate 04: S2 pacing,
S3 still non-fullscreen, P4 furniture, S9 wash-reveal, S8 payoff
salah beat (contoh v4 lama), T10 flag modern di 1204."""
import copy
import json
import pathlib
import sys

SKILL = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "scripts"))
sys.path.insert(0, str(SKILL / "03-raw-asset/flag/creator/scripts"))
import shotplan_check as sc  # noqa: E402
import flag_periode  # noqa: E402


def cek(m):
    fails, warns = sc.check(m, "sheet")[:2]
    return fails, warns


def ada(daftar, *potongan):
    return any(all(p in x for p in potongan) for x in daftar)


def plan(beats, **head):
    m = {"blok": "B2", "episode": 2, "baris_wajib": ["B2-01"],
         "beats": beats}
    m.update(head)
    return m


def beat(kode, **isi):
    b = {"kode": kode, "baris": ["B2-01"], "vo": "In Cairo they wait.",
         "peran": "peta", "durasi_detik": 20}
    b.update(isi)
    return b


def main():
    # S2: 60 dtk berisi highlight saja = WARN pacing 18
    sorot = {"efek": [{"jenis": "highlight", "kata_pemicu": "Cairo"}],
             "popup": True}
    _f, warns = cek(plan([beat("B2-%02d" % i, **copy.deepcopy(sorot))
                          for i in range(1, 4)]))
    assert ada(warns, "without new information"), warns
    # S3: still popup tidak tergambar
    _f, warns = cek(plan([beat("S", peran="still", mode_still="popup")]))
    assert ada(warns, "STILL-TAK-TERGAMBAR"), warns
    _f, warns = cek(plan([beat("S", peran="still",
                               mode_still="fullscreen")]))
    assert not ada(warns, "STILL-TAK-TERGAMBAR"), warns
    # furniture yang tidak digambar
    _f, warns = cek(plan([beat("F", furniture=["inset",
                                               "kartu-quote"])]))
    assert ada(warns, "FURNITURE-TAK-TERGAMBAR", "inset")
    assert ada(warns, "FURNITURE-TAK-TERGAMBAR", "kartu-quote")
    # S9: wash-reveal ber-mask tidak WARN; tanpa mask tetap WARN
    wash = {"efek": [{"jenis": "wash-reveal", "kata_pemicu": "Cairo",
                      "mulai": 1.0}]}
    _f, warns = cek(plan([beat("W", mask="x", **wash)]))
    assert not ada(warns, "W: EFEK-TAK-TERGAMBAR"), warns
    _f, warns = cek(plan([beat("W", **wash)]))
    assert ada(warns, "EFEK-TAK-TERGAMBAR", "wash-reveal"), warns
    # S8: contoh v4 bentuk LAMA (P06 membayar "pesta") WARN, tetap
    # bukan FAIL; contoh yang dibetulkan tidak
    v4 = json.loads((HERE.parent / "result/shot-manifest" / (
        "20261228-baghdad-story-and-shots-shot-manifest-prolog-"
        "contoh-v29-uji-v4.0.0.json")).read_text(encoding="utf-8"))
    fails, warns = cek(v4)
    assert not ada(warns, "di beat yang salah"), warns
    lama = copy.deepcopy(v4)
    p06 = next(b for b in lama["beats"] if b["kode"] == "P06")
    p06["payoff"] = {"janji_id": "pesta", "tahan_detik": 1.0}
    fails2, warns = cek(lama)
    assert ada(warns, "P06", "payoff", "di beat yang salah"), warns
    assert not ada(fails2, "di beat yang salah"), fails2
    # T10: flag modern di episode 1204 FAIL
    modern = {"tahun": 1204, "flag_ref": "flag/result/USA-usa.png"}
    head = {"episode": 3, "tahun_episode": [1198, 1204]}
    assert flag_periode.cek_flag_anakronistik(modern, head)
    assert flag_periode.cek_flag_anakronistik(
        {"flag_ref": "flag/result/USA-usa.png"}, head)
    assert not flag_periode.cek_flag_anakronistik(
        dict(modern, flag_ref="flag/result/BYZ-byzantium.png"), head)
    print("PASS test_review_opus_20261229")


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
