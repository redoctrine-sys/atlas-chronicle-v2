#!/usr/bin/env python3
"""Prolog versi 2 (Skipper 2026-12-29 12:29 dan 12:31 WIB): blok
mengepung, wash padam di kata VO, kota sejak zoom menengah, dan nama
token perisai. Tanpa aset LFS."""
import copy
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.join(HERE, "..", "..", "..")
for p in (HERE, os.path.join(HERE, "..", "creator", "scripts"),
          os.path.join(SKILL, "03-raw-asset/troop/creator/scripts"),
          os.path.join(SKILL, "03-raw-asset/banner-label/creator/scripts"),
          os.path.join(SKILL, "03-raw-asset/shield/creator/scripts")):
    sys.path.insert(0, p)
import banner_layers  # noqa: E402
import grammar_temporal_30s as gr  # noqa: E402
import plan_ke_beat as pb  # noqa: E402
import shield_flag_coa  # noqa: E402
import troop_pakai as tp  # noqa: E402

KOTA = [44.39, 33.34]


def beat_kepung(sudut):
    return {"durasi_detik": 3.0, "kepung": {"kota": "Baghdad", "lonlat": KOTA,
                       "pihak_dikepung": "abbasid", "sumber": "uji"},
            "pasukan": [{"pihak": "mongol", "mengepung": True, "masuk": {
                "mulai_detik": 0, "selesai_detik": 2.0}, "posisi": {
                "dari_lonlat": [KOTA[0] + .2, KOTA[1]],
                "lonlat": [KOTA[0] + .05 * math.cos(math.radians(a))
                           / math.cos(math.radians(KOTA[1])),
                           KOTA[1] + .05 * math.sin(math.radians(a))]}}
                for a in sudut]}


def tes_cincin_kepung():
    tertutup = beat_kepung(range(0, 360, 45))
    assert tp.cek_kepung(tertutup) == []
    assert "terbuka" in " ".join(tp.cek_kepung(
        beat_kepung(range(0, 270, 45))))
    assert tp.cek_kepung({"pasukan": [{"pihak": "mongol"}]}) == []
    b = copy.deepcopy(tertutup)
    b["kepung"]["sumber"] = ""
    assert "sumber" in " ".join(tp.cek_kepung(b))
    b = copy.deepcopy(tertutup)
    b["kepung"]["pihak_dikepung"] = "mongol"
    assert "pengepung" in " ".join(tp.cek_kepung(b))
    b = copy.deepcopy(tertutup)
    del b["kepung"]
    assert "kepung.lonlat" in " ".join(tp.cek_kepung(b))


def adapter(kata_ts=None):
    a = object.__new__(pb.Adapter)
    a.report = {"warnings": []}
    a.vo_units = {"P04": {"kata_ts": kata_ts, "durasi_dtk": 9}} \
        if kata_ts else {}
    return a


def tes_wash_padam_di_kata():
    kata = "In February 1258, its caliph surrendered it".split()
    ts = [{"kata": k, "mulai_s": m, "ts_sumber": "whisper"}
          for k, m in zip(kata, (0, .3, 1.0, 1.9, 2.2, 5.2, 6.0))]
    a = adapter(ts)
    b = {"baris": ["P04"], "vo": "1258, its caliph surrendered it",
         "durasi_detik": 7, "vo_potongan": True, "zoom": {"gerak": "tahan"}}
    # satu baris VO dibagi dua beat: detik dihitung dari potongannya
    assert a.disebut_vo("x", b, "1258") == (0.0, False)
    assert a.disebut_vo("x", b, "surrendered") == (4.2, False)
    utuh = dict(b, vo=" ".join(kata), vo_potongan=False)
    assert a.disebut_vo("x", utuh, "surrendered") == (5.2, False)
    area = {"negara": "abbasid", "disebut_vo_detik": 0.0}
    a.hilang_di_kata("x", b, area, "surrendered")
    tw = gr.timing_wash(area, 1 / 24)
    assert abs(tw["hilang_mulai_detik"] - 4.2) < .002, tw
    # batas 2-5 detik tidak dilonggarkan demi katanya
    for m in (3.0, 9.0):
        ts[5]["mulai_s"] = m
        try:
            a.hilang_di_kata("x", b, dict(area), "surrendered")
        except pb.TolakBeat as e:
            assert "2-5" in str(e)
        else:
            raise AssertionError(m)


def tes_kota_sejak_zoom_menengah():
    kota = {"gelombang": "regional",
            "kelas": "kota-tambahan", "tampil_sejak_span": 74}
    assert gr.alpha_item(kota, 72) == 1.0
    assert gr.alpha_item(kota, 200) == 0.0
    biasa = {"gelombang": "regional", "kelas": "kota-tambahan"}
    assert gr.alpha_item(biasa, 72) < 1.0


def tes_nama_token_perisai():
    for pihak in shield_flag_coa.PARTIES:
        f = banner_layers.shield_file(pihak)
        assert f.name == shield_flag_coa.out_name(pihak)
        assert f.is_file(), f


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    for nama, f in list(globals().items()):
        if nama.startswith("tes_"):
            f()
            print("PASS", nama)
