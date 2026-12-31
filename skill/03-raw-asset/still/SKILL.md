---
name: still
description: "Select, brief, generate and prove episode stills (original painting, AI Delacroix-style, artefact, pop-up, Rel and interlude stills) for Atlas: one style per episode, named figures never frontal/three-quarter (side profile allowed), period/glyph/non-graphic gates, ledger and credits manifest. It does not write the shot plan, build maps, or verify original-image licences (footage-finder)."
---

# still

Two lanes (Skipper, 2026-12-25):

- **Creator** — making/selecting the material: `creator/still-rules.md`
  (the single canonical home for these rules; every rule dated and
  statused), `creator/support/superseded.md` (replaced material,
  recorded so it is not revived).
- **Review/QC** — proving it: `review-qc/review-checklist.md`
  (gate G-STILL), `review-qc/support/recurring-defects.md`, and
  `review-qc/scripts/still_check.py` with `review-qc/tests/run_fixtures.py`.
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

1. Freeze the still slots from the locked script/shot plan (slot ID,
   VO line, named figures, place, year). No still is made before the
   episode violence-line ID list exists.
2. Route each slot by `creator/still-rules.md` §1 ladder; record the
   route and, for originals, the footage-finder licence proof.
3. Brief per slot (§4), generate, QC at generation time (§5); a FAIL
   is regenerated, never noted and kept.
4. Batch contact sheet for Skipper's eye verdict; ledger +
   credits-manifest entries completed before handover.
5. Gate G-STILL (`review-qc/review-checklist.md`): every slot FILLED
   or GAP-DECIDED, machine check passes, no [TEST pending Skipper]
   item presented as locked.

## Commands

```text
python3 review-qc/scripts/still_check.py manifest.json slots.json --assets-dir <dir>
python3 review-qc/tests/run_fixtures.py
```

Gate G-STILL does not pass on missing, empty, or unrecognised-shape
input, and does not pass on BELUM/undecided items presented as done.
Taste verdicts are Skipper's; this skill marks them
[TEST pending Skipper] instead of deciding them.
