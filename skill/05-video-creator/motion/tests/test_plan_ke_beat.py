#!/usr/bin/env python3
"""Tes plan_ke_beat (paket 1 Lane B): plan 04 geometri ->
beat JSON renderer sekuens/still, HELD mask TEST/banner UJI/
panel uji/tahan apa adanya, tanpa render."""
import copy
import glob
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(HERE, "..", "creator", "scripts"))
sys.path.insert(0, os.path.join(
    ROOT, "skill", "04-shot-plan", "story-and-shots",
    "review-qc", "scripts"))
import plan_ke_beat as pb  # noqa: E402
import shotplan_check as sc  # noqa: E402
from grammar_temporal_30s import (  # noqa: E402
    cek_georeferensi_beat, cek_kepadatan_label,
    xy_dari_lonlat as xy_grammar)

PLAN = os.path.join(
    ROOT, "skill/04-shot-plan/story-and-shots/result/"
    "shot-manifest/20261228-baghdad-story-and-shots-shot-"
    "manifest-prolog-contoh-inventaris-v3.0.0.json")
FX = os.path.join(HERE, "fixtures_plan_ke_beat")


def muat():
    plan = json.load(open(PLAN, encoding="utf8"))
    vo = json.load(open(os.path.join(FX, "vo-manifest.json"),
                        encoding="utf8"))
    assets = pb.load_assets([os.path.join(FX,
                                          "asset-manifest.json")])
    return plan, vo, assets


def assets_locked(assets):
    out = {}
    for ref, (entry, d) in assets.items():
        e = copy.deepcopy(entry)
        e["status"] = "LOCKED fixture tes"
        out[ref] = (e, d)
    return out


def cek_wash_tanpa_mask():
    """Wash yang dideklarasikan tanpa mask ditolak, bukan dibuang diam-diam."""
    plan, vo, assets = muat()
    beat = next(b for b in plan["beats"] if b["kode"] == "P-02")
    wash = beat["deklarasi_warna"]["wash"]
    asal = list(beat["mask"])
    # negara ber-wash tidak ada di mask[]
    wash.append(dict(wash[0], negara="england"))
    beats, report = pb.konversi(plan, vo, assets, mode="uji")
    assert "P-02" not in [b["kode"] for b in beats]
    assert any("P-02" in d and "england" in d and "tanpa mask" in d
               for d in report["ditolak"]), report["ditolak"]
    # mask[] kosong sama sekali: beat tetap jalan (S9), negaranya disebut
    del wash[-1]
    beat["mask"] = []
    beats, report = pb.konversi(plan, vo, assets, mode="uji")
    assert "P-02" in [b["kode"] for b in beats], report["ditolak"]
    assert any("P-02" in w and asal[0] in w and "tidak digambar" in w
               for w in report["warnings"]), report["warnings"]
    # render_blok meneruskan peringatan itu, hanya yang soal wash
    import render_blok
    report["warnings"].append("P-02: peringatan lain")
    tampil = render_blok.peringatan_wash(report)
    assert len(tampil) == 1 and asal[0] in tampil[0], tampil
    print("PASS wash tanpa mask")


def cek_peran_antar_episode():
    """Kota yang naik peran di satu episode tetap sah di episode lain."""
    cek = pb.cek_peran_kota
    for kelas in ("kota-penting", "kota-tambahan"):
        assert cek([{"kelas": kelas, "teks": "Jerusalem"}]) == []
    assert cek([{"kelas": "kota-cerita", "teks": "Jerusalem"}])
    print("PASS peran antar episode")


def main():
    cek_peran_antar_episode()
    cek_wash_tanpa_mask()
    plan, vo, assets = muat()
    # --- mapping contoh prolog v3 mode uji ---
    beats, report = pb.konversi(plan, vo, assets, mode="uji")
    assert [b["kode"] for b in beats] == [
        "P-R", "P-01", "P-02", "P-03"], beats
    # peta diam satu panel dirender (keputusan 2026-12-29 10:37)
    assert not any("tahan" in h for h in report["held"])
    del beats[1]  # P-01 diuji test_peta_diam_zoom_pelan
    assert any("mask_ref" in h and "HELD" in h
               for h in report["held"]), report["held"]
    # P-R rel prolog terpetakan (lane REL), bukan unmapped;
    # detail urutan/fase/renderer di test_rel_prolog.
    assert beats[0]["urutan_prolog"] == [
        "rel-thumbnail", "rel-timeline",
        "match-zoom-tile-prolog", "world-non-wash"]
    assert not report["unmapped"], report["unmapped"]
    p2 = beats[1]["sekuens"]
    # Tangga panel perantara penajaman tengah zoom
    # (Skipper 2026-12-28): 360->120->64->40->24.
    assert [round(p["span_deg"]) for p in p2["panel"]] == \
        [360, 120, 64, 40, 24]
    assert p2["panel"][-1]["anchor_xy"] == [960.0, 559.38]
    # Panel world DEM Mercator (vonis Gapapa + samakan P-R
    # 2026-12-28): anchor Baghdad Mercator bbox world
    # [-180,-58,180,78.379] = (1196.59,509.69).
    assert p2["panel"][0]["proyeksi"] == "mercator"
    assert p2["panel"][0]["anchor_xy"] == [1196.59, 509.69]
    assert p2["pin"][0]["xy_panel"][0] == [1196.59, 509.69]
    assert p2["areas"][0]["negara"] == "abbasid"
    assert p2["areas"][0]["disebut_vo_detik"] == 2.2
    assert p2["areas"][0]["disebut_vo_estimated"] is False
    assert p2["areas"][0]["status_kunci"] == "TEST"
    assert p2["areas"][0]["mask_panel"][0] is None
    assert p2["chip"][0] == {"detik": 0, "teks": "1258",
                             "tahun_berubah": True}
    assert p2["chip"][1] == {"detik": 4.5, "teks": "10 Feb 1258", "tahun_berubah": False}  # Sonnet 8
    assert p2["zoom"] == {"mulai_detik": 0.6,
                          "durasi_detik": 3.0}
    assert len(p2["labels"]) >= 23 and len(p2["pin"]) == 28
    # pin ter-link file asli terkunci, bukan fixture dummy
    # (vonis Skipper 2026-12-28 17:20 WIB)
    refs_pin = {p["aset_ref"] for b in beats[1:]
                for p in b["sekuens"]["pin"]}
    assert refs_pin and all("dummy" not in r and
        r.startswith("20261226-umum-city-pin-pin-kota-bulat-")
        for r in refs_pin), refs_pin
    assert p2["jalan"]["bbox"] == [38.0, 29.0, 50.0, 37.0]
    # xy_panel dari lonlat+bbox: cocok grammar + georeferensi
    for b in beats[1:]:
        s = b["sekuens"]
        assert cek_georeferensi_beat(s) == [], b["kode"]
        cek_kepadatan_label(s)  # label tergambar >=12 settle
        lab = s["labels"][5]
        gx, gy = xy_grammar(lab["lonlat"][0], lab["lonlat"][1],
                            s["panel"][1]["bbox"])
        assert abs(lab["xy_panel"][1][0]
                   - (gx + lab["offset_xy"][0])) < 0.01
        assert abs(lab["xy_panel"][1][1]
                   - (gy + lab["offset_xy"][1])) < 0.01
    # gap-fill subtitle P-03 (kartu selesai 3, beat 5 detik)
    p3 = beats[2]["sekuens"]
    assert p3["subtitle"][-1] == {"detik": 3.0, "teks": ""}
    assert any("gap-fill" in c for c in report["catatan"])
    # dataset_geometri_ref P-03 ter-resolve jadi labels/pin
    assert len(p3["labels"]) == len(p2["labels"])
    assert any(a["jenis"] == "dataset-geometri"
               for a in beats[2]["asal_aset"])

    # --- final: plan mode_uji + mask TEST tidak lolos ---
    beats_f, report_f = pb.konversi(plan, vo, assets,
                                    mode="final")
    assert beats_f == [] and report_f["held"], report_f
    plan2 = copy.deepcopy(plan)
    plan2["mode_uji"] = False
    beats_f, report_f = pb.konversi(plan2, vo, assets,
                                    mode="final")
    assert beats_f == [], beats_f  # panel/mask dummy HELD
    assert report_f["held"] and report_f["ditolak"]

    # --- final bersih: aset locked, tanpa mask/banner ---
    plan3 = copy.deepcopy(plan)
    plan3["mode_uji"] = False
    b = copy.deepcopy(plan3["beats"][2])  # P-02
    b["mask"] = []
    b.pop("mask_ref")
    plan3["beats"] = [b]
    beats3, report3 = pb.konversi(plan3, vo,
                                  assets_locked(assets),
                                  mode="final")
    assert len(beats3) == 1, report3
    assert not (report3["held"] or report3["ditolak"]
                or report3["unmapped"]), report3
    # S9 Opus 2026-12-29: wash-reveal tanpa mask memang tidak
    # tergambar (lewat areas hanya bila mask dinyatakan), jadi
    # tepat satu not_measured bernama itu yang jujur.
    assert len(report3["not_measured"]) == 1 and \
        "wash-reveal" in report3["not_measured"][0], report3

    # --- kata_ts tidak ada: estimated dinyatakan ---
    beats4, report4 = pb.konversi(plan, None, assets,
                                  mode="uji")
    area = beats4[2]["sekuens"]["areas"][0]
    assert area["disebut_vo_estimated"] is True
    assert any("estimated" in w for w in report4["warnings"])

    # --- carry-forward chip antar-beat dinyatakan ---
    ad = pb.Adapter(plan, {}, assets, "uji")
    ad.tahun_prev = 1258
    chip = ad.chip("X", {"furniture": ["tahun"],
                         "chip_tengah": []})
    assert chip == [{"detik": 0, "teks": "1258",
                     "tahun_berubah": False}]
    assert any("carry-forward" in c
               for c in ad.report["catatan"])

    # --- span bukan dari bbox / label miskin / overlay ---
    for mutasi, kata in (
            # Robinson superseded (Skipper 2026-12-28
            # 19:41): semua panel robinson1920 ditolak
            # adapter, bukan hanya campuran.
            (lambda b: [p.update(proyeksi="robinson1920")
                        for p in b["panel"]],
             "robinson1920"),
            (lambda b: b["panel"][1].update(span_deg=99),
             "span_deg"),
            (lambda b: b.update(labels=b["labels"][:5]),
             "label 5 < 12"),
            (lambda b: b.update(environment_overlay={
                "frame_px": [1920, 1080],
                "bbox_terburuk": [{"jenis": "inset",
                                   "bbox_px": [0, 0, 960,
                                               1080]}]}),
             "> 5%")):
        planx = copy.deepcopy(plan)
        mutasi(planx["beats"][2])
        planx["beats"] = [planx["beats"][2]]
        bx, rx = pb.konversi(planx, vo, assets, mode="uji")
        assert bx == [] and any(kata in d
                                for d in rx["ditolak"]), rx
    assert pb.PROYEKSI_PANEL == ("mercator",)
    try:
        pb.xy_dari_lonlat_panel(
            44.36, 33.31,
            {"proyeksi": "robinson1920",
             "bbox": [-180, -58, 180, 84]})
        raise AssertionError("xy panel Robinson lolos adapter")
    except pb.TolakBeat as e:
        assert "robinson1920" in str(e), e

    # --- banner kain + jejak sekuens tersambung (B1) ---
    pasukan = [{"pihak": "mongol", "unit_id": "mongol-1",
                "negara": "mongol", "wujud": "banner",
                "gerak": True,
                "posisi": {"lonlat": [48.51, 34.80],
                           "tinggi": 180},
                "banner": {
                    "layer1_ref":
                        "fixture/banner-mongol-layer1-dummy",
                    "layer2_ref":
                        "fixture/banner-mongol-layer2-dummy",
                    "coa_centered": True, "margin_px": 29,
                    "coa_id": "shield-mongol-flag-coa",
                    "checklist_coa": True,
                    "sumber_coa": "coa",
                    "bentuk": "swallowtail",
                    "warna_kain": "merah",
                    "tekstur": "polos"},
                "jejak": {
                    "dari": {"jenis": "kota-utama",
                             "nama": "Hamadan",
                             "lonlat": [48.51, 34.80]},
                    "ke": {"jenis": "kota-utama",
                           "nama": "Baghdad",
                           "lonlat": [44.36, 33.31]},
                    "kata_pemicu": "Baghdad",
                    "durasi_detik": 2.5,
                    "warna_rgb": [168, 52, 42]}}]
    planb = copy.deepcopy(plan)
    planb["beats"][2]["pasukan"] = copy.deepcopy(pasukan)
    planb["beats"] = [planb["beats"][2]]
    bb, rb = pb.konversi(planb, vo, assets, mode="uji")
    assert len(bb) == 1, rb
    # B2/R5: layer dummy fixture tidak terukur anti-
    # tabrakannya di adapter dan itu dinyatakan NOT
    # MEASURED (bukan lolos diam-diam); banner sekuens
    # sendiri tetap tersambung renderer (B1).
    assert any("anti-tabrakan kain NOT MEASURED" in n
               for n in rb["not_measured"]), rb
    assert not any("banner" in n and "NOT MEASURED" in n
                   and "anti-tabrakan" not in n
                   for n in rb["not_measured"]), rb
    bsek = bb[0]["sekuens"]["banner"][0]
    assert bsek["layer1"].endswith(
        "banner-mongol-layer1.png"), bsek
    assert bsek["status_kunci"] == "UJI"
    assert len(bsek["xy_panel"]) == len(
        bb[0]["sekuens"]["panel"]) == 5
    assert bsek["jejak"]["dari"]["nama"] == "Hamadan"
    assert bsek["jejak"]["ke"]["nama"] == "Baghdad"
    # kata_ts fixture: "Baghdad," mulai 1,0s, bukan estimated
    assert bsek["jejak"]["mulai_detik"] == 1.0, bsek
    assert bsek["jejak"]["mulai_estimated"] is False
    assert bsek["jejak"]["warna_rgb"] == [168, 52, 42]
    assert any(a["jenis"] == "banner-layer1"
               for a in bb[0]["asal_aset"])
    # negatif jejak/banner: wilayah tak disebut VO, warna
    # hilang, checklist CoA hilang -> beat ditolak jelas
    for mutasi, kata in (
            (lambda q: q[0]["jejak"]["ke"].update(
                jenis="wilayah-naskah", nama="Fars"),
             "wilayah-naskah"),
            (lambda q: q[0]["jejak"].pop("warna_rgb"),
             "warna_rgb"),
            (lambda q: q[0]["banner"].pop("checklist_coa"),
             "checklist_coa"),
            (lambda q: q[0]["jejak"].pop("kata_pemicu"),
             "kata_pemicu")):
        planx = copy.deepcopy(plan)
        px = copy.deepcopy(pasukan)
        mutasi(px)
        planx["beats"][2]["pasukan"] = px
        planx["beats"] = [planx["beats"][2]]
        bx, rx = pb.konversi(planx, vo, assets, mode="uji")
        assert bx == [] and any(
            kata in d for d in rx["ditolak"]), (kata, rx)
    # B2/R5 review ulang Sonnet: PARTIES + anti-tabrakan
    # banner kain di adapter dan gate 04, bukan hanya
    # build_layers. Mamluk berlabel sumber_coa coa FAIL
    # (PARTIES flag EU4); England layer asli bertabrakan
    # FAIL. PNG England wajib termaterialisasi.
    eng = ("skill/03-raw-asset/banner-label/result/"
           "20261227-baghdad-banner-label-banner-england-"
           "swallowtail-")
    for ubah, kata in (
            (lambda q: q[0].update(
                pihak="mamluk", negara="mamluk"), "sumber_coa"),
            (lambda q: (q[0].update(
                pihak="england", negara="england"),
                q[0]["banner"].update(
                    layer1_ref=eng + "layer1-base-alpha-"
                    "uji-v0.1.0.png",
                    layer2_ref=eng + "layer2-coa-alpha-"
                    "uji-v0.1.0.png",
                    coa_id="shield-england-flag-coa")),
             "bertabrakan")):
        planx = copy.deepcopy(plan)
        px = copy.deepcopy(pasukan)
        ubah(px)
        planx["beats"][2]["pasukan"] = px
        planx["beats"] = [planx["beats"][2]]
        bx, rx = pb.konversi(planx, vo, assets, mode="uji")
        assert bx == [] and any(
            kata in d for d in rx["ditolak"]), (kata, rx)
        # gate 04 atas pasukan yang sama juga FAIL
        fails, warns, held = [], [], []
        sc.check_lane_a(
            "P-02",
            {"furniture": ["banner"], "pasukan": px,
             "zoom": {"jenis": "kontinu"}},
            "sheet", fails, warns, held)
        assert any(kata in f for f in fails), (kata, fails)
    still = copy.deepcopy(plan["beats"][2])
    still["zoom"] = {"jenis": "war", "dari": 1, "ke": 1,
                     "gerak": "tahan", "dari_km": 350,
                     "ke_km": 350}
    still["frame_km"] = 350
    still["panel"] = [dict(still["panel"][1], frame_km=350)]
    still["mask"] = []
    still.pop("mask_ref")
    still["pasukan"] = copy.deepcopy(pasukan)
    still["pasukan"][0].pop("jejak")  # jejak kontinu saja
    plans = copy.deepcopy(plan)
    plans["beats"] = [still]
    bs, rs = pb.konversi(plans, vo, assets, mode="uji")
    assert len(bs) == 1, rs
    banner = bs[0]["banner"][0]
    assert banner["layer1"].endswith("banner-mongol-layer1.png")
    assert banner["layer2"].endswith("banner-mongol-layer2.png")
    # layer1 hasil rename ref; ref asal tetap dinyatakan
    # untuk konsistensi banner-CoA lintas beat (16:44)
    assert banner["layer1_ref"].endswith(
        "banner-mongol-layer1-dummy")
    assert banner["status_kunci"] == "UJI"
    assert banner["xy"] == pb.xy_dari_lonlat_panel(
        48.51, 34.80, still["panel"][0])
    # jejak di beat still/war ditolak (banner kontinu saja)
    stillj = copy.deepcopy(still)
    stillj["pasukan"] = copy.deepcopy(pasukan)
    planj = copy.deepcopy(plan)
    planj["beats"] = [stillj]
    bj, rj = pb.konversi(planj, vo, assets, mode="uji")
    assert bj == [] and any("jejak dotted" in d
                            for d in rj["ditolak"]), rj

    # --- checker 04 memvalidasi field baru ---
    assets_sc = {ref: e for ref, (e, _d) in assets.items()}
    vo_units = {u["id_baris"]: u["teks_kanon"]
                for u in vo["unit"]}
    fails, warns, held, _i = sc.check(
        plan, "sheet", None, vo_units, assets_sc)
    assert fails == [], fails
    fails, _w, held, _i = sc.check(
        plan, "render", None, vo_units, assets_sc)
    assert fails == [] and held, (fails, held)  # HELD uji
    mutasi_checker = [
        (lambda b: b["labels"][0].update(kelas="wilayah"),
         "wilayah"),
        (lambda b: b["panel"][1].update(span_deg=99),
         "span_deg"),
        (lambda b: b["mask_ref"][0].pop("tahun"), "tahun"),
        (lambda b: b.update(chip_tengah=[
            {"detik": 99, "teks": "1259",
             "tahun_berubah": True}]), "chip_tengah"),
        (lambda b: b["zoom"].pop("mulai_detik"),
         "mulai_detik"),
        (lambda b: b.update(pasukan=[{"pihak": "mongol",
                                      "gerak": True}]),
         "posisi"),
        (lambda b: b["pin"][0].update(
            lonlat=None, xy=[960, 540]), "pin"),
        # banner-nama country label (vonis 2026-12-28 17:06)
        (lambda b: b["labels"][0].pop("banner_nama"),
         "banner_nama"),
        (lambda b: b["labels"][0]["banner_nama"].update(
            checklist_coa=False), "banner_nama"),
        (lambda b: b["labels"][3].update(
            banner_nama=dict(b["labels"][0]["banner_nama"])),
         "banner_nama"),
        # inventaris bahan sumber jujur (vonis 17:26 "Betulkan")
        (lambda b: b["inventaris_aset"].update(coa={
            "status": "tidak-dipakai",
            "alasan": "tidak ada CoA ditampilkan"}),
         "bahan sumber"),
        (lambda b: b["inventaris_aset"].update(flag={
            "status": "tidak-dipakai",
            "alasan": "tidak ada flag ditampilkan"}),
         "bahan sumber"),
        (lambda b: b["labels"][0]["banner_nama"].pop(
            "sumber_coa"), "sumber_coa"),
    ]
    for mutasi, kata in mutasi_checker:
        planx = copy.deepcopy(plan)
        mutasi(planx["beats"][2])
        fails, _w, _h, _i = sc.check(
            planx, "render", None, vo_units, assets_sc)
        assert any(kata in f for f in fails), (kata, fails)

    # --- chip tanggal di war/micro: tampil, kecuali prolog terkunci ---
    plan2 = json.load(open(PLAN.replace(
        "20261228", "20261229").replace(
        "prolog-contoh-inventaris-v3.0.0", "prolog-versi-2-uji-v1.0.0"),
        encoding="utf8"))
    semua = pb.load_assets(sorted(glob.glob(os.path.join(
        ROOT, "skill", "03-raw-asset", "*", "result", "MANIFEST.json"))))
    for blok, harap in (("PROLOG", None), (4, "10 Feb 1258")):
        bs, _l = pb.konversi(dict(plan2, blok=blok),
                              {u["id_baris"]: u for u in vo["unit"]}, semua,
                              "uji")
        p4 = [x for x in bs if x["kode"] == "P-04"][0]
        assert [c["teks"] for c in p4.get("chip") or []] == \
            ([harap] if harap else []), (blok, p4.get("chip"))

    # --- CLI: exit code, bukti G-SHOT, deterministik ---
    cli = [sys.executable, "-X", "utf8", os.path.join(
        HERE, "..", "creator", "scripts", "plan_ke_beat.py"),
        "--shot-plan", PLAN,
        "--vo-manifest", os.path.join(FX, "vo-manifest.json"),
        "--asset-manifest",
        os.path.join(FX, "asset-manifest.json")]
    with tempfile.TemporaryDirectory() as td:
        out1, out2 = (os.path.join(td, n)
                      for n in ("a.json", "b.json"))
        for out in (out1, out2):
            r = subprocess.run(cli + ["--mode", "uji",
                                      "--out", out],
                               capture_output=True, text=True, encoding="utf-8")
            assert r.returncode == 2, r.stdout + r.stderr
        assert open(out1, "rb").read() == \
            open(out2, "rb").read()  # deterministik
        r = subprocess.run(cli + ["--mode", "final",
                                  "--out", out1],
                           capture_output=True, text=True, encoding="utf-8")
        assert r.returncode == 1  # final tanpa bukti ditolak
        bukti = os.path.join(td, "bukti.json")
        json.dump({"gate": "G-SHOT", "hasil": "PASS",
                   "stage": "render",
                   "manifest_sha256": "0" * 64}, open(bukti, "w", encoding="utf-8"))
        r = subprocess.run(cli + ["--mode", "uji",
                                  "--gshot-bukti", bukti,
                                  "--out", out1],
                           capture_output=True, text=True, encoding="utf-8")
        assert r.returncode == 1, r.stdout + r.stderr
        assert "bukti G-SHOT ditolak" in r.stderr
    print("PASS test_plan_ke_beat")


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
