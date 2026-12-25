# Evidence pack — format

Creator-side evidence for G-VIDEO-QA (rules: `../video-qa-rules.md`).
Built by `../scripts/contact_sheet.py` (external ffmpeg only; no
install, no Pillow dependency) plus the claim list and whitelist,
which are documents, not generated images.

## Contact sheet per shot

- First frame vs last frame of every shot, plus the tail: frames at
  shot start, shot end minus 2 s, and shot end, so tail decay is
  visible on the sheet.
- Episode sheet: 1 frame / 6 s across the whole episode, 960x540
  cells, two columns [LOCKED 2026-12-18], delivered as a labelled
  file stating the verdict asked for. A sampled sheet never proves a
  duration defect absent.
- Every extracted frame is listed in a JSON sidecar with its exact
  timestamp from the tool; conclusions cite the frame that proves
  them. Failed frames are included, never curated out.

## Boundary frames

- For every join: last frame of A and first frame of B side by side,
  plus frames at ±1 s around the join, so the five join continuities
  are checked from frames, not memory.
- Beat frames at each timed beat (rail shift, panel fully open, panel
  shrink/fade end, middle of the event-naming narration line) where
  rendered sync is judged; measured offsets are reported as measured.

## Claim list

- The one-claim-sentence-per-shot file from continuity-review,
  unchanged: video-qa checks the same claim against the rendered
  frame and the rendered VO, it does not write a second claim list.
- The continuity verdict list (PASS/FIX/FAIL per shot/still/sheet,
  Skipper-accepted defects as his decision) is attached; its absence
  is NOT MEASURED, not a pass.

## Detector whitelist [TEST]

Written before final render, derived from the shot plan:

```json
{"schema": "qc-whitelist/1",
 "ranges": [
   {"start_s": 12.0, "end_s": 15.0, "kind": "silence",
    "reason": "designed silence, act boundary"},
   {"start_s": 40.0, "end_s": 47.0, "kind": "freeze",
    "reason": "verified quote hold, Rel transition"}]}
```

`kind` is `black|freeze|silence|all`. A detector finding fully inside
a matching range drops to INFO; partially covered findings keep the
uncovered part. Without a whitelist file the technical script reports
detector findings as WARN only and the gate is NOT MEASURED.
