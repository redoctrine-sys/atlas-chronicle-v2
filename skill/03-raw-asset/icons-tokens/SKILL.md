---
name: icons-tokens
description: "Select and prove Atlas map symbols: shield tokens, ship v4, castle marks, arrows, pins, troop blocks, banners, contact mark and terrain glyphs, with verified-charge and acting-troops rules. Bases live in environment, labels in typography."
---

# icons-tokens

Two lanes (Skipper, 2026-12-25):

- **Creator** — making/selecting the material: `creator/icons-tokens-rules.md`
  (the single canonical home for these rules; every rule dated and
  statused), `creator/support/superseded.md` (replaced material,
  recorded so it is not revived).
- **Review/QC** — proving it: `review-qc/review-checklist.md`
  (gate G-ICONS), `review-qc/support/recurring-defects.md`, and
  `review-qc/scripts/icons_tokens_check.py` with `review-qc/tests/run_fixtures.py`.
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

1. Declare every symbol a shot draws; legend (typography) lists only
   drawn symbols. Charges verified per entity/date or plain shield.
2. Acting-troops rule decides blocks/banners; contact shots show
   contact. Zoom-band sizing is [TEST pending Skipper].
3. Gate G-ICONS: machine check + frame proof vs locked references.

## Commands

```text
python3 review-qc/scripts/icons_tokens_check.py manifest.json slots.json --assets-dir <dir>
python3 review-qc/tests/run_fixtures.py
```

Gate G-ICONS does not pass on missing, empty, or unrecognised-shape
input, and does not pass on BELUM/undecided items presented as done.
Taste verdicts are Skipper's; this skill marks them
[TEST pending Skipper] instead of deciding them.
