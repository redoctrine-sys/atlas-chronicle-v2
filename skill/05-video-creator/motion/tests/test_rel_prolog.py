#!/usr/bin/env python3
"""Tes lane REL: urutan prolog terkunci Rel Thumbnail ->
Rel Timeline (tile world map) -> match-zoom tile -> world
non-wash di adapter plan_ke_beat, renderer render_frame_peta
(segmen mp4 bersih subtitle/label UJI), dan gate 04
shotplan_check. Collage timeline status test = HELD mode
uji, final ditolak."""
import copy
import json
import os
import subprocess
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(HERE, "..", "creator", "scripts"))
sys.path.insert(0, os.path.join(
    ROOT, "skill", "04-shot-plan", "story-and-shots",
    "review-qc", "scripts"))
import plan_ke_beat as pb  # noqa: E402
import render_frame_peta as rp  # noqa: E402
import shotplan_check as sc  # noqa: E402

PLAN = os.path.join(
    ROOT, "skill/04-shot-plan/story-and-shots/result/"
    "shot-manifest/20261228-baghdad-story-and-shots-shot-"
    "manifest-prolog-contoh-inventaris-v3.0.0.json")
FX = os.path.join(HERE, "fixtures_plan_ke_beat")
URUTAN = ["rel-thumbnail", "rel-timeline",
          "match-zoom-tile-prolog", "world-non-wash"]
THUMB = ("gabungan/20261226-baghdad-rel-thumbnail-"
         "gabungan-cover-terkunci.png")
TL = ("collage/20261228-baghdad-rel-timeline-collage-"
      "gabungan-v1.6.0.png")
WORLD = ("base-map/20261228-baghdad-environment-base-map-"
         "world-mercator-uji.png")


def muat():
    plan = json.load(open(PLAN, encoding="utf8"))
    vo = json.load(open(os.path.join(FX, "vo-manifest.json"),
                        encoding="utf8"))
    assets = pb.load_assets([os.path.join(FX,
                                          "asset-manifest.json")])
    return plan, vo, assets


def main():
    # Satu urutan, tiga salinan persis (adapter/gate/renderer).
    assert list(pb.URUTAN_PROLOG) == URUTAN
    assert list(sc.URUTAN_PROLOG) == URUTAN
    assert list(rp.URUTAN_PROLOG) == URUTAN

    plan, vo, assets = muat()
    pr = plan["beats"][0]
    assert pr["kode"] == "P-R" and pr["peran"] == "rel"
    assert pr["urutan_prolog"] == URUTAN
    assert pr["durasi_detik"] == 7.0
    assert pr["aset_ref"] == [THUMB, TL, WORLD]
    assert pr["rel_prolog"]["tile_prolog"] == "world-map"
    assert pr["rel_prolog"]["tile_rect_collage"] == \
        [284, 665, 408, 820]
    assert pr["rel_prolog"]["map_rect_collage"] == \
        [284, 707, 408, 777]
    assert [f["durasi_detik"]
            for f in pr["rel_prolog"]["fase"]] == \
        [1.5, 1.5, 3.2, 0.8]

    # --- adapter mode uji: P-R terpetakan, bukan unmapped ---
    beats, report = pb.konversi(plan, vo, assets, mode="uji")
    assert beats[0]["kode"] == "P-R", report
    assert not any("P-R" in u for u in report["unmapped"])
    assert any("timeline_ref" in h and "HELD" in h
               for h in report["held"]), report["held"]
    rel = beats[0]["rel_prolog"]
    assert beats[0]["urutan_prolog"] == URUTAN
    assert rel["thumbnail"].endswith(
        "rel-thumbnail-gabungan.png")
    assert rel["timeline"].endswith(
        "rel-timeline-collage-gabungan.png")
    assert rel["world"].endswith(
        "environment-base-map-world-mercator-uji.png")
    assert rel["world_proyeksi"] == "mercator"
    assert rel["tile_world_ref"] == WORLD
    assert rel["tile_prolog"] == "world-map"
    assert rel["durasi_detik"] == 7.0
    assert rel["subtitle"] and rel["subtitle"][0]["teks"]
    assert beats[0]["subtitle_terbakar"] is False
    assert [a["jenis"] for a in beats[0]["asal_aset"]] == [
        "rel-prolog-thumbnail", "rel-prolog-timeline",
        "rel-prolog-world"]

    # --- adapter final: timeline test HELD, ditolak ---
    plan_f = copy.deepcopy(plan)
    plan_f["mode_uji"] = False
    plan_f["beats"] = [plan_f["beats"][0]]
    beats_f, report_f = pb.konversi(plan_f, vo, assets,
                                    mode="final")
    assert beats_f == [] and report_f["held"], report_f
    assert any("HELD" in d for d in report_f["ditolak"])

    # --- adapter: rel tanpa urutan persis = FAIL ditolak ---
    mutasi = [
        (lambda b: b.pop("urutan_prolog"), "urutan_prolog"),
        (lambda b: b.update(urutan_prolog=list(
            reversed(URUTAN))), "urutan_prolog"),
        (lambda b: b.pop("rel_prolog"), "rel_prolog"),
        (lambda b: b["rel_prolog"].update(
            tile_prolog="still"), "world-map"),
        (lambda b: b["rel_prolog"]["fase"][2].update(
            durasi_detik=3.0), "jumlah durasi fase"),
        (lambda b: b.update(aset_ref=[THUMB, WORLD]),
         "aset_ref"),
        # seam lama P-R Robinson (Skipper 2026-12-28 10:37)
        (lambda b: b["rel_prolog"].update(
            world_proyeksi="robinson1920"), "mercator"),
        (lambda b: b["rel_prolog"].update(
            tile_world_ref="base-map/lain.png"),
         "tile_world_ref"),
    ]
    for ubah, kata in mutasi:
        planx = copy.deepcopy(plan)
        ubah(planx["beats"][0])
        planx["beats"] = [planx["beats"][0]]
        bx, rx = pb.konversi(planx, vo, assets, mode="uji")
        assert bx == [] and any(kata in d
                                for d in rx["ditolak"]), rx
        assert not rx["unmapped"], rx

    # --- resolusi manifest nyata 03: path file sungguhan ---
    nyata = pb.load_assets([
        os.path.join(ROOT, "skill/03-raw-asset/rel-thumbnail/"
                           "result/MANIFEST.json"),
        os.path.join(ROOT, "skill/03-raw-asset/rel-timeline/"
                           "result/MANIFEST.json"),
        os.path.join(ROOT, "skill/03-raw-asset/environment/"
                           "result/MANIFEST.json")])
    plan_n = copy.deepcopy(plan)
    plan_n["beats"] = [plan_n["beats"][0]]
    beats_n, report_n = pb.konversi(plan_n, vo, nyata,
                                    mode="uji")
    assert len(beats_n) == 1, report_n
    rel_n = beats_n[0]["rel_prolog"]
    for kunci in ("thumbnail", "timeline", "world"):
        assert os.path.isfile(rel_n[kunci]), rel_n[kunci]
    status = {a["jenis"]: a["status"]
              for a in beats_n[0]["asal_aset"]}
    assert status == {"rel-prolog-thumbnail": "locked",
                      "rel-prolog-timeline": "test",
                      "rel-prolog-world": "test"}, status  # UJI belum vonis

    # --- gate 04: contoh lolos sheet, mutasi FAIL ---
    assets_sc = {ref: e for ref, (e, _d) in assets.items()}
    vo_units = {u["id_baris"]: u["teks_kanon"]
                for u in vo["unit"]}
    fails, _w, _h, _i = sc.check(plan, "sheet", None,
                                 vo_units, assets_sc)
    assert fails == [], fails
    mutasi_gate = [
        (lambda b: b.pop("urutan_prolog"), "urutan_prolog"),
        (lambda b: b.update(urutan_prolog=[
            "rel-timeline", "rel-thumbnail",
            "match-zoom-tile-prolog", "world-non-wash"]),
         "urutan_prolog"),
        (lambda b: b.pop("rel_prolog"), "rel_prolog"),
        (lambda b: b["rel_prolog"].update(
            tile_prolog="still"), "world-map"),
        (lambda b: b["rel_prolog"]["fase"].reverse(),
         "fase"),
        (lambda b: b["rel_prolog"]["fase"][0].update(
            durasi_detik=2.0), "jumlah durasi fase"),
        (lambda b: b["inventaris_aset"]["rel-timeline"]
         .update(ref="collage/lain.png"), "rel-timeline"),
        (lambda b: b.update(aset_ref=[THUMB, TL]), "aset_ref"),
        (lambda b: b["rel_prolog"].update(
            world_proyeksi="robinson1920"), "mercator"),
        (lambda b: b["rel_prolog"].update(
            tile_world_ref="base-map/lain.png"),
         "tile_world_ref"),
    ]
    for ubah, kata in mutasi_gate:
        planx = copy.deepcopy(plan)
        ubah(planx["beats"][0])
        fails, _w, _h, _i = sc.check(
            planx, "sheet", None, vo_units, assets_sc)
        assert any(kata in f for f in fails), (kata, fails)

    # Batas jujur gate: rel antarblok fixture-good (blok B1,
    # tanpa deklarasi prolog) tidak dipaksa urutan prolog.
    good = json.load(open(os.path.join(
        ROOT, "skill/04-shot-plan/story-and-shots/review-qc/"
              "tests/fixture-good.json"), encoding="utf8"))
    fails_g, _w, _h, _i = sc.check(good, "sheet")
    assert not any("urutan_prolog" in f for f in fails_g), \
        fails_g

    # --- renderer: frame tiap fase berbeda, world akhir ---
    beat = beats_n[0]
    mesin = rp._RelProlog(beat, ".")
    frame = {nama: np.asarray(mesin.frame_pada(t),
                              dtype=np.int16)
             for nama, t in (("thumbnail", 0.5),
                             ("timeline", 2.0),
                             ("zoom-tengah", 4.6),
                             ("world", 6.5))}
    for nama, fr in frame.items():
        assert fr.shape == (1080, 1920, 3), (nama, fr.shape)
    nama_list = list(frame)
    for i, a in enumerate(nama_list):
        for bname in nama_list[i + 1:]:
            beda = np.abs(frame[a] - frame[bname]).mean()
            assert beda > 1.0, (a, bname, beda)
    # Hold timeline = frame_zoom(0); akhir zoom = world.
    assert np.array_equal(
        np.asarray(mesin.frame_zoom(0.0)),
        np.asarray(mesin.timeline))
    assert np.array_equal(
        np.asarray(mesin.frame_zoom(1.0)),
        np.asarray(mesin.world))

    # Renderer menolak urutan salah + subtitle terbakar.
    for ubah in (lambda b: b.update(
                     urutan_prolog=list(reversed(URUTAN))),
                 lambda b: b["rel_prolog"].update(
                     tile_prolog="still"),
                 lambda b: b.update(subtitle_terbakar=True),
                 lambda b: b["rel_prolog"].update(
                     world_proyeksi="robinson1920")):
        beatx = copy.deepcopy(beat)
        ubah(beatx)
        try:
            rp._rel_validasi(beatx)
        except ValueError:
            pass
        else:
            raise AssertionError("renderer menerima beat rel "
                                 "salah")

    # --- renderer mp4 pendek: deklarasi + ffprobe ---
    beat_pendek = copy.deepcopy(beat)
    for f in beat_pendek["rel_prolog"]["fase"]:
        f["durasi_detik"] = 0.25
    beat_pendek["rel_prolog"]["durasi_detik"] = 1.0
    with tempfile.TemporaryDirectory() as td:
        out = os.path.join(td, "rel-prolog.mp4")
        dek = rp.render_rel_prolog_mp4(beat_pendek, ".", out,
                                       mode_uji=True)
        assert dek["urutan_prolog"] == URUTAN
        assert [f["nama"] for f in dek["fase"]] == URUTAN
        assert dek["subtitle_terbakar"] is False
        assert dek["label_uji_terbakar"] is False
        assert dek["fps"] == 24
        assert dek["cue_sfx"] == [{
            "detik": 0.55, "jenis": "zoom-peta",
            "momen": "match-zoom-tile-prolog-mulai"}]
        assert dek["aset_ref"]["timeline"] == TL
        probe = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries",
             "stream=width,height,r_frame_rate,nb_frames",
             "-of", "json", out],
            capture_output=True, text=True, encoding="utf-8")
        assert probe.returncode == 0, probe.stderr
        stream = json.loads(probe.stdout)["streams"][0]
        assert (stream["width"], stream["height"]) == \
            (1920, 1080), stream
        assert stream["r_frame_rate"] == "24/1", stream
        assert int(stream["nb_frames"]) == 24, stream

    print("PASS test_rel_prolog")


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
