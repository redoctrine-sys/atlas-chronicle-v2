#!/usr/bin/env python3
"""Tes review Opus 2026-12-29: K1 --kode, T4 jalan.sebelumnya,
K3/K4 data Rel per episode (gate 04, adapter, renderer)."""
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
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "04-shot-plan",
                                "story-and-shots", "review-qc",
                                "scripts"))
import plan_ke_beat as pb  # noqa: E402
import render_frame_peta as rfp  # noqa: E402
import rel_blok  # noqa: E402
import shotplan_check as sc  # noqa: E402


def tolak(fn, potongan):
    try:
        fn()
    except Exception as e:  # noqa: BLE001
        assert potongan in str(e), (potongan, str(e))
        return
    raise AssertionError("tidak ditolak: " + potongan)


def tes_kode(d):
    """K1: file beats[] tanpa --kode gagal jelas."""
    isi = {"schema": "beat-renderer/1",
           "beats": [{"kode": "A"}, {"kode": "B"}]}
    assert rfp.pilih_beat(isi, "B") == {"kode": "B"}
    tolak(lambda: rfp.pilih_beat(isi), "--kode")
    tolak(lambda: rfp.pilih_beat(isi, "Z"), "cocok 0 beat")
    p = os.path.join(d, "beats.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(isi, f)
    r = subprocess.run(
        [sys.executable, "-X", "utf8", os.path.join(SKRIP, "render_frame_peta.py"),
         "--beat", p, "--out", os.path.join(d, "x.png")],
        capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 1 and "--kode" in r.stderr \
        and "Traceback" not in r.stderr, r.stderr


def tes_jalan_lama(d):
    """T4: jalan.sebelumnya benar-benar tergambar (kode lama, yang
    mereset jalan_lama sesudah memuat, gagal di sini)."""
    from grammar_temporal_30s import render_sekuens
    for n in ("p0.png", "p1.png"):
        Image.new("RGB", (960, 540), (220, 205, 175)).save(
            os.path.join(d, n))
    for n, warna in (("lama.png", (255, 0, 255, 255)),
                     ("baru.png", (0, 255, 0, 255))):
        Image.new("RGBA", (960, 540), warna).save(os.path.join(d, n))
    panel = [{"base": "p%d.png" % i, "span_deg": s, "frame_km": k,
              "proyeksi": "mercator", "resep": "palet-v4",
              "bbox": [-s / 2, -s * 9 / 32, s / 2, s * 9 / 32],
              "anchor_lonlat": [0, 0], "anchor_xy": [480, 270]}
             for i, (s, k) in enumerate(((40, 9000), (24, 8500)))]
    bbox = [-30, -18, 30, 18]
    beat = {"panel": panel, "areas": [], "labels": [], "pin": [],
            "jalan": {"aset": "baru.png", "bbox": bbox,
                      "set": "tactical",
                      "sebelumnya": {"aset": "lama.png", "bbox": bbox}},
            "zoom": {"mulai_detik": 0.0, "durasi_detik": 3.0},
            "durasi_detik": 3.2, "mode_uji": True}

    def frame(b):
        (_t, f, _i), = render_sekuens(b, d, ukuran=(960, 540),
                                      hanya_frame={40})
        return f.astype(int)

    tanpa = copy.deepcopy(beat)
    del tanpa["jalan"]["sebelumnya"]
    a, b = frame(beat), frame(tanpa)
    magenta = (a[..., 0] - a[..., 1] > 100) & (a[..., 2] - a[..., 1] > 100)
    assert magenta.mean() > 0.5, magenta.mean()
    assert np.abs(a - b).mean() > 20, np.abs(a - b).mean()


TIRUAN = "contoh-uji-tiruan"


def data_tiruan(d):
    """K3: data episode TIRUAN (UJI, bukan 1204 nyata) lolos
    struktur dan dipilih lewat header."""
    ed = rel_blok.episode_data
    asli = json.loads((ed.DATA_DIR / ed.BAWAAN_CLI).read_text(
        encoding="utf-8"))
    asli.update(episode_id=TIRUAN, episode=99, tahun=[1198, 1204],
                collage="contoh-uji-rel-timeline-collage.png",
                still_card_mengandung="contoh-uji-rel-timeline-still-card")
    path = os.path.join(d, "episode-99-contoh-uji.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(asli, f)
    ed.muat(path)
    daftar = ed.semua() + [ed.muat(path)]
    ed.semua = lambda: daftar
    head = {"blok": "B2", "episode": 99, "tahun_episode": [1198, 1204]}
    data, galat = ed.cari(head)
    assert galat == [] and data["episode_id"] == TIRUAN, galat
    assert rel_blok.geometri(2, data)["tile"]


def tes_lintas_episode(d):
    """K4: episode lain menyalin rect/collage Baghdad FAIL di gate
    04, adapter, renderer; header Baghdad tetap PASS."""
    baghdad = {"blok": "B2", "episode": 2}
    ep = rel_blok.episode_data.cari(baghdad)[0]
    tile = os.path.join(d, "x-baghdad-rel-timeline-still-card-blok02.png")
    b = {"kode": "B2-R", "peran": "rel", "baris": ["B2-01"],
         "urutan_blok": list(rel_blok.URUTAN_BLOK), "durasi_detik": 2.0,
         "rel_blok": {
             "timeline_ref": os.path.join(d, ep["collage"]),
             "tile_ref": tile, "world_ref": "w.png",
             "tile_rect_collage": rel_blok.geometri(2, ep)["tile"],
             "world_proyeksi": "mercator", "world_resep": "palet-v4",
             "fase": [{"nama": n, "durasi_detik": t} for n, t in
                      zip(rel_blok.URUTAN_BLOK, (0.5, 0.6, 0.3, 0.3, 0.3))]}}

    def gate04(head):
        fails = sc.check(dict(head, baris_wajib=["B2-01"], beats=[b]),
                         "sheet")[0]
        return [f for f in fails if "data Rel" in f or "collage" in f
                or "tile blok" in f or "header tahun_episode" in f]

    def renderer(head):
        rel = dict(b["rel_blok"], timeline=b["rel_blok"]["timeline_ref"],
                   tile=tile, world="w.png")
        rfp._RelBlok(dict(b, **head, rel_blok=rel), d)

    assert rel_blok.validasi_rel_blok(b, baghdad) == []
    assert gate04(baghdad) == [], gate04(baghdad)
    for head in ({"blok": "B2", "episode": 3},
                 {"blok": "B2", "episode": 99},
                 {"blok": "B2", "episode_id": TIRUAN},
                 {"blok": "B2", "episode": 2,
                  "tahun_episode": [1198, 1204]}):
        assert gate04(head), head
        tolak(lambda: pb.Adapter(head, {}, {}, mode="uji").beat(b),
              "B2-R")
        tolak(lambda: renderer(head), "pembuka blok FAIL")


def tes_font_repo():
    """S7: tata gate hanya memakai font di dalam repo."""
    import rel_timeline_per_arc as arc
    akar = os.path.realpath(os.path.join(HERE, "..", "..", "..")) + os.sep
    for kind, daftar in arc.FONTS.items():
        for f in daftar[1:]:
            assert os.path.realpath(f).startswith(akar), (kind, f)
        assert os.path.realpath(arc.font(kind, 12).path).startswith(akar)


def main():
    tes_font_repo()
    with tempfile.TemporaryDirectory() as d:
        tes_kode(d)
        tes_jalan_lama(d)
        data_tiruan(d)
        tes_lintas_episode(d)
    print("PASS test_review_opus_20261229")


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
