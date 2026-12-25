---
name: keyframe-curve
description: "Data-driven map animation for Atlas: effect declarations bound to VO trigger words, territory/route/label/data-sheet effects from masks and data, easing and duration tokens per role, anti-slide and tells gates. Camera moves live in camera; effect look (fire/flood/wash) lives in vfx-shaders; troop phases live in rigging."
---

# keyframe-curve

Two lanes (Skipper, 2026-12-25):

- **Creator** — declaring effects: `creator/keyframe-rules.md`
  (the single canonical home for effect/curve rules),
  `creator/references/superseded.md`.
- **Review/QC** — proving effects exist: `review-qc/review-checklist.md`
  (gate G-EFFECT) and `review-qc/scripts/effect_check.py`.

`references/open-source-synthesis.md` holds cross-lane synthesis
(open source + beegnyc), all [TEST]. `CLASSIFICATION.md` is the
selection record; the merged map-code-animation material lands
here, in vfx-shaders, and in camera (pointer:
`../map-code-animation/POINTER.md`).

## Inputs and outputs

- In: shot plan beats with trigger words (04-shot-plan), masks/
  routes/labels data, locked assets (constraint manifest).
- Out: per-beat effect declarations — kind, trigger word,
  duration, driving data — consumed by the executor. An effect
  whose driving data does not exist does not exist and may not
  be named in a shot plan.
- Not here: camera framing (camera), wash/fire look
  (vfx-shaders + color-pipeline), troop squad phases (rigging),
  word-timing measurement (audio-visual-sync).

## Procedure

1. Declare each effect from the beat sentence: what changes,
   from what data, on which word.
2. Run `effect_check.py`; fix declarations, not the checker.
3. Sequential frames fraction 0/0.5/1 from the real base for
   every new effect kind; Skipper verdicts feel before it
   becomes a rule.
4. Gate G-EFFECT before assembly.

## Commands

```text
K=skill/05-video-creator/keyframe-curve
python3 -I $K/review-qc/scripts/effect_check.py --effects effects.json
python3 -I $K/tests/run_fixtures.py
```
