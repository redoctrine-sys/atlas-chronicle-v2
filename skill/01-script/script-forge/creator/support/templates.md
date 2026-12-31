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

| Act | Block | Years | Family (visit #) | Who | Why we move here | What changes | Why it matters | Effect on other families | One-sentence irony | Entry bridge | Picture plan | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

`Why we move here` is one of: consequence · same person or road ·
same problem, opposite choice · answers a question · unfinished
business. "Same year" is not a reason. The first block writes why the
story starts there. `script_stage.py outline <outline.md>` FAILs on an
empty `Why we move here`, `What changes` or `Picture plan` cell.

Check before submitting: every cell filled (irony cell may read
"none found — diagnosis"; arc strength is never a gate) · at most 3 visits per
family (act spine 4, declared) · backward jumps marked · 0 blocks
that only "happened in the same year".

Value-reversal test [TEST 2026-12-25]: for each block (does not apply
to flashes, whose job is to inform, or to the epilogue block, whose
locked job is each arc's final fate),
name the value
at entry and at exit (fortune, power, knowledge, safety). A block
whose value does not turn is evidence for flash or cut; a spine block
is expected to turn; report it if not. The turn always rests on a fact card, never invented
detail.

## 2. Fact cards — `cards-<slug>.md`

One table per block. Column names exact; the stage script reads them.

| Code | Who → action → object → order | Source 1 | Source 2 | Status | Safe wording / note |
|---|---|---|---|---|---|
| PA10c | Louis (wounded twice) → refuses to leave → Emperor Baldwin; after the pursuit | Villehardouin, <URL> | <second text, URL/page> | PASS | — |

Era names, one table per episode, filled while the cards are made:

| Modern name | Name in that year | Years | Source |
|---|---|---|---|

- **Code** = script line code; several codes may be comma-separated.
  Before the draft, use temporary codes.
- **Status:** `PASS` (two independent sources opened) ·
  `PASS — SINGLE SOURCE` (distanced wording only) · `NON-FACT`
  (bridge, question, punch with no new claim) · `UNVERIFIED`
  (claim not yet checked: line must carry [UNVERIFIED] +
  attribution in VO; `sources` READs it, FAILs if unmarked) ·
  `BACKUP` · `REJECT`. Optional `Tier` column (source-hierarchy
  tiers); without it, tier/independence is checked by eye.
- A source carries a URL or page. A name alone is not a source.
- The script rejects known derivative sites; unknown ones remain the
  writer's responsibility. Source judging: `source-hierarchy.md`.

## 3. Version notes — `version-notes-<slug>.md`

| Version | Date | Trigger | Lines changed (from check) | MUST-FIX rejected + reason | Gate |
|---|---|---|---|---|---|

## 4. Arc audit — `audit-<slug>.md` (station 1, before G0)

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

## 5. Stage format — `script-<slug>-v<n>-stage.md`

```text
# Script: <title>
STATUS: DRAFT | READY TO LOCK | LOCKED BY SKIPPER <date>
## PROLOG
- **P01** [TAHUN: 1251–1264] — <VO text>
- **[NAPAS]**
## BABAK I — <years> · <act title>
### Blok 1 — <family> · <visit I–IV, if more than one> (<years>)
- **B1-01** [TAHUN: 1251] — <VO text>
- **JN1** [TAHUN: 1253] — <summary of the finished block + bridge>
- **[NAPAS — hening 3 s]**      (act boundary or heaviest punch only)
- **[QUOTE 7 s — <author, edition, page>: "<verbatim>"]**
  (act boundary or heaviest punch only; verified quote only)
- **[Layar gelap]**             (after the final punch; no VO after it)
## Lampiran A                   (printed by `script_stage.py appendix`)
```

Keep these Indonesian tokens; the parser reads them. The body stops
at `## Lampiran`; `### Block n` and `[HENING]` are not recognised.
One code = one line, never reused. Aim for ≤25 words per line;
no sentence over 30 words [TEST, machine READ]; more than 3
sentences or 40 words in one VO line is a machine FAIL (locked rule).

Counts in the appendix are pasted from `script_stage.py appendix`
after the last edit, never typed. `check` compares them with the body
and prints READ when they differ.

Year marker: the year of that line's event; `A–B` for a process,
`A→B` for two points (older first), `c.` for uncertain, `TODAY` for
the present. It is never read aloud.
