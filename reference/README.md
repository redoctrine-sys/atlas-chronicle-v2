# reference — reference library

One door for everything reference, before the `skill/` production
stages (see root `README.md`): the skill that breaks a reference
down, and the episode shelves it fills. This README only explains
the shelves; rules live in the skill.

```text
reference/
  skill/
    reference-deconstructor/  the deconstructor skill (rules home)
  episode/
    episode-01-1204/      references gathered for episode 01
    episode-02-baghdad/   references gathered for episode 02
    umum/                 cross-episode references
      raw/                source reference cards, by target skill
        script/ voice-over/ raw-asset/ shot-plan/
        video-creator/ audio/ assembly/ qc/
      result/             deconstruction findings, same grouping
  CATALOG.md              index of every entry (one entry, one home)
```

## Workflow position

**Before the stage it feeds, parallel with research.** A reference
for shot-plan is deconstructed before shot planning starts, while
script/VO work runs; it never blocks a stage that does not consume
it, and no finding enters a skill as a rule before Skipper's
verdict (findings are `[TEST pending Skipper]` trial proposals).
Full order: root `README.md`.

## Naming: raw vs result

```text
raw/<target-skill>/YYYYMMDD-<episode>-<target-skill>-<mode>-<source-slug>-reference.md
result/<target-skill>/YYYYMMDD-<episode>-<target-skill>-<mode>-<source-slug>-findings.md
```

Raw holds the source card (source, licence, status); result holds
the deconstruction findings for that card, same date/episode/skill/
slug, suffix `-findings`. Catalogue cards and findings only — no
large files, no copied source material. Licence is recorded on
every raw card; see the deconstructor rules.

## Three modes

Every reference is deconstructed in one mode — `video` (a timed
sequence), `image` (one whole frame), or `text` (writing:
article, script, repository, document: structure, argument,
language style). The mode sits in the filename, on the raw card,
and in `CATALOG.md`. Mode rules and tools: the deconstructor
rules §7, all `[TEST]`.
