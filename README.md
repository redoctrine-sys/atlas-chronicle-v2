# Atlas Chronicle v2

The v2 repository is being built in stages since 2026-12-25 because the
old repository had too much overlap. The old repository is not deleted
and not modified.

The folder structure follows the stages of making a video: eight
stage folders (`skill/01-script/` … `skill/08-qc/`), each with its
own `README.md`, holding 25 skills in total. Every skill folder
carries `SKILL.md` (the rules — one rule, one home), `VERSION`,
`CHANGELOG.md`, its own `README.md`, and a `result/` folder for
work results. Start from the stage README, then the skill README,
then `SKILL.md`. Unreleased episode MP4/VO/assets and credentials
never enter this repository.

```text
skill/
  01-script/          script-forge (filled and approved)
  02-voice-over/      vo-production (filled)
  03-raw-asset/       still, footage-finder (filled), environment,
                      typography, icons-tokens, textures-frames,
                      data-sheets, thumbnail (v1 material catalogued,
                      UNSELECTED pending selection)
  04-shot-plan/       story-and-shots
  05-video-creator/   lighting, camera, layout, rigging, constraint,
                      keyframe-curve, vfx-shaders, color-pipeline,
                      state-machine, audio-visual-sync,
                      atlas-chronicle-engine, map-timeline, map-creator,
                      map-code-animation
  06-audio/           bgm-sfx-creator (filled)
  07-assembly/        assembly-and-delivery (filled)
  08-qc/              continuity-review, video-qa (filled)
```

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
