---
name: assembly-and-delivery
description: "Assemble an Atlas episode from locked inputs: per-line VO placed per block from the manifest, Rel Fullscreen block transitions, burned-in plaque subtitles, final mix and master loudness, FINAL/ANIMATIC asset gate, chapters from the final file, and the Unlisted-first delivery package. Owns the master loudness number."
---

# assembly-and-delivery

Two lanes (Skipper, 2026-12-25):

- **Creator** — assembling: `creator/assembly-rules.md` (the single
  canonical home for assembly rules), `creator/support/`
  (declarative manifest + FFmpeg commands, subtitles, open-source
  synthesis, beegnyc [TEST] creator clusters, superseded), and
  `creator/scripts/` (`build_subtitles.py`, `chapters.py`,
  `cue_rules.py` shared cue constants).
- **Review/QC** — proving the assembly:
  `review-qc/review-checklist.md` (gate G-ASSEMBLY),
  `review-qc/support/` (recurring defects, beegnyc [TEST] review
  clusters), and `review-qc/scripts/` (`manifest_check.py`
  pre-assembly validator, `assembly_qc.py` technical QC).

This file holds only procedure and gates; rules and numbers are not
copied here — they live in `creator/assembly-rules.md`.

## Inputs and outputs

- In: shot plan JSON with script sha256 (`04-shot-plan`), locked
  script, VO manifest with real per-line WAV files
  (`02-voice-over`), combined per-unit image manifest, BGM/SFX
  decision document + `cues.json` + credits manifest (`06-audio`),
  gate-passed stills/panels/maps (`05-video-creator`), Rel
  Fullscreen inputs, description + credit-card texts for attribution
  placement. Assembly consumes these; it never re-times VO,
  re-decides music, or patches visuals with overlays.
- Out: master file (FINAL or ANIMATIC, labelled as such) plus its
  `assembly_qc.py` report, handed to `08-qc/video-qa` (G-VIDEO-QA)
  before any SIAP TINJAU claim; burned-in subtitles plus SRT/VTT
  sidecars, closing credit card, chapters, description draft,
  review sheet and render log — the morning package at status
  SIAP TINJAU (ready for Skipper review) only after 08-qc
  G-VIDEO-QA, then Unlisted upload only on Skipper's order.
- Not here: script, VO recording, shot planning, map/still creation,
  music/SFX choice, title/thumbnail rules (03-raw-asset/rel-thumbnail),
  visual QC verdicts (08). Assembly rejects failed inputs back to their owner stage.

## Procedure

0. Check the render hold first (see rules): ep2+ FINAL /
   episode-penuh only with a written Skipper order file
   (`--skipper-order {tanggal,kutipan}`); ANIMATIC/UJI clips
   labelled may proceed. Executor ep2+:
   `creator/scripts/assemble_ep2.py` (via
   `assemble_full_episode.py --episode >=2`), manifest single
   render input with `segments[]`; ep1 legacy separate.
1. Build the declarative assembly manifest
   (`creator/support/manifest-and-ffmpeg.md`) from the combined
   per-unit manifest + VO manifest; it is the single render input.
   Log every external command verbatim.
2. Pre-assembly gate on the manifest just built:
   `review-qc/scripts/manifest_check.py
   --manifest assembly-manifest.json --script <locked script>
   --vo-manifest vo-manifest.json --description description.txt
   --credit-card credit-card.txt` (add `--final` for FINAL:
   completeness, fallback 0, text/order/directed pauses == locked
   script via the official 02 parser, blocks == script headings,
   Rel five inputs, kata_ts per word, VO binding, every used
   BGM/SFX/room-tone asset judged by 06's ledger_check.py in both
   ledger and catalog shapes, attribution in two places; `--final`
   also runs the upstream checkers itself on the manifest's
   `gate_inputs`, "belum lengkap" when inputs are missing). Exit 1 =
   refuse to start, return to the owning stage; exit 3 = NOT
   MEASURED, gate not passed.
3. Assemble per block: VO lines placed from the manifest (JN lines
   are ordinary lines, spoken over rail movement), Rel Fullscreen
   at every block transition with its timed `fase`, stills/panels/
   data sheets per the combined manifest.
4. Subtitles from locked VO text (`creator/scripts/build_subtitles.py`
   -> ASS for burn-in + SRT sidecar); timing from final onsets,
   plaque style from the locked format file.
5. Burn subtitles in, then final mix and master loudness per
   `creator/assembly-rules.md` (one episode gain + limiter,
   re-measure the encoded file); mux from the burned file, never
   from the unburned join. Apply the FINAL/ANIMATIC asset gate
   before naming the output.
6. Chapters from block onsets of the final file
   (`creator/scripts/chapters.py --file <final>`), jump-verified.
7. Gate G-ASSEMBLY (`review-qc/review-checklist.md`) including
   `assembly_qc.py` with `--detect --srt --ass --manifest --script
   --segments --burnin-evidence <frame dir> --description
   --credit-card --report assembly-qc-report.txt`; expectations
   come from the manifest output, burn-in without frame evidence
   and attribution without both texts are NOT MEASURED (exit 3),
   never a pass. FINAL also requires the G-AUDIO-B pointer
   (06-owned, [TEST pending] code-vs-checklist, see rules);
   otherwise ANIMATIC.
8. Hand the assembled file + saved `assembly-qc-report.txt`
   (sha256 + RESULT; loudness numbers owned by assembly-rules,
   pointed to downstream, never waived) to `08-qc/video-qa` for
   G-VIDEO-QA; only after 08-qc does the delivery package reach
   SIAP TINJAU for Skipper's eye/ear verdict.
   Only after explicit approval, and only on Skipper's order:
   upload Unlisted first with the AI label and badge; public
   release is a separate Skipper order.

Shipped paket 1 2026-12-28: ep2+ assembler
`creator/scripts/assemble_ep2.py` + `jembatan_cue_sfx.py`
(cue_sfx 05 -> sfx_cues 06 fps24), fixture
`tests/test_assembly_ep2.py`. Not shipped yet: a standalone
credits gate (`--final` binary); FINAL rests on
`manifest_check.py --final` (06's ledger_check.py judging ledger
and catalog alike) plus the checklist ledger items.
[Status note, not a Skipper lock.]

## Commands

```text
A=skill/07-assembly/assembly-and-delivery
python3 -I $A/review-qc/scripts/manifest_check.py --manifest assembly-manifest.json --script locked-script.md --vo-manifest vo-manifest.json --description description.txt --credit-card credit-card.txt --final
python3 -I $A/creator/scripts/build_subtitles.py --manifest assembly-manifest.json --ass subs.ass --srt subs.srt
python3 -I $A/creator/scripts/chapters.py --manifest assembly-manifest.json --file final.mp4
python3 -I $A/review-qc/scripts/assembly_qc.py --file final.mp4 --detect --srt subs.srt --ass subs.ass --manifest assembly-manifest.json --script locked-script.md --segments segments.json --burnin-evidence evidence/ --description description.txt --credit-card credit-card.txt --report assembly-qc-report.txt
python3 -I $A/creator/scripts/assemble_full_episode.py --episode 2 --manifest assembly-manifest.json --out out/ [--skipper-order perintah.json]
python3 -I $A/tests/run_fixtures.py
python3 -I $A/tests/test_assembly_ep2.py
```
