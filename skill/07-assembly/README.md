# 07-assembly — Assembly

## What this stage is

Assembles the episode from locked inputs: VO placement, Rel Fullscreen transitions, burned-in subtitles, final mix and delivery checks.

## Contents

| Skill | What it does |
|---|---|
| [`assembly-and-delivery/`](assembly-and-delivery/README.md) | Assemble an Atlas episode from locked inputs: per-line VO placed per block from the manifest, Rel Fullscreen block transitions, burned-in plaque subtitles, final mix and master loudness, FINAL/ANIMATIC asset gate, chapters from the final file, and the Unlisted-first delivery package. Owns the master loudness number. |

Each skill folder carries `SKILL.md` (the rules), `VERSION`,
`CHANGELOG.md`, its own `README.md`, and a `result/` folder for
work results. One rule, one home: this stage README points to the
skills, it does not restate their rules.

## How to use

Work the skills in the order `SKILL.md` files and the episode's
shot plan require; each skill's README explains its folder, and
`SKILL.md` defines its lanes, inputs, outputs and gates. Results
go in the producing skill's `result/` folder.

## Results and naming

```text
YYYYMMDD-<episode-or-project>-<skill>-<result-type>-v<major.minor.patch>.<ext>
```

Example: `20261225-baghdad-assembly-and-delivery-assembly-manifest-v2.3.1.json` (in `assembly-and-delivery/result/`).

Episode assets enter this repository under their owning skill
(Skipper 2026-12-25 17:05); unreleased episode MP4 and VO audio
never enter this repository. Canonical naming and versioning rules:
repository root `README.md` (`../../README.md`).

## Workflow position

**Position: final, sequential.** Assembly starts only after shots (05) and audio (06) are done; QC (08) runs after assembly. Nothing here is parallel with production lanes.

Full order (sequential / parallel / final): root `README.md`.
