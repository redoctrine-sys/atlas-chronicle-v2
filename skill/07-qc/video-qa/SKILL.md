---
name: video-qa
description: "Post-assembly video QA for Atlas: build the evidence pack (per-shot contact sheets, boundary frames, claim list, detector whitelist) and verdict the rendered file ship / fix (one variable) / cut per shot, with join continuity, technical QC and the four publish blockers before any upload."
---

# video-qa

Two lanes (Skipper, 2026-12-25):

- **Creator** — preparing QA evidence, not making shots:
  `creator/video-qa-rules.md` (the single canonical home for video-qa
  rules), `creator/references/` (evidence-pack format, open-source
  synthesis, beegnyc [TEST] creator clusters, superseded), and
  `creator/scripts/contact_sheet.py` (frame extraction + tiled sheet
  via the external ffmpeg binary).
- **Review/QC** — verdicting the rendered file:
  `review-qc/review-checklist.md` (gate G-VIDEO-QA),
  `review-qc/references/` (recurring defects, beegnyc [TEST] review
  clusters), and `review-qc/scripts/video_qc.py` (technical QC:
  ffprobe, black/freeze/silence detection against a written
  whitelist, loudness re-measurement).

This file holds only procedure and gates; rules and numbers are not
copied here — they live in `creator/video-qa-rules.md`. Visual rules
(map furniture, wash, zoom grammar, still style) live in their owner
stages (`03-shot-plan`, `04-video-creator`) and the episode's locked
format file; master loudness is owned by `06-assembly`. This skill
points at the violated item and gives the verdict.

## Inputs and outputs

- In: rendered episode/block file from `06-assembly`, shot plan /
  shot briefs (`03-shot-plan`), continuity verdict list + claim
  sentences (`07-qc/continuity-review`), VO manifest (`02-voice-over`),
  credits/licence ledger (`05-audio`), detector whitelist derived
  from the shot plan.
- Out: per-shot ship/fix/cut log (clip id, verdict, defect, what
  changed), technical QC report with timestamped findings, publish-
  blocker verdict, and the package at SIAP TINJAU for Skipper.
- Not here: pre-render frame-content plausibility (continuity-review),
  generating/regenerating shots, assembly fixes (returned to the
  owning stage), upload itself (only on Skipper's order, Unlisted
  first, owned by `06-assembly` delivery).

## Procedure

1. Creator builds the evidence pack
   (`creator/references/evidence-pack.md`): contact sheet per shot
   (first vs last frame, tail 2 s), boundary frames around every
   join, beat frames, the claim list from continuity-review, and the
   detector whitelist written **before** final render.
2. Cheap gates first, in order: (1) ffprobe container/resolution/
   duration; (2) contact sheet first-vs-last; (3) boundary frames
   around joins; (4) full watch with sound, only for what passed
   1–3. A failure at gate 1 never reaches gate 4.
3. Technical QC: `review-qc/scripts/video_qc.py --file final.mp4
   --expect 1920x1080 --whitelist whitelist.json`. Exit 1 = FAIL
   items; exit 3 = NOT MEASURED (e.g. no whitelist: detectors may
   only WARN), never a pass.
4. Review/QC verdicts per shot ship / fix (one variable) / cut per
   `review-qc/review-checklist.md` (G-VIDEO-QA), including join
   continuity and the four publish blockers. In an episode v1 QC pass
   (G4) fix/cut are revision notes only; execution waits for
   Skipper's G5 review. Pre-assembly asset review runs the fix loop
   directly.
5. Content defects first found here return to continuity-review as
   continuity findings; assembly defects return to `06-assembly`.
   Video-qa never patches a failed segment with an overlay.
6. FINAL labelling: the file may only be called FINAL with
   G-AUDIO-B = PASS (USABLE) recorded (see rules); otherwise it is
   ANIMATIC, however clean the picture QC is.

## Commands

```text
Q=skill/07-qc/video-qa
python3 -I $Q/creator/scripts/contact_sheet.py --file final.mp4 --out sheets/ --times 0,6,12,18
python3 -I $Q/review-qc/scripts/video_qc.py --file final.mp4 --expect 1920x1080 --whitelist whitelist.json
python3 -I $Q/tests/run_fixtures.py
```
