#!/usr/bin/env python3
"""Tanda contact masuk jalur sah: adapter plan_ke_beat dan
render_frame_peta (vonis Skipper 2026-12-28 20:07 "Oke. Minya sonnet
terapkan ini dan saran penerapan flag"). Base sintetis; aset pedang
silang dan font label memakai file asli (LFS wajib termaterialisasi,
tanpa itu tes FAIL, tidak dilewati)."""
import copy
import os
import sys
import tempfile

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(HERE, "..", "creator", "scripts"))
sys.path.insert(0, os.path.join(
    ROOT, "skill", "03-raw-asset", "panah-contact", "creator",
    "scripts"))
import plan_ke_beat as pb  # noqa: E402
import render_frame_peta as rfp  # noqa: E402
from contact_pakai import ASET_TERKUNCI  # noqa: E402

VO = "The two armies clashed."
SIMBOL = {"jenis": "contact", "kata_pemicu": "clashed",
          "pihak": ["A", "B"], "lonlat": [44.40, 33.30],
          "aset_ref": ASET_TERKUNCI}
PANEL = [{"bbox": [43.9, 32.9, 44.9, 33.7],
          "proyeksi": "mercator", "frame_km": 350}]

# Entri uji yang lengkap: catatan kerja, sha256, dan lisensi wajib ada.
LENGKAP = {"sha256": "0" * 64, "licence": "own code", "source": "tes",
           "catatan_kerja": dict(
               dict.fromkeys(("siapa", "diminta", "alat", "cara",
                              "diperiksa"), "fixture tes"),
               tanggal="2026-12-29", versi_repo="0000000")}


def assets():
    return {ASET_TERKUNCI: (
        dict(LENGKAP, id=ASET_TERKUNCI, path=ASET_TERKUNCI,
             status="LOCKED fixture tes"), ROOT)}


def plan(**kw):
    b = {"kode": "UJI-contact", "peran": "peta", "vo": VO,
         "zoom": {"jenis": "war"}, "simbol": [dict(SIMBOL)],
         "pasukan": [{"pihak": "A", "kontak": True},
                     {"pihak": "B", "kontak": True}]}
    b.update(kw)
    return b


def tolak(fn, potongan, jenis):
    try:
        fn()
    except jenis as e:
        assert potongan in str(e), (potongan, e)
    else:
        raise AssertionError("harus menolak: " + potongan)


def tes_adapter():
    ad = pb.Adapter({}, {}, assets(), mode="final")
    asal = []
    out = ad.kontak_tanda("UJI", plan(), PANEL, asal)
    assert len(out) == 1, out
    assert out[0]["xy"] == pb.xy_dari_lonlat_panel(
        44.40, 33.30, PANEL[0]), out
    assert out[0]["tinggi"] == 72 and out[0]["zoom_jenis"] == "war"
    assert [a["jenis"] for a in asal] == ["panah-contact"], asal

    def via_beat(beat, potongan):
        ad = pb.Adapter({}, {}, assets(), mode="final")
        tolak(lambda: ad.beat(beat), potongan, pb.TolakBeat)

    via_beat(plan(zoom={"jenis": "kontinu", "gerak": "zoom-in"}),
             "kontinu")
    via_beat(plan(zoom={"jenis": "kontinu", "gerak": "tahan"}),
             "war/micro saja")
    via_beat(plan(peran="rel"), "war/micro saja")
    via_beat(plan(peran="data"), "war/micro saja")
    via_beat(plan(simbol=[]), "kontak true but")
    via_beat(plan(simbol=[], furniture=["contact"]),
             "tanpa simbol contact")
    via_beat(plan(pasukan=[]), "tanpa kontak")

    def langsung(beat, potongan):
        ad = pb.Adapter({}, {}, assets(), mode="final")
        tolak(lambda: ad.kontak_tanda("UJI", beat, PANEL, []),
              potongan, pb.TolakBeat)

    langsung(plan(vo="The army marched.", simbol=[
        dict(SIMBOL, kata_pemicu="marched")]), "bukan kata kontak")
    langsung(plan(vo="The army waited."), "tidak ada di vo")
    langsung(plan(simbol=[dict(SIMBOL, pihak=["A"])]), "dua pihak")
    langsung(plan(simbol=[dict(SIMBOL, aset_ref="x-lingkaran.png")]),
             "bukan PNG pedang silang")


def tes_renderer():
    with tempfile.TemporaryDirectory() as d:
        Image.new("RGB", (960, 540), (220, 205, 175)).save(
            os.path.join(d, "base.png"))
        tanda = {"aset": ASET_TERKUNCI, "aset_ref": ASET_TERKUNCI,
                 "xy": [480, 270], "tinggi": 72, "pihak": ["A", "B"],
                 "kata_pemicu": "clashed", "vo": VO,
                 "zoom_jenis": "war"}
        label = {"kelas": "negara", "teks": "ABBASID", "xy": [150, 80]}
        beat = {"kode": "UJI", "frame_km": 350, "base": "base.png",
                "areas": [], "labels": [label], "kontak": True,
                "kontak_tanda": [tanda]}
        frame, dek = rfp.render_beat_peta(beat, d)
        polos, _ = rfp.render_beat_peta(
            dict(beat, kontak=False, kontak_tanda=[]), d)
        beda = np.argwhere((frame != polos).any(axis=2))
        y0, x0 = beda.min(0)
        y1, x1 = beda.max(0) + 1
        # xy = pusat tanda, ukuran 72
        assert 444 <= x0 <= 446 and 514 <= x1 <= 516, (x0, x1)
        assert 234 <= y0 <= 236 and 304 <= y1 <= 306, (y0, y1)
        assert dek["kontak_tanda"] == [tanda]

        def t(ubah, potongan):
            b = copy.deepcopy(beat)
            ubah(b)
            tolak(lambda: rfp.render_beat_peta(b, d), potongan,
                  ValueError)

        def e(**kw):
            return lambda b: b["kontak_tanda"][0].update(**kw)

        t(lambda b: b.update(kontak_tanda=[]), "kontak true but")
        t(lambda b: b.update(kontak=False), "tanpa kontak")
        t(e(zoom_jenis="kontinu"), "war/micro saja")
        t(lambda b: b.update(zoom_jenis="kontinu"), "war/micro saja")
        t(e(vo="Silence."), "tidak ada di vo")
        t(e(pihak=["A"]), "dua pihak")
        t(e(xy=[150, 80]), "menimpa label nama")
        t(e(xy=[10, 10]), "keluar frame")
        t(e(aset="x.png"), "bukan PNG pedang silang")
        # nama file terkunci tetapi isi lain (X merah) -> sha FAIL
        palsu = os.path.join(d, os.path.basename(ASET_TERKUNCI))
        Image.new("RGBA", (72, 72), (0, 0, 0, 0)).save(palsu)
        t(e(aset=palsu), "sha256 beda")
        for nama, fn in (("sekuens", rfp.render_sekuens_mp4),
                         ("rel prolog", rfp.render_rel_prolog_mp4)):
            tolak(lambda: fn({"sekuens": {"kontak_tanda": [tanda]},
                              "kontak": True}, d,
                             os.path.join(d, "x.mp4")),
                  "war/micro saja", ValueError)
            assert not os.path.exists(os.path.join(d, "x.mp4")), nama


def main():
    tes_adapter()
    tes_renderer()
    print("PASS test_kontak_renderer: adapter + renderer tanda contact, "
          "tes negatif fail-closed")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
