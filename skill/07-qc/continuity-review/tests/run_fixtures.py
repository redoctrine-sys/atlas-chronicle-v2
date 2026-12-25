#!/usr/bin/env python3
"""Fixtures: good pack must PASS, every bad path must be caught.

Covers manifest_audit.py: good pack + locked script (official 02
parser), no --script = exit 3 NOT MEASURED, fallback, placeholder,
duplicate hash, missing potong_kata / trigger word absent, claim
missing, label != teks_kanon, important name not on screen, pop-up
over still / colliding, sheet empty slot / panel too small / labels
unverified, script text mismatch, unverified declared = WARN only.
Exit 0 all pass, 1 mismatch.
"""
import copy, hashlib, json, pathlib, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
FAILURES = []

SCRIPT = """# Fixture script (locked)

- **JN1** — The world in 1251 was already coming apart.
- **B01-01** — Baghdad was the centre of learning and wealth.
- **B01-02** — In the west, Mosul taxed its own barons.
"""


def good_manifest(sha):
    return {
        "schema": "frame-manifest/1", "episode": "fixture",
        "script_sha256": sha,
        "units": [
            {"id": "JN1", "teks_kanon": "The world in 1251 was already coming apart.",
             "claim": "The rail opens on a world already coming apart.",
             "fact_refs": ["KF01"], "fingerprint": "fp-jn1",
             "important_names": [], "labels": [],
             "images": [{"file": "img/jn1.png", "sha256": "a" * 64,
                         "kind": "rel", "display": "fullscreen", "owner": "04",
                         "fallback_tier": 0, "potong_kata": None}]},
            {"id": "B01-01",
             "teks_kanon": "Baghdad was the centre of learning and wealth.",
             "claim": "Baghdad reads as a rich centre of learning.",
             "fact_refs": ["KF12"], "fingerprint": "fp-b0101",
             "important_names": ["Baghdad"],
             "labels": [{"text": "Baghdad", "kind": "city"}],
             "images": [
                 {"file": "img/b1.png", "sha256": "b" * 64, "kind": "map",
                  "display": "fullscreen", "owner": "04",
                  "fallback_tier": 0, "potong_kata": None},
                 {"file": "img/b2.png", "sha256": "c" * 64, "kind": "popup",
                  "display": "popup", "owner": "04", "fallback_tier": 0,
                  "potong_kata": "wealth", "popup_on": "map",
                  "collides_with": []}]},
            {"id": "B01-02",
             "teks_kanon": "In the west, Mosul taxed its own barons.",
             "claim": "Mosul's ruler taxes his own barons.",
             "fact_refs": ["KF20"], "fingerprint": "fp-b0102",
             "important_names": ["Mosul"],
             "labels": [{"text": "Mosul", "kind": "city"}],
             "images": [{"file": "img/m1.png", "sha256": "d" * 64,
                         "kind": "still", "display": "fullscreen",
                         "owner": "04", "fallback_tier": 0,
                         "potong_kata": None}]}],
        "sheets": [{"file": "sheets/block-01.png", "complete": True,
                    "columns": 4, "panel_width_px": 480, "panels": 3,
                    "filled": 3, "labels_match": True}]}


def run(manifest_path, script_path=None):
    args = [sys.executable, "-I",
            str(ROOT / "review-qc/scripts/manifest_audit.py"),
            "--manifest", str(manifest_path)]
    if script_path:
        args += ["--script", str(script_path)]
    r = subprocess.run(args, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def check(name, cond, detail=""):
    print(("PASS" if cond else "FAIL"), name, detail if not cond else "")
    if not cond:
        FAILURES.append(name)


def main():
    with tempfile.TemporaryDirectory() as td_s:
        td = pathlib.Path(td_s)
        script = td / "script.md"
        script.write_text(SCRIPT)
        sha = hashlib.sha256(SCRIPT.encode()).hexdigest()
        base = good_manifest(sha)

        def case(name, mutate, expect, use_script=True):
            man = copy.deepcopy(base)
            if mutate:
                mutate(man)
            p = td / "frame-manifest.json"
            p.write_text(json.dumps(man))
            code, out = run(p, script if use_script else None)
            check(name, code == expect, f"exit {code} != {expect}\n{out}")

        case("good pack PASS", None, 0)
        case("no --script = exit 3 NOT MEASURED", None, 3, use_script=False)
        case("fallback_tier>0", lambda m: m["units"][0]["images"][0]
             .update(fallback_tier=1), 1)
        case("placeholder image", lambda m: m["units"][0]["images"][0]
             .update(placeholder=True), 1)
        case("duplicate hash other unit", lambda m: m["units"][2]["images"][0]
             .update(sha256="b" * 64), 1)
        case("declared echo ok", lambda m: m["units"][2]["images"][0]
             .update(sha256="b" * 64, echo_of="B01-01"), 0)
        case("missing potong_kata", lambda m: m["units"][1]["images"][1]
             .update(potong_kata=None), 1)
        case("potong_kata not in text", lambda m: m["units"][1]["images"][1]
             .update(potong_kata="treasury"), 1)
        case("claim missing", lambda m: m["units"][0].update(claim=""), 1)
        case("fact_refs empty undeclared",
             lambda m: m["units"][0].update(fact_refs=[]), 1)
        case("unverified declared = WARN only",
             lambda m: m["units"][0].update(fact_refs=[], unverified=True), 0)
        case("label != teks_kanon", lambda m: m["units"][1]
             .update(labels=[{"text": "Bagdad", "kind": "city"}],
                     important_names=[]), 1)
        case("label exception = WARN only", lambda m: m["units"][1]["labels"]
             .append({"text": "1258", "kind": "other",
                      "label_exception": "year marker"}), 0)
        case("important name not on screen",
             lambda m: m["units"][2].update(labels=[]), 1)
        case("pop-up over still", lambda m: m["units"][1]["images"][1]
             .update(popup_on="still"), 1)
        case("pop-up collides", lambda m: m["units"][1]["images"][1]
             .update(collides_with=["legend"]), 1)
        case("sheet empty slot", lambda m: m["sheets"][0].update(filled=2), 1)
        case("sheet panel too small",
             lambda m: m["sheets"][0].update(panel_width_px=320), 1)
        case("sheet labels unverified",
             lambda m: m["sheets"][0].update(labels_match=False), 1)
        case("script text mismatch", lambda m: m["units"][1]
             .update(teks_kanon="Baghdad was a centre of learning."), 1)
        case("waiting unit no images",
             lambda m: m["units"][2].update(images=[]), 1)
    print("FAILURES:", FAILURES or "none")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
