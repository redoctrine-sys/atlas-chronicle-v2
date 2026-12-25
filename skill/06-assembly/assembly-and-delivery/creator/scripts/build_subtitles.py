#!/usr/bin/env python3
"""Build ASS (burn-in) + SRT (sidecar) cues from an assembly manifest.

Text is the locked VO text exactly; never ASR. Cue limits come from
creator/assembly-rules.md (Subtitles): <=42 chars/line, <=2 lines,
<=20 chars/s, 1.0-7 s per cue, 2-frame gap, no line under 2 words,
em dash kept or replaced by a comma, names never split.
Stdlib only. Exit 0 ok, 1 cue-rule violation, 2 cannot run.
"""
import argparse, json, pathlib, re, sys

MAX_CHARS, MAX_LINES, MAX_CPS = 42, 2, 20.0
MIN_DUR, MAX_DUR = 1.0, 7.0
PREP = {"of", "to", "in", "on", "at", "for", "with", "from", "by", "the", "a", "an"}


def wrap(words, names):
    """Greedy wrap into <=MAX_LINES lines of <=MAX_CHARS, lower line longer."""
    lines, cur = [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if len(trial) <= MAX_CHARS or not cur:
            cur = trial
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    if len(lines) == 2 and len(lines[0]) > len(lines[1]):
        # rebalance: move last word of upper line down if legal
        up = lines[0].split()
        if len(up) > 2 and len(lines[1]) + 1 + len(up[-1]) <= MAX_CHARS \
                and up[-1].strip(",.;:") not in names:
            lines = [" ".join(up[:-1]), up[-1] + " " + lines[1]]
    return lines


def split_cues(text, names):
    """Split one VO line into cue texts honouring clause boundaries."""
    text = text.replace(" — ", ", ").replace("—", ", ").strip()
    parts = re.split(r"(?<=[.;:!?])\s+|(?<=,)\s+", text)
    chunks, cur = [], ""
    for p in parts:
        trial = f"{cur} {p}".strip()
        if len(trial) <= MAX_CHARS * MAX_LINES or not cur:
            cur = trial
        else:
            chunks.append(cur); cur = p
    if cur:
        chunks.append(cur)
    cues = []
    for c in chunks:  # hard-split overlong chunks at word boundaries
        words = c.split()
        while len(" ".join(words)) > MAX_CHARS * MAX_LINES:
            take, n = [], 0
            for w in words:
                if n + len(w) + 1 > MAX_CHARS * MAX_LINES and take:
                    break
                take.append(w); n += len(w) + 1
            # avoid ending on a preposition/article or splitting a name
            while len(take) > 2 and (take[-1].strip(",.;:").lower() in PREP
                                     or take[-1].strip(",.;:") in names):
                take.pop()
            cues.append(" ".join(take)); words = words[len(take):]
        if words:
            cues.append(" ".join(words))
    # merge a trailing sub-2-word cue into the previous one
    if len(cues) > 1 and len(cues[-1].split()) < 2:
        cues[-2] = cues[-2] + " " + cues[-1]; cues.pop()
    return cues


def ts_srt(s):
    ms = int(round(s * 1000)); h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000); sec, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{sec:02d},{ms:03d}"


def ts_ass(s):
    cs = int(round(s * 100)); h, cs = divmod(cs, 360000)
    m, cs = divmod(cs, 6000); sec, cs = divmod(cs, 100)
    return f"{h}:{m:02d}:{sec:02d}.{cs:02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--ass", required=True)
    ap.add_argument("--srt", required=True)
    ap.add_argument("--font", default="Alegreya")
    ap.add_argument("--font-size", type=int, default=24)
    ap.add_argument("--names", default="", help="comma-separated names never to split")
    a = ap.parse_args()
    try:
        man = json.loads(pathlib.Path(a.manifest).read_text())
    except Exception as e:
        print(f"cannot read manifest: {e}"); return 2
    fps = man.get("output", {}).get("fps", 30)
    gap = 2.0 / fps
    names = {n.strip() for n in a.names.split(",") if n.strip()}
    cues, problems = [], []
    for act in man.get("acts", []):
        for block in act.get("blocks", []):
            for line in block.get("lines", []):
                texts = split_cues(line["text"], names)
                start, dur = float(line["onset_s"]), float(line["duration_s"])
                total = sum(len(t) for t in texts) or 1
                t = start
                for i, txt in enumerate(texts):
                    d = dur * len(txt) / total
                    end = start + dur if i == len(texts) - 1 else t + d - gap
                    lines = wrap(txt.split(), names)
                    if len(lines) > MAX_LINES or any(len(x) > MAX_CHARS for x in lines):
                        problems.append(f"{line['id']}: cue over limit: {txt!r}")
                    if any(len(x.split()) < 2 for x in lines):
                        problems.append(f"{line['id']}: line under 2 words: {lines}")
                    if end - t > MAX_DUR:
                        problems.append(f"{line['id']}: cue {end-t:.2f}s > {MAX_DUR}s")
                    if (end - t) > 0 and len(txt) / (end - t) > MAX_CPS:
                        problems.append(f"{line['id']}: {len(txt)/(end-t):.1f} cps > {MAX_CPS}")
                    cues.append((t, end, lines))
                    t = end + gap
    cues.sort()
    srt = "\n".join(f"{i}\n{ts_srt(s)} --> {ts_srt(e)}\n" + "\n".join(ls) + "\n"
                    for i, (s, e, ls) in enumerate(cues, 1))
    pathlib.Path(a.srt).write_text(srt)
    ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1920", "PlayResY: 1080", "",
           "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, BackColour, Bold, "
           "BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV",
           f"Style: Plaque,{a.font},{a.font_size},&H00262626,&H00E8DCC0,0,3,6,0,2,40,40,51",
           "", "[Events]",
           "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    ass += [f"Dialogue: 0,{ts_ass(s)},{ts_ass(e)},Plaque,,0,0,0,,"
            + "\\N".join(ls) for s, e, ls in cues]
    pathlib.Path(a.ass).write_text("\n".join(ass) + "\n")
    print(f"{len(cues)} cues -> {a.ass}, {a.srt}")
    for p in problems:
        print("VIOLATION", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
