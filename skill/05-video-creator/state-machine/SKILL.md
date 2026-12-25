---
name: state-machine
description: "Shot/beat state sequence for Atlas Chronicle: Rel Fullscreen block transitions, breathing pauses and quote holds, information-beat state choice, cut/scene state rules. Which beat exists lives in 04-shot-plan; camera move inside a state lives in camera; assembly execution lives in 07-assembly."
---

# state-machine

Two lanes (Skipper, 2026-12-25):

- **Creator** — declaring the sequence: `creator/state-rules.md`
  (the single canonical home for state/transition rules),
  `creator/references/superseded.md`.
- **Review/QC** — proving the sequence: `review-qc/review-checklist.md`
  (gate G-STATE) and `review-qc/scripts/state_check.py`.

`references/open-source-synthesis.md` holds cross-lane synthesis
(open source + beegnyc), all [TEST]. `CLASSIFICATION.md` is the
selection record. This file holds only procedure and gates.

## Inputs and outputs

- In: block/beat list with act boundaries and heaviest punches
  marked (04-shot-plan), Rel background/still/map assets,
  verified quotes.
- Out: ordered state sequence per episode (map / still / data
  sheet / Rel / quote) with transition kinds, consumed by the
  executor and 07-assembly.
- Not here: beat content choice (04-shot-plan), move curves
  (keyframe-curve), troop phases inside a war state (rigging),
  final join execution (07-assembly).

## Procedure

1. Declare states and transitions; block changes pass through
   Rel, never jump.
2. Run `state_check.py`; fix the sequence, not the checker.
3. Gate G-STATE before assembly; Rel five-input checklist must
   be complete or final render refuses.

## Commands

```bash
python3 review-qc/scripts/state_check.py --states <states.json>
python3 tests/run_fixtures.py
```
