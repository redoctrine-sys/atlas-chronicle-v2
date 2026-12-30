#!/usr/bin/env python3
"""One-defect-per-case fixtures for cue_check.py and ledger_check.py.

Each bad case breaks exactly one rule and must FAIL with a message naming
that rule; each good case must PASS. Exit 1 on any mismatch.
"""
import hashlib, json, pathlib, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
SHA = hashlib.sha256(b"fixture-audio").hexdigest()


def run(script, *args):
    r = subprocess.run([sys.executable, "-X", "utf8", "-I", str(ROOT / script), *args],
                       capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def good_cues():
    return [{"id": "C01", "anchor": "PA05a", "trigger": "first lightning flash",
             "kind": "SFX", "description": "one distant thunder roll, no rain",
             "asset_id": "sfx-thunder", "marker_word": "lightning"},
            {"id": "C02", "anchor": "JN1", "trigger": "act boundary summary ends",
             "kind": "HENING", "description": "bed and SFX drop, VO stops",
             "duration_s": 3, "act_boundary": True}]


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
                                            {"id_baris": "JN1"}]}), encoding="utf-8", newline="\n")

        def cue_case(name, cues, want_code, want_text, extra=()):
            p = td / f"cues-{name}.json"; p.write_text(json.dumps(cues), encoding="utf-8", newline="\n")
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
        c = good_cues(); c[1]["duration_s"] = 10
        cue_case("hening-10s-fail", c, 1, "!= locked 3.0s")
        c = good_cues(); del c[1]["act_boundary"]
        cue_case("hening-no-placement-fail", c, 1, "without act_boundary/heaviest")
        c = good_cues(); c[1]["duration_s"] = 4
        cue_case("hening-ep1-legacy-ok", c, 0, "PASS", ["--episode", "1"])
        check("build-audio-v4-inventory-guard",
              "creator/scripts/build_audio_v4.py", [], 2, "INVENTARIS ep1")
        c = good_cues(); del c[0]["asset_id"]
        cue_case("no-asset-link", c, 1, "neither asset_id nor empty_reason")
        # Density: 7 onsets clustered in one minute, rest far away; the old
        # whole-span average hid this. READ only, exit stays 0.
        onsets = td / "onsets.json"
        onsets.write_text(json.dumps(
            [{"id": f"C{i:02d}", "seconds": s} for i, s in
             enumerate([0, 8, 16, 24, 32, 40, 48, 900], 1)]), encoding="utf-8", newline="\n")
        many = [dict(good_cues()[0], id=f"C{i:02d}", anchor=f"PA{i:02d}a")
                for i in range(1, 9)]
        cue_case("density-sliding-window", many, 0,
                 "densest 60s window holds 7", ["--onsets", str(onsets)])
        # Impact counted by family only; "no impact" in a description is not one.
        c = good_cues(); c[0]["family"] = "impact"
        c[1]["description"] = "no impact here, designed silence"
        onsets.write_text(json.dumps([{"id": "C01", "seconds": 10},
                                      {"id": "C02", "seconds": 20}]), encoding="utf-8", newline="\n")
        cue_case("impact-by-family", c, 0, "1 impact cue(s)",
                 ["--onsets", str(onsets)])

        def ledger_case(name, manifest, want_code, want_text, extra=(),
                        assets_dir=None):
            p = td / f"manifest-{name}.json"; p.write_text(json.dumps(manifest), encoding="utf-8", newline="\n")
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
        desc = td / "desc.txt"; desc.write_text("Credits: Crusade Kevin MacLeod", encoding="utf-8", newline="\n")
        card = td / "card.txt"
        card.write_text(good_manifest()["aset"][0]["atribusi"], encoding="utf-8", newline="\n")
        ledger_case("placement-missing-in-description", good_manifest(), 1,
                    "not found in description",
                    ["--description", str(desc), "--credit-card", str(card)])
        desc.write_text("x " + good_manifest()["aset"][0]["atribusi"] + " y", encoding="utf-8", newline="\n")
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
            {"id": "C02", "frame": 330, "kind": "HENING"}]}), encoding="utf-8", newline="\n")
        cue_case("density-frame-fps", good_cues(), 0, "1 timed SFX",
                 ["--onsets", str(real)])
        real.write_text(json.dumps({"fps": 30, "cues": [{"id": "C01"}]}), encoding="utf-8", newline="\n")
        cue_case("density-unreadable", good_cues(), 1,
                 "NOT MEASURED, not PASS", ["--onsets", str(real)])
        # asset_id is checked against the credit manifest when given.
        man = td / "credits.json"; man.write_text(json.dumps(
            {"aset": [{"id": "sfx-thunder", "jenis": "sfx"}]}), encoding="utf-8", newline="\n")
        cue_case("asset-id-ok", good_cues(), 0, "PASS",
                 ["--manifest", str(man)])
        c = good_cues(); c[0]["asset_id"] = "tidak-ada"
        cue_case("asset-id-dangling", c, 1, "not in the credit manifest",
                 ["--manifest", str(man)])
        cue_case("asset-id-unchecked-read", good_cues(), 0,
                 "asset_id values not checked")

        # --- Sonnet2 P1 probes, one defect each (2026-12-25) ---
        def mutated(name, want_code, want_text, **fields):
            m = good_manifest(); m["aset"][0].update(fields)
            ledger_case(name, m, want_code, want_text)

        # P1-1: real domains pass (mixkit.co, uppbeat.io, subdomains);
        # look-alike domains FAIL. Bare name + licence page on the real
        # domain is the catalog shape and passes.
        mutated("mixkit-co-domain", 0, "PASS",
                sumber="https://mixkit.co/free-sound-effects/download/386/",
                lisensi="Mixkit Sound Effects Free License (tanpa atribusi)",
                lisensi_url="https://mixkit.co/license/", atribusi="")
        mutated("mixkit-subdomain", 0, "PASS",
                sumber="https://assets.mixkit.co/active_storage/sfx/386/x.mp3",
                lisensi="Mixkit Sound Effects Free License (tanpa atribusi)",
                lisensi_url="https://mixkit.co/license/", atribusi="")
        mutated("mixkit-com-lookalike", 1, "not in the verified allowlist",
                sumber="https://mixkit.com/free-sound-effects/",
                lisensi="Mixkit Sound Effects Free License (tanpa atribusi)",
                lisensi_url="https://mixkit.co/license/", atribusi="")
        mutated("uppbeat-io-domain", 0, "PASS",
                sumber="https://uppbeat.io/track/x",
                lisensi="Uppbeat free plan",
                lisensi_url="https://uppbeat.io/licence",
                atribusi="Music from Uppbeat (free for Creators!)")
        mutated("uppbeat-com-lookalike", 1, "not in the verified allowlist",
                sumber="https://uppbeat.com/track/x",
                lisensi="Uppbeat free plan",
                lisensi_url="https://uppbeat.io/licence",
                atribusi="Music from Uppbeat (free for Creators!)")
        # P1-2: the catalog's own licence text passes the ledger.
        mutated("catalog-licence-text", 0, "normalised to CC-BY-4.0",
                lisensi="Creative Commons: By Attribution 4.0")
        # P1-4: no wildcard tail -- GPL/NC/NoDerivs/editorial after an
        # accepted licence name FAILs.
        for name, lic, src, url, attr in (
                ("pixabay-gpl-tail", "Pixabay Content License GPL-3.0",
                 "https://pixabay.com/music/x",
                 "https://pixabay.com/service/license-summary/", ""),
                ("uppbeat-nc-tail", "Uppbeat NC",
                 "https://uppbeat.io/track/x", "https://uppbeat.io/licence",
                 "Music from Uppbeat (free for Creators!)"),
                ("bensound-noderivs-tail", "Bensound NoDerivs",
                 "https://www.bensound.com/track/x",
                 "https://www.bensound.com/licensing",
                 "Music: Bensound track credit line"),
                ("zapsplat-editorial-tail", "Zapsplat editorial use only",
                 "https://www.zapsplat.com/sound/x",
                 "https://www.zapsplat.com/license-type/standard-license/",
                 "Sound effect from Zapsplat credit line"),
                ("mixkit-gpl-tail",
                 "Mixkit Sound Effects Free License GPL-3.0",
                 "https://mixkit.co/free-sound-effects/download/386/",
                 "https://mixkit.co/license/", "")):
            mutated(name, 1, "never enter a monetised episode",
                    sumber=src, lisensi=lic, lisensi_url=url, atribusi=attr)
        # P1-5: lisensi_url must match the licence claimed.
        mutated("cc0-with-by-url", 1, "does not match licence CC0-1.0",
                sumber="freesound", lisensi="CC0-1.0",
                lisensi_url="https://creativecommons.org/licenses/by/4.0/",
                atribusi="")
        mutated("cc0-with-zero-url", 0, "PASS",
                sumber="freesound", lisensi="CC0-1.0",
                lisensi_url="https://creativecommons.org/publicdomain/zero/1.0/",
                atribusi="")
        mutated("cc-by-version-mismatch-url", 1, "does not match licence CC-BY-4.0",
                lisensi_url="https://creativecommons.org/licenses/by/3.0/")
        mutated("licence-url-placeholder", 1, "is not a licence page URL",
                lisensi_url="x")
        mutated("pixabay-foreign-licence-url", 1, "is not the pixabay licence domain",
                sumber="https://pixabay.com/music/x",
                lisensi="Pixabay Content License, no attribution required",
                lisensi_url="https://example.com/license", atribusi="")
        mutated("cc-zero-no-version", 1, "has no version",
                sumber="https://freesound.org/s/1",
                lisensi="Creative Commons Zero",
                lisensi_url="https://creativecommons.org/publicdomain/zero/1.0/",
                atribusi="")
        # P2 ledger hygiene: duplicate id, escaping file, stub attribution.
        m = good_manifest(); m["aset"].append(dict(m["aset"][0]))
        ledger_case("duplicate-entry-id", m, 1, "duplicate manifest entry id")
        mutated("file-escapes-assets-dir", 1, "escapes --assets-dir",
                catatan=f"file=../crusade.mp3 sha256={SHA}")
        mutated("attribution-stub", 1, "is not an exact credit line",
                atribusi="x")
        # Catalog copy: real asset-catalog texts (source, license,
        # lisensi_url, attribution) verbatim into a ledger must PASS.
        catalog = json.loads((ROOT / "creator/assets/asset-catalog.json")
                             .read_text(encoding="utf-8"))["assets"]
        bgm = next(a for a in catalog if a["kind"] == "BGM")
        sfx = next(a for a in catalog if a["kind"] == "SFX")
        (assets / "sfx").mkdir(exist_ok=True)
        (assets / "sfx" / "slap.wav").write_bytes(b"fixture-audio")
        m = {"skema": "credits-manifest/1", "aset": [
            {"id": bgm["id"], "jenis": "musik", "nama": bgm["name"],
             "sumber": bgm["source"], "lisensi": bgm["license"],
             "lisensi_url": bgm["lisensi_url"],
             "atribusi": bgm["attribution"], "status": "jelas",
             "catatan": f"file=bed/crusade.mp3 sha256={SHA}"},
            {"id": sfx["id"], "jenis": "sfx", "nama": sfx["name"],
             "sumber": sfx["source"], "lisensi": sfx["license"],
             "lisensi_url": sfx["lisensi_url"],
             "atribusi": sfx["attribution"], "status": "jelas",
             "catatan": f"file=sfx/slap.wav sha256={SHA}"}]}
        ledger_case("catalog-copy-passes-ledger", m, 0, "PASS")
        # P1-3: pack catalog honesty -- licence-checked sources outside
        # the verified table are marked pending, never "verified".
        pack = json.loads((ROOT / "creator/assets/pack-catalog.json")
                          .read_text(encoding="utf-8"))
        pending_ok = True
        for folder in pack["sfx_packs"][0]["folders"]:
            if "wyzowl" in folder["licence"] or "sfxfree" in folder["licence"]:
                pending_ok &= "pending Skipper" in folder["status"] and \
                    not folder["status"].startswith("verified")
        for entry in pack["bgm_packs"]:
            if entry["name"] in ("Free Music Archive", "OpenGameArt music"):
                pending_ok &= "pending Skipper" in entry["status"] and \
                    not entry["status"].startswith("verified")
        results.append(bool(pending_ok))
        print(f"{'ok  ' if pending_ok else 'BAD '} catalog/pack-pending-honest: "
              "wyzowl/sfxfree/FMA/OpenGameArt marked [TEST pending Skipper]")
        # P1-6: density over a partially read onsets file FAILs; unknown
        # or renamed onset ids FAIL; a subset of cues is fine.
        real.write_text(json.dumps({"fps": 30, "cues": [
            {"id": "C01", "frame": 300, "kind": "SFX"},
            {"id": "C02", "kind": "HENING"}]}), encoding="utf-8", newline="\n")
        cue_case("density-partially-read", good_cues(), 1,
                 "NOT MEASURED, not PASS", ["--onsets", str(real)])
        real.write_text(json.dumps({"fps": 30, "cues": [
            {"id": "k01", "frame": 300, "kind": "SFX"}]}), encoding="utf-8", newline="\n")
        cue_case("density-unknown-onset-id", good_cues(), 1,
                 "is not in the cue list", ["--onsets", str(real)])
        real.write_text(json.dumps({"fps": 30, "cues": [
            {"id": "C01", "frame": 300, "kind": "HENING"}]}), encoding="utf-8", newline="\n")
        cue_case("density-kind-conflict", good_cues(), 1,
                 "contradicts the cue list kind", ["--onsets", str(real)])
        real.write_text(json.dumps([{"id": "C01", "seconds": float("nan")}]), encoding="utf-8", newline="\n")
        cue_case("density-nan-onset", good_cues(), 1,
                 "no readable time", ["--onsets", str(real)])
        real.write_text(json.dumps({"fps": 30, "cues": [
            {"id": "C01", "frame": 300, "kind": "SFX"}]}), encoding="utf-8", newline="\n")
        cue_case("density-subset-ok", good_cues(), 0, "1 timed SFX",
                 ["--onsets", str(real)])
        # asset_id must name an audio entry, not a still.
        man.write_text(json.dumps({"aset": [
            {"id": "sfx-thunder", "jenis": "still"}]}), encoding="utf-8", newline="\n")
        cue_case("asset-id-non-audio", good_cues(), 1,
                 "non-audio manifest entry", ["--manifest", str(man)])
        # --assets-dir is required.
        p = td / "manifest-good.json"; p.write_text(json.dumps(good_manifest()), encoding="utf-8", newline="\n")
        check("ledger/assets-dir-required", "review-qc/scripts/ledger_check.py",
              ["--manifest", str(p)], 2, "--assets-dir")

    ok = all(results)
    print(f"{'PASS' if ok else 'FAIL'}: {sum(results)}/{len(results)} fixture cases")
    return 0 if ok else 1


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
