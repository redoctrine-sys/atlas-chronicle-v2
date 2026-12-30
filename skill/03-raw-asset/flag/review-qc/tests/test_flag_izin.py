#!/usr/bin/env python3
"""Daftar izin flag + tolak flag mentah (vonis Skipper
2026-12-28 20:23): modul, gate 04, adapter, renderer, gate 08.
Tes negatif wajib FAIL, jalur sah wajib PASS."""
import os
import shutil
import sys
import tempfile
from pathlib import Path

from PIL import Image

SKILL = Path(__file__).resolve().parents[4]
for p in ("03-raw-asset/flag/creator/scripts",
          "03-raw-asset/shield/creator/scripts",
          "04-shot-plan/story-and-shots/review-qc/scripts",
          "05-video-creator/motion/creator/scripts",
          "08-qc/video-qa/creator/scripts"):
    sys.path.insert(0, str(SKILL / p))
import flag_izin as fi  # noqa: E402
import shield_flag_coa as sfc  # noqa: E402
import shotplan_check as g04  # noqa: E402
import plan_ke_beat as pb  # noqa: E402
import render_frame_peta as rfp  # noqa: E402
import gate_aturan as g08  # noqa: E402

FLAG = SKILL / "03-raw-asset" / "flag" / "result"
ASING = ("BHA", "SPI", "PLC", "TTS", "SOK")
USA = "skill/03-raw-asset/flag/result/USA-united-states.png"
MAM = "skill/03-raw-asset/flag/result/MAM-mamluks.png"
TOKEN = "skill/03-raw-asset/shield/result/" + sfc.out_name("mamluk")


def harus_gagal(fn, potongan):
    try:
        fn()
    except (ValueError, pb.TolakBeat) as e:
        assert potongan in str(e), (potongan, str(e))
        return str(e)
    raise AssertionError("harus FAIL: " + potongan)


def gate04(beat, assets=None):
    fails = []
    g04._cek_flag_beat("B", beat, assets, fails)
    return fails


def gate08(beat):
    return [t for t in g08.cek_beat_aturan(beat)
            if "daftar izin" in str(t) or "flag mentah" in str(t)]


def tes_daftar_izin():
    assert fi.IZIN == {"MAM-mamluks.png", "TEU-teutonic-order.png"}
    for tag in ASING:
        stem = next(p.stem for p in FLAG.glob(tag + "-*.png"))
        for tahun in (1258, 1500, 1900):  # tidak tergantung tahun
            for ref in (stem + ".png", stem):
                beat = {"kode": "B", "tahun_layar": tahun,
                        "inventaris_aset": {"flag": {
                            "status": "dipakai", "ref": ref}}}
                assert gate04(beat), (stem, ref)
                assert gate08(beat), (stem, ref)
        harus_gagal(lambda: rfp.render_beat_peta(
            {"banner": [{"coa_id": stem + ".png"}]}), "daftar izin")
        harus_gagal(lambda: pb.Adapter({}, {}, {}, mode="uji").beat(
            {"kode": "B", "peran": "peta", "tahun_layar": 1258,
             "inventaris_aset": {"flag": {"status": "dipakai",
                                          "ref": stem + ".png"}}}),
            "daftar izin")
        print("  FAIL sesuai harapan:", stem)
    # ref inventaris flag yang bukan file izin FAIL (fail-closed)
    assert gate04({"inventaris_aset": {"flag": {
        "status": "dipakai", "ref": "bendera contoh"}}})
    # pihak tak terpetakan tidak boleh mengklaim sumber flag
    assert sfc.validasi_coa_party("bharat", "x", "flag",
                                  coa_id_wajib_cocok=False)
    assert sfc.validasi_coa_party("vassal-x", "x", "coa",
                                  coa_id_wajib_cocok=False) is None


def tes_jalur_sah():
    for ref in ("MAM-mamluks.png", "TEU-teutonic-order.png", MAM):
        beat = {"kode": "B", "tahun_layar": 1258,
                "inventaris_aset": {"flag": {"status": "dipakai",
                                             "ref": ref}},
                "labels": [{"kelas": "negara", "banner_nama": {
                    "party": "mamluk", "coa_id": "MAM-mamluks.png",
                    "coa_ref": MAM, "sumber_coa": "flag"}}],
                "asal_aset": [{"ref": MAM, "path": MAM}]}
        assert not gate04(beat), gate04(beat)
        assert not gate08(beat), gate08(beat)
    # token shield turunan = tampil sah
    assert not fi.cek_flag({"pin": [{"aset": TOKEN}]})
    # wash wilayah R4 + CoA CK3 tidak tersentuh
    lain = {"deklarasi_warna": {"wash": [
        {"negara": n} for n in ("syria", "iraq", "arabia", "rus")]},
        "coa": "skill/03-raw-asset/coa/result/k_england-england.png",
        "vo": "Sokoto and Bharat"}
    assert not fi.cek_flag(lain), fi.cek_flag(lain)


def tes_mentah():
    for flag in (USA, MAM, str(SKILL.parent / MAM),
                 "../flag/result/MAM-mamluks.png",
                 "USA-united-states.png"):
        for slot in ({"pin": [{"aset": flag}]},
                     {"sekuens": {"pin": [{"aset": flag}]}},
                     {"banner": [{"layer2": flag}]},
                     {"kepung": [{"aset": flag}]},
                     {"base": flag}, {"jalan": {"aset": flag}},
                     {"furniture": [{"aset_ref": flag}]},
                     {"simbol": [{"jenis": "shield", "aset_ref": flag}]}):
            assert fi.cek_flag_mentah(slot), slot
            assert gate04(dict(slot)), slot
    assert gate08({"pin": [{"aset": MAM}]})
    # id manifest yang path-nya flag mentah (gate 04)
    aset = {"pin-x": {"id": "pin-x", "status": "locked", "path": MAM}}
    assert gate04({"aset_ref": "pin-x"}, aset)
    with tempfile.TemporaryDirectory() as d:
        Image.new("RGB", (960, 540), (220, 205, 175)).save(
            os.path.join(d, "base.png"))
        # salinan ganti nama ketahuan lewat sha256
        shutil.copyfile(FLAG / "USA-united-states.png",
                        os.path.join(d, "penanda.png"))
        for flag in (USA, MAM, "penanda.png"):
            beat = {"kode": "B", "tahun_layar": 1258, "frame_km": 9000,
                    "base": "base.png",
                    "pin": [{"aset": flag, "xy": [100, 100],
                             "tinggi": 64}]}
            pesan = harus_gagal(
                lambda: rfp.render_beat_peta(beat, d), "flag mentah")
            print("  renderer FAIL:", pesan[:110])
        # token shield tetap tergambar
        frame, _ = rfp.render_beat_peta(
            {"kode": "B", "frame_km": 9000, "base": "base.png",
             "pin": [{"aset": TOKEN, "xy": [100, 100],
                      "tinggi": 64}]}, d)
        assert (frame != (220, 205, 175)).any()


def tes_adapter_pin():
    """Adapter: slot pin hasil ter-resolve diperiksa."""
    ad = pb.Adapter({}, {}, {"pin-x": (
        {"id": "pin-x", "status": "locked", "path": MAM},
        SKILL.parent)}, mode="uji")
    ad._beat = lambda beat: {"pin": [{"aset": ad.resolve(
        "B", "pin aset_ref", "pin-x")[0]}]}
    harus_gagal(lambda: ad.beat({"kode": "B"}), "flag mentah")


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    for tes in (tes_daftar_izin, tes_jalur_sah, tes_mentah,
                tes_adapter_pin):
        tes()
        print("PASS", tes.__name__)
