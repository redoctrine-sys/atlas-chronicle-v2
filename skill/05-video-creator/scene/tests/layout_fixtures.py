#!/usr/bin/env python3
"""Fixtures for layout_check.py: pass, overlap FAIL, out-of-frame
FAIL, safe-margin WARN-only, unreadable exit 2."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "review-qc/scripts/layout_check.py"
CASES = [
    ("pass", {"frame": [1920, 1080], "level": "war", "rects": [
        {"id": "a", "kind": "label", "x": 100, "y": 100, "w": 200, "h": 40},
        {"id": "inset", "kind": "inset", "x": 1616, "y": 32, "w": 272, "h": 154}]}, 0),
    ("overlap", {"frame": [1920, 1080], "level": "war", "rects": [
        {"id": "a", "kind": "label", "x": 100, "y": 100, "w": 200, "h": 40},
        {"id": "b", "kind": "label", "x": 150, "y": 110, "w": 200, "h": 40}]}, 1),
    ("out-of-frame", {"frame": [1920, 1080], "level": "war", "rects": [
        {"id": "a", "kind": "label", "x": 1900, "y": 100, "w": 200, "h": 40}]}, 1),
    ("safe-warn", {"frame": [1920, 1080], "level": "war", "safe_margin": 64, "rects": [
        {"id": "a", "kind": "label", "x": 10, "y": 100, "w": 200, "h": 40}]}, 0),
    ("empty", {"frame": [1920, 1080], "level": "war", "rects": []}, 2),
    ("bad-kind", {"frame": [1920, 1080], "level": "war", "rects": [
        {"id": "a", "kind": "Label", "x": 100, "y": 100, "w": 10, "h": 10},
        {"id": "b", "kind": "Label", "x": 100, "y": 100, "w": 10, "h": 10}]}, 1),
    ("label-over-inset", {"frame": [1920, 1080], "level": "war", "rects": [
        {"id": "a", "kind": "label", "x": 1650, "y": 50, "w": 200, "h": 40},
        {"id": "inset", "kind": "inset", "x": 1616, "y": 32,
         "w": 272, "h": 154}]}, 1),
    ("scale-bar-fail", {"frame": [1920, 1080], "level": "war", "rects": [
        {"id": "s", "kind": "scale-bar", "x": 60, "y": 1015, "w": 300, "h": 12}]}, 1),
    ("compass-war-fail", {"frame": [1920, 1080], "level": "war", "rects": [
        {"id": "c", "kind": "compass", "x": 60, "y": 60, "w": 64, "h": 64}]}, 1),
    ("banner-troop-fail", {"frame": [1920, 1080], "level": "world", "rects": [
        {"id": "b", "kind": "banner", "x": 100, "y": 100, "w": 80, "h": 120},
        {"id": "t", "kind": "troop", "x": 400, "y": 400, "w": 40, "h": 40}]}, 1),
    ("region-superseded", {"frame": [1920, 1080], "level": "region", "rects": [
        {"id": "a", "kind": "label", "x": 100, "y": 100, "w": 10, "h": 10}]}, 1),
    ("no-level-not-measured", {"frame": [1920, 1080], "rects": [
        {"id": "a", "kind": "label", "x": 100, "y": 100, "w": 10, "h": 10}]}, 3),
    ("duplicate", {"frame": [1920, 1080], "level": "war", "rects": [
        {"id": "a", "kind": "label", "x": 100, "y": 100, "w": 10, "h": 10},
        {"id": "a", "kind": "label", "x": 300, "y": 100, "w": 10, "h": 10}]}, 1),
]


def main() -> int:
    bad = 0
    with tempfile.TemporaryDirectory() as tmp:
        for name, data, want in CASES:
            p = Path(tmp) / f"{name}.json"
            p.write_text(json.dumps(data), encoding="utf-8", newline="\n")
            got = subprocess.run([sys.executable, "-X", "utf8", "-I", str(SCRIPT),
                                  "--rects", str(p)],
                                 capture_output=True, text=True, encoding="utf-8").returncode
            print(f"{name}: exit {got} want {want} "
                  f"{'ok' if got == want else 'MISMATCH'}")
            bad += got != want
        p = Path(tmp) / "broken.json"
        p.write_text("{not json", encoding="utf-8", newline="\n")
        got = subprocess.run([sys.executable, "-X", "utf8", "-I", str(SCRIPT),
                              "--rects", str(p)],
                             capture_output=True, text=True, encoding="utf-8").returncode
        print(f"broken: exit {got} want 2 {'ok' if got == 2 else 'MISMATCH'}")
        bad += got != 2
    print("ALL PASS" if not bad else f"{bad} MISMATCH")
    return 1 if bad else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
