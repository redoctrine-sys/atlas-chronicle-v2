#!/usr/bin/env python3
"""G-SYNC binding measurement.

Input JSON: {"vo_lines": [{"id": str, "text": str, "onset_s": n,
                            "end_s": n}],
             "bindings": [{"id": str, "line_id": str,
                           "trigger_word": str, "visual_onset_s": n,
                           "word_onset_s": n, "estimated": bool}],
             "subtitle_cues": [{"id": str, "line_id": str,
                                "start_s": n, "end_s": n,
                                "text": str (required; split cues join in order)}]}
word_onset_s is required: a missing word onset is NOT MEASURED,
never silently replaced by the line onset. Estimated timing is
declared per binding and WARNs. Bindings and cues must be
non-empty. FAIL: dead anchor, trigger absent, cue overlap, cue
text differing from its VO line. WARN [TEST]: delta outside
0..0.3s, estimated timing. Exit 0 pass, 1 FAIL, 2 cannot run,
3 INCOMPLETE/NOT MEASURED (any planned visual onset: delta not
measured, never PASS).

Subtitle coverage [LOCKED]: every VO line carries at least one cue
inside its own onset_s..end_s range, and every cue lies inside its
line's range. The only exception is a quote-card line
(quote_card: true, or burn_in: false as in 07-assembly), whose
burned-in subtitle hides while the card shows; a cue declared for
such a line is still range-checked. A line without a measured
onset/end is NOT MEASURED and FAILs.
"""
import argparse
import json
import math
import re
import sys


def num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) \
        and math.isfinite(v)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sync", required=True)
    args = ap.parse_args()
    try:
        with open(args.sync, encoding="utf-8") as fh:
            data = json.load(fh)
        lines = {ln["id"]: ln for ln in data["vo_lines"]}
        if len(lines) != len(data["vo_lines"]):
            raise ValueError("duplicate VO line ids")
        bindings = data["bindings"]
        cues = data["subtitle_cues"]
        if not isinstance(bindings, list) or not isinstance(cues, list):
            raise ValueError("bindings/cues must be lists")
        if not lines or not bindings or not cues:
            raise ValueError("vo_lines/bindings/subtitle_cues non-empty")
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR cannot read sync data: {exc}")
        return 2

    fails, warns, incomplete = [], [], []
    for b in bindings:
        if not isinstance(b, dict):
            fails.append("unreadable binding: NOT MEASURED")
            continue
        bid = b.get("id") or "<no id>"
        lid = b.get("line_id")
        line = lines.get(lid) if isinstance(lid, (str, int)) else None
        if line is None:
            fails.append(f"{bid}: dead VO line anchor {b.get('line_id')!r}")
            continue
        trigger = str(b.get("trigger_word") or "").strip()
        text = str(line.get("text") or "")
        if not trigger or not re.search(
                r"(?<!\w)" + re.escape(trigger) + r"(?!\w)", text, re.I):
            fails.append(f"{bid}: trigger word {trigger!r} absent from "
                         f"line {line['id']}")
            continue
        if not num(b.get("visual_onset_s")) or not num(b.get("word_onset_s")):
            fails.append(f"{bid}: word/visual onset missing: NOT MEASURED "
                         "(line onset is not a substitute)")
            continue
        delta = b["visual_onset_s"] - b["word_onset_s"]
        if b.get("visual_onset_source") not in ("planned", "rendered"):
            fails.append(f"{bid}: visual_onset_source must be planned|rendered, "
                         f"got {b.get('visual_onset_source')!r}: NOT MEASURED")
        elif b.get("visual_onset_source") == "planned":
            incomplete.append(f"{bid}: visual onset is planned (= word onset), "
                              "delta NOT MEASURED until a rendered onset exists")
        elif delta < 0 or delta > 0.3:
            warns.append(f"{bid}: visual delta {delta:+.3f}s vs trigger "
                         "word [TEST 0..0.3s]")
        for obj in (b, line):
            if "estimated" in obj and not isinstance(obj["estimated"], bool):
                fails.append(f"{bid}: estimated not boolean: NOT MEASURED")
        if b.get("estimated") is True or line.get("estimated") is True:
            warns.append(f"{bid}: word timing estimated, not measured")

    # line time ranges must be measured before coverage can pass
    for ln in lines.values():
        if not num(ln.get("onset_s")) or not num(ln.get("end_s")) \
                or ln["end_s"] <= ln["onset_s"]:
            fails.append(f"{ln['id']}: VO line onset/end missing or "
                         "invalid: NOT MEASURED")
        for flag in ("quote_card", "burn_in"):
            if flag in ln and not isinstance(ln[flag], bool):
                fails.append(f"{ln['id']}: {flag} not boolean: "
                             "NOT MEASURED")

    spans = []
    cued = set()
    cue_texts = {}  # line_id -> [(start, text)] split cues join in order
    for c in cues:
        if not isinstance(c, dict):
            fails.append("unreadable cue: NOT MEASURED")
            continue
        cid = c.get("id") or "<no id>"
        lid = c.get("line_id")
        line = lines.get(lid) if isinstance(lid, (str, int)) else None
        if line is None:
            fails.append(f"{cid}: subtitle cue dead anchor "
                         f"{c.get('line_id')!r}")
        elif not isinstance(c.get("text"), str) or not c["text"].strip():
            fails.append(f"{cid}: cue text missing: NOT MEASURED "
                         "(subtitle text is required, never assumed)")
        if not num(c.get("start_s")) or not num(c.get("end_s")) \
                or c["end_s"] <= c["start_s"]:
            fails.append(f"{cid}: bad cue span")
            continue
        spans.append((c["start_s"], c["end_s"], cid))
        if line is not None and isinstance(c.get("text"), str):
            cue_texts.setdefault(line["id"], []).append(
                (c["start_s"], c["text"]))
        if line is not None and num(line.get("onset_s")) \
                and num(line.get("end_s")):
            if c["start_s"] < line["onset_s"] - 0.001 \
                    or c["end_s"] > line["end_s"] + 0.001:
                fails.append(f"{cid}: subtitle cue outside its VO "
                             f"line time range ({line['id']} "
                             f"{line['onset_s']}..{line['end_s']}s)")
            else:
                cued.add(line["id"])
    for lid, parts in cue_texts.items():
        joined = " ".join(t.strip() for _, t in sorted(parts))
        if joined != str(lines[lid].get("text") or "").strip():
            fails.append(f"{lid}: joined cue text differs from locked VO line")
    for ln in lines.values():
        if ln["id"] in cued:
            continue
        if ln.get("quote_card") is True or ln.get("burn_in") is False:
            continue  # quote card hides the burned-in subtitle
        fails.append(f"{ln['id']}: VO line without subtitle cue in "
                     "its time range")
    spans.sort(key=lambda s: (s[0], s[1]))
    for (s1, e1, i1), (s2, _e2, i2) in zip(spans, spans[1:]):
        if s2 < e1:
            fails.append(f"subtitle cues overlap: {i1} x {i2}")

    for msg in warns:
        print(f"WARN {msg}")
    for msg in incomplete:
        print(f"NOT MEASURED {msg}")
    for msg in fails:
        print(f"FAIL {msg}")
    verdict = "FAIL" if fails else "INCOMPLETE" if incomplete else "PASS"
    print(f"{verdict} bindings={len(bindings)} "
          f"cues={len(cues)} warns={len(warns)} incomplete={len(incomplete)}")
    return 1 if fails else 3 if incomplete else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
