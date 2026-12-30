#!/usr/bin/env python3
"""Banner kain + jejak dotted di renderer zoom kontinu.

Review Sonnet 2026-12-28 B1: gambar_jejak sebelumnya
hanya dipanggil test dan adapter menyatakan banner
sekuens NOT MEASURED. Tes ini membuktikan jalur sah
render_frame_peta -> grammar_temporal_30s.render_sekuens
menggambar banner dua layer UJI mengikuti ujung jejak
dotted per frame (piksel + info), dan menolak deklarasi
banner/jejak yang melanggar aturan terkunci.
"""
import copy
import os
import sys
import tempfile

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "creator",
                                "scripts"))
from grammar_temporal_30s import cue_sfx, render_sekuens  # noqa: E402

B = ("skill/03-raw-asset/banner-label/result/"
     "20261227-baghdad-banner-label-banner-mongol-"
     "swallowtail-")
WARNA = [178, 34, 34]


def beat():
    return {
        "panel": [
            {"base": "panel0.png", "span_deg": 120,
             "frame_km": 12000, "proyeksi": "mercator",
             "resep": "palet-v4",
             "bbox": [-60, -33.75, 60, 33.75],
             "anchor_lonlat": [0, 0],
             "anchor_xy": [480, 270]},
            {"base": "panel1.png", "span_deg": 40,
             "frame_km": 9000, "proyeksi": "mercator",
             "resep": "palet-v4",
             "bbox": [-20, -11.25, 20, 11.25],
             "anchor_lonlat": [0, 0],
             "anchor_xy": [480, 270]}],
        "areas": [], "labels": [], "pin": [],
        "banner": [{
            "pihak": "mongol", "unit_id": "mongol-1",
            "layer1": B + "layer1-base-alpha-uji-v0.1.0.png",
            "layer2": B + "layer2-coa-alpha-uji-v0.1.0.png",
            "lonlat": [10, 5], "tinggi": 180,
            "coa_centered": True, "margin_px": 29,
            "coa_id": "shield-mongol-flag-coa",
            "checklist_coa": True, "sumber_coa": "coa",
            "status_kunci": "UJI",
            "jejak": {
                "dari": {"jenis": "kota-utama",
                         "nama": "Hamadan",
                         "lonlat": [10, 5]},
                "ke": {"jenis": "wilayah-naskah",
                       "nama": "Khuzistan",
                       "lonlat": [-5, -2]},
                "kata_pemicu": "marched",
                "mulai_detik": 0.5, "durasi_detik": 2.0,
                "warna_rgb": WARNA}}],
        "vo": "The army marched toward Khuzistan.",
        "zoom": {"mulai_detik": 0.0, "durasi_detik": 3.0},
        "durasi_detik": 3.2, "mode_uji": True}


def piksel_warna(frame):
    return int((frame == np.array(WARNA)).all(axis=2).sum())


def main():
    with tempfile.TemporaryDirectory() as d:
        Image.new("RGB", (960, 540),
                  (220, 205, 175)).save(d + "/panel0.png")
        Image.new("RGB", (960, 540),
                  (210, 198, 168)).save(d + "/panel1.png")
        frames = list(render_sekuens(
            beat(), d, ukuran=(960, 540),
            hanya_frame={0, 36, round(3.2 * 24) - 1}))
        assert len(frames) == 3
        awal = frames[0]           # t=0, jejak belum mulai
        tengah = frames[1]         # t=1,5, fraksi ~0,5
        akhir = frames[-1]         # fraksi 1, jejak bertahan
        for _t, _f, inf in (awal, tengah, akhir):
            assert inf["jumlah_banner"] == 1, inf
            assert inf["banner"][0]["status_kunci"] == "UJI"
            assert inf["banner"][0]["jejak"]["dari"][
                "nama"] == "Hamadan"
        assert awal[2]["banner"][0]["fraksi_jejak"] == 0.0
        assert 0.4 < tengah[2]["banner"][0][
            "fraksi_jejak"] < 0.6, tengah[2]["banner"]
        assert akhir[2]["banner"][0]["fraksi_jejak"] == 1.0
        # banner benar-benar bergerak mengikuti ujung jejak
        ujung = [f[2]["banner"][0]["ujung_xy"]
                 for f in (awal, tengah, akhir)]
        assert ujung[0][0] > ujung[1][0] > ujung[2][0], ujung
        # titik dotted warna pihak tergambar + bertahan
        assert piksel_warna(awal[1]) < 50, piksel_warna(awal[1])
        assert piksel_warna(tengah[1]) > 100, \
            piksel_warna(tengah[1])
        assert piksel_warna(akhir[1]) > \
            piksel_warna(tengah[1]), (
                piksel_warna(akhir[1]),
                piksel_warna(tengah[1]))
        # banner (bukan base polos) tergambar di frame akhir
        assert not np.all(akhir[1] == (210, 198, 168))
        # cue SFX menempel momen jejak mulai +0,05
        cues = cue_sfx(beat(), 3.0)
        assert any(c["momen"] == "jejak-banner-mongol"
                   and abs(c["detik"] - 0.55) < 1e-9
                   for c in cues), cues
        # banner tanpa jejak: unit belum bergerak, diam
        diam = beat()
        diam["banner"][0].pop("jejak")
        fd = list(render_sekuens(diam, d,
                                 ukuran=(960, 540),
                                 hanya_frame={0, 76}))
        assert all(inf["banner"][0]["fraksi_jejak"] is None
                   for _t, _f, inf in fd)
        # negatif: deklarasi melanggar aturan = FAIL jelas
        mutasi = [
            lambda b: b["banner"][0].update(margin_px=7),
            lambda b: b["banner"][0].update(
                checklist_coa=False),
            lambda b: b["banner"][0].pop("sumber_coa"),
            lambda b: b["banner"][0].update(
                status_kunci="terkunci"),
            lambda b: b["banner"][0].pop("tinggi"),
            lambda b: b["banner"][0]["jejak"]["dari"].update(
                jenis="desa"),
            lambda b: b["banner"][0]["jejak"]["ke"].update(
                nama="Fars"),
            lambda b: b["banner"][0]["jejak"].pop(
                "warna_rgb"),
            lambda b: b["banner"][0]["jejak"].pop(
                "mulai_detik"),
            # R5: Mamluk berlabel sumber_coa coa FAIL
            # PARTIES di renderer (bahan sumber flag EU4)
            lambda b: b["banner"][0].update(
                pihak="mamluk", negara="mamluk",
                sumber_coa="coa"),
            # B2: England layer asli bertabrakan warna
            # kain FAIL render, bukan hanya build_layers
            lambda b: b["banner"][0].update(
                pihak="england", negara="england",
                coa_id="shield-england-flag-coa",
                layer1=B.replace("mongol", "england")
                + "layer1-base-alpha-uji-v0.1.0.png",
                layer2=B.replace("mongol", "england")
                + "layer2-coa-alpha-uji-v0.1.0.png"),
        ]
        for m in mutasi:
            buruk = copy.deepcopy(beat())
            m(buruk)
            try:
                next(render_sekuens(buruk, d,
                                    ukuran=(960, 540)))
            except ValueError:
                pass
            else:
                raise AssertionError(
                    "banner/jejak buruk harus FAIL: %r"
                    % (buruk["banner"],))
    print("PASS banner kain + jejak dotted renderer zoom "
          "kontinu (fraksi 0/tengah/1, piksel dotted, "
          "negatif FAIL)")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
