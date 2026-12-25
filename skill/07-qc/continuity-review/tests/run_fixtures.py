#!/usr/bin/env python3
"""Fixtures: good pack must PASS, every bad path must be caught.

Real PNG files are generated per case and the manifest carries
their real sha256 — the audit opens and hashes every image/sheet,
so a fixture with invented hashes or missing files must FAIL
(Opus P0). Covers: good pack + locked script (official 02 parser),
no --script = exit 3, missing image, declared hash != real hash,
echo_of arbitrary text, script line missing from manifest (both
directions), sheet complete:false, panel matched to units
(unknown unit, swapped label, unit on no panel), important_names
absent FAIL / declared empty WARN, item-15 label + important name
WARN [TEST pending Skipper], label substring 'Ur' in 'court' not a
match, panel <480px WARN [TEST], claim/fact-pack WARN [TEST],
pop-up over still WARN [TEST], labels_match/collides_with
wrong-room WARN, single_image_reason read (multi FAIL, single
INFO), fallback, placeholder, duplicate real hash, declared echo,
missing potong_kata / trigger absent, script text mismatch.
Exit 0 all pass, 1 mismatch.
"""
import copy, hashlib, json, pathlib, struct, subprocess, sys, tempfile, zlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
FAILURES = []

SCRIPT = """# Fixture script (locked)

- **JN1** — The world in 1251 was already coming apart.
- **B01-01** — Baghdad was the centre of learning and wealth.
- **B01-02** — In the west, Mosul taxed its own barons at court.
"""


def png(width, height, rgb):
    def chunk(kind, data):
        c = struct.pack(">I", len(data)) + kind + data
        return c + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    raw = b"".join(b"\x00" + bytes(rgb) * width for _ in range(height))
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height,
                                         8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw))
            + chunk(b"IEND", b""))


def build_pack(td, sheet_width=1920):
    """Write real images + sheet; return manifest with real hashes."""
    files = {"img/jn1.png": png(64, 36, (200, 180, 140)),
             "img/b1.png": png(64, 36, (90, 120, 180)),
             "img/b2.png": png(64, 36, (180, 90, 90)),
             "img/m1.png": png(64, 36, (90, 160, 90)),
             "sheets/block-01.png": png(sheet_width, 270, (240, 230, 200))}
    for rel, data in files.items():
        p = td / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    sha = {rel: hashlib.sha256(data).hexdigest()
           for rel, data in files.items()}
    script_sha = hashlib.sha256(SCRIPT.encode()).hexdigest()
    man = {
        "schema": "frame-manifest/1", "episode": "fixture",
        "script_sha256": script_sha,
        "units": [
            {"id": "JN1", "teks_kanon": "The world in 1251 was already coming apart.",
             "claim": "The rail opens on a world already coming apart.",
             "fact_refs": ["KF01"], "fingerprint": "fp-jn1",
             "important_names": [], "labels": [],
             "images": [{"file": "img/jn1.png", "sha256": sha["img/jn1.png"],
                         "kind": "rel", "display": "fullscreen", "owner": "04",
                         "fallback_tier": 0, "potong_kata": None}]},
            {"id": "B01-01",
             "teks_kanon": "Baghdad was the centre of learning and wealth.",
             "claim": "Baghdad reads as a rich centre of learning.",
             "fact_refs": ["KF12"], "fingerprint": "fp-b0101",
             "important_names": ["Baghdad"],
             "labels": [{"text": "Baghdad", "kind": "city"}],
             "images": [
                 {"file": "img/b1.png", "sha256": sha["img/b1.png"],
                  "kind": "map", "display": "fullscreen", "owner": "04",
                  "fallback_tier": 0, "potong_kata": None},
                 {"file": "img/b2.png", "sha256": sha["img/b2.png"],
                  "kind": "popup", "display": "popup", "owner": "04",
                  "fallback_tier": 0, "potong_kata": "wealth",
                  "popup_on": "map"}]},
            {"id": "B01-02",
             "teks_kanon": "In the west, Mosul taxed its own barons at court.",
             "claim": "Mosul's ruler taxes his own barons.",
             "fact_refs": ["KF20"], "fingerprint": "fp-b0102",
             "important_names": ["Mosul"],
             "labels": [{"text": "Mosul", "kind": "city"}],
             "images": [{"file": "img/m1.png", "sha256": sha["img/m1.png"],
                         "kind": "still", "display": "fullscreen",
                         "owner": "04", "fallback_tier": 0,
                         "potong_kata": None}]}],
        "sheets": [{"file": "sheets/block-01.png",
                    "sha256": sha["sheets/block-01.png"],
                    "complete": True, "columns": 4,
                    "panel_width_px": sheet_width // 4,
                    "panels": 3, "filled": 3,
                    "panels_detail": [
                        {"unit_id": "JN1", "label": "JN1"},
                        {"unit_id": "B01-01", "label": "B01-01"},
                        {"unit_id": "B01-02", "label": "B01-02"}]}]}
    return man, sha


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
        counter = [0]

        def case(name, expect, mutate=None, mutate_files=None,
                 use_script=True, sheet_width=1920, needle=None):
            counter[0] += 1
            pack = td / f"case{counter[0]}"
            pack.mkdir()
            man, sha = build_pack(pack, sheet_width=sheet_width)
            if mutate:
                mutate(man, sha, pack)
            if mutate_files:
                mutate_files(pack)
            p = pack / "frame-manifest.json"
            p.write_text(json.dumps(man))
            code, out = run(p, script if use_script else None)
            ok = code == expect and (needle is None or needle in out)
            check(name, ok, f"exit {code} != {expect}\n{out}")

        case("good pack PASS (real images, real hashes)", 0)
        case("no --script = exit 3 NOT MEASURED", 3, use_script=False)
        # Opus P0: images opened, real hash, echo_of, dropped line, sheet
        case("image file missing FAIL", 1,
             mutate_files=lambda pack: (pack / "img/m1.png").unlink())
        case("declared sha256 invented FAIL", 1,
             lambda m, s, p: m["units"][0]["images"][0]
             .update(sha256="a" * 64))
        case("image file not an image FAIL", 1,
             mutate_files=lambda pack: (pack / "img/m1.png")
             .write_bytes(b"not an image"))
        case("echo_of arbitrary text FAIL", 1,
             lambda m, s, p: m["units"][2]["images"][0]
             .update(echo_of="whatever"))
        case("script line missing from manifest FAIL", 1,
             lambda m, s, p: (m["units"].pop(2),
                              m["sheets"][0].update(
                                  panels=2, filled=2,
                                  panels_detail=m["sheets"][0]
                                  ["panels_detail"][:2])),
             needle="missing from manifest")
        case("sheet complete:false FAIL", 1,
             lambda m, s, p: m["sheets"][0].update(complete=False))
        case("sheet file missing FAIL", 1,
             mutate_files=lambda pack: (pack / "sheets/block-01.png")
             .unlink())
        case("panel unit unknown FAIL", 1,
             lambda m, s, p: m["sheets"][0]["panels_detail"][2]
             .update(unit_id="B99-99", label="B99-99"))
        case("panel label swapped FAIL", 1,
             lambda m, s, p: m["sheets"][0]["panels_detail"][2]
             .update(label="B01-01"))
        case("unit on no panel FAIL", 1,
             lambda m, s, p: m["sheets"][0].update(
                 panels=2, filled=2,
                 panels_detail=m["sheets"][0]["panels_detail"][:2]))
        case("declared panel width != measured FAIL", 1,
             lambda m, s, p: m["sheets"][0].update(panel_width_px=999))
        case("important_names absent FAIL", 1,
             lambda m, s, p: m["units"][1].pop("important_names"))
        case("important_names empty reported WARN", 0,
             needle="important_names declared empty")
        # [TEST] never holds the gate
        case("panel <480px WARN only [TEST]", 0, sheet_width=1280,
             needle="WARN sheet")
        case("claim missing WARN only [TEST fact pack]", 0,
             lambda m, s, p: m["units"][0].update(claim=""))
        case("fact_refs empty WARN only [TEST fact pack]", 0,
             lambda m, s, p: m["units"][0].update(fact_refs=[]))
        case("unverified declared WARN only", 0,
             lambda m, s, p: m["units"][0].update(fact_refs=[],
                                                  unverified=True))
        case("label != teks_kanon WARN only [TEST item 15]", 0,
             lambda m, s, p: m["units"][1]
             .update(labels=[{"text": "Bagdad", "kind": "city"}],
                     important_names=[]),
             needle="item 15")
        case("label 'Ur' inside 'court' is no match WARN", 0,
             lambda m, s, p: m["units"][2]["labels"]
             .append({"text": "Ur", "kind": "city"}),
             needle="label 'Ur'")
        case("important name not on screen WARN [TEST pending]", 0,
             lambda m, s, p: m["units"][2].update(labels=[]),
             needle="important name 'Mosul'")
        case("pop-up over still WARN only [TEST]", 0,
             lambda m, s, p: m["units"][1]["images"][1]
             .update(popup_on="still"))
        case("labels_match/collides_with wrong-room WARN", 0,
             lambda m, s, p: (m["sheets"][0].update(labels_match=True),
                              m["units"][1]["images"][1]
                              .update(collides_with=["legend"])),
             needle="reviewer finding")
        # integration gate still refuses
        case("fallback_tier>0 FAIL", 1,
             lambda m, s, p: m["units"][0]["images"][0]
             .update(fallback_tier=1))
        case("placeholder image FAIL", 1,
             lambda m, s, p: m["units"][0]["images"][0]
             .update(placeholder=True))

        def dup(m, s, p):
            (p / "img/m1.png").write_bytes((p / "img/b1.png").read_bytes())
            m["units"][2]["images"][0]["sha256"] = s["img/b1.png"]
        case("duplicate real hash other unit FAIL", 1, dup)

        def echo(m, s, p):
            dup(m, s, p)
            m["units"][2]["images"][0]["echo_of"] = "B01-01"
        case("declared echo of real earlier hash PASS", 0, echo)
        case("missing potong_kata FAIL", 1,
             lambda m, s, p: m["units"][1]["images"][1]
             .update(potong_kata=None))
        case("potong_kata not in text FAIL", 1,
             lambda m, s, p: m["units"][1]["images"][1]
             .update(potong_kata="treasury"))
        case("single_image_reason on multi-image FAIL", 1,
             lambda m, s, p: m["units"][1]
             .update(single_image_reason="one image is enough"))
        case("single_image_reason recorded INFO", 0,
             lambda m, s, p: m["units"][2]
             .update(single_image_reason="held still, no cut"),
             needle="single image, reason recorded")
        case("label exception WARN only", 0,
             lambda m, s, p: m["units"][1]["labels"]
             .append({"text": "1258", "kind": "other",
                      "label_exception": "year marker"}))
        case("script text mismatch FAIL", 1,
             lambda m, s, p: m["units"][1]
             .update(teks_kanon="Baghdad was a centre of learning."))
        case("waiting unit no images FAIL", 1,
             lambda m, s, p: m["units"][2].update(images=[]))
    print("FAILURES:", FAILURES or "none")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
