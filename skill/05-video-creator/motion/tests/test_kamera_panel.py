#!/usr/bin/env python3
"""Zoom-out, pan, dan anchor pinggir: tidak ada frame hitam, dan
QC jalur kamera menolak jalur yang memang tidak tertutup panel.

Panel sintetis digambar dari satu fungsi (lon, lat) -> warna, jadi
frame benar bisa dihitung langsung: tiap piksel hasil komposit
dibandingkan dengan warna geografi yang seharusnya di titik itu.
Wilayah uji sengaja bukan hanya Baghdad.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "creator", "scripts"))
import grammar_temporal_30s as G  # noqa: E402

U = (960, 540)
WILAYAH = {"baghdad": (44.36, 33.31),
           "konstantinopel": (28.98, 41.01),
           "dali": (100.23, 25.60),
           "reykjavik": (-21.9, 64.1),
           "delhi": (77.2, 28.6)}


def _balik(y):
    return math.degrees(math.atan(math.sinh(y)))


def bbox(lon, lat, span):
    """Bbox Mercator 16:9 berpusat (lon, lat)."""
    m, t = G._merc(lat), math.radians(span) * 9 / 32
    return [lon - span / 2, _balik(m - t), lon + span / 2, _balik(m + t)]


def warna(lon, merc):
    """Warna halus unik per lokasi; tidak pernah gelap."""
    return np.stack([150 + 60 * np.sin(np.radians(lon) * 4),
                     150 + 60 * np.sin(merc * 4),
                     150 + 60 * np.cos(np.radians(lon) * 3 + merc * 3)],
                    -1)


def gambar(b, w=960, h=540):
    lon = b[0] + (np.arange(w) + 0.5) / w * (b[2] - b[0])
    a, z = G._merc(b[3]), G._merc(b[1])
    m = a + (np.arange(h) + 0.5) / h * (z - a)
    return Image.fromarray(np.clip(warna(
        *np.meshgrid(lon, m)), 0, 255).astype(np.uint8))


def panel(pusat_span, anchor):
    out = []
    for lon, lat, span in pusat_span:
        b = bbox(lon, lat, span)
        out.append({"bbox": b, "span_deg": span, "frame_km": span * 93,
                    "proyeksi": "mercator", "anchor_lonlat": list(anchor),
                    "anchor_xy": list(G.xy_dari_lonlat(*anchor, b, U))})
    return out


def frame(p, e):
    _pos, i, frac, span = G.posisi_panel(p, e)
    arah = G.target_anchor_layar(p, e)
    arr, tepi = G.komposit_panel([gambar(q["bbox"]) for q in p], p, i,
                                 frac, span, arah, U)
    return arr[..., :3], tepi


def benar(p, e):
    b = G.bbox_kamera(p, e, U)
    return np.asarray(gambar(b), np.float32)


def cek_isi(nama, p, daftar_e=(0.05, 0.25, 0.5, 0.75, 0.95)):
    for e in daftar_e:
        arr, tepi = frame(p, e)
        hitam = float((arr.max(-1) < 40).mean())
        beda = float(np.abs(arr - benar(p, e)).mean())
        assert hitam == 0, "%s e=%.2f hitam %.1f%%" % (
            nama, e, hitam * 100)
        assert beda < 3.0, "%s e=%.2f beda geografi %.1f" % (
            nama, e, beda)
        assert tepi["status"] == "PASS", (nama, e, tepi)


def tes_zoom_out():
    for nama, c in WILAYAH.items():
        p = panel([(*c, 12), (*c, 24), (*c, 40)], c)
        assert G.cek_jalur_kamera({"panel": p}, U) == [], nama
        cek_isi("zoom-out " + nama, p)


def tes_zoom_out_cermin_zoom_in():
    """Zoom-out = zoom-in diputar mundur, di posisi yang sama."""
    c = WILAYAH["dali"]
    masuk = panel([(*c, 40), (*c, 24), (*c, 12)], c)
    for e in (0.2, 0.55, 0.9):
        a, b = frame(masuk, e)[0], frame(masuk[::-1], 1 - e)[0]
        assert np.abs(a - b).max() < 1.5, (e, np.abs(a - b).max())


def tes_pan_tertutup():
    """Pan mendatar, panel saling tumpang."""
    for nama, c in WILAYAH.items():
        tuju = (c[0] + 12, c[1])
        p = panel([(*c, 24), (*tuju, 24)], tuju)
        assert G.cek_jalur_kamera({"panel": p}, U) == [], nama
        cek_isi("pan " + nama, p)


def tes_pan_panjang_lewat_perantara():
    c = WILAYAH["baghdad"]
    p = panel([(c[0] + 12 * k, c[1], 24) for k in range(4)],
              (c[0] + 36, c[1]))
    assert G.cek_jalur_kamera({"panel": p}, U) == []
    cek_isi("pan 4 panel", p)


def tes_pan_diagonal():
    """Dua panel sama lebar meninggalkan pojok kosong: ditolak.
    Panel yang lebih lebar di bawahnya menutupnya."""
    c, d = (28.98, 41.01), (40.98, 35.0)
    p = panel([(*c, 24), (*d, 24)], d)
    g = G.cek_jalur_kamera({"panel": p}, U)
    assert g and "hitam" in g[0], g
    # Yang ditolak memang hitam, bukan peringatan kosong.
    assert (frame(p, 0.5)[0].max(-1) < 40).mean() > 0.02


def tes_pan_berjauhan_ditolak():
    c = WILAYAH["baghdad"]
    p = panel([(*c, 24), (c[0] + 30, c[1], 24)], (c[0] + 30, c[1]))
    g = G.cek_jalur_kamera({"panel": p}, U)
    assert g and "hitam" in g[0], g


def tes_zoom_in_tetap():
    for nama, c in WILAYAH.items():
        p = panel([(*c, 40), (*c, 24), (*c, 12)], c)
        assert G.cek_jalur_kamera({"panel": p}, U) == [], nama
        cek_isi("zoom-in " + nama, p)


def tes_anchor_bukan_pusat_panel():
    """Anchor tidak di tengah panel akhir: awal zoom tetap persis
    panel pertama dan akhir persis panel terakhir."""
    c = (44.36, 33.31)
    p = panel([(38.0, 36.0, 40), (41.0, 35.0, 24)], c)
    for e, q in ((0.0, p[0]), (1.0, p[1])):
        x, y = G.target_anchor_layar(p, e)
        assert math.hypot(x - q["anchor_xy"][0],
                          y - q["anchor_xy"][1]) < 0.01, (e, x, y, q)
    assert G.cek_jalur_kamera({"panel": p}, U) == []
    cek_isi("anchor pinggir", p)


def tes_anchor_tiap_panel_sendiri():
    """Kontrak 04: anchor di dalam bbox panelnya, jadi pada pan
    tiap panel punya titik sendiri. Hasilnya sama dengan satu titik."""
    a, b = (28.98, 41.01), (40.98, 41.01)
    satu = panel([(*a, 24), (*b, 24)], b)
    sendiri = [panel([(*a, 24)], a)[0], satu[1]]
    assert G.cek_jalur_kamera({"panel": sendiri}, U) == []
    assert G.panel_satu_anchor(sendiri, U) == satu
    assert G.panel_satu_anchor(satu, U) == satu
    cek_isi("pan anchor sendiri", G.panel_satu_anchor(sendiri, U))


def tes_kota_tujuan_tetap_di_layar():
    """Zoom dari peta dunia ke kota yang jauh dari tengah peta: kota
    tujuannya tidak boleh keluar layar di tengah jalan."""
    dunia = [-180, -57.98480801923986, 180, 78.38485516080925]
    for nama, (lo, la) in WILAYAH.items():
        p = [{"bbox": dunia, "span_deg": 360}] + [
            {"bbox": bbox(lo, la, s), "span_deg": s} for s in (64, 24)]
        p = [dict(q, anchor_lonlat=[lo, la], proyeksi="mercator",
                  anchor_xy=list(G.xy_dari_lonlat(lo, la, q["bbox"], U)))
             for q in p]
        xy = [G.target_anchor_layar(p, e / 40) for e in range(41)]
        assert all(0 < x < U[0] and 0 < y < U[1] for x, y in xy), nama
        lompat = max(math.dist(a, b) for a, b in zip(xy, xy[1:]))
        assert lompat < 60, (nama, lompat)
        assert math.dist(xy[-1], (U[0] / 2, U[1] / 2)) < 1, nama


def tes_render_sekuens_pan():
    """Jalur render utuh pada pan dan zoom-out:
    tidak ada piksel hitam."""
    import tempfile
    a, b = (28.98, 41.01), (40.98, 41.01)
    for daftar in ([(*a, 24, a), (*b, 24, b)],
                   [(*b, 12, b), (*b, 24, b), (*b, 40, b)]):
        with tempfile.TemporaryDirectory() as d:
            p = []
            for n, (lon, lat, span, ank) in enumerate(daftar):
                q = panel([(lon, lat, span)], ank)[0]
                gambar(q["bbox"]).save(os.path.join(d, "%d.png" % n))
                p.append(dict(q, base="%d.png" % n, frame_km=9000,
                              resep="palet-v4"))
            beat = {"panel": p, "areas": [], "labels": [], "pin": [],
                    "zoom": {"mulai_detik": 0.0, "durasi_detik": 3.0},
                    "durasi_detik": 3.2}
            assert G.cek_kontinuitas_zoom(p, "log-utuh") == []
            for _t, f, inf in G.render_sekuens(
                    beat, d, ukuran=U, hanya_frame={0, 20, 36, 50, 74}):
                assert (f.max(-1) < 40).mean() == 0, (daftar, inf["e"])


def tes_urutan_dan_bobot():
    p = lambda *s: [{"span_deg": x} for x in s]  # noqa: E731
    assert G.bobot_panel(p(40, 24, 12), 1, 0.5) == [
        (0, 1.0), (1, 1.0), (2, 0.5)]
    assert G.bobot_panel(p(12, 24, 40), 0, 0.5) == [
        (2, 1.0), (1, 1.0), (0, 0.5)]
    assert G.bobot_panel(p(24, 24), 0, 0.7) == [(0, 1.0), (1, 1.0)]
    assert G.bobot_panel(p(24), 0, 0.0) == [(0, 1.0)]


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    gagal = 0
    for nama, fn in sorted(globals().copy().items()):
        if nama.startswith("tes_"):
            try:
                fn()
                print("[PASS]", nama)
            except Exception as e:  # noqa: BLE001
                gagal += 1
                print("[FAIL]", nama, type(e).__name__, str(e)[:300])
    print("FAILURES", gagal)
    sys.exit(1 if gagal else 0)
