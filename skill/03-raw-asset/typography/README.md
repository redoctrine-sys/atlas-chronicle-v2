# typography

Stage: `skill/03-raw-asset/` · Version: see `VERSION` (history in
`CHANGELOG.md`).

## What this folder is

Select and prove Atlas type: Alegreya family (SIL OFL 1.1), Opus generative frame layered plaque/inset/label model (legend assets moved to environment 2026-12-28 18:31 WIB, font Cormorant SC + Italianno stays here) with Cormorant SC + Italianno (SIL OFL 1.1, LOCKED Skipper 2026-12-26), subtitle plaque, map label hierarchy, inset type, date chip, act title, year corner and AI label. Plaque shapes live here (T8, superseded for those surfaces by the Opus model); this folder owns fonts and text rules.

The rules themselves live in `SKILL.md` (one rule, one home); this
README only explains the folder and points to them.

## Contents

- `CATALOG.md` — catalogue of the material this skill selects from
- `CHANGELOG.md` — dated record of every version: who changed what, and why
- `README.md` — this file
- `SKILL.md` — the skill itself: rules, lanes and gates (canonical; this README only points to it)
- `VERSION` — current version, kept in sync with the top entry of `CHANGELOG.md`
- `creator/` — creator lane: how the work is produced (incl. `creator/support/`)
- `result/` — migrated asset files + work results (see Results below)
- `review-qc/` — review/QC lane: how the work is checked (incl. `review-qc/tests/`)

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
YYYYMMDD-<episode-or-project>-typography-<result-type>-v<major.minor.patch>.<ext>
```

Example: `20261225-baghdad-typography-type-spec-v1.0.1.md`

Episode assets enter this repository under their owning skill
(Skipper 2026-12-25 17:05); unreleased episode MP4 and VO audio
never enter this repository, including `result/`. The canonical naming
and versioning rules are in the repository root `README.md`
(`../../../README.md`); `result/README.md` repeats the short form.
