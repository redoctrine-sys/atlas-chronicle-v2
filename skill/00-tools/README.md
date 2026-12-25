# 00-tools — Tools to install

## What this folder is

The canonical install list for Atlas Chronicle v2, sitting before
the production stages (`01-script` … `08-qc`) because a machine is
set up before any stage runs. It is not a production stage and
produces no episode work; it records what each stage/skill needs
installed, so tool names do not scatter across skill files again.

## Contents

| File | What it is |
|---|---|
| [`TOOLS.md`](TOOLS.md) | Per stage/skill list of tools to install: version, licence, install command, required/optional/concept-only status, and measured VM status. |
| `VERSION` | Version of this folder's list (`major.minor.patch`); always matches the top entry in `CHANGELOG.md`. |
| `CHANGELOG.md` | Who changed the list, what changed, and why, per version. |
| `result/` | Trackable results of tool work (install audits, VM measurements). |

One rule, one home: skill files keep the *why* (synthesis, rules);
`TOOLS.md` here is the only *what to install* list. If a skill
adopts or drops a tool, update `TOOLS.md` and this folder's
`CHANGELOG.md` in the same commit, and bump `VERSION`.

## How to use

Setting up a machine: read `TOOLS.md` top to bottom — base tools
first, then only the stages you will run. **Required** tools must
be installed; **Optional [TEST]** tools only when that trial runs,
pinned then; **Concept only** entries are never installed for
Atlas. Re-measure VM status before trusting it on another machine.

## Results and naming

```text
YYYYMMDD-<episode-or-project>-00-tools-<result-type>-v<major.minor.patch>.<ext>
```

Example: `20261225-atlas-00-tools-install-audit-v0.1.0.md` (in
`result/`).

Unreleased episode material (MP4, VO audio, episode assets) never
enters this repository. Canonical naming and versioning rules:
repository root `README.md` (`../../README.md`).

## Workflow position

**Position: before everything, setup only.** Installing tools
precedes `01-script` and blocks nothing by itself; a stage starts
when its required tools exist. Full order (sequential / parallel /
final): root `README.md`.
