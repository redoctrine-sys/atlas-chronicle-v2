#!/usr/bin/env python3
"""G-STATE sequence check.

Input JSON: {"states": [{"id": str, "kind": "map|still|data-sheet|rel|quote",
  "block": str, "act_boundary": bool, "heaviest": bool,
  "quote_hold_s": 7.0,
  "silence_s": number (optional), "quote_verified": bool (quote only)}]}
FAIL: unknown kind, missing block, block change without an
intervening rel state, quote away from an act boundary, quote
unverified or hold other than 7s, silence other than exactly 3s
or away from boundary/heaviest, mistyped flags, empty sequence.
WARN [TEST]: rel -> data-sheet (block-opening verdict pending).
Exit 0 pass (WARN allowed), 1 FAIL, 2 cannot run. Quote at heaviest
punch only = [TEST pending Skipper] WARN, never holds the gate.
"""
import argparse
import json
import math
import sys

KINDS = {"map", "still", "data-sheet", "rel", "quote"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--states", required=True)
    args = ap.parse_args()
    try:
        with open(args.states, encoding="utf-8") as fh:
            states = json.load(fh)["states"]
        if not isinstance(states, list) or not states:
            raise ValueError("states must be a non-empty list")
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR cannot read states: {exc}")
        return 2

    fails, warns = [], []
    prev_block = None          # block of last non-rel state
    rel_since = False          # rel seen since that state
    prev_kind = None
    for st in states:
        if not isinstance(st, dict):
            fails.append("unreadable state: NOT MEASURED")
            continue
        sid = st.get("id") or "<no id>"
        kind = st.get("kind")
        if not isinstance(kind, str) or kind not in KINDS:
            fails.append(f"{sid}: unknown state kind {kind!r}")
            continue
        block = st.get("block")
        if not block:
            fails.append(f"{sid}: state without block: NOT MEASURED")
            continue
        for flag in ("act_boundary", "heaviest", "quote_verified"):
            if flag in st and not isinstance(st[flag], bool):
                fails.append(f"{sid}: flag {flag} not boolean")
        if prev_kind == "rel" and kind == "data-sheet":
            warns.append(f"{sid}: rel -> data-sheet; block-opening "
                         "verdict pending [TEST]")
        prev_kind = kind
        if kind == "rel":
            rel_since = True
        else:
            if block is not None and prev_block is not None \
                    and block != prev_block and not rel_since:
                fails.append(f"{sid}: block change {prev_block}->{block} "
                             "without Rel transition")
            if block is not None:
                prev_block = block
            rel_since = False
        boundary = st.get("act_boundary") is True
        heaviest = st.get("heaviest") is True
        if kind == "quote":
            if not boundary and heaviest:
                warns.append(f"{sid}: quote at heaviest punch only — "
                             "placement [TEST pending Skipper], WARN not held")
            elif not boundary:
                fails.append(f"{sid}: quote away from act boundary")
            if st.get("quote_verified") is not True:
                fails.append(f"{sid}: unverified quote on screen")
            hold = st.get("quote_hold_s")
            if not isinstance(hold, (int, float)) \
                    or isinstance(hold, bool) or not math.isfinite(hold) \
                    or abs(hold - 7.0) > 0.05:
                fails.append(f"{sid}: quote hold {hold!r} != locked 7s")
        silence = st.get("silence_s") or 0
        if not isinstance(silence, (int, float)) or isinstance(silence, bool) or not math.isfinite(silence) \
                or silence < 0:
            fails.append(f"{sid}: bad silence_s {silence!r}")
        elif silence > 0 and not (boundary or heaviest):
            fails.append(f"{sid}: silence {silence}s away from "
                         "boundary/heaviest punch")
        elif silence > 0 and abs(silence - 3.0) > 0.05:
            fails.append(f"{sid}: silence {silence}s != locked 3s")

    for msg in warns:
        print(f"WARN {msg}")
    for msg in fails:
        print(f"FAIL {msg}")
    print(f"{'FAIL' if fails else 'PASS'} states={len(states)} "
          f"violations={len(fails)} warns={len(warns)}")
    return 1 if fails else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
