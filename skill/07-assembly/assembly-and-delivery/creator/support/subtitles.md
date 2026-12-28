# Subtitles from locked VO text — procedure

Cue rules, timing rules and exceptions live in
`../assembly-rules.md` (Subtitles) — pointed to here, never
restated. This file is only how the files are produced.
Burn-in subtitle pemiliknya assembly 07 [LOCKED Skipper
2026-12-28 07:03 "Kunci kelimanya sesuai saranmu" vonis 3]:
manifest `subtitle_dibakar_di: "07-assembly"`, segmen masuk
05 bersih subtitle (`subtitle_terbakar: false`, `true` hanya
pratinjau `mode_uji: true`); fps ep2+ 24 (vonis 1,
`model_30s.FPS_KANONIK`). Gate: `manifest_check.py` +
`assembly_qc.py` item lima-vonis. Synthesis
2026-12-25: subtitle text is born from the locked script + VO
manifest (pysubs2/libass pattern), never from ASR.

## Inputs

- Assembly manifest lines: `id`, `text` (locked VO text exactly,
  canonical spelling), final `onset_s`, `duration_s`, optional
  `kata_ts` word timestamps (`{kata,i,mulai_s,selesai_s,ts_sumber}`
  per the 02 contract), optional `"burn_in": false` (quote card:
  SRT-only, only while the line interval overlaps the block's quote
  `fase` — the builder FAILs it anywhere else, and manifest_check
  requires the quote text to match a script [QUOTE] entry),
  `subtitle_names` for names never to split (multi-word names
  protected as one unit).
- Locked format file (`format_file` in the manifest) carrying the
  plaque style under `subtitles`: `font`, `font_size`, `text_color`
  and `plaque_color` as `#RRGGBB`, `outline_px`, `margin_lr_px`,
  `margin_v_px`, `alignment`. Geometry's home is the visual stage
  (05); assembly reads it, never invents it. Missing/incomplete
  format = builder exit 2, no silent defaults, no style numbers in
  the script. Fonts come from the episode font folder (`fontsdir=`
  at burn-in), never a silent system fallback.

## Outputs

- `subs.ass` — styled plaque cues for burn-in via libass (`ass=`
  filter, `fontsdir=` pointing at the episode fonts). ASS colours
  are written in BGR order (`&HAABBGGRR`); `OutlineColour` carries
  the plaque colour because BorderStyle 3 draws the box in it.
- `subs.srt` (and VTT when needed) — plain sidecar for upload,
  complete even where the burn-in hides (`burn_in: false` lines).

Kartu detik tetap `lines[].subtitle_kartu[{teks, mulai_detik,
selesai_detik}]` dari 04 dibawa manifest line dan dipakai
verbatim (ASS+SRT dari kartu sama, tidak dihitung ulang bobot
teks); teks gabungan kartu wajib == teks baris. `output.fps/
width/height` wajib di manifest — builder tanpa default senyap
(exit 2). Burn-in sesudah concat oleh `assemble_ep2.py` 07.

## Generation

`creator/scripts/build_subtitles.py` (stdlib only) reads the
assembly manifest and writes ASS + SRT from the same cue list so
the two can never drift; cue constants are shared with review-qc
via `creator/scripts/cue_rules.py`. Implemented in the builder
(not just claimed): clause-boundary splitting, punctuation
preference, no preposition/article-ending cue (verb–object
breaks are a manual check — the builder only knows its
preposition/article/conjunction list), no line
under 2 words, em dash kept or replaced by a comma, multi-word
names never split, minimum/maximum cue duration, characters/second
(including zero-duration lines), 2-frame gap inside and between
lines, `kata_ts` anchoring sub-cue starts to real word onsets
(proportional-by-characters otherwise, animatic-grade), and
`burn_in: false` lines excluded from the ASS only. Violations exit
1 with the line ID; the files are still written for inspection.

```bash
python3 -I creator/scripts/build_subtitles.py \
  --manifest assembly-manifest.json --ass subs.ass --srt subs.srt
```

## Checks handed to review-qc

`review-qc/scripts/assembly_qc.py --srt subs.srt --ass subs.ass
--manifest assembly-manifest.json --script <locked script>
--burnin-evidence evidence/` reports cue limits, empty/malformed
SRT, per-line cue timing against manifest `onset_s`/`duration_s`,
SRT text against the manifest, manifest text/order +
`script_sha256` against the locked script, ASS dialogue text
against the burn-in lines, and frame evidence per block. Without
`--script`, `--ass`, or `--burnin-evidence` those items are NOT
MEASURED (exit 3), never silently PASS. The checklist item is in
`review-qc/review-checklist.md`.
