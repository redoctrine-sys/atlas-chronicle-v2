#!/usr/bin/env python3
"""One-defect-per-case fixtures for cue_check.py and ledger_check.py.

Each bad case breaks exactly one rule and must FAIL with a message naming
that rule; each good case must PASS. Exit 1 on any mismatch.
"""
import hashlib, json, pathlib, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
SHA = hashlib.sha256(b"fixture-audio").hexdigest()


def run(script, *args):
    r = subprocess.run([sys.executable, "-I", str(ROOT / script), *args],
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def good_cues():
    return [{"id": "C01", "anchor": "PA05a", "trigger": "first lightning flash",
             "kind": "SFX", "description": "one distant thunder roll, no rain",
             "asset_id": "sfx-thunder", "marker_word": "lightning"},
            {"id": "C02", "anchor": "JN1", "trigger": "act boundary summary ends",
             "kind": "HENING", "description": "bed and SFX drop, VO stops",
             "duration_s": 3}]


def good_manifest():
    # Real credits-manifest/1 shape: aset/jenis/lisensi/lisensi_url/status,
    # sha256 + file in catatan (schema addition pending Skipper).
    return {"skema": "credits-manifest/1", "aset": [
        {"id": "musik-bgm01", "jenis": "musik", "nama": '"Crusade" — Kevin MacLeod',
         "sumber": "https://incompetech.com/music/royaltyfree/music.html",
         "lisensi": "CC BY 4.0",
         "lisensi_url": "https://creativecommons.org/licenses/by/4.0/",
         "atribusi": "Crusade\nKevin MacLeod (incompetech.com)\n"
                     "Licensed under Creative Commons: By Attribution 4.0",
         "dipakai_di": "BGM prolog", "status": "jelas",
         "catatan": f"file=bed/crusade.mp3 sha256={SHA}"},
        {"id": "still-x", "jenis": "still", "nama": "panel", "sumber": "sendiri",
         "lisensi": "milik produksi", "status": "jelas"}]}


def main():
    results = []

    def check(name, script, args, want_code, want_text):
        code, out = run(script, *args)
        ok = code == want_code and want_text in out
        results.append(ok)
        print(f"{'ok  ' if ok else 'BAD '} {name}: exit {code} "
              f"(want {want_code}), message {want_text!r} "
              f"{'found' if want_text in out else 'MISSING'}")
        if not ok:
            print(out)

    with tempfile.TemporaryDirectory() as td:
        td = pathlib.Path(td)
        assets = td / "audio"; (assets / "bed").mkdir(parents=True)
        (assets / "bed" / "crusade.mp3").write_bytes(b"fixture-audio")
        vo = td / "vo.json"
        vo.write_text(json.dumps({"baris": [{"id_baris": "PA05a"},
                                            {"id_baris": "JN1"}]}))

        def cue_case(name, cues, want_code, want_text, extra=()):
            p = td / f"cues-{name}.json"; p.write_text(json.dumps(cues))
            check(f"cue/{name}", "creator/scripts/cue_check.py",
                  ["--cues", str(p), *extra], want_code, want_text)

        cue_case("good-pa05a", good_cues(), 0, "PASS",
                 ["--vo-manifest", str(vo)])
        cue_case("good-no-vo-manifest-read", good_cues(), 0,
                 "anchors not checked against script")
        c = good_cues(); c[0]["anchor"] = "B99-99"
        cue_case("dead-anchor", c, 1, "not in VO manifest",
                 ["--vo-manifest", str(vo)])
        c = good_cues(); c[0]["seconds"] = 54
        cue_case("seconds-in-cue", c, 1, "seconds belong in sfx_cues.json")
        c = good_cues(); c[0]["anchor"] = "54s"
        cue_case("anchor-not-line-id", c, 1, "not a script line ID")
        c = good_cues(); del c[1]["duration_s"]
        cue_case("hening-no-duration", c, 1, "HENING cue without a positive duration_s")
        c = good_cues(); del c[0]["asset_id"]
        cue_case("no-asset-link", c, 1, "neither asset_id nor empty_reason")
        # Density: 7 onsets clustered in one minute, rest far away; the old
        # whole-span average hid this. READ only, exit stays 0.
        onsets = td / "onsets.json"
        onsets.write_text(json.dumps(
            [{"id": f"C{i}", "seconds": s} for i, s in
             enumerate([0, 8, 16, 24, 32, 40, 48, 900])]))
        cue_case("density-sliding-window", good_cues(), 0,
                 "densest 60s window holds 7", ["--onsets", str(onsets)])
        # Impact counted by family only; "no impact" in a description is not one.
        c = good_cues(); c[0]["family"] = "impact"
        c[1]["description"] = "no impact here, designed silence"
        onsets.write_text(json.dumps([{"id": "C01", "seconds": 10},
                                      {"id": "C02", "seconds": 20}]))
        cue_case("impact-by-family", c, 0, "1 impact cue(s)",
                 ["--onsets", str(onsets)])

        def ledger_case(name, manifest, want_code, want_text, extra=(),
                        assets_dir=None):
            p = td / f"manifest-{name}.json"; p.write_text(json.dumps(manifest))
            check(f"ledger/{name}", "review-qc/scripts/ledger_check.py",
                  ["--manifest", str(p), "--assets-dir",
                   str(assets_dir or assets), *extra], want_code, want_text)

        ledger_case("good-real-schema", good_manifest(), 0,
                    "normalised to CC-BY-4.0")
        m = good_manifest(); m["aset"][0]["jenis"] = "aset lain"
        m["aset"][0]["nama"] = "SFX episode (15 berkas)"
        m["aset"][0]["id"] = "sfx"
        ledger_case("sfx-as-aset-lain", m, 1, "audio asset filed as 'aset lain'")
        m = good_manifest(); m["aset"][0]["jenis"] = "bunyi"
        ledger_case("unknown-kind", m, 1, "unknown kind 'bunyi'")
        m = good_manifest(); m["aset"][0]["status"] = "belum-jelas"
        ledger_case("status-belum-jelas", m, 1, "is not 'jelas'")
        m = good_manifest()
        m["aset"][0]["sumber"] = "https://random-free-music.example/track"
        ledger_case("foreign-source", m, 1, "not in the verified allowlist")
        for comp in ("NC", "ND", "SA"):
            m = good_manifest(); m["aset"][0]["lisensi"] = f"CC-BY-{comp}-4.0"
            ledger_case(f"licence-{comp.lower()}", m, 1,
                        f"contains {comp}; {comp} licences never enter")
        m = good_manifest(); m["aset"][0]["lisensi"] = "Creative Commons BY-NC 4.0"
        ledger_case("licence-nc-spelled-out", m, 1, "contains NC")
        m = good_manifest(); m["aset"][0]["lisensi"] = "CC BY"
        ledger_case("cc-by-no-version", m, 1, "has no version")
        m = good_manifest(); m["aset"][0]["atribusi"] = ""
        ledger_case("attribution-missing", m, 1,
                    "attribution licence without exact attribution text")
        m = good_manifest()
        m["aset"][0]["catatan"] = "file=bed/crusade.mp3 sha256=" + "0" * 64
        ledger_case("sha-mismatch", m, 1, "sha256 does not match")
        m = good_manifest(); m["aset"][0]["catatan"] = f"sha256={SHA}"
        empty = td / "empty"; empty.mkdir()
        ledger_case("entry-without-file", m, 1, "missing file",
                    assets_dir=empty)
        orphan_dir = td / "orphan"; (orphan_dir / "bed" / "sub").mkdir(parents=True)
        (orphan_dir / "bed" / "crusade.mp3").write_bytes(b"fixture-audio")
        (orphan_dir / "bed" / "sub" / "extra.wav").write_bytes(b"x")
        ledger_case("orphan-recursive", good_manifest(), 1,
                    "orphan asset file with no ledger entry: bed/sub/extra.wav",
                    assets_dir=orphan_dir)
        # "No attribution required" must not trigger the attribution gate.
        m = good_manifest()
        m["aset"][0].update({"sumber": "https://pixabay.com/music/x",
                             "lisensi": "Pixabay Content License, "
                                        "no attribution required",
                             "lisensi_url": "https://pixabay.com/service/license-summary/",
                             "atribusi": ""})
        ledger_case("no-attribution-required", m, 0, "PASS")
        # Phase B placement: exact text must be in description + credit card.
        desc = td / "desc.txt"; desc.write_text("Credits: Crusade Kevin MacLeod")
        card = td / "card.txt"
        card.write_text(good_manifest()["aset"][0]["atribusi"])
        ledger_case("placement-missing-in-description", good_manifest(), 1,
                    "not found in description",
                    ["--description", str(desc), "--credit-card", str(card)])
        desc.write_text("x " + good_manifest()["aset"][0]["atribusi"] + " y")
        ledger_case("placement-ok", good_manifest(), 0, "PASS",
                    ["--description", str(desc), "--credit-card", str(card)])
        # Sonnet P0: licence written out long must not slip NC / bare
        # attribution past the gate (fail-closed accepted forms).
        for name, lic, src, attr in (
                ("nc-long-form", "Creative Commons Attribution-NonCommercial 4.0",
                 "https://incompetech.com/music/x", "some credit"),
                ("nc-bare", "Attribution NonCommercial 4.0",
                 "https://freesound.org/s/1", ""),
                ("attribution-bare", "Attribution 4.0",
                 "https://freesound.org/s/1", ""),
                ("by-nc-short", "BY-NC 4.0", "https://freesound.org/s/1", "")):
            m = good_manifest()
            m["aset"][0].update({"lisensi": lic, "sumber": src, "atribusi": attr})
            ledger_case(f"licence-{name}", m, 1, "never enter a monetised episode"
                        if "NonCommercial" in lic or "NC" in lic
                        else "not an accepted form")
        m = good_manifest()
        m["aset"][0]["lisensi_url"] = "https://creativecommons.org/licenses/by-nc/4.0/"
        ledger_case("licence-url-by-nc", m, 1, "lisensi_url points to an NC/ND/SA")
        # Correct long form still passes (canonicalisation, not rejection).
        m = good_manifest()
        m["aset"][0]["lisensi"] = "Creative Commons Attribution 4.0"
        ledger_case("licence-by-long-form-ok", m, 0, "PASS")
        # Allowlist is a host/name match, never a substring.
        m = good_manifest()
        m["aset"][0]["sumber"] = "https://random.example/not-pixabay"
        ledger_case("allowlist-substring", m, 1, "not in the verified allowlist")
        # Placement: one of description/credit-card alone proves nothing.
        ledger_case("placement-description-only", good_manifest(), 1,
                    "placement needs both", ["--description", str(desc)])
        ledger_case("placement-card-only", good_manifest(), 1,
                    "placement needs both", ["--credit-card", str(card)])
        # Density reads the real sfx_cues.json shape (frame + fps, kind
        # filters HENING); an unreadable onsets file FAILs, never passes
        # as "0 timed SFX".
        real = td / "sfx_cues.json"
        real.write_text(json.dumps({"fps": 30, "cues": [
            {"id": "C01", "frame": 300, "kind": "SFX"},
            {"id": "C02", "frame": 330, "kind": "HENING"}]}))
        cue_case("density-frame-fps", good_cues(), 0, "1 timed SFX",
                 ["--onsets", str(real)])
        real.write_text(json.dumps({"fps": 30, "cues": [{"id": "C01"}]}))
        cue_case("density-unreadable", good_cues(), 1,
                 "no timed cue could be read", ["--onsets", str(real)])
        # asset_id is checked against the credit manifest when given.
        man = td / "credits.json"; man.write_text(json.dumps(
            {"aset": [{"id": "sfx-thunder"}]}))
        cue_case("asset-id-ok", good_cues(), 0, "PASS",
                 ["--manifest", str(man)])
        c = good_cues(); c[0]["asset_id"] = "tidak-ada"
        cue_case("asset-id-dangling", c, 1, "not in the credit manifest",
                 ["--manifest", str(man)])
        cue_case("asset-id-unchecked-read", good_cues(), 0,
                 "asset_id values not checked")
        # --assets-dir is required.
        p = td / "manifest-good.json"; p.write_text(json.dumps(good_manifest()))
        check("ledger/assets-dir-required", "review-qc/scripts/ledger_check.py",
              ["--manifest", str(p)], 2, "--assets-dir")

    ok = all(results)
    print(f"{'PASS' if ok else 'FAIL'}: {sum(results)}/{len(results)} fixture cases")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
