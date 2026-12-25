---
name: continuity-review
description: "Pre-render continuity QC for Atlas: prepare the QC pack (frame manifest, contact sheets, fact pack, one claim sentence per shot) and judge frame content against story, fact sheet and sibling shots before final render. Verdicts PASS / FIX (one variable) / FAIL per image; hands the verdict list to video-qa."
---

# continuity-review

Two lanes (Skipper, 2026-12-25):

- **Creator** — preparing QC material, not making stills/maps:
  `creator/continuity-rules.md` (the single canonical home for
  continuity-review rules), `creator/references/` (frame-manifest
  schema, contact sheet + fact pack format, superseded), and no
  generator scripts — the pack is assembled from owner-stage assets.
- **Review/QC** — judging the pack: `review-qc/review-checklist.md`
  (gate G-CONT), `review-qc/references/` (tells / anti-PPT catalogue,
  recurring defects), and `review-qc/scripts/manifest_audit.py`
  (mechanical manifest/sheet/label audit).

This file holds only procedure and gates; rules and numbers are not
copied here — they live in `creator/continuity-rules.md`. Visual rules
themselves (map furniture, wash, still style, pop-up form) live in
their owner stages (`04-shot-plan`, `05-video-creator`, the episode's
locked format file); this skill points at the violated item and gives
the verdict, it never restates the rule with new numbers.

## Inputs and outputs

- In: shot plan / beat data and combined per-unit image manifest
  (`04-shot-plan`, `05-video-creator`), locked script (`01-script`),
  VO manifest with `teks_kanon` per unit (`02-voice-over`), fact
  sheet + period profile + visual reference sheet (`01-script`),
  stills/maps/data sheets with ID + hash, locked example per visual
  kind.
- Out: QC pack per block/episode (frame manifest, contact sheets,
  fact pack, claim sentences, blank verdict list) and, after review,
  the filled verdict list per shot/still/sheet handed to
  `08-qc/video-qa` before final render.
- Not here: generating stills, drawing maps, rewriting script or shot
  plan, loudness, burned subtitles, assembled joins, credits
  `--final`, rendered sync (all `video-qa` / `07-assembly`), taste
  verdicts (Skipper's eye).

## Procedure

1. Creator builds the frame manifest
   (`creator/references/frame-manifest.md`): one entry per unit,
   ordered final images, `potong_kata`, kind/display/owner per image,
   text exactly the locked script, on-screen labels per unit, claim
   sentence, fact references, state fingerprint (hash of beat data /
   assets / config / code / frame number).
2. Creator builds contact sheets and the fact pack
   (`creator/references/contact-sheet-and-fact-pack.md`) and declares
   each sheet complete or incomplete explicitly. A placeholder only
   ever appears on a sheet declared incomplete.
3. Mechanical audit first:
   `review-qc/scripts/manifest_audit.py --manifest frame-manifest.json
   --script <locked script>` — it opens every image/sheet file,
   verifies real sha256, parses dimensions and checks image/sheet
   integrity (header-only/stub/truncated/tiny refused,
   exact manifest types; unreadable
   dimensions FAIL + NOT MEASURED), matches panels to units, and
   compares script lines both ways. Exit 1 = FAIL items listed;
   exit 2 = cannot run; exit 3 = NOT MEASURED (e.g. no
   `--script`), never a pass. [TEST] findings WARN and do not
   hold the gate (incl. absent `important_names` [TEST pending
   Skipper]), except integration-gate items. The audit WARNs on
   every sheet that the in-image panel/label check is MANUAL and
   mandatory — `panels_detail` alone never proves a sheet. Render hold [LOCKED 2026-12-25, owned
   by `07-assembly`]: no full-episode render without a new Skipper
   order, however green this gate is.
4. Review/QC judges content at full size per still plus the sheet
   gate, per `review-qc/review-checklist.md` (G-CONT). One verdict per
   image: PASS / FIX (single named variable) / FAIL. A recorded
   defect is FAIL until fixed, or accepted explicitly by Skipper and
   recorded as a Skipper decision — never as a QC pass.
5. Hand the verdict list to `video-qa` before final render. Content
   defects found later in the assembled file come back here as
   continuity findings and are fixed in data/assets + skill; they are
   not re-judged as a new check in video-qa.
6. Every new failure caught here births an upstream lock in the owner
   stage, not only a new check item here.

## Commands

```text
C=skill/08-qc/continuity-review
python3 -I $C/review-qc/scripts/manifest_audit.py --manifest frame-manifest.json --script locked-script.md
python3 -I $C/tests/run_fixtures.py
```
