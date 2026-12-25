---
name: script-forge
description: "Write and revise Atlas episode scripts from fact cards to numbered VO lines ready to lock."
---

# script-forge

Active rules: `skill/01-script/script-forge/script-rules.md` (the single
canonical home for script rules; other topics follow in stages).
This skill holds only procedure and gates; rules are not copied here.
Example sound: `references/golden-examples.md` (imitate the move, not
the sentence). Working references: `references/source-hierarchy.md`,
`references/templates.md`, `references/recurring-defects.md`.

## Procedure — nine stations

1. **Arc audit, region by region**: sweep every region of the time
   slice; an empty region is declared empty with its reason. Each
   region gets a verdict — spine, supporting, flash, or cut — with
   reasons, in an audit document. The audit's event list goes to
   Skipper for the G0 verdict, and the title year range is set from
   the audit's edge events
   (`skill/01-script/script-forge/script-rules.md` §2). No outline
   before G0 passes.
2. **Outline**: acts/blocks, families, one irony sentence per family
   (`skill/01-script/script-forge/script-rules.md` §2). The outline is
   approved by Skipper before prose.
3. **Fact cards**: primary and backup cards separated; every claim
   sourced, unverified claims marked. Cards follow
   `skill/01-script/script-forge/script-rules.md` §2.
4. **One full draft** in stage format: `## PROLOG`, `## BABAK …`,
   `### Blok n — …`, lines `- **CODE** [TAHUN: …] — VO text`, `[NAPAS]`
   markers, and breathing-pause summaries as their own VO lines.
   The prologue and flashes follow
   `skill/01-script/script-forge/script-rules.md` §2.1.
5. **Machine check**: `scripts/script_stage.py check` FAIL 0 and
   `script_stage.py sources` FAIL 0; every READ item answered in
   writing. A script with FAIL > 0 is not sent to a reviewer.
6. **One full review**: MUST-FIX and SUGGESTION findings separated, no
   numeric score; the reviewer opens the sources of risky lines and
   does not change the script. A review brief that needs fact
   verification states so explicitly.
7. **Patch every MUST-FIX** in one new version; the old version is not
   overwritten. Later rounds use only the diff pack
   (`script_stage.py diff-pack`) until 0 MUST-FIX. At most three
   versions.
8. **Read aloud**, then **lock by Skipper**. His verdict is the final
   lock and overrides metrics. At most 2 revision rounds per gate.
9. **Sync once** from the locked text: shot plan and subtitles,
   `script_stage.py sync` FAIL 0 before assembly. VO is recorded only
   from locked text.

## Gates

- Machine gate FAIL 0; no line without a card or an [UNVERIFIED] mark.
- Every changed line is read together with two neighbours on each side.
- Scan the new script's violence lines; record their IDs for
  documentary tone and non-graphic stills
  (`skill/01-script/script-forge/script-rules.md` §2; the QC topic is
  not in the v2 repository yet).
- The full numbered script is shown for verdict; locking happens only
  on Skipper's verdict.
