---
name: script-forge
description: "Write and revise Atlas episode scripts from fact cards to numbered VO lines ready to lock."
---

# script-forge

This folder is the only home of script-forge (Skipper 2026-12-29 10:51
WIB, R-39). A copy anywhere else is read-only history: a rule changed
there does not exist until it is written here.

Two lanes (Skipper, 2026-12-25):

- **Creator** — making the script: `creator/script-rules.md` (the
  single canonical home for script rules; other topics follow in
  stages), `creator/support/golden-examples.md` (imitate the move,
  not the sentence), `creator/support/source-hierarchy.md`,
  `creator/support/templates.md`, `creator/support/superseded.md`,
  and `creator/scripts/script_stage.py`.
- **Review/QC** — checking the script: `review-qc/review-checklist.md`
  [TEST], `review-qc/support/review-briefs.md`,
  `review-qc/support/recurring-defects.md`, and
  `review-qc/scripts/script_check.py`.
- **Shared** — `lint_rules.py` at this folder's root: declarative
  lint rules and internal-ID leak patterns used by both lanes;
  neither lane imports from the other.

This file holds only procedure and gates; rules are not copied here.

## Procedure — nine stations

1. **Arc audit, region by region**: sweep every region of the time
   slice; an empty region is declared empty with its reason. Each
   region gets a verdict — spine, supporting, flash, or cut — with
   reasons, in an audit document. The audit's event list goes to
   Skipper for the G0 verdict, and the title year range is set from
   the audit's edge events
   (`skill/01-script/script-forge/creator/script-rules.md` §2;
   template `creator/support/templates.md` §4). No outline
   before G0 passes.
2. **Outline**: acts/blocks, families, one irony sentence per family
   (`skill/01-script/script-forge/creator/script-rules.md` §2;
   template `creator/support/templates.md` §1). The outline is
   approved by Skipper before prose.
3. **Fact cards**: primary and backup cards separated; every claim
   sourced, unverified claims marked. Cards follow
   `skill/01-script/script-forge/creator/script-rules.md` §2
   (template `creator/support/templates.md` §2).
4. **One full draft** in stage format: `## PROLOG`, `## BABAK …`,
   `### Blok n — …`, lines `- **CODE** [TAHUN: …] — VO text`, `[NAPAS]`
   markers, and breathing-pause summaries as their own VO lines.
   The prologue and flashes follow
   `skill/01-script/script-forge/creator/script-rules.md` §2.1
   (stage format `creator/support/templates.md` §5).
   Each block is written by `creator/script-rules.md` "Resep menulis
   satu blok" and passes the four-question test in "Rasa tanya dan
   alasan penonton dibawa ke sini" [TEST] before the draft is handed
   over.
5. **Machine check**: `creator/scripts/script_stage.py check` FAIL 0 and
   `script_stage.py sources` FAIL 0; run
   `review-qc/scripts/script_check.py lint` for stage directions, long
   quotes, and repeated "imagine"; every READ item answered in
   writing. Answers go in the version-notes file, under the table.
   A script with FAIL > 0 is not sent to a reviewer.
6. **One full review** (review-qc lane): the review is a separate
   pass by a reviewer who did not write the draft; brief from
   `review-qc/support/review-briefs.md` §1; run
   `review-qc/review-checklist.md` [TEST] and
   `review-qc/support/recurring-defects.md`; MUST-FIX and
   SUGGESTION findings separated (score rule:
   `creator/script-rules.md` §2); the reviewer opens the sources of
   risky lines and does not change the script. A review brief that
   needs fact verification states so explicitly.
7. **Patch every MUST-FIX** in one new version (version notes:
   `creator/support/templates.md` §3; diff brief:
   `review-qc/support/review-briefs.md` §2); the old version is not
   overwritten. Later rounds use only the diff pack
   (`script_stage.py diff-pack`) until 0 MUST-FIX. At most three
   versions. Reviewer replacements are drafts: check their card and
   neighbours first. If MUST-FIX items remain at the third version,
   stop patching, return to the leaking station (outline or cards),
   and report to Skipper. A gate never passes because rounds ran out.
8. **Read aloud** (names first: the read-aloud test for names in
   `review-qc/review-checklist.md` §5; a scratch TTS listen is
   allowed, it is never a delivered VO; flag stretches that only
   make sense with the image — `review-qc/review-checklist.md` §5
   [TEST]), then **lock by Skipper**. On Skipper's verdict,
   set `STATUS: LOCKED BY SKIPPER <date>`. His verdict is the final
   lock and overrides metrics. At most 2 revision rounds per gate.
9. **Sync once** from the locked text: shot plan and subtitles,
   `script_stage.py sync` FAIL 0 before assembly. VO is recorded only
   from locked text. Subtitles are rebuilt from the measured VO;
   subtitle visibility/cue rules are owned downstream (05/07),
   `sync` checks codes, order and text only. `sync` reads both
   shot-plan shapes: stage-04 per-block `{"beats": [{"baris":
   [codes], "vo": text}]}` (codes covered in order, joined `vo`
   equals joined script text) and the legacy
   `{"baris": [{"kode", "teks", …}]}` (Indonesian keys are the
   existing data format).

**New script** (from episode 3): the outline carries the story-path
columns and passes `script_stage.py outline`; one sample block is
approved before the rest is drafted; a scratch TTS listen is allowed
before lock. Rules: `creator/script-rules.md`, "Cara kerja naskah
baru".

## Commands

Working draft: `script-<slug>-v<n>-stage.md`, kept with the
episode's working files outside this repository; the finished
script result enters `result/` under the canonical naming rule
(Skipper 2026-12-25). Run from the repository root.

```text
S=skill/01-script/script-forge/creator/scripts/script_stage.py
python3 -I $S outline outline.md
python3 -I $S check script.md [--old old.md]
python3 -I $S sources script.md cards.md [--only-new old.md]
python3 -I $S names script.md
python3 -I $S appendix script.md
python3 -I $S diff-pack new.md old.md
python3 -I $S sync script.md shot_plan.json
python3 -I skill/01-script/script-forge/review-qc/scripts/script_check.py lint script.md
```

## Gates

- Machine gate FAIL 0; every VO line has a card
  (`creator/script-rules.md` §2). [UNVERIFIED] is an extra mark on a
  carded line, never a
  substitute for a card.
- Changed-line neighbour check: `creator/script-rules.md` §2.
- Scan the new script's violence lines; record the IDs in the
  version-notes file, for
  documentary tone and non-graphic stills
  (`skill/01-script/script-forge/creator/script-rules.md` §2;
  downstream QC home `skill/08-qc/`, pointed to here).
- The full numbered script is shown for verdict; locking happens only
  on Skipper's verdict.
