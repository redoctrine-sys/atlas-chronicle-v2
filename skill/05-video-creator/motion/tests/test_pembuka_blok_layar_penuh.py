#!/usr/bin/env python3
"""Pembuka blok: kamera zoom ke still card (kartu tidak melebar),
berhenti saat kartu penuh atas-bawah, lalu potongannya membuka
jadi still landscape layar penuh (keputusan Skipper 2026-12-29
09:34 dan 09:53 WIB). Gambar sintetis semua tile episode 2;
butuh font collage (git lfs pull)."""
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
FASE = (0.5, 1.5, 1.0, 1.0, 0.5)
LAYAR = (1920, 1080)


def still(w, h):
    x, y = np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h))
    return Image.fromarray(np.stack([
        40 + 180 * x, 40 + 180 * y,
        128 + 90 * np.sin(x * 25) * np.sin(y * 14)],
        -1).astype(np.uint8))


def mesin(d, n, ukuran=(2048, 1152), tetangga=None, chip=None):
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
        "chip": chip or [],
        "rel_blok": dict(
            berkas, tetangga=tetangga or {}, timeline_ref="t", tile_ref="s", world_ref="w",
            tile_rect_collage=rb.geometri(n, ep)["tile"],
            world_proyeksi="mercator", world_resep="palet-v4",
            fase=[{"nama": a, "durasi_detik": b}
                  for a, b in zip(urut, FASE)])}, d)


def larik(im):
    return np.asarray(im).astype(int)


def tengah(m, a):
    """Isi kartu di akhir zoom tanpa kolom leader line."""
    x0, x1 = round(m.akhir[0]) + 2, round(m.akhir[2]) - 2
    k = m.ujung_zoom[1] * 1920 / 2048
    s = (m.geo["ubin"]["stem"] * 1920 / 2048 - m.tile[0]) \
        * m.ujung_zoom[1] + m.akhir[0]
    kolom = [x for x in range(x0, x1) if abs(x - s) > 9 * k]
    return a[:, kolom]


def tes_kartu_tidak_melebar(d):
    """Ukuran dan tempat kartu relatif ke collage tetap sepanjang
    zoom, dan kartu tetangga tidak tertutup."""
    for n in BLOK:
        g = rb.geometri(n, EP)
        x0, y0, x1, y1 = g["tile"]
        tile = [v * 1920 / 2048 for v in g["tile"]]
        akhir = rb.rect_akhir_zoom(rb._collage().ref.kotak_crop(
            (2048, 1152), x1 - x0, y1 - y0, g["fokus"]),
            (0, 0, 2048, 1152), LAYAR)
        assert abs(akhir[1]) < 0.5 and abs(akhir[3] - 1080) < 0.5, akhir
        assert akhir[0] >= -0.5 and akhir[2] <= 1920.5, (n, akhir)
        for i in range(101):
            s, (cx, cy), r = rb.kamera_tile(i / 100, tile, akhir, LAYAR)
            assert abs((r[2] - r[0]) / s - (tile[2] - tile[0])) < 1e-6
            assert abs((r[3] - r[1]) / s - (tile[3] - tile[1])) < 1e-6
            assert abs((r[0] - 960) / s + cx - tile[0]) < 1e-6
            assert abs((r[1] - 540) / s + cy - tile[1]) < 1e-6
        # dilihat di koordinat layar: mulai tile, berhenti penuh
        assert max(abs(a - b) for a, b in zip(r, akhir)) < 0.5
    m = mesin(d, 17)
    im = larik(m.frame_zoom(0.6))[540]
    s, _c, r = rb.kamera_tile(0.648, m.tile, m.akhir, LAYAR)
    kertas = (np.abs(im - np.array([210, 190, 150])) < 3).all(1)
    b = 3 * s
    assert kertas[:int(r[0] - b)].all() and kertas[int(r[2] + b):].all()
    assert not kertas[int(r[0] + 2):int(r[2] - 2)].any()


def tes_membuka_tanpa_geser(d):
    for ukuran in ((2048, 1152), (1920, 1080), (1792, 1024)):
        m = mesin(d, 17, ukuran)
        penuh = larik(rfp._still_penuh(still(*ukuran))[0])
        # sambungan zoom -> membuka: frame yang sama persis
        assert (larik(m.frame_zoom(1)) == larik(m.frame_buka(0))).all()
        n = round(FASE[1] * 24)
        lepas = tengah(m, larik(m.frame_zoom((n - 1) / n)))
        beda = np.abs(lepas - tengah(m, penuh))[20:-20]
        assert beda.mean() < 1.5, (ukuran, beda.mean())
        # tengah tidak bergeser dan tidak berubah skala
        for i in range(0, 11):
            f = larik(m.frame_buka(i / 10))
            assert (tengah(m, f) == tengah(m, penuh)).all(), i
        assert (f == penuh).all(), "akhir bukan still landscape"
        t = sum(FASE[:3])
        for x in (t - 1e-9 + 0.01, t + FASE[3] - 0.03):
            assert (larik(m._gambar_pada(x)) == penuh).all()
        # sambungan membuka -> tahan
        dekat = larik(m.frame_buka(1 - 1 / 24))
        assert np.abs(dekat - penuh).mean() < 1.0


def tes_hanya_tepi_bergerak(_d):
    akhir = [450.0, 0.0, 1300.0, 1080.0]
    lama = rb.jendela_buka(0, akhir, 1920)
    assert lama == (450.0, 1300.0)
    for i in range(1, 101):
        a, b = rb.jendela_buka(i / 100, akhir, 1920)
        assert a < lama[0] and b > lama[1]
        lama = (a, b)
    assert lama == (0.0, 1920.0)


def tes_potongan_tidak_setinggi_penuh_ditolak(_d):
    try:
        rb.rect_akhir_zoom((500, 200, 900, 800), (0, 0, 2048, 1152),
                           LAYAR)
    except ValueError as e:
        assert "setinggi penuh" in str(e), e
    else:
        raise AssertionError("potongan sebagian lolos")


def tes_kartu_tetangga_tajam(d):
    """Kartu tetangga digambar dari still aslinya, bukan dari
    piksel collage yang diperbesar."""
    halus = np.indices((1152, 2048)).sum(0) // 6 % 2 * 255
    Image.fromarray(np.stack([halus] * 3, -1).astype(np.uint8)).save(
        os.path.join(d, "garis.png"))
    for n in BLOK:
        lain = {str(k): "garis.png"
                for k in rb.kartu_lain(n, EP) if k != "P"}
        polos, isi = mesin(d, n), mesin(d, n, tetangga=lain)
        assert sorted(polos.tetangga_tanpa_still) == sorted(
            map(int, lain)) and not isi.tetangga_tanpa_still
        a, b = larik(polos.frame_zoom(1)), larik(isi.frame_zoom(1))
        # kartu blok ini tidak tersentuh
        x0, x1 = round(isi.akhir[0]), round(isi.akhir[2])
        assert (a[:, x0:x1] == b[:, x0:x1]).all(), n
        s, (cx, cy) = isi.ujung_zoom[1:]
        for g in isi.tetangga:
            if g["ubin"]["k"] == "P":
                continue
            t = [(g["tile"][i] - (cx, cy)[i % 2]) * s
                 + (960, 540)[i % 2] for i in range(4)]
            t = [max(t[0], 0), max(t[1], 0),
                 min(t[2], 1920), min(t[3], 1080)]
            if t[2] - t[0] < 60 or t[3] - t[1] < 60:
                continue
            q = b[round(t[1]) + 8:round(t[3]) - 8,
                  round(t[0]) + 8:round(t[2]) - 8, 0]
            assert ((q < 40) | (q > 215)).mean() > 0.5, (
                n, g["ubin"]["k"])


def tes_kotak_tahun_sesudah_judul(d):
    """Kotak tahun menutupi judul timeline, jadi baru muncul saat
    kartu membuka; sesudah itu tetap ada dan tidak pindah tempat."""
    fase = [{"nama": a, "durasi_detik": b}
            for a, b in zip(rb.URUTAN_BLOK, FASE)]
    mulai = rb.detik_chip(fase)
    assert mulai == FASE[0] + FASE[1]
    chip = [{"detik": mulai, "teks": "1258"}]
    m = mesin(d, 17, chip=chip)
    t, isi = 0.0, []
    for f in FASE:
        for x in (t + 0.02, t + f - 0.02):
            jadi, polos = larik(m.frame_pada(x)), \
                larik(m._gambar_pada(x))
            ys, xs = np.where(np.abs(jadi - polos).max(-1) > 0)
            if x < mulai:
                assert not len(xs), ("kotak menutupi judul", x)
                continue
            assert len(xs), ("kotak tahun hilang", x)
            assert xs.min() >= 90 and ys.min() >= 80 \
                and xs.max() < 420 and ys.max() < 160
            # Kotaknya agak tembus; bandingkan di latar yang sama.
            if mulai + 0.9 < x < sum(FASE[:4]):
                isi.append(jadi[100:130, 130:220])
        t += f
    assert len(isi) > 1 and all(
        np.abs(i - isi[0]).mean() < 6 for i in isi)
    try:
        mesin(d, 17, chip=[{"detik": 0.0, "teks": "1258"}])
    except Exception:
        return
    raise AssertionError("kotak tahun di atas judul tidak ditolak")


def tes_tepi_collage_tidak_hitam(d):
    """Kartu dekat tepi collage: kamera melewati tepinya."""
    for n in (20, 25):
        m = mesin(d, n)
        for t in (0.5, 0.9, 1):
            f = np.asarray(m.frame_zoom(t))
            assert not (f[:, -3:] < 5).all(-1).any(), (n, t)


def tes_masuk_peta_potong_langsung(d):
    m = mesin(d, 17)
    t = sum(FASE[:4])
    penuh = np.asarray(m.penuh)
    assert (np.asarray(m._gambar_pada(t - 1 / 24)) == penuh).all()
    assert m._gambar_pada(t + 1e-6).getextrema() == (
        (1, 1), (2, 2), (3, 3)), "still ke peta bukan potong langsung"


def tes_still_dua_detik_sisa_di_peta(d):
    fase = [{"nama": n, "durasi_detik": rb.FASE_DETIK.get(n, 6.0)}
            for n in rb.URUTAN_BLOK]
    assert rb.cek_fase_detik(fase) == []
    fase[3]["durasi_detik"] = 7.0
    assert any("still-layar-penuh" in g for g in rb.cek_fase_detik(fase))


def tes_peta_pembuka_tidak_beku(d):
    m = mesin(d, 17)
    m.world = still(1920, 1080)
    t, ujung = sum(FASE[:4]), sum(FASE)
    awal, akhir = larik(m._gambar_pada(t)), larik(m._gambar_pada(ujung - 1e-6))
    assert np.abs(awal - akhir).mean() > 0.5, "peta beku"
    assert np.abs(akhir - larik(m.world)).mean() < 0.5, "tidak berakhir di skala 1"


def tes_peta_pembuka_bertanda(d):
    assert rb.cek_tanda({"fase": [{"nama": "world-non-wash",
                                   "durasi_detik": 5.0}]})
    m = mesin(d, 17)
    with open(os.path.join(d, "world.meta.json"), "w") as fh:
        fh.write('{"bbox_aktual": [-180, -58, 180, 78]}')
    still(2560, 1440).save(os.path.join(d, "world.png"))
    rel = dict(m.rel, tanda=[
        {"teks": "Baghdad", "kelas": "kota-penting", "lonlat": [44.4, 33.3]},
        {"teks": "ENGLAND", "kelas": "negara", "lonlat": [-2.0, 53.0]}])
    assert rb.cek_tanda(rel) == []
    m._siapkan_tanda(rel, d)
    awal, akhir = larik(m._peta_bertanda(0.0)), larik(m._peta_bertanda(1.0))
    assert np.abs(awal - akhir).mean() > 2, "kamera diam"
    polos = larik(still(2560, 1440).resize((1920, 1080), Image.BICUBIC))
    assert (np.abs(awal - polos).max(-1) > 40).sum() > 500, "tanda tak terlihat"


def tes_pembuka_tanpa_peta_dunia(d):
    """Pembuka yang langsung ke still tidak membawa peta dunia; kartu
    prolog di collage digambar dari tetangga["P"], atau dilewati."""
    m = mesin(d, 5)
    berkas = {"timeline": EP["collage"], "tile": "x-%s-blok05.png" % EP[
        "still_card_mengandung"]}
    beat = {"kode": "B5-R", "blok": "B5", "episode": 2}
    urut = list(rb.urutan_untuk("still"))
    rel = dict(berkas, **{
           "timeline_ref": "t", "tile_ref": "s",
           "tile_rect_collage": rb.geometri(5, EP)["tile"],
           "fase": [{"nama": a, "durasi_detik": b}
                    for a, b in zip(urut, FASE)]})
    for tetangga in ({}, {"P": "world.png"}):
        x = rfp._RelBlok(dict(
            beat, urutan_blok=urut, durasi_detik=sum(FASE[:len(urut)]),
            rel_blok=dict(rel, tetangga=tetangga)), d)
        assert ("P" in x.tetangga_tanpa_still) is (not tetangga)
        akhir = larik(x.frame_pada(sum(FASE[:len(urut)]) - 0.01))
        assert abs(akhir - larik(m.penuh)).mean() < 1.5


def tes_still_kecil_ditolak(d):
    try:
        mesin(d, 17, (1024, 1280))
    except ValueError as e:
        assert "memotong" in str(e), e
    else:
        raise AssertionError("still tegak lolos untuk layar penuh")


def tes_label_ai_ikut_kartu(d):
    """Pelat "AI generated" di pojok still utuh di kartu, selama
    membuka, dan persis di posisi aslinya saat layar penuh."""
    m = mesin(d, 17)
    im = m.still.copy()
    x0, y0, x1, y1 = kotak = [im.width - 185, im.height - 41,
                              im.width - 13, im.height - 10]
    g = np.full((y1 - y0, x1 - x0, 3), 255, np.uint8)
    g[8:-8, 10:-10][:, ::6] = 0
    g[8:-8, 10:-10][:, 1::6] = 0
    im.paste(Image.fromarray(g), (x0, y0))
    m.still = im
    m.penuh, m.crop_penuh = rfp._still_penuh(im)
    m._siapkan_label({"teks": "AI generated", "kotak": kotak})
    m.ujung_zoom = m._zoom(1.0)
    a, b, c, e = m.label
    pelat = np.asarray(m.penuh)[b:e, a:c].astype(int)
    for t in (0.0, 0.3, 0.7, 0.95, 1.0):
        f = np.asarray(m.frame_buka(t)).astype(int)
        _k, kanan = rfp.rel_blok.jendela_buka(
            t * t * (3 - 2 * t), m.akhir, 1920)
        x = a - (1920 - round(kanan))
        assert abs(f[b:e, x:x + c - a] - pelat).mean() < 1, t
    assert (np.asarray(m.frame_buka(1)) == np.asarray(m.penuh)).all()
    for rusak in ([0, 0, 172, 31], [x0, y0, x1 + 90, y1]):
        try:
            m._siapkan_label({"teks": "AI generated", "kotak": rusak})
        except ValueError:
            continue
        raise AssertionError("label %r lolos" % rusak)


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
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
