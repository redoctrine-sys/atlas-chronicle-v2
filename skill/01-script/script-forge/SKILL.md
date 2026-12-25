---
name: script-forge
description: "Write and revise Atlas episode scripts from fact cards to numbered VO lines ready to lock."
---

# script-forge

Two lanes (Skipper, 2026-12-25):

- **Creator** — making the script: `creator/script-rules.md` (the
  single canonical home for script rules; other topics follow in
  stages), `creator/references/golden-examples.md` (imitate the move,
  not the sentence), `creator/references/source-hierarchy.md`,
  `creator/references/templates.md`, `creator/references/superseded.md`,
  and `creator/scripts/script_stage.py`.
- **Review/QC** — checking the script: `review-qc/review-checklist.md`
  [TEST], `review-qc/references/recurring-defects.md`, and
  `review-qc/scripts/script_check.py`. The reviewer does not change
  the script; the creator patches.

This file holds only procedure and gates; rules are not copied here.

## Procedure — nine stations

1. **Arc audit, region by region**: sweep every region of the time
   slice; an empty region is declared empty with its reason. Each
   region gets a verdict — spine, supporting, flash, or cut — with
   reasons, in an audit document. The audit's event list goes to
   Skipper for the G0 verdict, and the title year range is set from
   the audit's edge events
   (`skill/01-script/script-forge/creator/script-rules.md` §2). No outline
   before G0 passes.
2. **Outline**: acts/blocks, families, one irony sentence per family
   (`skill/01-script/script-forge/creator/script-rules.md` §2). The outline is
   approved by Skipper before prose.
3. **Fact cards**: primary and backup cards separated; every claim
   sourced, unverified claims marked. Cards follow
   `skill/01-script/script-forge/creator/script-rules.md` §2.
4. **One full draft** in stage format: `## PROLOG`, `## BABAK …`,
   `### Blok n — …`, lines `- **CODE** [TAHUN: …] — VO text`, `[NAPAS]`
   markers, and breathing-pause summaries as their own VO lines.
   The prologue and flashes follow
   `skill/01-script/script-forge/creator/script-rules.md` §2.1.
5. **Machine check**: `creator/scripts/script_stage.py check` FAIL 0 and
   `script_stage.py sources` FAIL 0; every READ item answered in
   writing. A script with FAIL > 0 is not sent to a reviewer.
6. **One full review** (review-qc lane): run
   `review-qc/review-checklist.md` [TEST] and
   `review-qc/references/recurring-defects.md`; MUST-FIX and
   SUGGESTION findings separated, no numeric score; the reviewer
   opens the sources of risky lines and does not change the script.
   A review brief that needs fact verification states so explicitly.
7. **Patch every MUST-FIX** in one new version; the old version is not
   overwritten. Later rounds use only the diff pack
   (`script_stage.py diff-pack`) until 0 MUST-FIX. At most three
   versions. Reviewer replacements are drafts: check their card and
   neighbours first. If MUST-FIX items remain at the third version,
   stop patching, return to the leaking station (outline or cards),
   and report to Skipper. A gate never passes because rounds ran out.
8. **Read aloud**, then **lock by Skipper**. His verdict is the final
   lock and overrides metrics. At most 2 revision rounds per gate.
9. **Sync once** from the locked text: shot plan and subtitles,
   `script_stage.py sync` FAIL 0 before assembly. VO is recorded only
   from locked text. Handoff: this station runs only when the
   story-and-shots v2 skill exists; the script stage itself ends at
   station 8. Subtitles are rebuilt from the measured VO.

## Commands

Working file: `script-<slug>-v<n>-stage.md`, kept with the episode's
working files (never in this repository).

```text
S=skill/01-script/script-forge/creator/scripts/script_stage.py
python3 -I $S check script.md [--old old.md]
python3 -I $S sources script.md cards.md [--only-new old.md]
python3 -I $S names script.md
python3 -I $S appendix script.md
python3 -I $S diff-pack new.md old.md
python3 -I $S sync script.md shot_plan.json
```

## Gates

- Machine gate FAIL 0; every VO line has a card
  (`creator/script-rules.md` §2). [UNVERIFIED] is an extra mark on a
  carded line, never a
  substitute for a card.
- Every changed line is read together with two neighbours on each side.
- Scan the new script's violence lines; record their IDs for
  documentary tone and non-graphic stills
  (`skill/01-script/script-forge/creator/script-rules.md` §2; the QC topic is
  not in the v2 repository yet).
- The full numbered script is shown for verdict; locking happens only
  on Skipper's verdict.
