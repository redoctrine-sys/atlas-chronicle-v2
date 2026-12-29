#!/usr/bin/env python3
"""Pembuka blok: zoom Rel Timeline -> still card sampai layar
penuh, lalu still yang sama ditahan tanpa lompatan (keputusan
Skipper 2026-12-29 09:34 WIB). Gambar sintetis semua tile
episode 2; butuh font collage (git lfs pull)."""
import os
import sys
import tempfile

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "creator", "scripts"))
import render_frame_peta as rfp  # noqa: E402

rb = rfp.rel_blok
EP = rb.episode_data.cari({"episode": 2})[0]
BLOK = [n for n in range(1, 40) if rb.geometri(n, EP)]
FASE = (0.5, 1.5, 1.0, 0.5)


def still(w, h):
    x, y = np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h))
    return Image.fromarray(np.stack([
        40 + 180 * x, 40 + 180 * y,
        128 + 90 * np.sin(x * 25) * np.sin(y * 14)],
        -1).astype(np.uint8))


def mesin(d, n, ukuran=(2048, 1152)):
    ep = EP
    berkas = {"timeline": ep["collage"], "world": "world.png",
              "tile": "x-%s-blok%02d.png" % (
                  ep["still_card_mengandung"], n)}
    Image.new("RGB", (2048, 1152), (210, 190, 150)).save(
        os.path.join(d, berkas["timeline"]))
    Image.new("RGB", (1920, 1080), (1, 2, 3)).save(
        os.path.join(d, "world.png"))
    still(*ukuran).save(os.path.join(d, berkas["tile"]))
    urut = list(rb.URUTAN_BLOK)
    return rfp._RelBlok({
        "kode": "B%d-R" % n, "blok": "B%d" % n, "episode": 2,
        "urutan_blok": urut, "durasi_detik": sum(FASE),
        "rel_blok": dict(
            berkas, timeline_ref="t", tile_ref="s", world_ref="w",
            tile_rect_collage=rb.geometri(n, ep)["tile"],
            world_proyeksi="mercator", world_resep="palet-v4",
            fase=[{"nama": a, "durasi_detik": b}
                  for a, b in zip(urut, FASE)])}, d)


def tes_layar_penuh_tanpa_lompatan(d):
    for ukuran in ((2048, 1152), (1920, 1080), (1792, 1024)):
        m = mesin(d, 17, ukuran)
        penuh = np.asarray(rfp._still_penuh(still(*ukuran))[0])
        akhir = np.asarray(m.frame_zoom(1)).astype(int)
        assert (akhir == penuh).all(), "zoom tidak sampai layar penuh"
        tahan = np.asarray(m.frame_pada(FASE[0] + FASE[1] + 0.02))
        assert (tahan == penuh).all(), "still blok beda dari akhir zoom"
        # frame zoom terakhir sebelum sambungan: posisi, skala, crop
        n = round(FASE[1] * 24)
        lepas = np.asarray(m.frame_zoom((n - 1) / n)).astype(int)
        beda = np.abs(lepas - penuh)[20:-20, 20:-20]
        assert beda.mean() < 1.5, (ukuran, beda.mean())


def tes_gerak_mulus_semua_tile(_d):
    penuh = (0, 0, 2048, 1152)
    for n in BLOK:
        g = rb.geometri(n, EP)
        tile = [v * 1920 / 2048 for v in g["tile"]]
        x0, y0, x1, y1 = g["tile"]
        crop = rb._collage().ref.kotak_crop(
            (2048, 1152), x1 - x0, y1 - y0, g["fokus"])
        lama = None
        for i in range(0, 201):
            _s, _c, r, k = rb.jendela_still(
                i / 200, tile, crop, penuh, (1920, 1080))
            rasio = ((r[2] - r[0]) / (r[3] - r[1])) / (
                (k[2] - k[0]) / (k[3] - k[1]))
            assert abs(rasio - 1) < 1e-6, (n, i, "still gepeng")
            if i in (0, 200):
                harap = tile if i == 0 else (0, 0, 1920, 1080)
                assert max(abs(a - b) for a, b in
                           zip(r, harap)) < 0.5, (n, i, r)
            if lama:
                assert r[2] - r[0] > lama[2] - lama[0] \
                    and r[3] - r[1] > lama[3] - lama[1], (n, i)
            lama = r


def tes_garis_tepi_di_luar_still(d):
    """Kartu berbingkai selama zoom, still penuh tanpa sisa garis."""
    m = mesin(d, 17)
    im = np.asarray(m.frame_zoom(0.6)).astype(int)
    tinta = np.array(rb._collage().INK[:3])
    kolom = np.flatnonzero((np.abs(im[540] - tinta) < 3).all(1))
    assert len(kolom) >= 2 and kolom[0] < 960 < kolom[-1], kolom
    assert (np.asarray(m.frame_zoom(0.6))[540, kolom[0] + 30:
            kolom[-1] - 30] != np.array([210, 190, 150])).any(1).all()


def tes_masuk_peta_potong_langsung(d):
    m = mesin(d, 17)
    t = sum(FASE[:3])
    penuh = np.asarray(m.penuh)
    assert (np.asarray(m.frame_pada(t - 1 / 24)) == penuh).all()
    assert m.frame_pada(t + 1e-6).getextrema() == (
        (1, 1), (2, 2), (3, 3)), "still ke peta bukan potong langsung"


def tes_still_kecil_ditolak(d):
    try:
        mesin(d, 17, (1024, 1280))
    except ValueError as e:
        assert "memotong" in str(e), e
    else:
        raise AssertionError("still tegak lolos untuk layar penuh")


if __name__ == "__main__":
    gagal = 0
    for nama, fn in sorted(globals().copy().items()):
        if nama.startswith("tes_"):
            try:
                with tempfile.TemporaryDirectory() as d:
                    fn(d)
                print("[PASS]", nama)
            except Exception as e:  # noqa: BLE001
                gagal += 1
                print("[FAIL]", nama, type(e).__name__, str(e)[:300])
    print("FAILURES", gagal)
    sys.exit(1 if gagal else 0)
