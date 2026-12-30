#!/usr/bin/env python3
"""G-EFFECT declaration check.

Input JSON: {"effects": [{"id": str, "kind": str,
  "trigger_word": str, "duration_s": number, "data": {...},
  "easing": str (optional), "alasan_durasi": str (optional),
  "beat": str (optional), "large": bool (optional)}]}
FAIL (data integrity / false claim): unknown kind, missing trigger
word, missing/empty driving data, non-positive duration.
WARN [TEST]: linear easing, duration far from token without
alasan_durasi, two large effects in one beat.
Exit 0 pass (WARN allowed), 1 FAIL, 2 cannot run.
"""
import argparse
import json
import math
import sys

TOKENS = {  # [TEST 2026-12-24] duration tokens, seconds
    "label-stagger": 0.25, "pin-drop": 0.45, "leader-grow": 0.6,
    "wash-reveal": 1.6, "route-draw": 1.6, "arrow-grow": 1.6,
    "split": 2.0, "merge": 2.0, "border-morph": 2.0,
}
KINDS = set(TOKENS) | {
    "hatch-grow", "dim", "border-chase", "trail-fade",
    "contact-pop", "container-fill", "highlight", "counter",
    "waterfall",
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--effects", required=True)
    args = ap.parse_args()
    try:
        with open(args.effects, encoding="utf-8") as fh:
            effects = json.load(fh)["effects"]
        if not isinstance(effects, list) or not effects:
            raise ValueError("effects must be a non-empty list")
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR cannot read effects: {exc}")
        return 2

    fails, warns = [], []
    large_by_beat = {}
    for e in effects:
        if not isinstance(e, dict):
            fails.append("unreadable effect: NOT MEASURED")
            continue
        eid = e.get("id") or "<no id>"
        kind = e.get("kind")
        if not isinstance(kind, str) or kind not in KINDS:
            fails.append(f"{eid}: unknown effect kind {kind!r}")
            continue
        if not str(e.get("trigger_word") or "").strip():
            fails.append(f"{eid}: effect without trigger word")
        data = e.get("data")
        if not isinstance(data, dict) or not data or \
                any(v is None or (isinstance(v, str) and not v.strip())
                    or (isinstance(v, (list, dict)) and not v)
                    for v in data.values()):
            fails.append(f"{eid}: effect without driving data "
                         "(null/empty values do not count)")
        if kind == "contact-pop":
            warns.append(f"{eid}: contact-pop [NOT IN ENGINE] in beat "
                         "path until connected + verdicted")
        dur = e.get("duration_s")
        if not isinstance(dur, (int, float)) or not math.isfinite(dur) or dur <= 0:
            fails.append(f"{eid}: bad duration {dur!r}")
        elif kind in TOKENS and not e.get("alasan_durasi"):
            ratio = dur / TOKENS[kind]
            if ratio < 0.4 or ratio > 2.5:
                warns.append(f"{eid}: duration {dur}s is {ratio:.2f}x token "
                             f"{TOKENS[kind]}s without alasan_durasi [TEST]")
        if str(e.get("easing") or "").lower() == "linear":
            warns.append(f"{eid}: linear easing [TEST tells]")
        if e.get("large") and e.get("beat"):
            large_by_beat.setdefault(str(e["beat"]), []).append(eid)
    for beat, ids in large_by_beat.items():
        if len(ids) > 1:
            warns.append(f"beat {beat}: two large effects {ids} [TEST tells]")

    for msg in warns:
        print(f"WARN {msg}")
    for msg in fails:
        print(f"FAIL {msg}")
    print(f"{'FAIL' if fails else 'PASS'} effects={len(effects)} "
          f"warns={len(warns)}")
    return 1 if fails else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
