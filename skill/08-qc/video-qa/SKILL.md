---
name: video-qa
description: "Post-assembly video QA for Atlas: build the evidence pack (per-shot contact sheets, boundary frames, claim list, detector whitelist) and verdict the rendered file ship / fix (one variable) / cut per shot, with join continuity, technical QC and the four publish blockers before any upload."
---

# video-qa

Two lanes (Skipper, 2026-12-25):

- **Creator** — preparing QA evidence, not making shots:
  `creator/video-qa-rules.md` (the single canonical home for video-qa
  rules), `creator/support/` (evidence-pack format, beegnyc
  [TEST] creator clusters, superseded), and
  `creator/scripts/contact_sheet.py` (labelled episode/shot/join
  contact sheets via the external ffmpeg binary).
- **Review/QC** — verdicting the rendered file:
  `review-qc/review-checklist.md` (gate G-VIDEO-QA),
  `review-qc/support/` (recurring defects, open-source synthesis,
  beegnyc [TEST] review clusters), and
  `review-qc/scripts/video_qc.py` (technical QC evidence checked
  against the 07-assembly report + sha256/bytes [07 owns
  and measures technical QC, 08 reads its report; a missing/INCOMPLETE report
  leaves the 07-report-only items NOT MEASURED, never PASS,
  and a measured [LOCKED] violation FAILs in 08 whoever owns
  the check]:
  fps/codec/duration/subtitle/A-V difference, detector intervals
  incl. short black, loudness, cream/white edge margin per
  edge/pair, streamed/bounded memory).

This file holds only procedure and gates; rules and numbers are not
copied here — they live in `creator/video-qa-rules.md`. Visual rules
(map furniture, wash, zoom grammar, still style) live in their owner
stages (`04-shot-plan`, `05-video-creator`) and the episode's locked
format file; master loudness is owned by `07-assembly`. This skill
points at the violated item and gives the verdict.

## Inputs and outputs

- In: rendered episode/block file **plus its `assembly_qc.py`
  report** from `07-assembly` (07 owns technical QC
  [Skipper 2026-12-29]; when present the report must
  name this file by sha256 + bytes with consistent item
  lines, when absent/INCOMPLETE the 07-report-only items are
  NOT MEASURED, never PASS),
  shot plan /
  shot briefs (`04-shot-plan`), continuity verdict list + claim
  sentences (`08-qc/continuity-review`), VO manifest (`02-voice-over`),
  credits/licence ledger (`06-audio`), detector whitelist derived
  from the shot plan.
- Out: per-shot ship/fix/cut log (clip id, verdict, defect, what
  changed), technical QC report with timestamped findings, publish-
  blocker verdict, and the package at SIAP TINJAU for Skipper.
- Not here: pre-render frame-content plausibility (continuity-review),
  generating/regenerating shots, assembly fixes (returned to the
  owning stage), upload itself (only on Skipper's order, Unlisted
  first, owned by `07-assembly` delivery).

## Procedure

1. Check the render hold first [LOCKED 2026-12-25, owned by
   `07-assembly`]: no full-episode render without a new Skipper
   order. Then creator builds the evidence pack
   (`creator/support/evidence-pack.md`): shot-mode contact
   sheets (first vs last frame, tail 2 s), join-mode boundary
   sheets around every join, episode sheet, beat frames, the claim
   list from continuity-review, and the detector whitelist written
   **before** final render.
2. Cheap gates first, in order: (1) ffprobe container/resolution/
   duration; (2) contact sheet first-vs-last; (3) boundary frames
   around joins; (4) full watch with sound, only for what passed
   1–3. A failure at gate 1 never reaches gate 4.
3. Technical QC evidence: `review-qc/scripts/video_qc.py --file
   final.mp4 --expect 1920x1080 --expect-fps 24 --expect-codec h264
   --expect-duration-s <durasi-detik dari shot plan> (fps ep2+ terkunci 24,
   lima vonis 2026-12-28) --subtitle subs.srt
   --assembly-report assembly-qc-report.txt --whitelist
   whitelist.json`. Exit 1 = FAIL (measured [LOCKED] violation:
   resolution/loudness/declared-brief mismatch, majority/full
   black, whole-file digital silence, gross missing stream
   coverage, defective 07 report, invalid subtitle sidecar,
   truncated/corrupt decode); exit 2 = cannot run (incl.
   missing tool); exit 3 = NOT MEASURED (no/INCOMPLETE 07
   report for the 07-only items, no whitelist/subtitle, or
   undeclared expectation), never a pass. [TEST] findings
   WARN only, incl. a digital-silence interval over the
   agent-origin 0.5 s threshold [TEST pending Skipper].
4. Review/QC verdicts per shot ship / fix (one variable) / cut per
   `review-qc/review-checklist.md` (G-VIDEO-QA), including join
   continuity and the four publish blockers. Beat gates
   `rel_prolog` (exact prolog rail order, tile world-map,
   prolog evidence without rail phases FAIL) and `tepi_panel`
   (visible panel edge FAIL; continuous-zoom beat without the
   blend lane's `tepi_panel` declaration FAIL NOT MEASURED)
   run in `creator/scripts/gate_aturan.py`; schema and the
   checker threshold live in `creator/video-qa-rules.md`. In an episode v1 QC pass
   (G4) fix/cut are revision notes only; execution waits for
   Skipper's G5 review. Pre-assembly asset review runs the fix loop
   directly.
5. Content defects first found here return to continuity-review as
   continuity findings; assembly defects return to `07-assembly`.
   Video-qa never patches a failed segment with an overlay.
6. FINAL labelling: the file may only be called FINAL with
   G-AUDIO-B = PASS (USABLE) recorded (see rules); otherwise it is
   ANIMATIC, however clean the picture QC is.

## Commands

```text
Q=skill/08-qc/video-qa
python3 -I $Q/creator/scripts/contact_sheet.py --file final.mp4 --out sheets/ --mode episode --font <episode-font.ttf>
python3 -I $Q/creator/scripts/contact_sheet.py --file final.mp4 --out sheets/ --mode shot --shots shots.json --font <episode-font.ttf>
python3 -I $Q/creator/scripts/contact_sheet.py --file final.mp4 --out sheets/ --mode join --joins joins.json --font <episode-font.ttf>
python3 -I $Q/review-qc/scripts/video_qc.py --file final.mp4 --expect 1920x1080 --expect-fps 24 --expect-codec h264 --expect-duration-s <durasi-detik dari shot plan> --subtitle subs.srt --assembly-report assembly-qc-report.txt --whitelist whitelist.json
python3 -I $Q/tests/run_fixtures.py
```
