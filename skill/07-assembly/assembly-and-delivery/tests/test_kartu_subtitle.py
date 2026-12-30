#!/usr/bin/env python3
"""Kartu subtitle dua baris = satu kartu utuh (cacat bukti prolog
2026-12-28): jalur lama BorderStyle 3 wajib FAIL builder + QC."""
import json
import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
SKILL = HERE.parents[2]
BUILD = HERE.parent / "creator/scripts/build_subtitles.py"
sys.path.insert(0, str(HERE.parent / "review-qc/scripts"))
sys.path.insert(0, str(HERE.parent / "creator/scripts"))
from assembly_qc import check_ass  # noqa: E402

TEKS = "The world, in the years around Baghdad's fall."
GAYA = {"font": "Alegreya", "font_size": 41, "text_color": "#3E2C1C",
        "plaque_color": "#F8EBCB", "outline_px": 6, "shadow_px": 5,
        "margin_lr_px": 40, "border_px": 2, "border_color": "#8A6A3B",
        "shadow_color": "#3E2C1C", "margin_v_px": 59, "alignment": 2}
KARTU = {"font_file": "Alegreya.ttf", "font_px": 28, "height_px": 56,
         "line_gap_px": 6, "radius_px": 12, "pad_total_px": 60,
         "bottom_px": 51, "outline_px": 2, "shadow_offset_px": [4, 5]}


def bangun(d, gaya):
    man = {"format_file": "format.json",
           "font_dir": str(SKILL / "03-raw-asset/typography/result/font/alegreya"),
           "output": {"width": 1920, "height": 1080, "fps": 24},
           "acts": [{"blocks": [{"lines": [{
               "id": "P00", "text": TEKS, "onset_s": 0.0,
               "duration_s": 6.9}]}]}]}
    (d / "format.json").write_text(json.dumps({"subtitles": gaya}), encoding="utf-8", newline="\n")
    (d / "man.json").write_text(json.dumps(man), encoding="utf-8", newline="\n")
    r = subprocess.run([sys.executable, "-X", "utf8", str(BUILD), "--manifest",
                        str(d / "man.json"), "--ass", str(d / "s.ass"),
                        "--srt", str(d / "s.srt")],
                       capture_output=True, text=True, encoding="utf-8")
    return r, man


def main():
    with tempfile.TemporaryDirectory() as t:
        d = pathlib.Path(t)
        r, man = bangun(d, GAYA)  # kasus lama
        assert r.returncode == 1 and "berundak" in r.stdout, r.stdout
        gagal = check_ass(d / "s.ass", man)
        assert gagal and "berundak" in gagal[0], gagal
        r, man = bangun(d, dict(GAYA, card=KARTU))
        assert r.returncode == 0, r.stdout + r.stderr
        ass = (d / "s.ass").read_text(encoding="utf-8")
        gambar = [x for x in ass.splitlines() if "\\p1}" in x]
        assert len(gambar) == 2, gambar  # bayangan + satu plakat
        assert " b " in gambar[1], "sudut wajib bulat"
        assert ",0,3," not in ass, "BorderStyle 3 tidak boleh tersisa"
        assert check_ass(d / "s.ass", man) == []
        # vonis 13:27: ukuran lama (ASS 35) ditolak di jalur ep2+
        ep2 = dict(man, jalur_renderer="render_frame_peta.py")
        assert check_ass(d / "s.ass", ep2) == []
        (d / "s.ass").write_text(ass.replace(
            "Style: Plaque,Alegreya,41,", "Style: Plaque,Alegreya,35,"), encoding="utf-8", newline="\n")
        gagal = check_ass(d / "s.ass", ep2)
        assert gagal and "Fontsize" in gagal[0], gagal
    print("PASS test_kartu_subtitle")


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
