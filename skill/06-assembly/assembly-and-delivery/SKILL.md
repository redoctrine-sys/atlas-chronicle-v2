---
name: assembly-and-delivery
description: "Assemble an Atlas episode from locked inputs: per-line VO placed per block from the manifest, Rel Fullscreen block transitions, burned-in plaque subtitles, final mix and master loudness, FINAL/ANIMATIC asset gate, chapters from the final file, and the Unlisted-first delivery package. Owns the master loudness number."
---

# assembly-and-delivery

Two lanes (Skipper, 2026-12-25):

- **Creator** — assembling: `creator/assembly-rules.md` (the single
  canonical home for assembly rules), `creator/references/`
  (declarative manifest + FFmpeg commands, subtitles, open-source
  synthesis, beegnyc [TEST] creator clusters, superseded), and
  `creator/scripts/` (`build_subtitles.py`, `chapters.py`).
- **Review/QC** — proving the assembly:
  `review-qc/review-checklist.md` (gate G-ASSEMBLY),
  `review-qc/references/` (recurring defects, beegnyc [TEST] review
  clusters), and `review-qc/scripts/assembly_qc.py`.

This file holds only procedure and gates; rules and numbers are not
copied here — they live in `creator/assembly-rules.md`.

## Inputs and outputs

- In: shot plan JSON with script sha256 (`03-shot-plan`), VO manifest
  with real per-line WAV files (`02-voice-over`), combined per-unit
  image manifest, BGM/SFX decision document + credits manifest
  (`05-audio`), gate-passed stills/panels/maps (`04-video-creator`),
  Rel Fullscreen inputs. Assembly consumes these; it never re-times
  VO, re-decides music, or patches visuals with overlays.
- Out: master file (FINAL or ANIMATIC, labelled as such), burned-in
  subtitles plus SRT/VTT sidecars, closing credit card, chapters,
  description draft, review sheet and render log — the morning
  package at status SIAP TINJAU (ready for Skipper review), then
  Unlisted upload only on Skipper's order.
- Not here: script, VO recording, shot planning, map/still creation,
  music/SFX choice, title/thumbnail rules (03), visual QC verdicts
  (07). Assembly rejects failed inputs back to their owner stage.

## Procedure

1. Pre-assembly gate: validate every input against
   `creator/assembly-rules.md` (manifest completeness, fallback 0,
   text == locked script, Rel five-input checklist). Any failure =
   refuse to start, return to the owning stage.
2. Build the declarative assembly manifest
   (`creator/references/manifest-and-ffmpeg.md`); it is the single
   input to rendering. Log every external command verbatim.
3. Assemble per block: VO lines placed from the manifest, Rel
   Fullscreen at every block transition with its JN/quote/silence
   phases, stills/panels/data sheets per the combined manifest.
4. Subtitles from locked VO text (`creator/scripts/build_subtitles.py`
   -> ASS for burn-in + SRT sidecar); timing from final onsets.
5. Final mix and master loudness per `creator/assembly-rules.md`
   (two-pass measurement, re-measure the encoded file); apply the
   FINAL/ANIMATIC asset gate before naming the output.
6. Chapters from block onsets of the final file
   (`creator/scripts/chapters.py`), verified against the final file.
7. Gate G-ASSEMBLY (`review-qc/review-checklist.md`) including
   `assembly_qc.py`; Skipper's eye/ear verdict is the last item.
8. Delivery package at SIAP TINJAU. Upload Unlisted first, with the
   AI label and badge, only on Skipper's order; public release is a
   separate Skipper order. No full-episode render while the render
   hold stands (see rules).

## Commands

```text
A=skill/06-assembly/assembly-and-delivery
python3 -I $A/creator/scripts/build_subtitles.py --manifest assembly-manifest.json --ass subs.ass --srt subs.srt
python3 -I $A/creator/scripts/chapters.py --manifest assembly-manifest.json
python3 -I $A/review-qc/scripts/assembly_qc.py --file master.mp4 --expect 1920x1080
python3 -I $A/tests/run_fixtures.py
```
