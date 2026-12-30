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
    cek_georeferensi_beat, cek_jalur_kamera,
    cek_kontinuitas_zoom, cek_timing_furniture,
    RAMP_FURNITURE_LAMA,
    cek_satu_proyeksi_zoom, cek_flicker_spike,
    cek_rasio_upscale_zoom, posisi_panel, span_frame,
    cek_kepadatan_label, xy_robinson1920,
    xy_dari_lonlat_panel, PROYEKSI_PANEL,
    chip_pada, cue_sfx, envelope_wash, faktor_blend_batas_panel,
    faktor_morph, FPS,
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
    # Cacat Skipper 2026-12-28: anchor Baghdad Robinson
    # (1174,348) vs Mercator bbox world (1197,600 =
    # Madagaskar). Robinson kini superseded (19:41
    # "Lah? Perbaiki dong"): panel robinson1920 FAIL
    # apa pun walau anchornya benar Robinson;
    # xy_robinson1920 tinggal legacy aset lama.
    assert PROYEKSI_PANEL == ("mercator",)
    assert [round(v) for v in xy_robinson1920(44.36, 33.31)] \
        == [1174, 348]
    panel_robinson = [
        {"span_deg": 360, "proyeksi": "robinson1920",
         "bbox": [-180, -58, 180, 84],
         "anchor_lonlat": [44.36, 33.31],
         "anchor_xy": [1173.89, 348.32]},
        {"span_deg": 24, "proyeksi": "mercator",
         "bbox": [32.36, 26.8, 56.36, 39.8],
         "anchor_lonlat": [44.36, 33.31],
         "anchor_xy": [960.0, 559.38]}]
    gagal = cek_jalur_kamera({"panel": panel_robinson})
    assert gagal and "robinson1920" in gagal[0], gagal
    assert cek_satu_proyeksi_zoom(panel_robinson)
    # Semua panel Robinson + panel tunggal Robinson FAIL.
    assert cek_satu_proyeksi_zoom(
        [dict(p, proyeksi="robinson1920")
         for p in panel_robinson])
    assert cek_satu_proyeksi_zoom(panel_robinson[:1])
    assert cek_jalur_kamera({"panel": panel_robinson[:1]})
    try:
        xy_dari_lonlat_panel(44.36, 33.31, panel_robinson[0])
        raise AssertionError("xy panel Robinson lolos")
    except ValueError as e:
        assert "robinson1920" in str(e), e
    panel_salah = [dict(panel_robinson[0],
                        anchor_xy=[1196.59, 599.84]),
                   panel_robinson[1]]
    assert cek_jalur_kamera({"panel": panel_salah})
    # Mercator anchor Robinson (1174,348) = Madagaskar FAIL;
    # Mercator anchor benar (1197,600) PASS monoton.
    panel_merc = [dict(panel_robinson[0],
                       proyeksi="mercator"),
                  panel_robinson[1]]
    gagal = cek_jalur_kamera({"panel": panel_merc})
    assert gagal and "Madagaskar" in gagal[0], gagal
    panel_merc_benar = [dict(panel_merc[0],
                             anchor_xy=[1196.59, 599.84]),
                        panel_merc[1]]
    assert cek_jalur_kamera(
        {"panel": panel_merc_benar}) == []
    # Tengah zoom blur (Skipper 2026-12-28 08:36): tangga
    # lama 360->24 rasio 15 FAIL gate upscale; tangga
    # perantara 360->120->64->40->24 PASS. Panel
    # perantara Mercator span120 sah (semua panel
    # Mercator), anchor monoton tetap dicek jalur kamera.
    assert cek_rasio_upscale_zoom(panel_robinson)
    tangga = [{"span_deg": s, "lebar_px": w} for s, w in
              [(360, 1920), (120, 3840), (64, 2560),
               (40, 2560), (24, 2560)]]
    assert cek_rasio_upscale_zoom(tangga) == []
    assert cek_rasio_upscale_zoom(tangga[::-1]) == []
    # Smoothness + timing furniture (Skipper 2026-12-28
    # 08:59): pemetaan lama langkah-sama FAIL berangka,
    # log-utuh PASS; span e=0,5 log-utuh = sqrt(360*24).
    panel_tangga = [dict(p, anchor_xy=[1174, 348] if i == 0
                         else [960, 540])
                    for i, p in enumerate(tangga)]
    assert cek_kontinuitas_zoom(panel_tangga,
                                "langkah-sama")
    assert cek_kontinuitas_zoom(panel_tangga, None)
    assert cek_kontinuitas_zoom(panel_tangga,
                                "log-utuh") == []
    assert cek_timing_furniture(panel_tangga,
                                "langkah-sama")
    assert cek_timing_furniture(panel_tangga,
                                "log-utuh") == []
    # Dua arah kurva 30s (Skipper 2026-12-28 label/font
    # belakangan): durasi zoom 6,0s bukti lama FAIL
    # belakangan, 3,0s persis 30s PASS, terlalu cepat
    # FAIL, span awal kelewat lebar alpha tertinggal FAIL.
    assert cek_timing_furniture(panel_tangga, "log-utuh",
                                3.0) == []
    _telat = cek_timing_furniture(panel_tangga,
                                  "log-utuh", 6.0)
    assert _telat and "belakangan" in _telat[0], _telat
    assert cek_timing_furniture(panel_tangga, "log-utuh",
                                1.5)
    # Satu proyeksi/sumber + flicker (glip-glip Skipper
    # 2026-12-28): Robinson->Mercator FAIL, semua
    # Robinson FAIL, Mercator semua PASS; spike diff
    # batas panel FAIL.
    _merc = [dict(p, proyeksi="mercator", resep="palet-v4")
             for p in panel_tangga]
    assert cek_satu_proyeksi_zoom(_merc) == []
    _campur = [dict(_merc[0], proyeksi="robinson1920")] \
        + _merc[1:]
    assert cek_satu_proyeksi_zoom(_campur)
    assert cek_satu_proyeksi_zoom(
        [dict(p, proyeksi="robinson1920") for p in _merc])
    assert cek_satu_proyeksi_zoom(_campur[:1])
    assert cek_flicker_spike([10, 10, 10, 13, 10, 10, 10,
                              10])
    assert cek_flicker_spike([10, 10.2, 10.4, 10.6, 10.8,
                              11, 11.2]) == []
    _lebar = [dict(p) for p in panel_tangga]
    _lebar[0] = dict(_lebar[0], span_deg=720)
    assert any("belakangan" in g for g in
               cek_timing_furniture(_lebar, "log-utuh",
                                    3.0))
    assert abs(span_frame(panel_tangga, 0.5)
               - (360 * 24) ** 0.5) < 1e-6
    # Panel kini dari span: e=0,75 span~47 panel span64.
    _pos, _i, _f, _span = posisi_panel(panel_tangga, 0.75)
    assert _i == 2 and 40 < _span < 64, (_i, _span)
    # Transisi kota visual 30s (Skipper 2026-12-28 11:08):
    # hanya Baghdad sejak world, kota/road/negara masuk
    # akhir zoom span 32->25. Deklarasi ramp lama FAIL
    # dua arah (cerita alpha 0,52 span47 terlalu awal,
    # penting fade-in tengah zoom belakangan).
    assert cek_timing_furniture(
        panel_tangga, "log-utuh", 3.0,
        ramp_deklarasi=RAMP_FURNITURE_LAMA)
    assert alpha_ramp("kota-penting", 360, "bersama") == 1.0
    assert alpha_ramp("kota-cerita", 47, "bersama") == 0.0
    assert alpha_ramp("negara", 47, "bersama") == 0.0
    assert alpha_ramp("jalan", span_frame(panel_tangga,
                                          0.75),
                      "bersama") == 0.0
    assert alpha_ramp("jalan", 25, "bersama") == 1.0
    assert alpha_ramp("kota-tambahan", 30, "bersama") == 0.0
    assert alpha_ramp("kota-tambahan", 24, "bersama") == 1.0
    # label ramp span, bukan pop
    assert alpha_ramp("negara", 60) == 0.0
    assert alpha_ramp("negara", 44) == 0.0
    assert 0 < alpha_ramp("negara", 30) < 1
    assert alpha_ramp("negara", 25) == 1.0
    assert alpha_ramp("negara", 13) == 0.0  # fade-out tactical
    assert alpha_ramp("jalan", 50) == 0.0
    assert alpha_ramp("jalan", 24) == 1.0
    # Ramp visual 30s: sungai/laut/negara 32->25,
    # fade-out 17,5->13,5; tactical 18,5->14; bersama = maks.
    for kelas in ("negara", "geografi", "laut", "sungai",
                  "danau", "pegunungan"):
        assert abs(alpha_ramp(kelas, 28.5) - 0.5) < 1e-9, kelas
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
                   "frame_km": 2600, "proyeksi": "mercator",
                   "bbox": [32.36, 26.8, 56.36, 39.8],
                   "anchor_lonlat": [44.36, 33.31],
                   "anchor_xy": [480, 280]},
                  {"base": "panel1.png", "span_deg": 12,
                   "frame_km": 1300, "proyeksi": "mercator",
                   "bbox": [38.36, 27.8, 50.36, 38.8],
                   "anchor_lonlat": [44.36, 33.31],
                   "anchor_xy": [480, 280]}],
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
    cek = (((xx // 4) + (yy // 4)) % 2 * 255).astype("uint8")
    Image.fromarray(np.stack([cek, 255 - cek, cek], -1)) \
        .save(tmp + "/cek0.png")
    Image.fromarray(np.stack([255 - cek, cek, 255 - cek], -1)) \
        .save(tmp + "/cek1.png")
    beat_blend = {
        "panel": [{"base": "cek0.png", "span_deg": 120,
                   "frame_km": 12000, "proyeksi": "mercator",
                   "bbox": [-60, -33.75, 60, 33.75],
                   "anchor_lonlat": [0, 0], "anchor_xy": [240, 135]},
                  {"base": "cek1.png", "span_deg": 40,
                   "frame_km": 9000, "proyeksi": "mercator",
                   "bbox": [-20, -11.25, 20, 11.25],
                   "anchor_lonlat": [0, 0], "anchor_xy": [240, 135]}],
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
    # Tangga landai 120->40: blend awal nyaris identik
    # ujung awal (smooth, bukan cacat); blend akhir wajib
    # beda terukur dari kedua ujung.
    assert d_akhir > 1.0, (d_awal, d_akhir)
    assert bf[3][2]["blend_faktor"] is None   # settle: no blend
    assert bf[70][2]["blend_faktor"] is None
    # --- Cacat Skipper 2026-12-28 frame 4s: panel berikut
    # tampil inset kotak sepanjang frac zoom. Sekarang:
    # di luar jendela blend base = panel kini saja.
    # Jendela batas panel hanya >2 panel, 8 frame sebelum
    # batas internal (zn72, 3 panel: batas zi36, jendela
    # 28..35); 2 panel tidak pernah blend coverage.
    assert faktor_blend_batas_panel(36, 72, 2) == (None, None)
    assert faktor_blend_batas_panel(27, 72, 3) == (None, None)
    assert faktor_blend_batas_panel(28, 72, 3) == (1 / 9, 1)
    assert faktor_blend_batas_panel(35, 72, 3) == (8 / 9, 1)
    assert faktor_blend_batas_panel(36, 72, 3) == (None, None)
    for nama, warna in (("merah", (200, 30, 30)),
                        ("hijau", (30, 180, 30)),
                        ("biru", (30, 30, 200))):
        Image.new("RGB", (480, 270), warna).save(
            tmp + "/solid-%s.png" % nama)
    def hijau_dominan(frame):
        f = frame.astype(int)
        return int((f[..., 1] > f[..., 0]).sum())
    # 2 panel, frame tengah zoom frac~0,5 di luar jendela:
    # tidak ada inset hijau panel berikut di mana pun,
    # termasuk kanan atas tempat kotak span24 dulu muncul.
    # Panel world benar-benar 360 derajat dan satu titik anchor di
    # kedua panel (dulu bbox 120 derajat + dua anchor beda: panel
    # pertama tertempel di tempat salah dan pojok frame hitam).
    beat_inset = {
        "panel": [{"base": "solid-merah.png", "span_deg": 360,
                   "frame_km": 12000, "proyeksi": "mercator", "resep": "palet-v4",
                   "bbox": [-180, -70.9, 180, 70.9],
                   "anchor_lonlat": [27.5, 13.35],
                   "anchor_xy": list(xy_dari_lonlat_panel(
                       27.5, 13.35, {"bbox": [-180, -70.9, 180, 70.9]},
                       (480, 270)))},
                  {"base": "solid-hijau.png", "span_deg": 120,
                   "frame_km": 9000, "proyeksi": "mercator",
                   "bbox": [-60, -33.75, 60, 33.75],
                   "anchor_lonlat": [27.5, 13.35], "anchor_xy": [350, 84]}],
        "areas": [], "labels": [],
        "zoom": {"mulai_detik": 0.0, "durasi_detik": 3.0},
        "durasi_detik": 3.2}
    fi_frames = list(render_sekuens(beat_inset, tmp,
                                    ukuran=(480, 270)))
    tengah = fi_frames[36]          # zi36, e~0,5, frac~0,5
    # Blend kontinu satu sumber: panel berikut masuk
    # sebanding frac full-frame feathered, bukan inset
    # kotak dan bukan pop 8 frame (glip-glip 2026-12-28).
    assert tengah[2]["blend_panel_berikut_faktor"] is not None
    assert tengah[2]["tepi_panel"]["jendela"] == \
        "kontinu-satu-sumber"
    assert tengah[2]["tepi_panel"]["status"] == "PASS"
    # settle akhir: panel terakhir utuh, bukan warp kini
    akhir = fi_frames[-1]
    assert hijau_dominan(akhir[1]) > 480 * 270 * 0.9
    assert all(inf["tepi_panel"]["status"] == "PASS"
               for _t, _f, inf in fi_frames)
    # 3 panel: jendela batas panel feathered lolos QC tepi,
    # di luar jendela tidak ada inset, sesudah batas panel
    # berikut jadi panel kini.
    beat_batas = {
        "panel": [{"base": "solid-merah.png", "span_deg": 360,
                   "frame_km": 12000, "proyeksi": "mercator", "resep": "palet-v4",
                   "bbox": [-60, -33.75, 60, 33.75],
                   "anchor_lonlat": [0, 0], "anchor_xy": [240, 135]},
                  {"base": "solid-hijau.png", "span_deg": 120,
                   "frame_km": 9000, "proyeksi": "mercator",
                   "bbox": [-60, -33.75, 60, 33.75],
                   "anchor_lonlat": [0, 0], "anchor_xy": [240, 135]},
                  {"base": "solid-biru.png", "span_deg": 40,
                   "frame_km": 8500, "proyeksi": "mercator",
                   "bbox": [-60, -33.75, 60, 33.75],
                   "bbox": [-6, -3, 6, 3],
                   "anchor_lonlat": [0, 0], "anchor_xy": [240, 135]}],
        "areas": [], "labels": [],
        "zoom": {"mulai_detik": 0.0, "durasi_detik": 3.0},
        "durasi_detik": 3.2}
    fb = list(render_sekuens(beat_batas, tmp, ukuran=(480, 270)))
    assert fb[20][2]["blend_panel_berikut_faktor"] is not None
    jendela = fb[32]
    tepi = jendela[2]["tepi_panel"]
    assert tepi["jendela"] == "kontinu-satu-sumber", tepi
    assert 0 <= tepi["maks_gradien_coverage"] \
        <= tepi["ambang_gradien_coverage"], tepi
    assert tepi["status"] == "PASS", tepi
    assert hijau_dominan(jendela[1]) > 0   # blend memang jalan
    assert hijau_dominan(fb[40][1]) > 480 * 270 * 0.9
    assert all(inf["tepi_panel"]["status"] == "PASS"
               for _t, _f, inf in fb)
    print("tepi panel jendela batas: gradien %.4f <= ambang "
          "%.2f PASS; tengah zoom tanpa inset"
          % (tepi["maks_gradien_coverage"],
             tepi["ambang_gradien_coverage"]))
    # --- P1-2 konstanta chip/subtitle §1O
    assert CHIP_GEOMETRI == {"x": 96, "y": 84, "h": 60, "r": 6,
                             "font_px": 38, "outline_w": 2,
                             "shadow_offset": (4, 5)}
    assert CHIP_OUTLINE == (138, 106, 59)
    assert SUBTITLE_GEOMETRI["font_px"] == 28  # vonis 2026-12-28 13:27
    assert SUBTITLE_GEOMETRI["h"] == 56 and SUBTITLE_GEOMETRI["y"] == 973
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
    assert (sub[985, 850:1070] > 200).any()       # plakat Sonnet y950 h76
    assert not (sub[940] > 200).any()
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
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
