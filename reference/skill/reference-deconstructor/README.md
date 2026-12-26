# reference-deconstructor

Home: `reference/skill/reference-deconstructor/` (before the `skill/`
stages) · Version: see `VERSION` (history in `CHANGELOG.md`).

## What this folder is

Breaks outside references down into findings grouped by episode
and target skill, shelved under `../../episode/`: raw cards in
`<episode>/raw/<target-skill>/`, findings in
`<episode>/result/<target-skill>/`.

The rules themselves live in `SKILL.md` and
`creator/reference-rules.md` (one rule, one home); this README
only explains the folder and points to them.

## Contents

- `CHANGELOG.md` — dated record of every version: who changed what, and why
- `README.md` — this file
- `SKILL.md` — procedure and gates (canonical; this README only points to it)
- `VERSION` — current version, kept in sync with the top entry of `CHANGELOG.md`
- `creator/` — creator lane: deconstruction rules
- `result/` — work results produced with this skill
- `review-qc/` — review/QC lane: gate G-REFERENCE
- `tests/` — fixtures proving the checker

## Workflow position

Before the stage it feeds, parallel with research; blocks nothing
except its target stage's start. Full order: root `README.md`.

## Results

```text
YYYYMMDD-<episode-or-project>-reference-deconstructor-<result-type>-v<major.minor.patch>.<ext>
```

Example: `20261225-baghdad-reference-deconstructor-qc-report-v0.1.0.md`

Reference findings themselves live on the episode shelves in
`../../episode/<episode>/result/`.
Canonical naming and versioning rules: root `README.md`.

## Three modes

Every reference is deconstructed in one mode — `video` (a timed
sequence), `image` (one whole frame), or `text` (writing:
article, script, repository, document: structure, argument,
language style). The mode sits in the filename, on the raw card,
and in `CATALOG.md`. Mode rules and tools: the deconstructor
rules §7, all `[TEST]`.
