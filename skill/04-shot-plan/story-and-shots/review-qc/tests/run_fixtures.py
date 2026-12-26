#!/usr/bin/env python3
"""Fixture gate: good manifest is HELD only by pending Rel item 5;
bad and Opus-review manifests FAIL on each named gap.

Probes 04-E cover [TEST 2026-12-25] G-SHOT 15-18: every new item
WARNs (or prints INFO pacing) without holding the gate.
Probes 04-F cover the 2026-12-26 Opus A1-A6 contract (G-SHOT
17-cut/22/23/24): efek mulai/target/redup/keadaan_akhir + derived
mode, longest empty gap, fungsi_kalimat table, cut lag WARN [TEST];
jangkar_lokasi (§1B), banner/furniture (§1A), still lag >1s
(ST-37) FAIL [LOCKED]; gerak=tahan without kata_pemicu passes.
Cross-stage probes (P0 04-A/04-B/04-C) use the real shapes:
stage-02 vo-manifest unit[].id_baris + teks_kanon
(fixture-vo-manifest.json, as vo_manifest.py writes it) and stage-03
asset manifest plain list (fixture-asset-manifest.json). Each probe
breaks exactly one thing: it must FAIL, or for [TEST] items WARN
without holding the gate."""
import copy, hashlib, json, pathlib, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
CHECK = HERE.parent / "scripts" / "shotplan_check.py"
def run(name, *extra):
    r = subprocess.run([sys.executable, "-I", str(CHECK), "--manifest", str(HERE / name), *extra],
                       capture_output=True, text=True)
    return r.returncode, r.stdout
def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))

def main():
    rc, out = run("fixture-good.json", "--stage", "sheet")
    assert rc == 0 and "PASS" in out, out
    rc, out = run("fixture-good.json")
    assert rc == 2 and "NOT MEASURED" in out and "FAIL" not in out, out
    rc, out = run("fixture-bad.json")
    assert rc == 1, out
    for n in ("orphan", "superseded", "kata_pemicu", "fallback", "idle+no contact", "teks_layar",
              "jangkar_lokasi", "banner on war"):
        assert n in out, (n, out)
    rc, out = run("fixture-opus.json")
    assert rc == 1, out
    for n in ("rel_checklist.background", "baris_wajib", "celah_aset", "teks_layar must be list",
              "fallback must be integer 0", "durasi_detik", "zoom.kata_pemicu", "first beat must be",
              "jangkar_lokasi"):
        assert n in out, (n, out)

    # --- cross-stage probes: full inputs, render stage, real shapes ---
    good, vo, assets = load("fixture-good.json"), load("fixture-vo-manifest.json"), load("fixture-asset-manifest.json")
    script = b"locked script fixture\n"
    good["naskah_sha256"] = hashlib.sha256(script).hexdigest()
    probes = 0
    with tempfile.TemporaryDirectory() as td:
        td = pathlib.Path(td)
        (td / "script.md").write_bytes(script)
        def probe(manifest=None, vo_m=None, asset_m=None, stage="render"):
            (td / "m.json").write_text(json.dumps(manifest or good), encoding="utf-8")
            (td / "vo.json").write_text(json.dumps(vo_m or vo), encoding="utf-8")
            (td / "aset.json").write_text(json.dumps(asset_m or assets), encoding="utf-8")
            r = subprocess.run([sys.executable, "-I", str(CHECK), "--manifest", str(td / "m.json"),
                                "--stage", stage, "--script", str(td / "script.md"),
                                "--vo-manifest", str(td / "vo.json"),
                                "--asset-manifest", str(td / "aset.json")],
                               capture_output=True, text=True)
            return r.returncode, r.stdout + r.stderr
        def expect(name, cond, out):
            nonlocal probes; probes += 1
            assert cond, (name, out)
            print(f"[PASS] {name}")

        # 04-A: real stage-02 shape passes at render with full inputs
        rc, out = probe(); expect("04-A real vo unit[] + asset plain list render PASS", rc == 0 and "PASS" in out, out)
        v = copy.deepcopy(vo); v["unit"][1]["teks_kanon"] = "In Damascus, the caliph waited."
        rc, out = probe(vo_m=v); expect("04-A one teks_kanon changed FAILs", rc == 1 and "teks_kanon" in out, out)
        v = copy.deepcopy(vo); v["unit"][1]["id_baris"] = "B1-99"
        rc, out = probe(vo_m=v); expect("04-A one id_baris renamed FAILs", rc == 1 and "not in vo-manifest" in out, out)

        # 04-B: status from asset manifest list, beat declaration ignored
        for status, stage, want_rc, needle in (
                ("withdrawn", "render", 1, "withdrawn"), ("withdrawn", "sheet", 1, "withdrawn"),
                ("candidate", "render", 1, "render requires locked"),
                ("TEST", "render", 1, "render requires locked"),
                ("candidate", "sheet", 0, "not locked yet")):
            a = copy.deepcopy(assets)
            for it in a:
                if it["id"] == "still/library": it["status"] = status
            # beat still declares still.status=locked; manifest must win
            rc, out = probe(asset_m=a, stage=stage)
            expect(f"04-B still {status} at {stage} -> exit {want_rc}",
                   rc == want_rc and needle in out, out)
        a = [i for i in copy.deepcopy(assets) if i["id"] != "still/library"]
        rc, out = probe(asset_m=a); expect("04-B aset_ref absent from asset list FAILs",
                                           rc == 1 and "not in asset manifest" in out, out)

        # 04-C: [TEST] warns, never holds the gate
        m = copy.deepcopy(good)
        m["beats"][3]["gambar"] = [{"sha256": "e" * 64}, {"sha256": "f" * 64}]
        rc, out = probe(manifest=m); expect("04-C multi-image without potong_kata WARNs, PASS",
                                            rc == 0 and "WARN" in out and "potong_kata" in out, out)
        m = copy.deepcopy(good)
        m["beats"][3]["popup"] = {"aset_ref": "still/library", "kata_pemicu": "library"}
        rc, out = probe(manifest=m); expect("04-C popup on still beat WARNs, PASS",
                                            rc == 0 and "WARN" in out and "popup only on map" in out, out)
        m = copy.deepcopy(good)
        m["beats"][3]["fullscreen"] = True; m["beats"][3]["still"]["asal_popup"] = True
        rc, out = probe(manifest=m); expect("04-C fullscreen without vonis_fullscreen WARNs, PASS",
                                            rc == 0 and "WARN" in out and "vonis_fullscreen" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["efek"][0]["kata_pemicu"] = "Damascus"
        rc, out = probe(manifest=m); expect("04-C effect kata_pemicu not in vo WARNs, PASS",
                                            rc == 0 and "WARN" in out and "kata_pemicu" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["teks_layar"] = ["B1-01 status: UNVERIFIED"]
        rc, out = probe(manifest=m); expect("04-C production code in teks_layar WARNs, PASS",
                                            rc == 0 and "WARN" in out and "teks_layar" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["kanvas"]["frame_km"] = 900
        rc, out = probe(manifest=m); expect("04-C frame_km != kanvas.frame_km WARNs, PASS",
                                            rc == 0 and "WARN" in out and "frame_km" in out, out)
        # but a withdrawn popup asset is a locked-rule FAIL, not [TEST]
        m = copy.deepcopy(good)
        m["beats"][1]["popup"] = {"aset_ref": "still/library", "kata_pemicu": "Baghdad"}
        a = copy.deepcopy(assets)
        for it in a:
            if it["id"] == "still/library": it["status"] = "withdrawn"
        rc, out = probe(manifest=m, asset_m=a)
        expect("04-B/C withdrawn popup asset still FAILs", rc == 1 and "withdrawn" in out, out)


        # 04-D: UNSELECTED (real inventory wording) HELD at sheet, FAIL render
        a = copy.deepcopy(assets)
        for it in a:
            if it["id"] == "still/library":
                it["status"] = "locked form; UNSELECTED \u2014 awaiting Skipper selection"
        rc, out = probe(asset_m=a, stage="sheet")
        expect("04-D UNSELECTED sheet HELD pending Skipper",
               rc == 2 and "UNSELECTED" in out and "pending Skipper" in out, out)
        rc, out = probe(asset_m=a, stage="render")
        expect("04-D UNSELECTED render FAILs", rc == 1 and "UNSELECTED" in out, out)
        # legacy wrapper rejected by name, never crash
        rc, out = probe(asset_m={"items": assets})
        expect("04-D legacy items[] wrapper FAILs, no crash",
               rc == 1 and "plain list" in out and "Traceback" not in out, out)
        # real repo manifest: locked environment entry resolves by name
        real = (HERE.parents[2] / "03-raw-asset" / "environment"
                / "assets" / "MANIFEST.json")
        if real.is_file():
            m = copy.deepcopy(good)
            m["beats"][1]["aset_ref"] = "world-map/20261225-baghdad-environment-world-map-base-3840.png"
            (td / "m.json").write_text(json.dumps(m), encoding="utf-8")
            (td / "vo.json").write_text(json.dumps(vo), encoding="utf-8")
            r = subprocess.run([sys.executable, "-I", str(CHECK),
                                "--manifest", str(td / "m.json"),
                                "--stage", "sheet",
                                "--script", str(td / "script.md"),
                                "--vo-manifest", str(td / "vo.json"),
                                "--asset-manifest", str(real),
                                "--asset-manifest",
                                str(HERE / "fixture-asset-manifest.json")],
                               capture_output=True, text=True)
            expect("04-D real environment MANIFEST.json locked ref resolves",
                   r.returncode == 0 and "PASS" in r.stdout,
                   r.stdout + r.stderr)
        # 04-E: [TEST] G-SHOT 15-18 WARN/INFO, never hold the gate
        m = copy.deepcopy(good)
        for b in m["beats"][1:]:
            b["transisi_masuk"] = {"jenis": "cut", "hubungan": "lanjut", "alasan": "orientasi"}
        rc, out = probe(manifest=m)
        expect("04-E valid join reasons: no item-15 WARN, pacing INFO printed, PASS",
               rc == 0 and "item 15" not in out and "INFO pacing [TEST item 18]" in out
               and "no score, no target" in out, out)
        m["beats"][1]["transisi_masuk"]["alasan"] = "biar keren"
        m["beats"][1]["jangkar_mata"] = {"dari": "kiri-tengah", "ke": "kanan-tengah"}
        rc, out = probe(manifest=m)
        expect("04-E free-text alasan + anchor jump WARN item 15, PASS",
               rc == 0 and "item 15" in out and "jangkar_mata jumps" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["label_baca"] = {"teks": "Samarkand", "rumus": "beegnyc",
                                       "lantai_detik": 9.9, "tahan_detik": 1.0, "baru": True}
        m["beats"][1]["lag_detik"] = 2.0
        m["beats"][1]["efek"][0]["konten_lag_detik"] = 3.0
        rc, out = probe(manifest=m)
        expect("04-E unspoken label/floor/hold WARN 16, zoom timing NOT MEASURED, lag WARN 17, PASS",
               rc == 0 and "not spoken this/next beat" in out and "reading floor" in out
               and "zoom/label timing NOT MEASURED" in out and "item 17" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["label_baca"] = {"teks": "Baghdad", "rumus": "agent-video-editor",
                                       "lantai_detik": 1.5, "tahan_detik": 2.0}
        rc, out = probe(manifest=m)
        expect("04-E spoken label at recorded floor: no item-16 WARN, PASS",
               rc == 0 and "item 16" not in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["label_baca"] = {"teks": "Baghdad", "rumus": "beegnyc",
                                       "lantai_detik": 1.33, "tahan_detik": 2.0,
                                       "baru": True, "mulai_detik": 0.5}
        m["beats"][1].setdefault("zoom", {})["selesai_detik"] = 2.0
        rc, out = probe(manifest=m)
        expect("04-E zoom/label overlap measured WARN 16, PASS",
               rc == 0 and "zoom move overlaps" in out, out)
        m = copy.deepcopy(good)
        for b in m["beats"][1:]:
            b["peran"] = "peta"; b["durasi_detik"] = 25; b["efek"] = []
            b.pop("pasukan", None)
            b.setdefault("zoom", {"jenis": "kontinu", "dari": 3, "ke": 3,
                                  "gerak": "tahan", "kata_pemicu": "library"})
            b.setdefault("pusat", "Baghdad"); b.setdefault("alasan_zoom", "hold")
            b.setdefault("jangkar_lokasi", {"nama": "Baghdad", "jenis": "kota-berlabel",
                                            "cara_baca": "berlabel"})
            b.setdefault("furniture", ["label-kota", "tahun", "subtitle", "border"])
            b["fungsi_kalimat"] = "di-mana-ke-mana"
        rc, out = probe(manifest=m)
        expect("04-E pacing monotony + >45s no-new-info WARN item 18, PASS",
               rc == 0 and "monotony candidate" in out
               and "without new information" in out, out)
        # 04-F: Opus A1-A6 contract (2026-12-26)
        # A2: zoom without jangkar_lokasi FAILs (§1B locked); tahan
        # without kata_pemicu passes; zoom-in without it still FAILs.
        m = copy.deepcopy(good); del m["beats"][1]["jangkar_lokasi"]
        rc, out = probe(manifest=m)
        expect("04-F map beat without jangkar_lokasi FAILs §1B",
               rc == 1 and "jangkar_lokasi" in out, out)
        m = copy.deepcopy(good); m["beats"][1]["jangkar_lokasi"]["jenis"] = "padang-kosong"
        rc, out = probe(manifest=m)
        expect("04-F jangkar_lokasi.jenis outside §1B vocabulary FAILs",
               rc == 1 and "jangkar_lokasi.jenis" in out, out)
        m = copy.deepcopy(good); del m["beats"][2]["zoom"]["kata_pemicu"]
        rc, out = probe(manifest=m)
        expect("04-F gerak=tahan without kata_pemicu PASSes",
               rc == 0 and "zoom.kata_pemicu" not in out, out)
        m = copy.deepcopy(good); del m["beats"][1]["zoom"]["kata_pemicu"]
        rc, out = probe(manifest=m)
        expect("04-F zoom-in without kata_pemicu still FAILs",
               rc == 1 and "zoom.kata_pemicu missing" in out, out)
        # A6/§1A: banner on war FAILs; banner with troops FAILs;
        # troop furniture on kontinu FAILs; undeclared furniture WARNs.
        m = copy.deepcopy(good); m["beats"][2]["furniture"].append("banner")
        rc, out = probe(manifest=m)
        expect("04-F banner on war beat FAILs §1A",
               rc == 1 and "banner on war" in out, out)
        m = copy.deepcopy(good); m["beats"][1]["furniture"].append("banner")
        m["beats"][1]["pasukan"] = [{"pihak": "Hulagu", "gerak": True}]
        rc, out = probe(manifest=m)
        expect("04-F banner together with troops FAILs §1A",
               rc == 1 and "banner together with troop" in out, out)
        m = copy.deepcopy(good); m["beats"][1]["furniture"].append("pasukan")
        rc, out = probe(manifest=m)
        expect("04-F troop furniture on kontinu FAILs §1A",
               rc == 1 and "troop-block furniture outside war/micro" in out, out)
        m = copy.deepcopy(good); del m["beats"][1]["furniture"]
        rc, out = probe(manifest=m)
        expect("04-F furniture[] undeclared WARNs item 23, PASS",
               rc == 0 and "furniture[] not declared" in out, out)
        # A1: each efek contract field missing WARNs item 22, PASS.
        for field in ("mulai", "target", "redup", "keadaan_akhir"):
            m = copy.deepcopy(good); del m["beats"][1]["efek"][0][field]
            rc, out = probe(manifest=m)
            expect(f"04-F efek without {field} WARNs item 22, PASS",
                   rc == 0 and field in out and "item 22" in out, out)
        # A5: typed mode contradicting derived mode WARNs.
        m = copy.deepcopy(good); m["beats"][1]["efek"][0]["mode_gerak"] = "kontinu"
        rc, out = probe(manifest=m)
        expect("04-F mode_gerak != derived (highlight=stepped) WARNs, PASS",
               rc == 0 and "mode_gerak" in out and "derived" in out, out)
        # A6: 10s beat, effects at 0s and 1s -> 9s empty tail WARNs.
        m = copy.deepcopy(good); b = m["beats"][1]; b["durasi_detik"] = 10
        b["efek"][0]["mulai"] = 0; b["efek"][1]["mulai"] = 1
        rc, out = probe(manifest=m)
        expect("04-F jeda kosong terpanjang 9.00s WARNs item 22, PASS",
               rc == 0 and "jeda kosong terpanjang 9.00s" in out, out)
        # A4: fungsi_kalimat mismatch WARNs; recorded alasan_visual
        # downgrades to INFO; data family checked.
        m = copy.deepcopy(good); m["beats"][3]["fungsi_kalimat"] = "angka-diperselisihkan"
        rc, out = probe(manifest=m)
        expect("04-F fungsi angka on still beat WARNs item 24, PASS",
               rc == 0 and "fungsi_kalimat angka-diperselisihkan wants data/klaim-banding" in out, out)
        m["beats"][3]["alasan_visual"] = "angka dibacakan di atas still perpustakaan"
        rc, out = probe(manifest=m)
        expect("04-F fungsi mismatch with alasan_visual INFO, no WARN, PASS",
               rc == 0 and "alasan_visual recorded" in out
               and "no alasan_visual" not in out, out)
        # A3: cut lag outside [0.3,0.8] WARNs; still lag >1s FAILs ST-37.
        m = copy.deepcopy(good); m["beats"][1]["lag_cut_detik"] = 1.4
        rc, out = probe(manifest=m)
        expect("04-F lag_cut_detik 1.4s WARNs item 17 cut row, PASS",
               rc == 0 and "lag_cut_detik=1.4s outside [0.3, 0.8]s" in out, out)
        m = copy.deepcopy(good); m["beats"][3]["lag_detik"] = 1.5
        rc, out = probe(manifest=m)
        expect("04-F still keyword lag 1.5s FAILs ST-37",
               rc == 1 and "ST-37" in out, out)
    print(f"fixtures: 3/3 PASS, probes: {probes}/{probes} PASS")
    return 0
if __name__ == "__main__":
    sys.exit(main())
