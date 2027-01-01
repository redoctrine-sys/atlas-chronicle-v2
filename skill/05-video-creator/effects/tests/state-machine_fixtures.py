#!/usr/bin/env python3
"""Fixtures for state_check.py."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = (Path(__file__).resolve().parent.parent
          / "review-qc/scripts/state_check.py")
CLEAN = {"states": [
    {"id": "a", "kind": "map", "block": "B1"},
    {"id": "r", "kind": "rel", "block": "B2"},
    {"id": "b", "kind": "still", "block": "B2"},
    {"id": "q", "kind": "quote", "block": "B2", "act_boundary": True,
     "quote_verified": True, "quote_hold_s": 7.0, "silence_s": 3.0},
]}
CASES = [
    ("clean", CLEAN, 0),
    ("block-jump", {"states": [
        {"id": "a", "kind": "map", "block": "B1"},
        {"id": "b", "kind": "map", "block": "B2"}]}, 1),
    ("unknown-kind", {"states": [
        {"id": "a", "kind": "montage", "block": "B1"}]}, 1),
    ("quote-ordinary", {"states": [
        {"id": "q", "kind": "quote", "block": "B1",
         "quote_verified": True}]}, 1),
    ("quote-unverified", {"states": [
        {"id": "q", "kind": "quote", "block": "B1",
         "act_boundary": True}]}, 1),
    ("silence-ordinary", {"states": [
        {"id": "a", "kind": "rel", "block": "B1", "silence_s": 3.0}]}, 1),
    ("quote-heaviest-only", {"states": [
        {"id": "q", "kind": "quote", "block": "B1", "heaviest": True,
         "quote_verified": True, "quote_hold_s": 7.0}]}, 0),  # [TEST pending] WARN, tidak menahan
    ("quote-hold-wrong", {"states": [
        {"id": "q", "kind": "quote", "block": "B1",
         "act_boundary": True, "quote_hold_s": 7.0, "quote_verified": True,
         "quote_hold_s": 4.0}]}, 1),
    *[(name, {"states": [
        {"id": "q", "kind": "quote", "block": "B1", "act_boundary": True,
         "quote_verified": True, "quote_hold_s": hold, "kutipan": kut}]}, want)
      for name, hold, kut, want in (
          ("quote-hold-verdict", 5.0,
           {"vonis_tahan": "Skipper", "tahan_detik": 5.0}, 0),
          ("quote-hold-no-verdict", 5.0, {"tahan_detik": 5.0}, 1),
          ("quote-hold-blank-verdict", 5.0,
           {"vonis_tahan": " ", "tahan_detik": 5.0}, 1),
          ("quote-hold-verdict-mismatch", 4.0,
           {"vonis_tahan": "Skipper", "tahan_detik": 5.0}, 1),
          ("quote-hold-verdict-only", 5.0, {"vonis_tahan": "Skipper"}, 1))],
    ("silence-wrong-length", {"states": [
        {"id": "a", "kind": "rel", "block": "B1",
         "act_boundary": True, "silence_s": 10.0}]}, 1),
    ("no-block", {"states": [{"id": "a", "kind": "map"}]}, 1),
    ("string-flag", {"states": [
        {"id": "q", "kind": "quote", "block": "B1",
         "act_boundary": True, "quote_verified": "false",
         "quote_hold_s": 7.0}]}, 1),
    ("rel-datasheet-warn", {"states": [
        {"id": "a", "kind": "map", "block": "B1"},
        {"id": "r", "kind": "rel", "block": "B2"},
        {"id": "d", "kind": "data-sheet", "block": "B2"}]}, 0),
]


def main() -> int:
    bad = 0
    with tempfile.TemporaryDirectory() as tmp:
        for name, data, want in CASES:
            p = Path(tmp) / f"{name}.json"
            p.write_text(json.dumps(data), encoding="utf-8", newline="\n")
            got = subprocess.run([sys.executable, "-X", "utf8", "-I", str(SCRIPT),
                                  "--states", str(p)],
                                 capture_output=True, text=True, encoding="utf-8").returncode
            print(f"{name}: exit {got} want {want} "
                  f"{'ok' if got == want else 'MISMATCH'}")
            bad += got != want
    print("ALL PASS" if not bad else f"{bad} MISMATCH")
    return 1 if bad else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
