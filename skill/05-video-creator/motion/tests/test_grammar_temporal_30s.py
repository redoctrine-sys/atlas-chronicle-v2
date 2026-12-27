#!/usr/bin/env python3
"""Tes grammar temporal model 30s (Skipper 20:10 diterapkan)."""
import os
import sys

sys.path.insert(0, os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..",
    "creator", "scripts"))
from grammar_temporal_30s import (  # noqa: E402
    alpha_ramp, chip_pada, cue_sfx, envelope_wash, kamera_zoom,
    subtitle_pada)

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
    # hilang beberapa detik sesudahnya
    assert envelope_wash(AREA, mulai + 1.5 + 0.5 + 3 + 0.6,
                         SETTLE)[0] == 0.0
    # label ramp span, bukan pop
    assert alpha_ramp("negara", 60) == 0.0
    assert 0 < alpha_ramp("negara", 44) < 1
    assert alpha_ramp("negara", 30) == 1.0
    assert alpha_ramp("negara", 13) == 0.0  # fade-out tactical
    assert alpha_ramp("kota-penting", 100) > 0
    assert alpha_ramp("jalan", 50) == 0.0
    assert alpha_ramp("jalan", 24) == 1.0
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
    print("PASS test_grammar_temporal_30s")


if __name__ == "__main__":
    main()
