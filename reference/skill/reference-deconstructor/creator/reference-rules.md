# Reference rules — canonical home

Every rule dated and statused. Findings produced under these
rules are `[TEST pending Skipper]` until his verdict.

## 1. Shelves [LOCKED Skipper 2026-12-25]

- References live in root `reference/`: this skill under
  `reference/skill/reference-deconstructor/`, shelves under
  `reference/episode/` grouped by episode (`episode-01-1204/`,
  `episode-02-baghdad/`, `umum/` for cross-episode). Under each
  episode: `raw/` (source reference cards) and `result/`
  (deconstruction findings), both grouped by target skill
  (`script/`, `voice-over/`, `raw-asset/`, `shot-plan/`,
  `video-creator/`, `audio/`, `assembly/`, `qc/`).
- One entry, one home. A reference feeding several skills is
  catalogued once under its main target; `reference/CATALOG.md`
  carries the cross-pointers. Rule bodies are never copied here.

## 2. Naming [LOCKED Skipper 2026-12-25]

```text
episode/<episode>/raw/<target-skill>/YYYYMMDD-<episode>-<target-skill>-<source-slug>-reference.md
episode/<episode>/result/<target-skill>/YYYYMMDD-<episode>-<target-skill>-<source-slug>-findings.md
```

Raw card and its findings share date, episode, target skill and
source slug; only the folder (`raw/` vs `result/`) and suffix
(`-reference` vs `-findings`) differ.

Catalogue cards and findings only. No large files, no episode
assets, no unreleased material on the shelves.

## 3. Entry contract [TEST pending Skipper]

Every entry records: Source, Licence, Episode, Target skill,
Status, Verdict, recorded date, findings, and a do-not-copy note.
An entry missing any field fails G-REFERENCE; an empty shelf set
is NOT MEASURED, never PASS.

## 4. Licence [TEST pending Skipper]

- Licence is recorded before findings are written.
- Unknown or absent licence = study only: technique may be
  described, nothing copied, nothing redistributed.
- Copyrighted video/article/repo: findings describe technique
  and structure in our own words; no verbatim text, frames,
  artwork, music or code.
- Public-domain / CC material still needs per-file proof through
  footage-finder before it is used as an asset; a reference entry
  is not licence proof.

## 5. Status and verdict [LOCKED Skipper 2026-12-25]

- Findings are trial proposals (`[TEST pending Skipper]`), never
  active rules, however good they look.
- Conflicts with locked rules are listed on the entry, not
  resolved silently; newer [LOCKED] beats older [LOCKED], and a
  [TEST] finding never beats a [LOCKED] rule.
- On Skipper's verdict: record it on the entry with date; adopted
  findings are written as rules in the target skill's home with
  its changelog entry; rejected findings stay marked rejected.
- No score without a rubric locked by Skipper.

## 6. Workflow position [LOCKED Skipper 2026-12-25]

Reference work enters before the stage it feeds and runs parallel
with research and earlier stages. It blocks only its target
stage's start, never the whole line.
