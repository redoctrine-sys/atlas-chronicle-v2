# Templates

Trimmed from v1 `atlas-templat.md` (2026-12-25), cleaned of
superseded material: no words-per-minute pace target (duration
follows breathing; pace belongs to the voice-over stage), no fixed
count of big silences or big scenes (breathing-pause rules govern),
no general-path genre/mode/register header. Copy the part needed.

## 1. Outline — `outline-<slug>.md`

```text
# Outline: The World When <marker event> Fell (<year>–<year>)
Status: DRAFT | APPROVED BY SKIPPER <date>
Time marker, not the centre: <title event>
Prologue: age marker <…> · city descriptor <…> · tragedy
  <subject → object> · flashes west to east → paying block: <…> → <block>
Prologue promises → blocks that pay them: <promise> → <block> | …
Deliberately NOT promised (late-act surprises): <…>
Final line of the film (the punch): <…>
Open decisions for Skipper: <…>
```

| Act | Block | Family (visit #) | Who | Why it matters | Effect on other families | One-sentence irony | Entry bridge | Verdict |
|---|---|---|---|---|---|---|---|---|

Check before submitting: every cell filled · at most 3 visits per
family (act spine 4, declared) · backward jumps marked · 0 blocks
that only "happened in the same year".

Value-reversal test [TEST 2026-12-25]: for each block, name the value
at entry and at exit (fortune, power, knowledge, safety). A block
whose value does not turn is evidence for flash or cut; a spine block
must turn. The turn always rests on a fact card, never invented
detail.

## 2. Fact cards — `cards-<slug>.md`

One table per block. Column names exact; the stage script reads them.

| Code | Who → action → object → order | Source 1 | Source 2 | Status | Safe wording / note |
|---|---|---|---|---|---|
| PA10c | Louis (wounded twice) → refuses to leave → Emperor Baldwin; after the pursuit | Villehardouin, <URL> | <second text, URL/page> | PASS | — |

- **Code** = script line code; several codes may be comma-separated.
  Before the draft, use temporary codes.
- **Status:** `PASS` (two independent sources opened) ·
  `PASS — SINGLE SOURCE` (distanced wording only) · `NON-FACT`
  (bridge, question, punch with no new claim) · `BACKUP` · `REJECT`.
- A source carries a URL or page. A name alone is not a source.
- The script rejects known derivative sites; unknown ones remain the
  writer's responsibility. Source judging: `source-hierarchy.md`.

## 3. Full-review brief (once)

```text
You are the Atlas Chronicle script reviewer. Read-only; change no files.
Read: <script>, <outline>, <cards>, <check output>. Locked concept:
../script-rules.md §2–§2.1. Do not propose a new concept.
Counts, breathing, line lengths, and appendices are machine-checked;
do not repeat them.

1. One-sentence verdict and findings per aspect, no numeric score
   (no score without a rubric locked by Skipper): prologue order,
   state of the world, family wholeness, irony, significance,
   connections, breathing room, language, ending. A single premise,
   forced neatness, and pronouns without antecedents are MUST-FIX
   clarity findings.
2. MUST-FIX — table: line | problem | replacement | basis. Only:
   facts/who-does-what, reversed causes, broken order/connections,
   misdirected references, missed irony, breathing. Open the source
   for risky lines and state which were OPENED, SNIPPET, or
   NOT CHECKED. Test every replacement with the two lines before
   and after it before writing it down.
3. SUGGESTIONS — at most 10, separate; they do not hold the lock.
4. Thin blocks that remain, and blocks not to touch.
5. Review limits: what was not checked.
Be honest; give no taste number.
```

## 4. Diff-review brief

```text
Read-only. Judge ONLY the lines marked NEW/CHANGED/MOVED and their
connections in this pack: <pack output>. Cards for those lines: <…>.
Previous MUST-FIX list: <…>.
Answer: (1) each old MUST-FIX: closed or not; (2) new MUST-FIX, if
any, with replacements tested against their neighbours; (3) "0
MUST-FIX, text ready to lock" or "not yet". No numeric score. Do not
open aspects or blocks outside the pack unless you find a wrong fact.
```

## 5. Version notes — `version-notes-<slug>.md`

| Version | Date | Trigger | Lines changed (from check) | MUST-FIX rejected + reason | Gate |
|---|---|---|---|---|---|

## 6. Arc audit — `audit-<slug>.md` (station 1, before G0)

| Region | Event (exact date) | Who does what to whom | Significance | One-sentence irony | Sources | Verdict: spine/supporting/flash/cut | Reason |
|---|---|---|---|---|---|---|---|

An empty region is declared empty with its reason. The event list
goes to Skipper for the G0 verdict; the title year range is set from
the audit's edge events.

Terms: **family** = one actor-group's whole arc (pre–event–post);
**arc** = a family's thread across blocks; **spine** = the related
arc that carries the episode; **flash** = an unrelated one-scene
window; **act** = a year band of blocks; **block** = one visit to
one family; **visit** = one block of a family; **breathing pause /
JN** = the spoken summary + bridge at a block/act boundary;
**punch** = the closing line a block or film lands on; **G0** =
Skipper's approval of the event list before any script work.

## 7. Stage format — `script-<slug>-v<n>-stage.md`

```text
# Script: <title>
STATUS: DRAFT | READY TO LOCK | LOCKED BY SKIPPER <date>
## PROLOG
- **P01** [TAHUN: 1251–1264] — <VO text>
- **[NAPAS]**
## BABAK I — <years> · <act title>
### Blok 1 — <family> (<years>)
- **B1-01** [TAHUN: 1251] — <VO text>
- **JN1** [TAHUN: 1253] — <summary of the finished block + bridge>
- **[NAPAS — hening 3 s]**      (act boundary or heaviest punch only)
- **[Layar gelap]**             (after the final punch; no VO after it)
## Lampiran A                   (printed by `script_stage.py appendix`)
```

Keep these Indonesian tokens; the parser reads them. The body stops
at `## Lampiran`; `### Block n` and `[HENING]` are not recognised.
One code = one line, never reused. Aim for ≤25 words per line; no
sentence over 30 (machine FAIL).

Year marker: the year of that line's event; `A–B` for a process,
`A→B` for two points (older first), `c.` for uncertain, `TODAY` for
the present. It is never read aloud.
