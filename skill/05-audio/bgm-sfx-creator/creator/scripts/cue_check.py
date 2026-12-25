#!/usr/bin/env python3
"""Check a BGM/SFX cue list (JSON list) against creator/audio-rules.md.

Each cue: {"anchor": "S07+0.4", "trigger": "...", "kind": "SFX|BED|HENING",
"description": "...", optional "seconds": float, "duration_s": float}.
Anchors are script line IDs, never seconds. Exit 1 on any FAIL.
"""
import argparse, json, re, sys
ANCHOR = re.compile(r"^(P\d+[a-z]?|B\d+-\d+[a-z]?|JN\d+|S\d+)([+-]\d+(?:\.\d+)?)?$")
KINDS = {"SFX", "BED", "HENING"}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cues", required=True)
    a = ap.parse_args()
    cues = json.loads(open(a.cues, encoding="utf-8").read())
    if not isinstance(cues, list) or not cues:
        print("FAIL: cue list is empty or not a list"); return 1
    fails, seen, sfx_seconds = [], set(), []
    for i, c in enumerate(cues):
        tag = f"cue[{i}]"
        if not isinstance(c, dict):
            fails.append(f"{tag}: not an object"); continue
        anchor, kind = str(c.get("anchor", "")), str(c.get("kind", "")).upper()
        if not ANCHOR.match(anchor):
            fails.append(f"{tag}: anchor {anchor!r} is not a script line ID + offset")
        if kind not in KINDS:
            fails.append(f"{tag}: kind {kind!r} not in {sorted(KINDS)}")
        if not str(c.get("trigger", "")).strip():
            fails.append(f"{tag}: no beat trigger recorded")
        if not str(c.get("description", "")).strip():
            fails.append(f"{tag}: no one-sentence sound description")
        key = (anchor, kind)
        if key in seen:
            fails.append(f"{tag}: duplicate anchor+kind {key}")
        seen.add(key)
        if kind == "HENING" and not (isinstance(c.get("duration_s"), (int, float)) and c["duration_s"] > 0):
            fails.append(f"{tag}: HENING cue without a positive duration_s")
        if kind == "SFX" and isinstance(c.get("seconds"), (int, float)):
            sfx_seconds.append(float(c["seconds"]))
    if sfx_seconds:
        sfx_seconds.sort()
        for x, y in zip(sfx_seconds, sfx_seconds[1:]):
            if y - x < 5:
                print(f"READ [TEST density]: SFX at {x:.1f}s and {y:.1f}s are <5s apart")
        span_min = max(sfx_seconds[-1] - sfx_seconds[0], 1) / 60
        rate = len(sfx_seconds) / span_min
        print(f"READ [TEST density]: {len(sfx_seconds)} timed SFX, {rate:.1f}/min over span")
        if rate > 6:
            print("READ [TEST density]: above 6/minute cap")
    else:
        print(f"READ: {len(cues)} cues, no seconds supplied; density reported, not judged")
    impacts = [c for c in cues if isinstance(c, dict) and "impact" in str(c.get("description","")).lower()]
    if impacts:
        print(f"READ [TEST beegnyc]: {len(impacts)} impact cue(s); if every beat is an impact, none is")
    for f in fails:
        print("FAIL:", f)
    print(f"{'FAIL' if fails else 'PASS'}: {len(fails)} fail(s), {len(cues)} cue(s)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
