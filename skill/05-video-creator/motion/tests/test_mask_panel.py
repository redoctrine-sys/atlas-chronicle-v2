#!/usr/bin/env python3
"""R-14: wash menutup wilayahnya sendiri, di wilayah mana pun.

Letak wash diukur dari piksel hasil render (frame dengan wash
dikurangi frame tanpa wash), lalu dibandingkan dengan letak kota
yang seharusnya ditutupnya.
"""
import copy
import json
import math
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
ENV = os.path.join(ROOT, "skill/03-raw-asset/environment")
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "creator", "scripts"))
sys.path.insert(0, os.path.join(ENV, "creator", "scripts"))
sys.path.insert(0, os.path.join(
    ROOT, "skill/04-shot-plan/story-and-shots/review-qc/scripts"))
import grammar_temporal_30s as G  # noqa: E402
import render_frame_peta as R  # noqa: E402
from test_kamera_panel import WILAYAH, bbox, gambar, panel  # noqa: E402

U = (960, 540)
BUAT = os.path.join(ENV, "creator/scripts/buat_mask_panel.py")
POLIGON = os.path.join(ENV, "result/mask/20261226-baghdad-"
                       "environment-mask-poligon-sumber.geojson")


def mask_kotak(b, c, sisi, w=1600, h=900):
    """Mask Mercator b berisi kotak +-sisi derajat di kota c."""
    x0, y0 = G.xy_dari_lonlat(c[0] - sisi, c[1] + sisi, b, (w, h))
    x1, y1 = G.xy_dari_lonlat(c[0] + sisi, c[1] - sisi, b, (w, h))
    a = np.zeros((h, w), np.uint8)
    a[max(0, round(y0)):max(0, round(y1)),
      max(0, round(x0)):max(0, round(x1))] = 255
    return Image.fromarray(a)


def beat_wash(d, c, b_mask, geo=True):
    p = panel([(*c, 40), (*c, 24)], c)
    for n, q in enumerate(p):
        gambar(q["bbox"]).save(os.path.join(d, "p%d.png" % n))
        q.update(base="p%d.png" % n, frame_km=9000)
    mask_kotak(b_mask, c, 2.0).save(os.path.join(d, "mask.png"))
    area = {"negara": "abbasid", "rgb": [196, 64, 38],
            "mask": "mask.png", "disebut_vo_detik": 1.0,
            "hilang_setelah_detik": 5}
    if geo:
        area["mask_geo"] = {"proyeksi": "mercator", "bbox": b_mask}
    return {"panel": p, "areas": [area], "labels": [], "pin": [],
            "zoom": {"mulai_detik": 0.0, "durasi_detik": 3.0},
            "durasi_detik": 8.0}


def titik_berat(a, b):
    beda = np.abs(a.astype(int) - b.astype(int)).sum(-1) > 12
    assert beda.any(), "wash tidak tergambar"
    y, x = np.nonzero(beda)
    return x.mean(), y.mean(), beda


def tes_wash_sekuens_di_wilayahnya():
    """Mask berbbox lebih lebar dari panel dan tidak sepusat."""
    for nama, c in WILAYAH.items():
        with tempfile.TemporaryDirectory() as d:
            b = beat_wash(d, c, bbox(c[0] - 5, c[1] - 2, 60))
            kosong = dict(b, areas=[])
            f = [next(G.render_sekuens(x, d, ukuran=U,
                                       hanya_frame={150}))[1]
                 for x in (b, kosong)]
        x, y, _ = titik_berat(*f)
        tx, ty = G.xy_dari_lonlat(*c, b["panel"][-1]["bbox"], U)
        assert math.hypot(x - tx, y - ty) <= 10, (nama, x - tx, y - ty)


def tes_wash_still_di_wilayahnya():
    c = WILAYAH["konstantinopel"]
    with tempfile.TemporaryDirectory() as d:
        s = beat_wash(d, c, bbox(c[0] + 6, c[1], 60))
        b = {"kode": "X", "frame_km": 4000, "base": "p1.png",
             "base_bbox": s["panel"][1]["bbox"], "areas": s["areas"],
             "vo": ""}
        # Yang diukur letak wash; gate piksel (butuh scipy) punya tes
        # sendiri di environment.
        R.cek_piksel_opsi_c = lambda *a, **k: []
        a, _dek = R.render_beat_peta(b, d)
        x, y, _ = titik_berat(a, R.render_beat_peta(
            dict(b, areas=[]), d)[0])
    assert math.hypot(x - 480, y - 270) <= 10, (x, y)


def tolak(fn, potongan):
    try:
        fn()
    except Exception as e:  # noqa: BLE001
        assert potongan in str(e), (potongan, str(e)[:300])
        return
    raise AssertionError("tidak ditolak: " + potongan)


def tes_mask_tanpa_koordinat_ditolak():
    c = WILAYAH["baghdad"]
    with tempfile.TemporaryDirectory() as d:
        b = beat_wash(d, c, bbox(*c, 60), geo=False)
        tolak(lambda: next(G.render_sekuens(b, d, ukuran=U)),
              "bukan 'mercator'")
        b["areas"][0]["mask_geo"] = {"proyeksi": "robinson",
                                     "bbox": bbox(*c, 60)}
        tolak(lambda: next(G.render_sekuens(b, d, ukuran=U)),
              "robinson")


def tes_mask_terpotong_ditolak():
    """Wilayah lebih lebar dari mask: bukan dipotong lurus diam."""
    c = WILAYAH["dali"]
    with tempfile.TemporaryDirectory() as d:
        b = beat_wash(d, c, bbox(c[0] + 1.5, c[1], 5))
        tolak(lambda: next(G.render_sekuens(b, d, ukuran=U)),
              "terpotong")


def tes_adapter_dan_gate04():
    import plan_ke_beat as pb
    import shotplan_check as sc
    from test_plan_ke_beat import muat
    plan, vo, assets = muat()
    ref = "fixture/mask-abbasid-1258-dummy"
    assert ref in assets
    beats, _ = pb.konversi(plan, vo, assets, mode="uji")
    p2 = next(b for b in beats if b["kode"] == "P-02")
    assert p2["sekuens"]["areas"][0]["mask_geo"]["proyeksi"] \
        == "mercator"
    datar = {k: v[0] for k, v in assets.items()}

    def dengan(ref_, **ubah):
        x = copy.deepcopy(assets)
        x[ref_][0].update(ubah)
        return x

    panel_ref = next(b for b in plan["beats"] if b["kode"] == "P-02")[
        "panel"][-1]["base_ref"]
    for aset, pesan in (
            (dengan(ref, proyeksi="robinson"), "bukan 'mercator'"),
            (dengan(ref, bbox=None), "bbox None"),
            (dengan(panel_ref, bbox=[30, 27, 54, 39.6]),
             "beda dari bbox aset")):
        _b, rep = pb.konversi(plan, vo, aset, mode="uji")
        assert any(pesan in m for m in rep["ditolak"]), rep["ditolak"]
        f = sc.check(plan, "sheet", None, None,
                     {k: v[0] for k, v in aset.items()})[0]
        assert any(pesan in m for m in f), (pesan, f)
    f = sc.check(plan, "sheet", None, None, datar)[0]
    assert not any("mercator" in m or "bbox aset" in m for m in f), f


def buat(d, *arg):
    r = subprocess.run([sys.executable, "-X", "utf8", BUAT, "--out-dir", d,
                        "--tanggal", "20261229", *arg],
                       capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def nilai(d, kota):
    m, = [f for f in os.listdir(d) if f.endswith(".meta.json")]
    e = json.load(open(os.path.join(d, m), encoding="utf-8"))["entri_manifest"]
    im = Image.open(os.path.join(d, os.path.basename(e["name"])))
    assert e["proyeksi"] == "mercator" and "TEST" in e["status"]
    x, y = G.xy_dari_lonlat(*kota, e["bbox"], im.size)
    return im.getpixel((round(x), round(y))) > 127


def tes_buat_mask_dari_poligon_repo():
    with tempfile.TemporaryDirectory() as d:
        rc, out = buat(d, "--episode", "baghdad",
                       "--pihak", "abbasid", "--tahun", "1258",
                       "--panel-meta", os.path.join(
                           ENV, "result/base-map/20261228-baghdad-"
                           "environment-base-map-panel-dem-span24-uji"
                           ".meta.json"))
        assert rc == 0, out
        assert nilai(d, (44.36, 33.31)) and nilai(d, (47.3, 30.8))
        assert not nilai(d, (36.3, 33.5))  # Damaskus
        # tahun tanpa poligon: gagal, bukan tahun terdekat
        rc, out = buat(d, "--episode", "baghdad",
                       "--pihak", "abbasid", "--tahun", "1204",
                       "--bbox", "32,27,56,39")
        assert rc == 1 and "tidak dikarang" in out, out


def tes_buat_mask_episode_lain():
    """Dataset utuh, tahun lain, poligon berlubang, dan poligon
    yang melewati bujur 180."""
    def fitur(nama, a, b, *cincin):
        return {"type": "Feature", "properties": {
            "Name": nama, "Type": "POLITY", "FromYear": a, "ToYear": b},
            "geometry": {"type": "Polygon", "coordinates": cincin}}
    kotak = lambda x0, y0, x1, y1: [  # noqa: E731
        [x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]]
    data = {"features": [
        fitur("Latin Empire", 1204, 1220, kotak(24, 38, 30, 42),
              kotak(26, 39, 27, 40)),
        fitur("Latin Empire", 1221, 1261, kotak(28, 40.5, 30, 41.5)),
        fitur("Ujung Timur", 1200, 1300,
              [[170, 60], [-170, 60], [-170, 70], [170, 70], [170, 60]])]}
    with tempfile.TemporaryDirectory() as d:
        src = os.path.join(d, "c.geojson")
        json.dump(data, open(src, "w", encoding="utf-8"))
        for pihak, bb, dalam, luar in (
                ("latin=Latin Empire", "16,34.5,40,46.2",
                 [(28.98, 41.01), (24.5, 38.5)], [(26.5, 39.5), (32, 40)]),
                ("timur=Ujung Timur", "150,50,180,72",
                 [(175, 65)], [(160, 65)]),
                ("timur=Ujung Timur", "-180,50,-150,72",
                 [(-175, 65)], [(-160, 65)])):
            o = os.path.join(d, bb.split(",")[0].strip("-"))
            os.makedirs(o, exist_ok=True)
            rc, out = buat(o, "--cliopatria", src, "--pihak", pihak,
                           "--tahun", "1204", "--bbox=" + bb,
                           "--episode", "konstantinopel")
            assert rc == 0, out
            assert all(nilai(o, k) for k in dalam), (pihak, bb)
            assert not any(nilai(o, k) for k in luar), (pihak, bb)
            for f in os.listdir(o):
                os.remove(os.path.join(o, f))


def tes_mode_plan_membuat_semua_ref():
    """--plan: satu mask per panel yang memuat wilayahnya, ref tertulis
    di plan baru, dan panel yang tidak memuatnya jadi null."""
    man = json.load(open(os.path.join(ENV, "result/MANIFEST.json"), encoding="utf-8"))
    base = [e["name"] for e in man if e["name"].startswith("base-map/")
            and os.path.isfile(os.path.join(
                ENV, "result", e["name"][:-4] + ".meta.json"))]
    pilih = [n for n in base if "-baghdad-" in n and ("span24-" in n or "span40-" in n)]
    assert len(pilih) == 2
    plan = {"episode": 2, "beats": [
        {"kode": "X-1", "aset_ref": ["lama.png"],
         "panel": [{"base_ref": n} for n in pilih],
         "mask_ref": [{"negara": "mongol", "tahun": 1264,
                       "ref": "lama.png"}]},
        {"kode": "X-2", "panel": []}]}
    with tempfile.TemporaryDirectory() as d:
        src, out = os.path.join(d, "p.json"), os.path.join(d, "q.json")
        json.dump(plan, open(src, "w", encoding="utf-8"))
        rc, log = buat(d, "--plan", src, "--out-plan", out)
        assert rc == 0, log
        b = json.load(open(out, encoding="utf-8"))["beats"][0]
        m = b["mask_ref"][0]
        assert len(m["mask_panel_ref"]) == 2 and all(m["mask_panel_ref"])
        assert m["ref"] == m["mask_panel_ref"][-1]
        assert b["aset_ref"] == [m["ref"]]
        for r in m["mask_panel_ref"]:
            assert os.path.isfile(os.path.join(d, os.path.basename(r)))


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
