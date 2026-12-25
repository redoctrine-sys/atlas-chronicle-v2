---
name: constraint
description: "Hard constraints for Atlas shots: acting troops only, vassal blocks, visible contact, castle exit only on script, legend only for appearing parties, encircled sieges, locked-asset manifest and anti-revert gate, schematic marking, and the prohibition list. Movement itself lives in rigging; placement lives in layout."
---

# constraint

Two lanes (Skipper, 2026-12-25):

- **Creator** — declaring what may appear: `creator/constraint-rules.md`
  (the single canonical home for shot constraints),
  `creator/references/superseded.md`.
- **Review/QC** — proving nothing forbidden appears:
  `review-qc/review-checklist.md` (gate G-CONSTRAINT) and
  `review-qc/scripts/constraint_check.py`.

`references/open-source-synthesis.md` holds cross-lane synthesis
(open source + beegnyc), all [TEST]. `CLASSIFICATION.md` is the
selection record. This file holds only procedure and gates.

## Inputs and outputs

- In: shot data declarations (parties, acting/contact/garrison
  flags, legend entries, siege/contact flags, route sources),
  locked-asset manifest, VO lines naming contingents.
- Out: pass/fail per shot with named violations; a failed shot
  returns to its owning discipline, never patched at QC.
- Not here: how troops move (rigging), where labels sit
  (layout), still generation (03-raw-asset/still), fact research
  (01-script / 04-shot-plan).

## Procedure

1. Declare parties and flags in shot data before rendering;
   undeclared parties do not get drawn.
2. Run `constraint_check.py` on the declaration; fix data, not
   the checker.
3. Diff frames against the locked-asset manifest; withdrawn
   assets fail even when freshly rendered.
4. Gate G-CONSTRAINT before assembly.

## Commands

```text
C=skill/05-video-creator/constraint
python3 -I $C/review-qc/scripts/constraint_check.py --shots shots.json
python3 -I $C/tests/run_fixtures.py
```
