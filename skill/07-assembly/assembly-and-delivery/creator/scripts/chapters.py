#!/usr/bin/env python3
"""Chapters from act/block onsets in the assembly manifest.

Rule (assembly-rules.md, Chapters): per act, per block when needed,
first chapter 00:00, timestamps from final-file onsets and verified
against the final file in review-qc. Manifest order is authoritative:
an act without blocks, out-of-order onsets, or two onsets in the same
second are FAIL (exit 1), never silently sorted/skipped. With
--file, onsets must lie inside the final file's duration (ffprobe).
Exit 0 ok, 1 invalid chapter list, 2 cannot run.
"""
import argparse, json, pathlib, subprocess, sys


def fmt(s):
    s = int(round(s))
    h, s = divmod(s, 3600)
    m, s = divmod(s, 60)
    return f"{h:02d}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def onset_blok(b):
    try:
        return float(b["onset_s"])
    except (KeyError, TypeError, ValueError):
        sys.exit(f"block {b.get('id', '?')}: onset_s missing or not a number")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--per-block", action="store_true")
    ap.add_argument("--file", help="final file; onsets checked vs duration")
    a = ap.parse_args()
    try:
        man = json.loads(pathlib.Path(a.manifest).read_text(encoding="utf-8"))
    except Exception as e:
        print(f"cannot read manifest: {e}")
        return 2
    chapters = []
    for act in man.get("acts", []):
        blocks = act.get("blocks", [])
        if not blocks:
            print(f"act {act.get('id','?')} has no blocks")
            return 1
        if a.per_block:
            for b in blocks:
                chapters.append((onset_blok(b),
                                 b.get("chapter_title") or b.get("heading", b["id"])))
        else:
            chapters.append((onset_blok(blocks[0]),
                             act.get("chapter_title") or act.get("title", act["id"])))
    if not chapters:
        print("no chapters: manifest has no acts/blocks")
        return 1
    if chapters[0][0] != 0.0:
        print(f"first chapter onset {chapters[0][0]} != 0 (00:00 required)")
        return 1
    for i in range(1, len(chapters)):
        if chapters[i][0] <= chapters[i - 1][0]:
            print("chapter onsets not strictly increasing "
                  "(manifest order kept; not re-sorted)")
            return 1
        if fmt(chapters[i][0]) == fmt(chapters[i - 1][0]):
            print("two chapter onsets in the same second")
            return 1
    if a.file:
        try:
            r = subprocess.run(
                ["ffprobe", "-v", "error", "-show_entries",
                 "format=duration", "-of", "json", a.file],
                capture_output=True, text=True, encoding="utf-8")
        except FileNotFoundError:
            print("cannot run: ffprobe missing")
            return 2
        if r.returncode != 0:
            print("cannot run: ffprobe failed on --file")
            return 2
        dur = float(json.loads(r.stdout)["format"]["duration"])
        if chapters[-1][0] >= dur:
            print(f"last chapter onset {chapters[-1][0]} >= "
                  f"file duration {dur:.2f}")
            return 1
    for onset, title in chapters:
        print(f"{fmt(onset)} {title}")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
