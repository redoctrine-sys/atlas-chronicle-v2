---
name: typography
description: "Select and prove Atlas type: Alegreya family (SIL OFL 1.1), Opus generative frame layered plaque/inset/label model (legend assets moved to environment 2026-12-28 18:31 WIB, font Cormorant SC + Italianno stays here) with Cormorant SC + Italianno (SIL OFL 1.1, LOCKED Skipper 2026-12-26), subtitle plaque, map label hierarchy, inset type, date chip, act title, year corner and AI label. Plaque shapes live here (T8, superseded for those surfaces by the Opus model); this folder owns fonts and text rules."
---

# typography

Two lanes (Skipper, 2026-12-25):

- **Creator** — making/selecting the material: `creator/typography-rules.md`
  (the single canonical home for these rules; every rule dated and
  statused), `creator/support/superseded.md` (replaced material,
  recorded so it is not revived).
- **Review/QC** — proving it: `review-qc/review-checklist.md`
  (gate G-TYPOGRAPHY), `review-qc/support/recurring-defects.md`, and
  `review-qc/scripts/typography_check.py` with `review-qc/tests/run_fixtures.py`.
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

1. Use only fonts/rules in `creator/typography-rules.md`; record font
   file + licence beside any bundled font.
2. Set furniture type at locked sizes; zoom-band label scaling is
   [TEST pending Skipper] under continuous zoom.
3. Proof at final size and at contact-sheet size; check keep-outs
   (title zone, hard subjects, subtitle band).
4. Gate G-TYPOGRAPHY: machine check + legibility proof.

## Commands

```text
python3 review-qc/scripts/typography_check.py manifest.json slots.json --assets-dir <dir>
python3 review-qc/tests/run_fixtures.py
```

Gate G-TYPOGRAPHY does not pass on missing, empty, or unrecognised-shape
input, and does not pass on BELUM/undecided items presented as done.
Taste verdicts are Skipper's; this skill marks them
[TEST pending Skipper] instead of deciding them.
