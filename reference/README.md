# reference — reference library

One door for everything reference: the skill that breaks a
reference down (`reference-deconstructor/`, its rules are the
canonical home) and the shelves it fills, grouped first by
episode, then by the skill they feed. This folder sits before
the `skill/` stages in the workflow (see root `README.md`);
this README only explains the shelves.

```text
reference/
  reference-deconstructor/  the deconstructor skill (rules home)
  CATALOG.md            index of every entry (one entry, one home)
  episode-01-1204/      references gathered for episode 01
  episode-02-baghdad/   references gathered for episode 02
  umum/                 cross-episode references
    script/ voice-over/ raw-asset/ shot-plan/
    video-creator/ audio/ assembly/ qc/
```

## Workflow position

**Before the stage it feeds, parallel with research.** A reference
for shot-plan is deconstructed before shot planning starts, while
script/VO work runs; it never blocks a stage that does not consume
it, and no finding enters a skill as a rule before Skipper's
verdict (findings are `[TEST pending Skipper]` trial proposals).
Full order: root `README.md`.

## Naming

```text
YYYYMMDD-<episode>-<target-skill>-<source-slug>-reference.md
YYYYMMDD-<episode>-<target-skill>-<source-slug>-findings.md
```

Catalogue entries only — no large files, no copied source material.
Licence is recorded on every entry; see the deconstructor rules.
