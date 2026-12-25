---
name: thumbnail
description: "Select and prove Atlas episode thumbnails: locked floral border reference regenerated per episode over a full-bleed map/still bottom layer, map requirement example, 320x180 legibility proof and Skipper eye verdict before upload. Border frame canonical home is here (H-01); textures-frames only points here."
---

# thumbnail

Two lanes (Skipper, 2026-12-25):

- **Creator** — making/selecting the material: `creator/thumbnail-rules.md`
  (the single canonical home for these rules; every rule dated and
  statused), `creator/support/superseded.md` (replaced material,
  recorded so it is not revived).
- **Review/QC** — proving it: `review-qc/review-checklist.md`
  (gate G-THUMBNAIL), `review-qc/support/recurring-defects.md`, and
  `review-qc/scripts/thumbnail_check.py` with `review-qc/tests/run_fixtures.py`.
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

1. Two locked sources: border+font top layer as-is (regenerated from
   reference per episode), still/map bottom layer full-bleed
   1280×720 centre-cropped. Plain alpha composite only.
2. Judge map without border first; then composite; proof at 320×180.
3. Gate G-THUMBNAIL: machine check + 320×180 proof + Skipper eye
   verdict before upload. No verdict, no upload.

## Commands

```text
python3 review-qc/scripts/thumbnail_check.py manifest.json slots.json --assets-dir <dir>
python3 review-qc/tests/run_fixtures.py
```

Gate G-THUMBNAIL does not pass on missing, empty, or unrecognised-shape
input, and does not pass on BELUM/undecided items presented as done.
Taste verdicts are Skipper's; this skill marks them
[TEST pending Skipper] instead of deciding them.
