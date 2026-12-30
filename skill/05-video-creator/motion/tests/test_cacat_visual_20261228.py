#!/usr/bin/env python3
"""Tes negatif cacat visual prolog 2026-12-28 (review ulang
Sonnet atas bukti 3a49451c): tiap kasus lama wajib FAIL gate,
jalur baru wajib lolos."""
import os
import sys

import numpy as np
from PIL import Image

_HERE = os.path.dirname(os.path.abspath(__file__))
_SKILL = os.path.normpath(os.path.join(_HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(_HERE, "..", "creator", "scripts"))
sys.path.insert(0, os.path.join(
    _SKILL, "03-raw-asset", "environment", "creator", "scripts"))
from grammar_temporal_30s import (  # noqa: E402
    _merc, _warp_membesar, bbox_kamera, haluskan_mask,
    komposit_panel, tata_furniture, xy_dari_lonlat, _xy_morph,
    span_frame, cek_upscale_wilayah_beat)
from model_30s import (cek_jalan_sejajar,  # noqa: E402
                       cek_lapisan_sungai, cek_pin_hierarki,
                       cek_subtitle_chip_30s, cek_tata_label)
from warp_cakupan import (coverage_taper_dalam,  # noqa: E402
                          maks_gradien_coverage)

U = (1920, 1080)


def _panel(span, lon_tengah):
    """Panel Mercator 16:9 berpusat lon_tengah, lat 33,31."""
    per_px = np.radians(span) / 1920
    m = _merc(33.31)
    lat = lambda y: float(np.degrees(np.arctan(np.sinh(y))))
    bbox = [lon_tengah - span / 2, lat(m - 540 * per_px),
            lon_tengah + span / 2, lat(m + 540 * per_px)]
    return {"span_deg": span, "bbox": bbox,
            "anchor_lonlat": [44.36, 33.31],
            "anchor_xy": list(xy_dari_lonlat(44.36, 33.31, bbox, U))}


def tes_sungai():
    # garis 8px; crop membesar harus tetap garis, bukan layar penuh
    a = np.zeros((1080, 1920, 4), np.uint8)
    a[536:544, :, 3] = 255
    im = Image.fromarray(a)
    out = np.asarray(_warp_membesar(im, (960, 540), 1.8,
                                    (960, 540), U))[..., 3]
    assert cek_lapisan_sungai(float((out > 24).mean())) == [], \
        (out > 24).mean()
    # kasus lama: alpha diganti cakupan crop -> penuh
    assert cek_lapisan_sungai(1.0)
    panel = [_panel(24, 44.36), _panel(12, 44.36)]
    sel = komposit_panel([im, im], panel, 0, 0.3, 19.0,
                         (960, 540))[0][..., 3]
    assert cek_lapisan_sungai(float((sel > 24).mean())) == []


def tes_jalan():
    panel = [_panel(360, 0.0), _panel(120, 5.0), _panel(24, 44.36)]
    kota = (48.67, 31.32)  # Ahvaz
    for e in (0.3, 0.6, 0.85):
        span = span_frame(panel, e)
        item = {"xy_panel": [list(xy_dari_lonlat(*kota, p["bbox"], U))
                             for p in panel]}
        px, py = _xy_morph(item, e, span, panel)
        jx, jy = xy_dari_lonlat(*kota, bbox_kamera(panel, e, U), U)
        assert cek_jalan_sejajar(np.hypot(jx - px, jy - py)) == [], \
            (e, jx - px, jy - py)
    # kasus lama: bbox lerp linear tepi panel -> node bergeser
    from grammar_temporal_30s import posisi_panel
    e = 0.85
    _p, i, f, span = posisi_panel(panel, e)
    lama = [panel[i]["bbox"][j] + (panel[i + 1]["bbox"][j]
            - panel[i]["bbox"][j]) * f for j in range(4)]
    item = {"xy_panel": [list(xy_dari_lonlat(*kota, p["bbox"], U))
                         for p in panel]}
    px, py = _xy_morph(item, e, span, panel)
    jx, jy = xy_dari_lonlat(*kota, lama, U)
    assert cek_jalan_sejajar(np.hypot(jx - px, jy - py))


def _lab(nama, kelas, xy, sisi="kanan", gel="lokal"):
    return {"teks": nama, "kelas": kelas, "_xy": xy,
            "sisi_label": sisi, "gelombang": gel, "set": "bersama"}


def tes_tata():
    labels = [
        _lab("Baghdad", "kota-penting", (960, 540), gel="regional"),
        _lab("Kufa", "kota-cerita", (962, 786)),
        _lab("Najaf", "kota-cerita", (957, 792), "kiri"),
        _lab("Hillah", "kota-cerita", (966, 700)),
        _lab("Karbala", "kota-cerita", (906, 672), "kiri"),
    ]
    terpilih, tata = tata_furniture(labels, 12.0, 1116, [], 12.0)
    assert cek_tata_label(tata, settle=True) == [], tata
    pus = {t["lab"]["teks"]: t for t in terpilih}
    assert set(pus) == {"Baghdad", "Kufa", "Najaf", "Hillah",
                        "Karbala"}, set(pus)
    b = pus["Baghdad"]
    # huruf B tidak menimpa medali: tepi kiri nama di luar radius
    assert b["pusat"][0] - b["sprite"].width / 2 \
        >= 960 + b["pin_dia"] / 2
    assert pus["Najaf"]["pusat"][0] < 957 < pus["Kufa"]["pusat"][0]
    assert pus["Karbala"]["pusat"][0] < 906
    # kasus lama dinyatakan gate
    for kunci in ("tabrak_label_pin", "tabrak_label_label",
                  "pin_tanpa_nama", "nama_tanpa_pin"):
        assert cek_tata_label({kunci: ["Baghdad"]}), kunci
    hilang = {"kota_disembunyikan": ["Aleppo"]}
    assert cek_tata_label(hilang, settle=True)
    assert cek_tata_label(hilang, settle=False) == []
    # Kermanshah (bertahan) tetap bernama di zoom tactical
    k = dict(_lab("Kermanshah", "kota-tambahan", (1400, 340),
                  "kiri", "regional"))
    assert tata_furniture([k], 12.0, 1116)[0] == []
    k["bertahan"] = True
    assert len(tata_furniture([k], 12.0, 1116)[0]) == 1


def tes_panel_dan_mask():
    cov = coverage_taper_dalam(U, (-50, -30, 1650, 1110))
    assert maks_gradien_coverage(cov) <= 0.08
    assert cov[540, 0] == 1.0 and cov[540, 1700] == 0.0
    tangga = np.zeros((1080, 1920), np.uint8)
    for x in range(400, 1200):
        tangga[400 + 8 * ((x // 8) % 2):700, x] = 255
    halus = haluskan_mask(Image.fromarray(tangga), U)
    def keliling(m):
        return int((m[1:] != m[:-1]).sum() + (m[:, 1:]
                                             != m[:, :-1]).sum())
    assert keliling(halus) < keliling(tangga > 127)


def tes_pin_dan_subtitle():
    pin = lambda n, g, k, t, tier: {
        "teks": n, "gelombang": g, "kelas": k, "tinggi": t,
        "aset_ref": "pin-alpha-%s.png" % tier}
    assert cek_pin_hierarki([
        pin("Kufa", "lokal", "kota-cerita", 28, "sedang"),
        pin("Edessa", "regional", "kota-tambahan", 22, "kecil")]) == []
    assert cek_pin_hierarki(  # lama: lokal cokelat kecil
        [pin("Kufa", "lokal", "kota-cerita", 22, "kecil")])
    assert cek_pin_hierarki(  # lama: sekunder regional merah besar
        [pin("Edessa", "regional", "kota-tambahan", 30, "sedang")])
    kartu = [{"teks": "Baghdad fell."}]
    assert cek_subtitle_chip_30s(kartu, []) == []
    for lama in ({"font_px": 40, "h": 76}, {"font_px": 24, "h": 48}):
        assert cek_subtitle_chip_30s(kartu, [], geometri=dict(
            lama, r=12, outline_w=2, shadow_offset=(5, 6)))


# --- sisa 4 butir checklist (2026-12-28 13:26) ------------------

def _beat_sisi(lon120):
    world = {"span_deg": 360, "bbox": [-180, -58, 180, 78.37908294932043],
             "anchor_lonlat": [44.36, 33.31]}
    world["anchor_xy"] = list(xy_dari_lonlat(44.36, 33.31,
                                             world["bbox"], U))
    return {"zoom": {"mulai_detik": 0.6, "durasi_detik": 3.0},
            "panel": [world, _panel(120, lon120), _panel(64, 35.36),
                      _panel(40, 44.36), _panel(24, 44.36)]}


def tes_sisi_upscale():
    lebar = [2560, 3840, 2560, 2560, 2560]
    lama = cek_upscale_wilayah_beat(_beat_sisi(5.33), lebar)
    assert lama and "sisi frame buram" in lama[0], lama
    # pusat lon 18 = pusat frame kamera saat span 120
    baru = _beat_sisi(18.0)
    p = baru["panel"][1]
    m = _merc(30.45)
    per_px = np.radians(120) / 1920
    lat = lambda y: float(np.degrees(np.arctan(np.sinh(y))))
    p["bbox"] = [-42.0, lat(m - 540 * per_px), 78.0, lat(m + 540 * per_px)]
    p["anchor_xy"] = list(xy_dari_lonlat(44.36, 33.31, p["bbox"], U))
    assert cek_upscale_wilayah_beat(baru, lebar) == []


def _wilayah(nama, xy):
    return {"teks": nama, "kelas": "geografi", "_xy": xy,
            "set": "region"}


def tes_label_wilayah():
    # lama: Anatolia di atas tepi frame -> hilang di settle = FAIL
    _db = {"label_wilayah_wajib": ["Anatolia", "Caspian Sea"]}
    _t, tata = tata_furniture([_wilayah("Anatolia", (132, -3000))],
                              24.0, 2232, data_blok=_db)
    assert tata["wilayah_hilang"] == ["Anatolia"]
    assert cek_tata_label(tata, settle=True)
    assert cek_tata_label(tata, settle=False) == []
    # lama: cap 24 habis oleh label tambahan lebih prioritas
    labels = [{"teks": "NEG %d" % i, "kelas": "negara", "set": "region",
               "_xy": (150 + 320 * (i % 6), 200 + 80 * (i // 6))}
              for i in range(30)]
    labels.append(_wilayah("Caspian Sea", (1500, 850)))
    terpilih, tata = tata_furniture(labels, 24.0, 2232, data_blok=_db)
    assert len(terpilih) == 24  # cap tidak dinaikkan
    assert "Caspian Sea" in {t["lab"]["teks"] for t in terpilih}
    assert tata["wilayah_hilang"] == []


def main():
    for f in (tes_sungai, tes_jalan, tes_tata, tes_panel_dan_mask,
              tes_pin_dan_subtitle, tes_sisi_upscale,
              tes_label_wilayah):
        f()
        print("PASS", f.__name__)
    print("PASS test_cacat_visual_20261228")


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
