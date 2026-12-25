# lighting

Stage: `skill/05-video-creator/` · Version: see `VERSION` (history in
`CHANGELOG.md`).

## What this folder is

Shot lighting for Atlas Chronicle: relief/hillshade direction consistency, war/micro terrain shading with landscape always present, and light direction/quality vocabulary for generative terrain and still direction. Still generation itself lives in 03-raw-asset/still; colour grading lives in color-pipeline.

The rules themselves live in `SKILL.md` (one rule, one home); this
README only explains the folder and points to them.

## Contents

- `CHANGELOG.md` — dated record of every version: who changed what, and why
- `CLASSIFICATION.md` — selection record of classified v1 items for this folder
- `README.md` — this file
- `SKILL.md` — the skill itself: rules, lanes and gates (canonical; this README only points to it)
- `VERSION` — current version, kept in sync with the top entry of `CHANGELOG.md`
- `creator/` — creator lane: how the work is produced
- `references/` — reference material the skill points to
- `result/` — work results produced with this skill (see Results below)
- `review-qc/` — review/QC lane: how the work is checked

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
YYYYMMDD-<episode-or-project>-lighting-<result-type>-v<major.minor.patch>.<ext>
```

Example: `20261225-baghdad-lighting-lighting-brief-v1.0.1.md`

Unreleased episode material (MP4, VO audio, episode assets) never
enters this repository, including `result/`. The canonical naming
and versioning rules are in the repository root `README.md`
(`../../../README.md`); `result/README.md` repeats the short form.
