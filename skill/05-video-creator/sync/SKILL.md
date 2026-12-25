---
name: sync
description: "Audio-visual sync for Atlas Chronicle: visual beats bound to VO trigger words, subtitle cue timing. Sequential after VO timing is locked; subtitle style lives in 03-raw-asset/typography, burn-in gate in 07-assembly."
---

# sync

One function skill, merged 2026-12-25 from audio-visual-sync
(Skipper: video-creator was too fat; slim by function). Each former
discipline keeps its own rule file — one rule, one home, unchanged
wording; only the folder changed.

## Creator rules
- `creator/sync-rules.md`
Superseded and classification records: `creator/references/`.
Cross-lane synthesis [TEST]: `references/`.

## Review/QC
- `review-qc/audio-visual-sync-checklist.md`
Gate scripts: `review-qc/scripts/`. Fixtures: `tests/run_fixtures.py`
(runs every former discipline fixture suite).

## Workflow position
See stage README `../README.md` — workflow order, parallel lanes
and the final pass are explained there and in the root README.
