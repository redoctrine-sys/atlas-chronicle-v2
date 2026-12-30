#!/usr/bin/env python3
"""Nama kota tidak melompat sisi saat pan, dan mengalah pada
banner kain. Jalur render utuh; hanya gambar hurufnya diganti
kotak supaya tidak butuh font LFS."""
import os
import sys
import tempfile

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "creator", "scripts"))
import grammar_temporal_30s as G  # noqa: E402
import test_kamera_panel as K  # noqa: E402
from test_kamera_panel import WILAYAH, gambar, panel  # noqa: E402

U = K.U = (1920, 1080)
G._sprite_label = lambda *a, **k: Image.new(
    "RGBA", (300, 50), (40, 30, 20, 255))
G.LABEL_KAYA_MIN = 0  # kepadatan bukan yang diuji


def rekam(d, c, tuju, kota, banners=()):
    """[{nama: kotak layar nama}] per frame, plus kotak pin."""
    p = [panel([(*x, 24)], x)[0] for x in (c, tuju)]
    for n, q in enumerate(p):
        gambar(q["bbox"], *U).save("%s/p%d.png" % (d, n))
        q.update(base="p%d.png" % n, frame_km=9000)
    lab = [{"kelas": "kota-cerita", "teks": n, "lonlat": list(ll),
            "sisi_label": s, "set": "bersama", "xy_panel": [
                G.xy_dari_lonlat_panel(*ll, q, U) for q in p]}
           for n, ll, s in kota]
    beat = {"panel": p, "areas": [], "labels": lab, "pin": [],
            "banner": [], "zoom": {"mulai_detik": 0.0,
                                   "durasi_detik": 2.0},
            "durasi_detik": 2.5}
    hasil, asli, val = [], G.tata_furniture, G._validasi_banner_sekuens

    def catat(labels, *a, **k):
        r = asli(labels, *a, **k)
        hasil.append({i["lab"]["teks"]: (
            i["pusat"][0] - i["lab"]["_xy"][0],
            i["pusat"][1] - i["lab"]["_xy"][1], *i["lab"]["_xy"])
            for i in r[0]})
        return r
    G.tata_furniture = catat
    G._validasi_banner_sekuens = lambda *a, **k: [
        {"pihak": "x", "unit_id": "x", "jejak": None,
         "sprite": Image.new("RGBA", (120, 170), (9, 9, 9, 255)),
         "xy_panel": [G.xy_dari_lonlat_panel(*ll, q, U) for q in p]}
        for ll in banners]
    try:
        for _ in G.render_sekuens(beat, d, ukuran=U, mode_uji=False,
                                  hanya_frame=set(range(0, 60, 6))):
            pass
    finally:
        G.tata_furniture, G._validasi_banner_sekuens = asli, val
    return hasil


def tes_nama_tidak_pindah_sisi(d):
    for nama, c in list(WILAYAH.items())[:3]:
        tuju = (c[0] + 5, c[1])
        r = rekam(d, c, tuju, [
            ("Barat", (c[0] - 4.0, c[1]), "kiri"),
            ("Tengah", (c[0] + 2.0, c[1] + 2), "kiri")])
        for kota in ("Barat", "Tengah"):
            sisi = {(round(f[kota][0] / 40), round(f[kota][1] / 20))
                    for f in r if kota in f}
            assert len(sisi) == 1, (nama, kota, sisi)
        # sisi shot-plan dipertahankan bila memang muat
        assert r[0]["Tengah"][0] < 0 < r[0]["Barat"][0], r[0]


def tes_nama_menghindari_banner(d):
    for nama, c in list(WILAYAH.items())[:3]:
        kota = [("Kota", (c[0] - 1.6, c[1] + 0.6), "kanan")]
        tuju = (c[0] + 2, c[1])
        tanpa = rekam(d, c, tuju, kota)[0]["Kota"]
        assert tanpa[0] > 0
        for f in rekam(d, c, tuju, kota, [c]):
            dx, dy, x, y = f["Kota"]
            bx = 960 + (x - tanpa[2])  # banner ikut kamera
            kena = abs(x + dx - bx) < 210 and \
                540 - 170 < y + dy + 25 and y + dy - 25 < 540
            assert not kena, (nama, f["Kota"], bx)


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    gagal = 0
    for nama, fn in sorted(globals().copy().items()):
        if nama.startswith("tes_") and fn.__module__ == "__main__":
            try:
                with tempfile.TemporaryDirectory() as d:
                    fn(d)
                print("[PASS]", nama)
            except Exception as e:  # noqa: BLE001
                gagal += 1
                print("[FAIL]", nama, type(e).__name__, str(e)[:400])
    print("FAILURES", gagal)
    sys.exit(1 if gagal else 0)
