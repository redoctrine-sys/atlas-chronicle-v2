#!/usr/bin/env python3
"""Segmen sungguhan dari render_sekuens: deklarasi per frame membuat
gate label/sungai preflight --plan terukur; tanpa deklarasi itu =
TIDAK DIUKUR; label wajib yang hilang = FAIL."""
import contextlib
import copy
import io
import json
import pathlib
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image

SKILL = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(SKILL / "08-qc/video-qa/creator/scripts"))
sys.path.insert(0, str(SKILL / "05-video-creator/motion/creator/scripts"))
from grammar_temporal_30s import FPS, render_sekuens  # noqa: E402
from preflight import main_plan  # noqa: E402

KODE_UKUR = ("LABEL_TIDAK_TERPERIKSA", "SUNGAI_TIDAK_TERPERIKSA",
             "LABEL_WAJIB_TIDAK_TERPERIKSA", "BANNER_TIDAK_TERPERIKSA")


def beat_uji(d):
    rng = np.random.default_rng(1)
    for i in (0, 1):
        px = np.array((238, 208, 157)) + rng.integers(-8, 8, (1080, 1920, 1))
        # tinta di rect judul: judul tidak digambar renderer
        px[90:130, 800:1100] = (62, 44, 28)
        Image.fromarray(px.astype(np.uint8)).save(d / ("panel%d.png" % i))
    Image.new("RGBA", (1920, 1080)).save(d / "sungai.png")
    panel = [{"base": "panel%d.png" % i, "sungai": "sungai.png",
              "span_deg": s, "frame_km": s * 93, "proyeksi": "mercator",
              "resep": "palet-v4",
              "bbox": [-s / 2, -s * 9 / 32, s / 2, s * 9 / 32],
              "anchor_lonlat": [0, 0], "anchor_xy": [960, 540]}
             for i, s in enumerate((120, 100))]
    return {"panel": panel, "durasi_detik": 0.25, "fps": FPS,
            "zoom": {"mulai_detik": 0, "durasi_detik": 0.2},
            "labels": [{"teks": "Baghdad", "kelas": "kota-penting",
                        "xy_panel": [[700, 500], [700, 500]]}],
            "world_furniture": {"label_samudra": [["Persia", 20, 0]]}}


def jalan(d):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        rc = main_plan(["--plan", str(d / "plan.json"),
                        "--segmen-dir", str(d)])
    return rc, out.getvalue()


def main():
    with tempfile.TemporaryDirectory() as tmp:
        d = pathlib.Path(tmp)
        info, frames = [], []
        for t, frame, inf in render_sekuens(beat_uji(d), str(d)):
            frames.append(np.asarray(frame).tobytes())
            if not info or inf != info[-1][1]:
                info.append((round(t, 3), inf))
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt",
             "rgb24", "-s", "1920x1080", "-framerate", str(FPS), "-i", "-",
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17",
             str(d / "X.mp4")], input=b"".join(frames), check=True)
        (d / "plan.json").write_text(json.dumps(
            {"blok": "B2", "beats": [{"kode": "X", "peran": "peta",
                                      "label_wajib": ["Baghdad"]}]}),
            encoding="utf-8")

        def tulis(isi):
            (d / "X.deklarasi.json").write_text(json.dumps(
                {"kode": "X", "info_perubahan": isi}), encoding="utf-8")
            return jalan(d)

        md = info[0][1]["metadata_piksel"]
        assert {x["nama"] for x in md["label_rects"]} == {
            "Baghdad", "Persia"}, md
        assert md["sungai"] == [] and md["banner_rects"] == [], md
        rc, out = tulis(info)
        assert rc == 3 and "0 FAIL" in out, out
        assert not any(k in out for k in KODE_UKUR), out

        tanpa = copy.deepcopy(info)
        for _t, inf in tanpa:
            del inf["metadata_piksel"]
        rc, out = tulis(tanpa)
        assert all("TIDAK DIUKUR X@awal " + k in out
                   for k in KODE_UKUR[:2]), out

        buang = copy.deepcopy(info)
        for _t, inf in buang:
            inf["metadata_piksel"]["label_rects"] = [
                x for x in inf["metadata_piksel"]["label_rects"]
                if x["nama"] != "Baghdad"]
        rc, out = tulis(buang)
        assert rc == 2 and "LABEL_WAJIB_HILANG" in out, out
    print("PASS test_preflight_metadata")


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    for _s in (sys.stdout, sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
