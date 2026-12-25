# 00-reference — Reference

## What this stage is

Breaks outside references (video, image, article, repo) down into
findings grouped by episode and target skill, shelved in the root
`reference/` folder. It produces trial proposals, never rules:
a finding becomes a rule only by Skipper's verdict, recorded in
the target skill's own home.

## Contents

| Skill | What it does |
|---|---|
| [`reference-deconstructor/`](reference-deconstructor/README.md) | Deconstruct a reference into per-skill findings with licence and status. |

## Workflow position

**Before the stage it feeds, parallel with research.** Reference
work for a stage runs while earlier stages run; it blocks nothing
except its own target stage's start. Full order: root `README.md`.

## Results and naming

Findings live on the shelves in `../../reference/`, named per
`../../reference/README.md`. Skill work results go in
`reference-deconstructor/result/` under the canonical naming rule
(root `README.md`).
