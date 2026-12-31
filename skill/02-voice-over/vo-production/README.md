# vo-production

Stage: `skill/02-voice-over/` · Version: see `VERSION` (history in
`CHANGELOG.md`).

## What this folder is

Produce and measure voice-over from a locked Atlas script: run TTS per unit in the locked voice, hold pace against its target, apply the series pronunciation lexicon, and publish vo-manifest.json as the single timing ruler for every downstream stage.

The rules themselves live in `creator/vo-rules.md` (one rule, one
home); `SKILL.md` holds procedure and gates only. This README
only explains the folder and points to them.

## Contents

- `CHANGELOG.md` — dated record of every version: who changed what, and why
- `README.md` — this file
- `SKILL.md` — procedure, lanes and gates (rules: `creator/vo-rules.md`)
- `VERSION` — current version, kept in sync with the top entry of `CHANGELOG.md`
- `creator/` — creator lane: how the work is produced
- `result/` — work results produced with this skill (see Results below)
- `review-qc/` — review/QC lane: how the work is checked
- `tests/` — tests for the skill's scripts/gates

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
YYYYMMDD-<episode-or-project>-vo-production-<result-type>-v<major.minor.patch>.<ext>
```

Naming example (not a file in the repo): `20261225-baghdad-vo-production-vo-manifest-v0.7.1.json`

Episode assets enter this repository under their owning skill
(Skipper 2026-12-25 17:05); unreleased episode MP4 and VO audio
never enter this repository, including `result/`. The canonical naming
and versioning rules are in the repository root `README.md`
(`../../../README.md`); `result/README.md` repeats the short form.
