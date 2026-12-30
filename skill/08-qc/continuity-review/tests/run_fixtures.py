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
absent WARN [TEST pending Skipper] / declared empty WARN, item-15
label + important name
WARN [TEST pending Skipper], label substring 'Ur' in 'court' not a
match, panel <480px WARN [TEST], claim/fact-pack WARN [TEST],
pop-up over still WARN [TEST], labels_match/collides_with
wrong-room WARN, single_image_reason read (multi FAIL, single
INFO), fallback, placeholder, duplicate real hash, declared echo,
missing potong_kata / trigger absent, script text mismatch.
Sonnet S1: VP8/VP8L/JPEG sheet dimensions measured, unreadable
dimensions FAIL + NOT MEASURED (never skipped). S2: tiny image,
header-only PNG/JPEG, truncated PNG/WebP, missing fingerprint
all FAIL. S4: every sheet WARNs the MANUAL in-image panel check.
Sonnet P1: interlaced PNG with a 1-byte IDAT, illegal PNG colour
type / bit depth, and a JPEG with a 1-byte entropy scan all
refuse; "complete": "false" (string), a display typo
("full-screen") that would lower the dimension floor,
fallback_tier: false and a kind typo all refuse.
JPEG/WebP fixtures are structural (segment/chunk complete, JPEG
scan sized plausibly for its dimensions), like the audit
itself; PNG fixtures are fully decodable.
Exit 0 all pass, 1 mismatch.
"""
import copy, hashlib, json, pathlib, struct, subprocess, sys, tempfile, zlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
FAILURES = []

SCRIPT = """# Fixture script (locked)

- **P01** — The world in 1251 was already coming apart.
- **B01-01** — Baghdad was the centre of learning and wealth.
- **B01-02** — In the west, Mosul taxed its own barons at court.
"""


def png(width, height, rgb, bit_depth=8, color_type=2,
        interlace=0, idat=None):
    def chunk(kind, data):
        c = struct.pack(">I", len(data)) + kind + data
        return c + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    raw = b"".join(b"\x00" + bytes(rgb) * width for _ in range(height))
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height,
                                         bit_depth, color_type,
                                         0, 0, interlace))
            + chunk(b"IDAT", zlib.compress(raw) if idat is None
                    else idat)
            + chunk(b"IEND", b""))


def jpeg(width, height, sof=True, scan=True, scan_bytes=None):
    def seg(marker, payload):
        return b"\xff" + bytes([marker]) + struct.pack(
            ">H", len(payload) + 2) + payload
    out = b"\xff\xd8" + seg(0xE0, b"JFIF\x00" + b"\x00" * 9)
    out += seg(0xDB, b"\x00" + b"\x10" * 64)          # DQT
    out += seg(0xC4, b"\x00" + b"\x00" * 16 + b"\x00")  # DHT
    if sof:
        out += seg(0xC0, struct.pack(">BHHB", 8, height, width, 1)
                   + b"\x01\x11\x00")
    if scan:
        out += seg(0xDA, b"\x01\x01\x00\x00\x3f\x00")
        # entropy scan sized plausibly for the dimensions (the
        # audit is structural, so the bytes need only not contain
        # an unstuffed marker); scan_bytes=1 builds the stub
        n = scan_bytes if scan_bytes is not None else \
            max(128, width * height // 256)
        out += (b"\x11\x22\xff\x00\x33" * (n // 5 + 1))[:n]
    return out + b"\xff\xd9"


def _riff(chunks):
    body = b"WEBP" + b"".join(
        fourcc + struct.pack("<I", len(data)) + data
        + (b"\x00" if len(data) & 1 else b"")
        for fourcc, data in chunks)
    return b"RIFF" + struct.pack("<I", len(body)) + body


def webp_vp8(width, height):
    body = (b"\x00\x00\x00\x9d\x01\x2a"
            + struct.pack("<HH", width, height) + b"\x00" * 64)
    return _riff([(b"VP8 ", body)])


def webp_vp8l(width, height):
    body = b"\x2f" + struct.pack(
        "<I", (width - 1) | ((height - 1) << 14)) + b"\x00" * 64
    return _riff([(b"VP8L", body)])


def webp_vp8x_only(width, height):
    body = (b"\x00" * 4 + (width - 1).to_bytes(3, "little")
            + (height - 1).to_bytes(3, "little"))
    return _riff([(b"VP8X", body)])


def build_pack(td, sheet_width=1920):
    """Write real images + sheet; return manifest with real hashes."""
    files = {"img/jn1.png": png(1280, 720, (200, 180, 140)),
             "img/b1.png": png(1280, 720, (90, 120, 180)),
             "img/b2.png": png(480, 270, (180, 90, 90)),
             "img/m1.png": png(1280, 720, (90, 160, 90)),
             "sheets/block-01.png": png(sheet_width, 540, (240, 230, 200))}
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
            {"id": "P01", "teks_kanon": "The world in 1251 was already coming apart.",
             "claim": "The rail opens on a world already coming apart.",
             "fact_refs": ["KF01"], "fingerprint": "fp-jn1",
             "important_names": [], "labels": [],
             "images": [{"file": "img/jn1.png", "sha256": sha["img/jn1.png"],
                         "kind": "rel", "display": "fullscreen", "owner": "05",
                         "fallback_tier": 0, "potong_kata": None}]},
            {"id": "B01-01",
             "teks_kanon": "Baghdad was the centre of learning and wealth.",
             "claim": "Baghdad reads as a rich centre of learning.",
             "fact_refs": ["KF12"], "fingerprint": "fp-b0101",
             "important_names": ["Baghdad"],
             "labels": [{"text": "Baghdad", "kind": "city"}],
             "images": [
                 {"file": "img/b1.png", "sha256": sha["img/b1.png"],
                  "kind": "map", "display": "fullscreen", "owner": "05",
                  "fallback_tier": 0, "potong_kata": None},
                 {"file": "img/b2.png", "sha256": sha["img/b2.png"],
                  "kind": "popup", "display": "popup", "owner": "05",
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
                         "owner": "05", "fallback_tier": 0,
                         "potong_kata": None}]}],
        "sheets": [{"file": "sheets/block-01.png",
                    "sha256": sha["sheets/block-01.png"],
                    "complete": True, "columns": 4,
                    "panel_width_px": sheet_width // 4,
                    "panels": 3, "filled": 3,
                    "panels_detail": [
                        {"unit_id": "P01", "label": "P01"},
                        {"unit_id": "B01-01", "label": "B01-01"},
                        {"unit_id": "B01-02", "label": "B01-02"}]}]}
    return man, sha


def run(manifest_path, script_path=None):
    args = [sys.executable, "-X", "utf8", "-I",
            str(ROOT / "review-qc/scripts/manifest_audit.py"),
            "--manifest", str(manifest_path)]
    if script_path:
        args += ["--script", str(script_path)]
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def check(name, cond, detail=""):
    print(("PASS" if cond else "FAIL"), name, detail if not cond else "")
    if not cond:
        FAILURES.append(name)


def main():
    with tempfile.TemporaryDirectory() as td_s:
        td = pathlib.Path(td_s)
        script = td / "script.md"
        script.write_text(SCRIPT, encoding="utf-8", newline="\n")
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
            p.write_text(json.dumps(man), encoding="utf-8", newline="\n")
            code, out = run(p, script if use_script else None)
            ok = code == expect and (needle is None or needle in out)
            check(name, ok, f"exit {code} != {expect}\n{out}")

        def swap_image(data, ui=2, ii=0, rel="img/m1.png"):
            def mut(m, s, p):
                (p / rel).write_bytes(data)
                m["units"][ui]["images"][ii]["sha256"] = \
                    hashlib.sha256(data).hexdigest()
            return mut

        def swap_sheet(data, panel=480):
            def mut(m, s, p):
                (p / "sheets/block-01.png").write_bytes(data)
                m["sheets"][0].update(
                    sha256=hashlib.sha256(data).hexdigest(),
                    panel_width_px=panel)
            return mut

        case("good pack PASS (real images, real hashes)", 0,
             needle="MANUAL in-image sheet check")
        # Sonnet S1: dimensions parsed for every sheet format
        case("S1 VP8 WebP sheet measured PASS", 0,
             swap_sheet(webp_vp8(1920, 540)),
             needle="measured panel width 480px")
        case("S1 VP8L WebP sheet measured PASS", 0,
             swap_sheet(webp_vp8l(1920, 540)),
             needle="measured panel width 480px")
        case("S1 JPEG sheet measured PASS", 0,
             swap_sheet(jpeg(1920, 540)),
             needle="measured panel width 480px")
        case("S1 JPEG image measured PASS", 0,
             swap_image(jpeg(1280, 720)))
        case("S1 sheet dimensions unreadable FAIL+NOT MEASURED", 1,
             swap_sheet(jpeg(1920, 540, sof=False)),
             needle="NOT MEASURED sheet")
        case("S1 VP8X-only sheet header-only FAIL", 1,
             swap_sheet(webp_vp8x_only(1920, 540)),
             needle="no VP8/VP8L/ANMF image chunk")
        # Sonnet S2: size/integrity/fingerprint refuse
        case("S2 tiny 64x36 fullscreen image FAIL", 1,
             swap_image(png(64, 36, (1, 2, 3))),
             needle="below fullscreen minimum")
        case("S2 header-only PNG FAIL", 1,
             swap_image(png(1280, 720, (1, 2, 3))[:33]),
             needle="no IDAT")
        full = png(1280, 720, (7, 7, 7))
        case("S2 truncated PNG FAIL", 1, swap_image(full[:len(full) // 2]))
        case("S2 header-only JPEG FAIL", 1,
             swap_image(jpeg(1280, 720, scan=False)), needle="no SOS")
        case("S2 truncated WebP sheet FAIL", 1,
             swap_sheet(webp_vp8(1920, 540)[:-40]), needle="truncated")
        case("S2 tiny sheet FAIL", 1,
             swap_sheet(png(64, 36, (9, 9, 9)), panel=16),
             needle="below minimum")
        case("S2 fingerprint missing WARN [TEST, does not hold]", 0,
             lambda m, s, p: m["units"][0].pop("fingerprint"),
             needle="no state fingerprint")
        # Sonnet P1-1: stub images refuse
        case("P1 interlaced PNG 1-byte IDAT FAIL", 1,
             swap_image(png(1920, 1080, (1, 2, 3), interlace=1,
                            idat=zlib.compress(b"\x00"))),
             needle="decodes to 1 bytes")
        case("P1 PNG colour type 5 illegal FAIL", 1,
             swap_image(png(1280, 720, (1, 2, 3), color_type=5)),
             needle="colour type 5 illegal")
        case("P1 PNG bit depth 0 illegal FAIL", 1,
             swap_image(png(1280, 720, (1, 2, 3), bit_depth=0)),
             needle="bit depth 0 illegal")
        case("P1 JPEG 1-byte entropy scan FAIL", 1,
             swap_image(jpeg(1920, 1080, scan_bytes=1)),
             needle="entropy scan is 1 byte")
        # Sonnet P1-2: loose manifest types refuse
        case('P1 sheet complete:"false" string FAIL', 1,
             lambda m, s, p: m["sheets"][0].update(complete="false"),
             needle="not a JSON boolean")
        case("P1 display typo full-screen FAIL, floor not lowered", 1,
             lambda m, s, p: (
                 (p / "img/m1.png").write_bytes(png(480, 270,
                                                    (1, 2, 3))),
                 m["units"][2]["images"][0].update(
                     display="full-screen",
                     sha256=hashlib.sha256(
                         png(480, 270, (1, 2, 3))).hexdigest())),
             needle="display 'full-screen' is not a schema value")
        case("P1 fallback_tier:false FAIL (not integer 0)", 1,
             lambda m, s, p: m["units"][0]["images"][0]
             .update(fallback_tier=False),
             needle="not the integer 0")
        case("P1 kind typo FAIL", 1,
             lambda m, s, p: m["units"][2]["images"][0]
             .update(kind="stil"),
             needle="kind 'stil' is not a schema value")
        # Sonnet S4: plain sheet never passes silently
        case("S4 plain sheet WARN manual, not silent PASS", 0,
             needle="plain/blank sheet does not pass silently")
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
        case("S3 important_names absent WARN only [TEST pending]", 0,
             lambda m, s, p: m["units"][1].pop("important_names"),
             needle="important_names field absent")
        case("important_names empty reported WARN", 0,
             needle="important_names declared empty")
        # [TEST] never holds the gate
        case("panel <480px WARN only [TEST]", 0, sheet_width=1280,
             needle="measured panel width 320px < 480px")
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
            (p / "img/m1.png").write_bytes((p / "img/jn1.png").read_bytes())
            m["units"][2]["images"][0]["sha256"] = s["img/jn1.png"]
            m["units"][2]["images"][0]["echo_of"] = "P01"
        case("declared prologue echo of real earlier hash PASS", 0, echo)
        def echo_nonprolog(m, s, p):
            dup(m, s, p)
            m["units"][2]["images"][0]["echo_of"] = "B01-01"
        case("echo_of non-prologue unit FAIL", 1, echo_nonprolog,
             needle="not an earlier prologue")
        case("missing potong_kata WARN [TEST, does not hold]", 0,
             lambda m, s, p: m["units"][1]["images"][1]
             .update(potong_kata=None))
        case("potong_kata not in text WARN [TEST]", 0,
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
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
