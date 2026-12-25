# Atlas Chronicle v2

The v2 repository is being built in stages since 2026-12-25 because the
old repository had too much overlap. The old repository is not deleted
and not modified.

The folder structure follows the stages of making a video: stage folders (`skill/01-script/` … `skill/08-qc/`), each with
its own `README.md`, holding 19 skills in total. Before those
stages sits root `reference/`: `reference/skill/` holds the
reference-deconstructor skill, `reference/episode/` the shelves
(episode, then `raw/` cards and `result/` findings, each grouped
by target skill), in one door;
see `reference/README.md`. Every skill folder
carries `SKILL.md` (the rules — one rule, one home), `VERSION`,
`CHANGELOG.md`, its own `README.md`, and a `result/` folder for
work results. Start from the stage README, then the skill README,
then `SKILL.md`. Tools to install per stage/skill (version,
licence, required vs optional, VM status) live in
`skill/00-tools/TOOLS.md`, before the production stages;
root-level changes are logged in root `CHANGELOG.md`. Unreleased
episode MP4/VO/assets and credentials never enter this repository.

```text
reference/             BEFORE the skill stages
  skill/               reference-deconstructor skill
  episode/             shelves: <episode>/raw + <episode>/result,
                      each grouped by target skill
skill/
  00-tools/           README + TOOLS.md only: which tools are used
                      at which stage/skill (setup, before the
                      production stages; not a skill, no result/)
  01-script/          script-forge (filled and approved)
  02-voice-over/      vo-production (filled)
  03-raw-asset/       still, footage-finder (filled), environment,
                      typography, icons-tokens, textures-frames,
                      data-sheets, thumbnail (v1 material catalogued,
                      UNSELECTED pending selection)
  04-shot-plan/       story-and-shots
  05-video-creator/   scene, motion, effects, sync
                      (four function skills, slimmed 2026-12-25
                      from ten disciplines + four pointer folders)
  06-audio/           bgm-sfx-creator (filled)
  07-assembly/        assembly-and-delivery (filled)
  08-qc/              continuity-review, video-qa (filled)
```

## Workflow: what is sequential, what is parallel, what is last

This section is the canonical home of the workflow order; stage
READMEs only state their own position in it.

```text
PARALLEL with research, before the stage it feeds
  reference/ deconstructor + shelves (findings are trial
  proposals until Skipper's verdict; blocks only its target
  stage's start)

SEQUENTIAL (each waits for the previous)
  01-script -> 02-voice-over -> 03-raw-asset -> 04-shot-plan

PARALLEL per shot, after the shot plan exists
  05-video-creator/scene    (layout + lighting)
  05-video-creator/motion   (camera, curves, rigging, constraint)
  05-video-creator/effects  (vfx look, beat/Rel state)
  06-audio                  (BGM/SFX choice, after VO; parallel
                             with the shot lanes above)

SEQUENTIAL inside 05, after the parallel lanes
  05-video-creator/sync     (only after VO timing is locked)
  scene colour pass         (LAST inside 05: colour judges the
                             combined frame, so it runs after
                             layout/lighting/motion/effects)

FINAL, sequential
  07-assembly  (after shots + audio are done)
  08-qc        (last; nothing ships before QC)
```

Rules of thumb: a stage starts only when its input above exists;
parallel lanes never wait for each other, only for the shot plan
(and audio only for VO); sync and colour are deliberately late
because they judge timing and the combined frame; assembly and QC
close the line in that order.

## Results: where work goes and how it is named

This section is the canonical home of the result rule; stage and
skill READMEs only point here.

Work produced with a skill is stored in that skill's `result/`
folder, named:

```text
YYYYMMDD-<episode-or-project>-<skill>-<result-type>-v<major.minor.patch>.<ext>
```

- `YYYYMMDD` — date the result was produced.
- `<episode-or-project>` — short slug, e.g. `baghdad`.
- `<skill>` — the producing skill's folder name.
- `<result-type>` — what the result is, e.g. `script`, `shot-plan`,
  `qc-report`.
- `v<major.minor.patch>` — version of the result, bumped by the
  versioning rules below.
- `<ext>` — file extension.

Example: `20261225-baghdad-script-forge-script-v4.0.0.md` in
`skill/01-script/script-forge/result/`.

Unreleased episode material — MP4, VO audio and episode assets —
never enters this repository, including any `result/` folder.
`result/` holds only trackable work products (scripts, plans,
manifests, reports, specs and the like). Catalogue folders are not
result stores; their READMEs point to the owning skill's `result/`.

## Versioning and changelogs

This section is the canonical home of the versioning rule; skill
READMEs and changelogs only point here.

Every skill has a `VERSION` file (`major.minor.patch`) and a
`CHANGELOG.md`. `VERSION` always matches the top (newest) changelog
entry. Every changelog entry records the date, the version, who
changed it, what changed, and why. Any change to a skill bumps its
version and adds a changelog entry in the same commit:

- **Major** — an existing rule or output becomes incompatible, or
  its meaning changes fundamentally.
- **Minor** — a new capability, rule, template or result type is
  added compatibly; existing work stays valid.
- **Patch** — a correction, clarification or gate fix that does not
  change meaning.

Result files carry their own version in the file name (above),
bumped by the same rules.
