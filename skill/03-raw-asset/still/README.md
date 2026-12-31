# still

Stage: `skill/03-raw-asset/` · Version: see `VERSION` (history in
`CHANGELOG.md`).

## What this folder is

Select, brief, generate and prove episode stills — generated per episode, the asset set is not locked as a reusable library (LOCKED Skipper 2026-12-26 12:49 WIB); the rules + G-STILL QC gate are what carry over. Episode stills: (original painting, AI Delacroix-style, artefact, pop-up, Rel and interlude stills) for Atlas: one style per episode, named figures never frontal/three-quarter (side profile allowed), period/glyph/non-graphic gates, ledger and credits manifest. It does not write the shot plan, build maps, or verify original-image licences (footage-finder).

Aturan ada di `creator/still-rules.md` (rumah tunggal); `SKILL.md` hanya
memuat prosedur dan gate. README ini hanya menunjuk.

## Contents

- `CATALOG.md` — catalogue of the material this skill selects from
- `CHANGELOG.md` — dated record of every version: who changed what, and why
- `README.md` — this file
- `SKILL.md` — prosedur dan gate; aturan ada di `creator/still-rules.md`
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
YYYYMMDD-<episode-or-project>-still-<result-type>-v<major.minor.patch>.<ext>
```

Example: `20261225-baghdad-still-still-brief-v1.0.1.md`

Episode assets enter this repository under their owning skill
(Skipper 2026-12-25 17:05); unreleased episode MP4 and VO audio
never enter this repository, including `result/`. The canonical naming
and versioning rules are in the repository root `README.md`
(`../../../README.md`); `result/README.md` repeats the short form.
