#!/usr/bin/env python3
"""Tes grammar temporal model 30s (Skipper 20:10 diterapkan)."""
import os
import sys

sys.path.insert(0, os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..",
    "creator", "scripts"))
from grammar_temporal_30s import (  # noqa: E402
    CHIP_GEOMETRI, CHIP_OUTLINE, FONT_CHIP, SUBTITLE_GEOMETRI,
    _gambar_chip_subtitle, _warp_jalan, alpha_ramp,
    cek_georeferensi_beat, cek_kepadatan_label,
    chip_pada, cue_sfx, envelope_wash, faktor_morph, FPS,
    jendela_blend, jumlah_label_tergambar, kamera_zoom,
    render_sekuens, subtitle_pada, timing_wash)

ZOOM = {"mulai_detik": 0.6, "durasi_detik": 3.0}
SETTLE = 3.6
AREA = {"negara": "abbasid", "disebut_vo_detik": 1.0,
        "hilang_setelah_detik": 3}


def main():
    # settle kamera: diam 6 frame awal + 7 akhir, gerak tengah
    assert kamera_zoom(ZOOM, 0.6)[0] == 0.0
    assert kamera_zoom(ZOOM, 0.6 + 5 / 24)[1] is False
    e, gerak, _ = kamera_zoom(ZOOM, 2.1)
    assert gerak and 0.4 < e < 0.6, e
    assert kamera_zoom(ZOOM, 3.6 - 3 / 24)[0] == 1.0
    assert kamera_zoom(ZOOM, 3.6)[1] is False
    # wash tidak muncul saat kamera bergerak walau VO menyebut
    for t in (1.0, 2.0, 3.6, SETTLE + 0.4):
        assert envelope_wash(AREA, t, SETTLE)[0] == 0.0, t
    mulai = SETTLE + 0.445
    assert 0 < envelope_wash(AREA, mulai + 0.75, SETTLE)[0] < 1
    assert envelope_wash(AREA, mulai + 1.5, SETTLE)[0] == 1.0
    # Vonis 4 (2026-12-28): hilang dihitung sejak wash PENUH.
    # penuh=mulai+1,5; fade mulai penuh+3 (hilang_setelah),
    # bukan penuh+0,5 hold+3 seperti sebelum vonis.
    tw = timing_wash(AREA, SETTLE)
    assert tw["penuh_detik"] == round(mulai + 1.5, 3), tw
    assert tw["hilang_mulai_detik"] == round(
        mulai + 1.5 + 3, 3), tw
    assert envelope_wash(AREA, mulai + 1.5 + 2.99,
                         SETTLE)[0] == 1.0
    assert abs(envelope_wash(AREA, mulai + 1.5 + 3.25,
                             SETTLE)[0] - 0.5) < 1e-9
    assert envelope_wash(AREA, mulai + 1.5 + 3.5,
                         SETTLE)[0] == 0.0
    assert FPS == 24
    # label ramp span, bukan pop
    assert alpha_ramp("negara", 60) == 0.0
    assert 0 < alpha_ramp("negara", 44) < 1
    assert alpha_ramp("negara", 30) == 1.0
    assert alpha_ramp("negara", 13) == 0.0  # fade-out tactical
    assert alpha_ramp("kota-penting", 100) > 0
    assert alpha_ramp("jalan", 50) == 0.0
    assert alpha_ramp("jalan", 24) == 1.0
    # P1-1 ramp §1O persis: sungai/laut 52->37 (bukan 42/130),
    # fade-out 17,5->13,5; tactical 18,5->14; bersama = maks.
    for kelas in ("negara", "geografi", "laut", "sungai",
                  "danau", "pegunungan"):
        assert abs(alpha_ramp(kelas, 44.5) - 0.5) < 1e-9, kelas
        assert abs(alpha_ramp(kelas, 15.5) - 0.5) < 1e-9, kelas
        assert alpha_ramp(kelas, 13.5) == 0.0, kelas
    assert abs(alpha_ramp("kota-tambahan", 16.25,
                          "tactical") - 0.5) < 1e-9
    assert alpha_ramp("kota-tambahan", 14, "tactical") == 1.0
    assert abs(alpha_ramp("laut", 15.5, "bersama")
               - 2 / 3) < 1e-9
    assert alpha_ramp("kota-cerita", 13, "region") == 0.0
    assert alpha_ramp("kota-cerita", 13, "bersama") == 1.0
    assert abs(alpha_ramp("jalan", 15.5) - 0.5) < 1e-9
    assert alpha_ramp("jalan", 13, "region") == 0.0
    assert alpha_ramp("jalan", 13, "bersama") == 1.0
    assert alpha_ramp("jalan", 13, "tactical") == 1.0
    # morph set region->tactical span 19->13,5
    assert faktor_morph(19) == 0.0
    assert abs(faktor_morph(16.25) - 0.5) < 1e-9
    assert faktor_morph(13.5) == 1.0
    # P1-5 jendela blend sesudah settle awal, sebelum akhir
    assert jendela_blend(72) == (6, 7, 57, 8), jendela_blend(72)
    # chip merah tepat 0,6 dtk hanya tahun berubah
    chip = [{"detik": 0, "teks": "1258", "tahun_berubah": True},
            {"detik": 5, "teks": "10 Feb 1258"}]
    assert chip_pada(chip, 0.59)[1] is True
    assert chip_pada(chip, 0.6)[1] is False
    assert chip_pada(chip, 5.1)[1] is False
    # subtitle detik tetap
    sub = [{"detik": 0, "teks": "a"}, {"detik": 4.2, "teks": "b"}]
    assert subtitle_pada(sub, 4.19) == "a"
    assert subtitle_pada(sub, 4.2) == "b"
    # SFX menempel reveal, bukan sebutan VO tengah zoom
    beat = {"zoom": ZOOM, "areas": [AREA], "chip": chip}
    cues = cue_sfx(beat, SETTLE)
    wash = [c for c in cues if c["jenis"] == "wash-sapu"][0]
    assert abs(wash["detik"] - (mulai + 0.05)) < 0.01, wash
    marker = [c for c in cues
              if c["momen"].startswith("wash-marker")][0]
    assert abs(marker["detik"] - wash["detik"] - 0.3) < 0.01
    # --- Frame uji ter-render: hitung label tergambar (P1-1)
    # dan beda piksel blend (P1-5), bukan deklarasi.
    import tempfile

    import numpy as np
    from PIL import Image
    tmp = tempfile.mkdtemp(prefix="grammar30s-")
    yy, xx = np.mgrid[0:540, 0:960]
    grad = np.stack([xx * 255 // 960, yy * 255 // 540,
                     (xx + yy) * 255 // 1500], -1).astype("uint8")
    Image.fromarray(grad).save(tmp + "/panel0.png")
    Image.fromarray(grad[:, ::-1].copy()).save(tmp + "/panel1.png")
    labels = []
    kelas_cycle = ["negara", "geografi", "laut", "sungai"]
    for i in range(30):
        kelas = kelas_cycle[i % 4]
        x, y = 90 + (i % 6) * 156, 70 + (i // 6) * 100
        labels.append({
            "kelas": kelas, "set": "bersama",
            "teks": "S%d R." % i if kelas == "sungai"
                    else "AB%d" % i,
            "xy_panel": [[x, y], [x, y]],
            "xy_panel_tactical": [[x + 20, y + 10],
                                  [x + 20, y + 10]]})
    beat_kaya = {
        "panel": [{"base": "panel0.png", "span_deg": 24,
                   "frame_km": 2600, "anchor_xy": [480, 270]},
                  {"base": "panel1.png", "span_deg": 12,
                   "frame_km": 1300, "anchor_xy": [480, 270]}],
        "areas": [], "labels": labels,
        "zoom": {"mulai_detik": 0.5, "durasi_detik": 2.0},
        "durasi_detik": 3.0}
    assert jumlah_label_tergambar(beat_kaya, 0.0) >= 23
    assert jumlah_label_tergambar(beat_kaya, 1.0) >= 23
    frames = list(render_sekuens(beat_kaya, tmp,
                                 ukuran=(960, 540)))
    settle = [inf for _t, _f, inf in frames
              if not inf["bergerak"]]
    assert settle and all(inf["jumlah_label"] >= 23
                          for inf in settle), settle[:3]
    print("label tergambar settle awal/akhir:",
          settle[0]["jumlah_label"], settle[-1]["jumlah_label"])
    # label kurang -> renderer GAGAL jelas
    beat_miskin = dict(beat_kaya, labels=labels[:5])
    for fn in (lambda: cek_kepadatan_label(beat_miskin),
               lambda: next(render_sekuens(
                   beat_miskin, tmp, ukuran=(960, 540)))):
        try:
            fn()
            raise AssertionError("gate label tidak FAIL")
        except ValueError as e:
            assert "kaya-30s FAIL" in str(e), e
    # --- Blend: frame jendela blend beda dari kedua ujung.
    # Panel checkerboard tajam: warp skala kecil pun menggeser
    # fase pola, beda piksel blend terukur jelas (ease cubic
    # di ujung zoom membuat gradien halus nyaris tak beda).
    cek = (((xx // 16) + (yy // 16)) % 2 * 255).astype("uint8")
    Image.fromarray(np.stack([cek, 255 - cek, cek], -1)) \
        .save(tmp + "/cek0.png")
    Image.fromarray(np.stack([255 - cek, cek, 255 - cek], -1)) \
        .save(tmp + "/cek1.png")
    beat_blend = {
        "panel": [{"base": "cek0.png", "span_deg": 360,
                   "frame_km": 12000, "anchor_xy": [480, 270]},
                  {"base": "cek1.png", "span_deg": 45,
                   "frame_km": 9000, "anchor_xy": [480, 270]}],
        "areas": [], "labels": [],
        "zoom": {"mulai_detik": 0.0, "durasi_detik": 3.0},
        "durasi_detik": 3.2}
    bf = list(render_sekuens(beat_blend, tmp, ukuran=(480, 270)))
    def beda(a, b):
        return float(np.abs(a.astype(int)
                            - b.astype(int)).mean())
    # fi=9 di jendela blend awal (6..12), faktor 0,5
    assert bf[9][2]["blend_faktor"] == 0.5, bf[9][2]
    d_awal = beda(bf[9][1], bf[0][1])
    # fi=61 di jendela blend akhir (57..64), faktor 5/9
    assert bf[61][2]["blend_faktor"] == round(5 / 9, 3), bf[61][2]
    d_akhir = beda(bf[61][1], bf[-1][1])
    print("beda piksel rata-rata blend awal vs ujung awal:"
          " %.2f; blend akhir vs ujung akhir: %.2f"
          % (d_awal, d_akhir))
    assert d_awal > 1.0 and d_akhir > 1.0, (d_awal, d_akhir)
    assert bf[3][2]["blend_faktor"] is None   # settle: no blend
    assert bf[70][2]["blend_faktor"] is None
    # --- P1-2 konstanta chip/subtitle §1O
    assert CHIP_GEOMETRI == {"x": 96, "y": 84, "h": 60, "r": 6,
                             "font_px": 38, "outline_w": 2,
                             "shadow_offset": (4, 5)}
    assert CHIP_OUTLINE == (138, 106, 59)
    assert SUBTITLE_GEOMETRI == {"font_px": 24, "h": 48, "r": 10,
                                 "lebar_tambah": 52, "y": 981}
    kosong = np.zeros((1080, 1920, 3), "uint8")
    # Vonis 3: default subtitle TIDAK dibakar (milik 07);
    # hanya pratinjau mode_uji yang membakar plakat.
    bersih = _gambar_chip_subtitle(
        kosong, {"subtitle": [{"detik": 0, "teks": "Baghdad"}]},
        0.0)
    assert not (bersih > 200).any()
    sub = _gambar_chip_subtitle(
        kosong, {"subtitle": [{"detik": 0, "teks": "Baghdad"}]},
        0.0, mode_uji=True)
    assert (sub[985, 850:1070] > 200).any()       # plakat y981
    assert not (sub[970] > 200).any()
    if not os.path.isfile(FONT_CHIP):
        # font chip BELUM ADA: gagal jelas, bukan fallback
        try:
            _gambar_chip_subtitle(
                kosong,
                {"chip": [{"detik": 0, "teks": "1258",
                           "tahun_berubah": True}]}, 0.0)
            raise AssertionError("chip tanpa font tidak FAIL")
        except ValueError as e:
            assert "BELUM ADA" in str(e), e
        print("font chip BELUM ADA -> FAIL jelas (sesuai P1-2)")
    else:
        chip_fr = _gambar_chip_subtitle(
            kosong,
            {"chip": [{"detik": 0, "teks": "1258",
                       "tahun_berubah": True}]}, 0.0)
        assert (np.abs(chip_fr.astype(int)
                       - np.array(CHIP_OUTLINE)).sum(-1)
                < 30).any()
    # --- QC georeferensi (Skipper 2026-12-28: pin/label/
    # jalan kegeser). Panel P03/P04 + jalan tactical.
    B03 = [34.0, 28.508124870545494, 56.0, 38.78392499325614]
    B04 = [38.5, 30.743745523890205, 50.5, 36.36470321930544]
    panel_geo = [{"bbox": B03}, {"bbox": B04}]
    # pin Baghdad xy linear lama (904,575)/(938,587) FAIL:
    # Mercator benar (905,592)/(938,597).
    beat_geo = {"panel": panel_geo,
                "pin": [{"teks": "Baghdad",
                         "lonlat": [44.36, 33.31],
                         "xy_panel": [[904, 575], [938, 587]]}],
                "labels": [],
                "jalan": {"aset": "road.png"}}
    gagal = cek_georeferensi_beat(beat_geo)
    assert any("kegeser" in g for g in gagal), gagal
    assert any("tanpa bbox" in g for g in gagal), gagal
    beat_geo["pin"][0]["xy_panel"] = [[905, 592], [938, 597]]
    beat_geo["jalan"]["bbox"] = [38.0, 30.0, 50.0, 36.5]
    assert cek_georeferensi_beat(beat_geo) == [], \
        cek_georeferensi_beat(beat_geo)
    # warp jalan: node aset di lonlat Baghdad mendarat di
    # xy Mercator Baghdad panel P04, bukan +80px timur.
    aset = Image.new("RGBA", (1200, 650), (0, 0, 0, 0))
    from PIL import ImageDraw as _ID
    # titik di posisi Baghdad dalam bbox aset tactical
    bx = (44.36 - 38.0) / 12.0 * 1200
    import math as _m
    def _merc(lat):
        return _m.log(_m.tan(_m.pi / 4 + _m.radians(lat) / 2))
    by = (_merc(36.5) - _merc(33.31)) / (_merc(36.5)
                                         - _merc(30.0)) * 650
    _ID.Draw(aset).ellipse([bx - 6, by - 6, bx + 6, by + 6],
                           fill=(255, 0, 0, 255))
    lap = np.asarray(_warp_jalan(aset, [38.0, 30.0, 50.0, 36.5],
                                 B04, (1920, 1080)))
    ys, xs = np.where(lap[..., 3] > 100)
    assert abs(xs.mean() - 938) < 6 and abs(ys.mean() - 597) < 6, \
        (xs.mean(), ys.mean())
    print("PASS test_grammar_temporal_30s")


if __name__ == "__main__":
    main()
