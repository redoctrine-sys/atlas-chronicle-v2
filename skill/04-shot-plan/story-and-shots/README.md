# story-and-shots

Stage: `skill/04-shot-plan/` · Version: see `VERSION` (history in
`CHANGELOG.md`).

## What this folder is

Plan an Atlas episode shot by shot from the locked script, the G-VO vo-manifest, and the raw assets collected in stage 03: one beat per VO line, visual role (map/still/data/rel) per beat, VO-word triggers, continuous Vox zoom, Rel transitions, and a gated shot manifest. Use after raw assets exist and before video creation or contact sheets.

The rules themselves live in `SKILL.md` (one rule, one home); this
README only explains the folder and points to them.

## Contents

- `CHANGELOG.md` — dated record of every version: who changed what, and why
- `CLASSIFICATION.md` — selection record of classified v1 items for this folder
- `README.md` — this file
- `SKILL.md` — the skill itself: rules, lanes and gates (canonical; this README only points to it)
- `VERSION` — current version, kept in sync with the top entry of `CHANGELOG.md`
- `beat-shot-grammar/`
- `contact-sheet-review/`
- `creator/` — creator lane: how the work is produced
- `motion-thesis-effects/`
- `raw-asset-dependency/`
- `rel-transitions/`
- `result/` — work results produced with this skill (see Results below)
- `review-qc/` — review/QC lane: how the work is checked
- `shot-manifest/`
- `tests/` — tests for the skill's scripts/gates
- `visual-choice/`
- `vo-trigger-timing/`
- `zoom-levels/`

## How to use

1. Read `SKILL.md` first; it defines the lanes, inputs, outputs and
   gates for this skill.
2. Produce in the creator lane and check in the review-qc lane, as
   `SKILL.md` directs. Do not restate its rules elsewhere — point to
   them.
3. Put the work result in `result/` (below), and record any change
   to this skill in `CHANGELOG.md` with a version bump (canonical
   rules in the repository root `README.md`).

## Results

Work results of this skill go in `result/`, named:

```text
YYYYMMDD-<episode-or-project>-story-and-shots-<result-type>-v<major.minor.patch>.<ext>
```

Example: `20261225-baghdad-story-and-shots-shot-plan-v1.0.1.md`

Episode assets enter this repository under their owning skill
(Skipper 2026-12-25 17:05); unreleased episode MP4 and VO audio
never enter this repository, including `result/`. The canonical naming
and versioning rules are in the repository root `README.md`
(`../../../README.md`); `result/README.md` repeats the short form.
