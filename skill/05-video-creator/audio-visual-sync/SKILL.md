---
name: audio-visual-sync
description: "Audio-visual synchronisation for Atlas Chronicle: visual beats bound to VO trigger words, subtitle cue timing against locked VO text, accent-word holds, estimated vs measured word timing honesty. Subtitle style lives in 03-raw-asset/typography; subtitle burn-in gate lives in 07-assembly; music/SFX choice lives in 06-audio."
---

# audio-visual-sync

Two lanes (Skipper, 2026-12-25):

- **Creator** — binding picture to voice: `creator/sync-rules.md`
  (the single canonical home for sync rules),
  `creator/references/superseded.md`.
- **Review/QC** — measuring the binding: `review-qc/review-checklist.md`
  (gate G-SYNC) and `review-qc/scripts/sync_check.py`.

`references/open-source-synthesis.md` holds cross-lane synthesis
(open source + beegnyc), all [TEST]. `CLASSIFICATION.md` is the
selection record. This file holds only procedure and gates.

## Inputs and outputs

- In: VO manifest with line onsets and word timing where it
  exists (02-voice-over), beat/effect declarations with trigger
  words (keyframe-curve, camera, rigging), locked script text.
- Out: measured delta per trigger (visual onset minus word
  onset), subtitle cue list timing, estimate flags where word
  timing is proportional rather than measured.
- Not here: subtitle plaque style (typography), burn-in and
  sidecar gate (07-assembly), BGM/SFX selection and loudness
  (06-audio / 07-assembly), VO production (02-voice-over).

## Procedure

1. Bind every visual change to a named trigger word in a named
   VO line; unbound changes are decoration (keyframe-curve).
2. Run `sync_check.py` against the VO manifest; fix bindings,
   not the checker. Estimated word timing is declared, never
   presented as measured.
3. Gate G-SYNC before assembly; final subtitle proof remains
   assembly's gate.

## Commands

```bash
python3 review-qc/scripts/sync_check.py --sync <sync.json>
python3 tests/run_fixtures.py
```
