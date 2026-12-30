#!/usr/bin/env python3
"""Peta diam satu panel dan zoom pelan war/micro (keputusan
Skipper 2026-12-29 10:37 WIB, R-18 dan R-02). Tanpa aset LFS."""
import copy
import json
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SKRIP = os.path.join(HERE, "..", "creator", "scripts")
sys.path.insert(0, SKRIP)
sys.path.insert(0, HERE)
import grammar_temporal_30s as gr  # noqa: E402
import render_frame_peta as rfp  # noqa: E402
import test_plan_ke_beat as dasar  # noqa: E402

pb = dasar.pb


def plan_tahan():
    plan, vo, assets = dasar.muat()
    b = copy.deepcopy(plan["beats"][2])
    b["panel"] = b["panel"][-1:]
    z = b["zoom"]
    b["zoom"] = {"jenis": "kontinu", "gerak": "tahan",
                 "dari": z["ke"], "ke": z["ke"],
                 "dari_km": z["ke_km"], "ke_km": z["ke_km"]}
    for mr in b.get("mask_ref") or []:
        if mr.get("mask_panel_ref"):
            mr["mask_panel_ref"] = mr["mask_panel_ref"][-1:]
    return plan, b, vo, assets


def tes_adapter_menerima_peta_diam(_d):
    plan, b, vo, assets = plan_tahan()
    beats, lapor = pb.konversi(dict(plan, beats=[b]), vo, assets,
                               mode="uji")
    assert len(beats) == 1, lapor
    assert not any("tahan" in h for h in lapor["held"]), lapor
    s = beats[0]["sekuens"]
    assert len(s["panel"]) == 2 and s["panel"][0] == s["panel"][1]
    # kamera tidak bergerak dan tidak ada bunyi zoom
    for t in (0.0, 1.0, b["durasi_detik"]):
        e = gr.kamera_zoom(s["zoom"], t)[0]
        assert abs(gr.span_frame(s["panel"], e)
                   - s["panel"][0]["span_deg"]) < 1e-6
    settle = s["zoom"]["mulai_detik"] + s["zoom"]["durasi_detik"]
    assert not any(c["jenis"] == "zoom-peta"
                   for c in gr.cue_sfx(s, settle))
    # dua panel berbeda bukan peta diam
    asli = plan["beats"][2]
    beda = dict(b, panel=copy.deepcopy(asli["panel"][-2:]))
    beats, lapor = pb.konversi(dict(plan, beats=[beda]), vo, assets,
                               mode="uji")
    assert not beats and "satu panel" in " ".join(lapor["ditolak"])


def tes_gate_menerima_peta_diam(_d):
    plan, b, vo, assets = plan_tahan()
    units = {u["id_baris"]: u["teks_kanon"] for u in vo["unit"]}
    aset = {r: e for r, (e, _d) in assets.items()}
    m = copy.deepcopy(plan)
    m["beats"][2] = b
    for stage in ("sheet", "render"):
        fails, warns, held, _i = dasar.sc.check(m, stage, None, units,
                                                aset)
        teks = [x for x in fails + warns + held if b["kode"] in x
                and "tahan" in x]
        assert teks == [], (stage, teks)
        assert not any("mulai_detik" in x for x in fails), fails


def beat_war(d, ukuran=(2048, 1152)):
    a = np.zeros((ukuran[1], ukuran[0], 3), np.uint8) + 200
    a[::64], a[:, ::64] = 40, 40
    Image.fromarray(a).save(os.path.join(d, "war.png"))
    return {"kode": "B9-01", "episode": 2, "base": "war.png",
            "frame_km": 350, "zoom_jenis": "war", "mode_uji": True,
            "durasi_detik": 1.0, "vo": "x"}


def bingkai(mp4, i):
    r = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", mp4, "-vf",
         "select=eq(n\\,%d)" % i, "-frames:v", "1", "-f", "rawvideo",
         "-pix_fmt", "rgb24", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(1080, 1920, 3)


def tes_war_jadi_segmen_zoom_pelan(d):
    b, out = beat_war(d), os.path.join(d, "w.mp4")
    with open(os.path.join(d, "b.json"), "w", encoding="utf-8") as f:
        json.dump(b, f)
    r = subprocess.run(
        [sys.executable, "-X", "utf8", os.path.join(SKRIP, "render_frame_peta.py"),
         "--beat", os.path.join(d, "b.json"), "--out", out],
        capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, r.stderr[-600:]
    dek = json.load(open(os.path.join(d, "w.deklarasi.json"), encoding="utf-8"))
    assert dek["gerak"]["skala_akhir"] == rfp.ZOOM_PELAN_WAR
    assert dek["durasi_detik"] == 1.0 and dek["mode_uji"] is True
    awal, akhir = bingkai(out, 0), bingkai(out, 23)

    def jarak(a):  # jarak garis vertikal dekat tengah
        x = np.where(a[540 + 7:540 + 20].mean((0, 2)) < 120)[0]
        x = [v for i, v in enumerate(x) if i == 0 or v - x[i - 1] > 5]
        return np.diff(x).mean()
    assert abs(jarak(akhir) / jarak(awal)
               - rfp.ZOOM_PELAN_WAR) < 0.01, (jarak(awal), jarak(akhir))


def tes_war_ditolak_jelas(d):
    for ubah, kata in (({"durasi_detik": None}, "durasi"),
                       ({"skala_akhir": 1.5}, "skala_akhir"),
                       ({}, "16:9")):
        b = dict(beat_war(d, (1000, 1000) if not ubah
                          else (2048, 1152)), **ubah)
        try:
            rfp.render_beat_peta_mp4(b, d, os.path.join(d, "z.mp4"))
        except ValueError as e:
            assert kata in str(e), e
        else:
            raise AssertionError("lolos: %r" % ubah)


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    gagal = 0
    for nama, fn in sorted(globals().copy().items()):
        if nama.startswith("tes_"):
            try:
                with tempfile.TemporaryDirectory() as d:
                    fn(d)
                print("[PASS]", nama)
            except Exception as e:  # noqa: BLE001
                gagal += 1
                print("[FAIL]", nama, type(e).__name__, str(e)[:500])
    print("FAILURES", gagal)
    sys.exit(1 if gagal else 0)
