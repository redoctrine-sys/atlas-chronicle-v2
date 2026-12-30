# Review checklist — script-forge

[TEST 2026-12-25] Review package adopted for trial from the enrichment
review; it becomes a rule only after Skipper's verdict on a real
episode. Findings are MUST-FIX or SUGGESTION (score rule:
`../creator/script-rules.md` §2; MUST-FIX is defined once in
`support/review-briefs.md`). The reviewer does not change the
script; the creator patches.

Run at station 6 (one full review), after the machine gate passes.

## 1. Audience-state audit

Every 30–90 seconds of script, state what the viewer now knows, what
question is open, and what they are waiting for. Flag stretches where
nothing new is learned and no question is open. Breathing-pause (JN)
summaries are locked and are not flagged as recap.

[TEST 2026-12-25] Question chain per block: state the question each
block answers and the one it opens; a block answering and opening
nothing is flagged (flash/JN/prologue/epilogue exempt).

## 2. Beat-function test

Every beat must do a job: plant, turn, pay off, bridge, breathe, or
inform (state of the world). An unrelated flash that informs is
doing its locked job and is never suggested for cutting on that
ground. "inform" never excuses a block with no scene and no
tragedy (script-rules §2, LOCKED 2026-12-24). A beat with no
function is a SUGGESTION to cut; prologue, block
order and ending are Skipper's decision. A beat doing two jobs badly
is split or simplified.

[TEST 2026-12-25] What-breaks per block: remove the block in your
head; if nothing downstream breaks, suggest cutting or merging it.
(flash, JN, prologue, epilogue and locked lines exempt; an informing flash is never flagged here)

## 3. Falsification pass on MUST-FIX

Before a MUST-FIX finding triggers a patch, try to falsify it: open
the cited source, read the two neighbours on each side, and state the
strongest reading under which the line is already correct. A finding
that does not survive its counter-diagnosis is downgraded to
SUGGESTION with the reason recorded.

## 4. Trial diagnostics

Run H-8, H-6 and the value-reversal test as defined in their homes
(`../creator/script-rules.md` §2; `../creator/support/templates.md`
§1). Findings are SUGGESTION only. Name the single weakest line per
act and why, as a SUGGESTION with no number attached [TEST 2026-12-25].
Skip the prologue frame and the final punch.

[TEST 2026-12-25] Leak taxonomy: name weak stretches empty /
repeated / confusing / flat / tiring, so the patch targets the named
leak.

## 5. beegnyc diagnostics [TEST 2026-12-25, trial proposal]

SUGGESTION only, no score, no numeric gate.
No item in this section may suggest cutting or rewording locked prologue, JN, flash or epilogue lines.

- Read the draft aloud without pictures before locking (the
  station-8 read-aloud; a scratch TTS listen is allowed): stretches that only
  make sense with the image are flagged.
- Read-aloud test for names [TEST 2026-12-29]: take the two READ
  lists of `script_stage.py check` ("name repeated inside one line",
  "same name in 4+ lines in a row") and say each line with the line
  before it, once. Answer per line: stiff → pronoun or role; owner
  unclear without the name → keep; contrast → keep. Then read only
  the replacements to someone, or cover the page, and ask of every
  pronoun: who is it? One wrong or slow answer restores the name.
  An empty list is not the goal: the machine cannot hear contrast.
- Haiku cut test: try cutting a weak stretch hard; if nothing is
  lost, suggest the cut. No percentage or word-count gate.
- Pointed evidence: using the existing cards, flag a claim whose line names no concrete person, act, object or witness. No separate table; never a request for an on-screen quote.
- Fresh-reader log, no score: a reader who has not seen the script
  — not the station-6 reviewer; receives the script only — writes
  who-where-what per act from one read; mismatches with the
  intended state are findings, never a grade.
