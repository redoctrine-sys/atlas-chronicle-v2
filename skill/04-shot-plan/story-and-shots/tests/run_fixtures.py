#!/usr/bin/env python3
"""Fixture gate: good manifest is HELD only by pending Rel item 5;
bad and Opus-review manifests FAIL on each named gap.

Cross-stage probes (P0 04-A/04-B/04-C) use the real shapes:
stage-02 vo-manifest unit[].id_baris + teks_kanon
(fixture-vo-manifest.json, as vo_manifest.py writes it) and stage-03
asset manifest plain list (fixture-asset-manifest.json). Each probe
breaks exactly one thing: it must FAIL, or for [TEST] items WARN
without holding the gate."""
import copy, hashlib, json, pathlib, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
CHECK = HERE.parent / "review-qc" / "scripts" / "shotplan_check.py"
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
    for n in ("orphan", "superseded", "kata_pemicu", "fallback", "idle+no contact", "teks_layar"):
        assert n in out, (n, out)
    rc, out = run("fixture-opus.json")
    assert rc == 1, out
    for n in ("rel_checklist.background", "baris_wajib", "celah_aset", "teks_layar must be list",
              "fallback must be integer 0", "durasi_detik", "zoom.kata_pemicu", "first beat must be"):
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
            m["beats"][1]["aset_ref"] = "code-dem/terrarium.py"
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
    print(f"fixtures: 3/3 PASS, probes: {probes}/{probes} PASS")
    return 0
if __name__ == "__main__":
    sys.exit(main())
