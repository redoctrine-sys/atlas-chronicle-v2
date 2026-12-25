#!/usr/bin/env python3
"""Chapters from act/block onsets in the assembly manifest.

Rule (assembly-rules.md, Chapters): per act, per block when needed,
first chapter 00:00, timestamps from final-file onsets and verified
against the final file in review-qc. This script only formats.
Exit 0 ok, 1 invalid chapter list, 2 cannot run.
"""
import argparse, json, pathlib, sys


def fmt(s):
    s = int(round(s)); h, s = divmod(s, 3600); m, s = divmod(s, 60)
    return f"{h:02d}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--per-block", action="store_true")
    a = ap.parse_args()
    try:
        man = json.loads(pathlib.Path(a.manifest).read_text())
    except Exception as e:
        print(f"cannot read manifest: {e}"); return 2
    chapters = []
    for act in man.get("acts", []):
        blocks = act.get("blocks", [])
        if not blocks:
            continue
        if a.per_block:
            for b in blocks:
                chapters.append((float(b["onset_s"]),
                                 b.get("chapter_title") or b.get("heading", b["id"])))
        else:
            chapters.append((float(blocks[0]["onset_s"]),
                             act.get("chapter_title") or act.get("title", act["id"])))
    if not chapters:
        print("no chapters: manifest has no acts/blocks"); return 1
    chapters.sort()
    if chapters[0][0] != 0.0:
        print(f"first chapter onset {chapters[0][0]} != 0 (00:00 required)")
        return 1
    if any(chapters[i][0] <= chapters[i - 1][0] for i in range(1, len(chapters))):
        print("chapter onsets not strictly increasing"); return 1
    for onset, title in chapters:
        print(f"{fmt(onset)} {title}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
