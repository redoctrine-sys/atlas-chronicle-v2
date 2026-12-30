#!/usr/bin/env python3
"""Tepi frame bukan batas wilayah, lubang kecil bukan enklave, letak
jalan = bbox asetnya, dan furniture world menurut lebar panel."""
import json
import pathlib
import sys

import numpy as np

ENV = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ENV / "creator" / "scripts"))
import buat_mask_panel as B  # noqa: E402
import mask_geo  # noqa: E402
import model_30s as M  # noqa: E402
import renderer_opsi_c as R  # noqa: E402


def kotak(x0, y0, x1, y1):
    return [[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]]


def tes_wilayah_terpotong_frame_tanpa_garis_tepi():
    m = np.zeros((60, 100), bool)
    m[:, 40:] = True      # menyentuh atas, bawah, kanan
    band = R._dilasi(m, 4) & ~R._erosi(m, 4)
    assert band[:, 36:44].all()          # batas sungguhan tetap ada
    assert not band[:, 50:].any()        # tepi layar tanpa garis


def tes_erosi_dalam_frame_tidak_berubah():
    m = np.zeros((60, 100), bool)
    m[10:50, 20:80] = True
    e = R._erosi(m, 3)
    assert e.sum() == 34 * 54 and e[13:47, 23:77].all()


def tes_lubang_kecil_diisi_lubang_besar_tetap():
    for lon in (10, 100, -60):           # wilayah mana pun
        geo = {"type": "Polygon", "coordinates": [
            kotak(lon, 20, lon + 20, 31),
            kotak(lon + 4, 24, lon + 4.1, 24.1),
            kotak(lon + 10, 24, lon + 13, 27)]}
        c = {}
        a = np.asarray(B.raster(geo, [lon, 20, lon + 20, 31],
                                (960, 540), catatan=c)) > 127
        x = lambda d: int(d / 20 * 960)
        baris = a[270:400]
        assert c["lubang_kecil_diisi"] == 1
        assert baris[:, x(3.8):x(4.3)].all()
        assert not a[:, x(11):x(12)].all()


def tes_jalan_wajib_bbox_aset():
    ref = [10, 20, 30, 31]
    ok = mask_geo.cek_bbox_plan
    assert not ok(ref, {"bbox": ref}, "jalan", wajib=True)
    assert ok([10.6, 19.7, 30.6, 30.9], {"bbox": ref}, "jalan", wajib=True)
    assert ok(ref, {"name": "x"}, "jalan", wajib=True)
    assert not ok(ref, {"name": "x"}, "panel")


def tes_semua_road_di_manifest_ber_bbox():
    man = json.loads((ENV / "result/MANIFEST.json").read_text("utf-8"))
    road = [e for e in man if e["name"].startswith("road/")]
    assert road and all(len(e.get("bbox") or []) == 4 for e in road)


def tes_furniture_world_menurut_lebar():
    lebar = [{"span_deg": 120}, {"span_deg": 24}]
    dekat = [{"span_deg": 24}, {"span_deg": 12}]
    w = M.world_furniture_wajib
    assert "label-samudra" in w(lebar, False)
    assert not w(dekat, False)
    assert set(w(dekat, True)) == {"atribusi"}


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    gagal = 0
    for n, f in sorted(globals().copy().items()):
        if n.startswith("tes_"):
            try:
                f()
                print("[PASS]", n)
            except Exception as e:  # noqa: BLE001
                gagal += 1
                print("[FAIL]", n, type(e).__name__, str(e)[:300])
    print("FAILURES", gagal)
    sys.exit(1 if gagal else 0)
