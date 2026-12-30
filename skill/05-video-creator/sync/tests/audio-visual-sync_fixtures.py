#!/usr/bin/env python3
"""Fixtures for sync_check.py."""
import copy
import json
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = (Path(__file__).resolve().parent.parent
          / "review-qc/scripts/sync_check.py")
CLEAN = {
    "vo_lines": [{"id": "L1", "text": "Baghdad fell in 1258",
                  "onset_s": 10.0, "end_s": 13.0}],
    "bindings": [{"id": "B1", "line_id": "L1", "trigger_word": "Baghdad",
                  "visual_onset_s": 10.1, "word_onset_s": 10.0,
                  "visual_onset_source": "rendered"}],
    "subtitle_cues": [{"id": "C1", "line_id": "L1",
                       "start_s": 10.0, "end_s": 13.0,
                       "text": "Baghdad fell in 1258"}],
}


def variant(mutator):
    data = copy.deepcopy(CLEAN)
    mutator(data)
    return data


CASES = [
    ("clean", CLEAN, 0),
    ("dead-anchor", variant(
        lambda d: d["bindings"][0].update(line_id="L9")), 1),
    ("trigger-absent", variant(
        lambda d: d["bindings"][0].update(trigger_word="Cairo")), 1),
    ("late-warn", variant(
        lambda d: d["bindings"][0].update(visual_onset_s=11.0)), 0),
    ("estimated-warn", variant(
        lambda d: d["bindings"][0].update(estimated=True)), 0),
    ("missing-word-onset", variant(
        lambda d: d["bindings"][0].pop("word_onset_s")), 1),
    ("empty-bindings", variant(lambda d: d.update(bindings=[])), 2),
    ("cue-text-differs", variant(
        lambda d: d["subtitle_cues"][0].update(text="Bagdad fell")), 1),
    ("cue-overlap", variant(lambda d: d["subtitle_cues"].append(
        {"id": "C2", "line_id": "L1", "start_s": 12.0, "end_s": 14.0})), 1),
    ("cue-dead", variant(
        lambda d: d["subtitle_cues"][0].update(line_id="L9")), 1),
    # 05-A probes: one thing broken -> FAIL; quote card is the only exception
    ("line-without-cue", variant(
        lambda d: d["vo_lines"].append(
            {"id": "L2", "text": "The caliph waited",
             "onset_s": 13.0, "end_s": 16.0})), 1),
    ("cue-far-outside-line", variant(
        lambda d: d["subtitle_cues"][0].update(start_s=100.0, end_s=103.0)), 1),
    ("cue-ends-after-line", variant(
        lambda d: d["subtitle_cues"][0].update(end_s=14.0)), 1),
    ("cue-starts-before-line", variant(
        lambda d: d["subtitle_cues"][0].update(start_s=9.0)), 1),
    ("quote-card-line-no-cue-ok", variant(
        lambda d: d["vo_lines"].append(
            {"id": "L2", "text": "A verified quote",
             "onset_s": 13.0, "end_s": 20.0, "quote_card": True})), 0),
    ("burn-in-false-line-no-cue-ok", variant(
        lambda d: d["vo_lines"].append(
            {"id": "L2", "text": "A verified quote",
             "onset_s": 13.0, "end_s": 20.0, "burn_in": False})), 0),
    ("planned-not-measured", variant(
        lambda d: d["bindings"][0].update(
            visual_onset_source="planned")), 3),
    ("cue-text-missing", variant(
        lambda d: d["subtitle_cues"][0].pop("text")), 1),
    ("cue-split-ok", variant(lambda d: d.update(subtitle_cues=[
        {"id": "C1", "line_id": "L1", "start_s": 10.0, "end_s": 11.5,
         "text": "Baghdad fell"},
        {"id": "C2", "line_id": "L1", "start_s": 11.5, "end_s": 13.0,
         "text": "in 1258"}])), 0),
    ("line-without-end", variant(
        lambda d: d["vo_lines"][0].pop("end_s")), 1),
]


def main() -> int:
    bad = 0
    with tempfile.TemporaryDirectory() as tmp:
        for name, data, want in CASES:
            p = Path(tmp) / f"{name}.json"
            p.write_text(json.dumps(data), encoding="utf-8", newline="\n")
            got = subprocess.run([sys.executable, "-X", "utf8", "-I", str(SCRIPT),
                                  "--sync", str(p)],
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
