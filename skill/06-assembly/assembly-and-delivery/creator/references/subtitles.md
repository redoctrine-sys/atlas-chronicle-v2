# Subtitles from locked VO text — procedure

Cue rules, timing rules and exceptions live in
`../assembly-rules.md` (Subtitles). This file is only how the files
are produced. Synthesis 2026-12-25: subtitle text is born from the
locked script + VO manifest (pysubs2/libass pattern), never from ASR;
ASR is a review-qc ear only.

## Inputs

- Assembly manifest lines: `id`, `text` (locked VO text exactly,
  canonical spelling), final `onset_s`, `duration_s`; `kata_ts` word
  timestamps when the VO manifest carries them.
- Locked format file for the plaque style (font, size, position);
  fonts from the episode font folder.

## Outputs

- `subs.ass` — styled plaque cues for burn-in via libass
  (`ass=` filter, `fontsdir=` pointing at the episode fonts).
- `subs.srt` (and VTT when needed) — plain sidecar for upload,
  complete even where the burn-in hides (quote cards).

## Generation

`creator/scripts/build_subtitles.py` (stdlib only, no dependency)
reads the assembly manifest, splits each line into cues under the
assembly-rules limits, and writes ASS + SRT from the same cue list so
the two can never drift. Splitting honours: sentence/clause
boundaries first, punctuation preferred, no verb–object or
preposition–object break, no line under 2 words, em dash kept or
replaced by a comma, names never split (a name list may be passed
with `--names`). Cue timing: line onset to onset+duration, split
proportionally by characters across sub-cues, 2-frame gap enforced
at the manifest fps; `kata_ts`, when present, anchors sub-cue starts
to real word onsets.

```bash
python3 -I creator/scripts/build_subtitles.py \
  --manifest assembly-manifest.json --ass subs.ass --srt subs.srt \
  --font "Alegreya" --font-size 24
```

Font size/position arguments must come from the locked format file,
not from taste; the defaults in the script are placeholders that the
pre-assembly gate replaces with locked values and records in the log.

## Checks handed to review-qc

Cue count, max characters/line, lines/cue, characters/second, cue
durations, em-dash survival, sub-2-word lines, and text equality
against the locked script — `review-qc/scripts/assembly_qc.py
--srt subs.srt --manifest assembly-manifest.json` reports these;
the checklist item is in `review-qc/review-checklist.md`.
