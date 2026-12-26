---
name: textures-frames
description: "Select and prove Atlas surfaces and frames: parchment, Rel Fullscreen background, torn book-plate border, thumbnail floral border frame, watercolour/sea/flood wash, acanthus divider, plaques and torn-paper plates. Type on plaques lives in typography; thumbnail composition in rel-thumbnail."
---

# textures-frames

Two lanes (Skipper, 2026-12-25):

- **Creator** — making/selecting the material: `creator/textures-frames-rules.md`
  (the single canonical home for these rules; every rule dated and
  statused), `creator/support/superseded.md` (replaced material,
  recorded so it is not revived).
- **Review/QC** — proving it: `review-qc/review-checklist.md`
  (gate G-TEXTURES), `review-qc/support/recurring-defects.md`, and
  `review-qc/scripts/textures_frames_check.py` with `review-qc/tests/run_fixtures.py`.
- `creator/support/open-source-synthesis.md` holds cross-lane
  synthesis notes [TEST]. `CATALOG.md` is the v1 classification this
  selection was made from; it is evidence, not an active rule.

This file holds only procedure and gates; rules are not copied here.
Status words: [LOCKED Skipper <date>] is Skipper's verdict carried
from v1; [TEST pending Skipper] is a trial/proposal awaiting his
eye/ear verdict and never overrides a [LOCKED] rule; superseded
material lives only in `creator/support/superseded.md`. Newer
[LOCKED] beats older [LOCKED] (2026-12-25). No score without a
rubric locked by Skipper.

## Procedure

1. Apply grading/wash once on the base layer; never patch a locked
   background or grading — regenerate whole / re-render base.
2. Rel background regenerated whole per episode; thumbnail border
   regenerated from reference, never code-redrawn/squashed.
3. Gate G-TEXTURES: wash≠parchment proof, machine check, frame diff
   vs locked references.

## Commands

```text
python3 review-qc/scripts/textures_frames_check.py manifest.json slots.json --assets-dir <dir>
python3 review-qc/tests/run_fixtures.py
```

Gate G-TEXTURES does not pass on missing, empty, or unrecognised-shape
input, and does not pass on BELUM/undecided items presented as done.
Taste verdicts are Skipper's; this skill marks them
[TEST pending Skipper] instead of deciding them.
