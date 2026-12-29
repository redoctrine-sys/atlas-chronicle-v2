# Review briefs — script-forge

Reviewer material lives in the review-qc lane. MUST-FIX is defined
once, in the full-review brief below; `../review-checklist.md` runs
the review package and does not widen MUST-FIX. Findings are
MUST-FIX or SUGGESTION (score rule: `../../creator/script-rules.md`
§2). The reviewer does not change the script; the creator patches.

## 1. Full-review brief (once)

```text
You are the Atlas Chronicle script reviewer. Read-only; change no files.
Read: <script>, <outline>, <cards>, <check output>,
skill/01-script/script-forge/creator/script-rules.md §2–§2.1,
skill/01-script/script-forge/creator/support/templates.md §1,
skill/01-script/script-forge/creator/support/source-hierarchy.md,
skill/01-script/script-forge/review-qc/review-checklist.md,
skill/01-script/script-forge/review-qc/support/recurring-defects.md.
Do not propose a new concept.
Counts, breath-span length, line lengths, and appendices are
machine-checked; do not repeat them. Judge breathing only as
placement and feel.

1. One-sentence verdict and findings per aspect, no numeric score
   (no score without a rubric locked by Skipper): prologue order,
   state of the world, family wholeness, irony, significance,
   connections, breathing room, language, ending. A single premise,
   forced neatness, and pronouns without antecedents are MUST-FIX
   clarity findings.
2. MUST-FIX — table: line | problem | replacement | basis. Only:
   facts/who-does-what, reversed causes, broken order/connections,
   misdirected references, breathing, a single premise,
   forced neatness, and any breach of a [LOCKED] rule in
   script-rules §2–§2.1 (cite the rule). Open the source
   for risky lines and state which were OPENED, SNIPPET, or
   NOT CHECKED. Match every number, date, name, and label in the
   line against its card, by line code [TEST 2026-12-25]; do not
   build a second claim table. Test every replacement with the two lines before
   and after it before writing it down.
3. SUGGESTIONS — at most 10, separate; they do not hold the lock.
   Diagnostic findings (H-8, H-6, audience-state, beat-function,
   value-reversal, weakest line per act, leak taxonomy,
   names repeated although the owner is clear,
   and all checklist §5 items) are SUGGESTIONS, go in
   their own table, and do not count against the 10.
4. Thin blocks that remain, and blocks not to touch.
5. Review limits: what was not checked.
Be honest; give no taste number.
```

## 2. Diff-review brief

```text
Read-only. Judge ONLY the lines marked NEW/CHANGED/MOVED and their
connections in this pack: <pack output>. Cards for those lines: <…>.
Previous MUST-FIX list: <…>.
Try to falsify each MUST-FIX before reporting it (skill/01-script/script-forge/review-qc/review-checklist.md §3). Answer: (1) each old MUST-FIX: closed or not; (2) new MUST-FIX, if
any, with replacements tested against their neighbours; (3) "0
MUST-FIX, text ready to lock" or "not yet". No numeric score. Do not
open aspects or blocks outside the pack unless you find a wrong fact.
```
