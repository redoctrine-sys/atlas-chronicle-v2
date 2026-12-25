---
name: rigging
description: "Troop/ship movement rigs for Atlas war and micro shots: five war-model profiles (open plain, open plain terrain A-D, naval, castle siege, micro 20 km), squad/phase data bound to VO words, anti-stiff movement. Which troops may appear at all lives in constraint; curves live in keyframe-curve; ship v4 asset is a locked asset, home icons-tokens I2 pointer."
---

# rigging

Two lanes (Skipper, 2026-12-25):

- **Creator** — writing the movement: `creator/rigging-rules.md`
  (the single canonical home for rigging rules),
  `creator/references/rig-profiles.md` (the five war models),
  `creator/references/superseded.md`.
- **Review/QC** — proving the movement: `review-qc/review-checklist.md`
  (gate G-RIGGING).

`references/open-source-synthesis.md` holds cross-lane synthesis
(open source + beegnyc), all [TEST]. `CLASSIFICATION.md` plus the
five sub-folder `CLASSIFICATION.md` files are the selection
record. This file holds only procedure and gates.

## Inputs and outputs

- In: shot plan war beat with VO words (04-shot-plan), sector/
  troop data, locked unit assets (blocks, leader shields, ship
  v4 pointer), terrain base (lighting).
- Out: `war.gerak` movement data per shot — model, squads,
  phases, routes, contact, each with source or
  `[BELUM VERIFIED] schematic` mark — consumed by the executor.
- Not here: whether a troop block may be drawn at all
  (constraint), easing tokens (keyframe-curve), camera framing
  (camera), asset production (03-raw-asset).

## Procedure

1. Choose the war model first, then write data against its
   profile (`creator/references/rig-profiles.md`). One model per
   shot; models are not mixed inside a shot.
2. Every phase binds to a VO word; every route carries a source
   or the schematic mark.
3. Sequential frames start/middle/end per phase; feel is
   Skipper's eye (all rig numbers are [TEST] until verdicted).
4. Gate G-RIGGING before assembly.
