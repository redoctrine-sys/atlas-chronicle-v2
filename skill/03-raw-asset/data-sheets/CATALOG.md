# Data Sheets — Raw Asset Catalog (Atlas Chronicle v2)

Current state, corrected 2026-12-28. This catalog describes the
files actually in `result/`; `result/MANIFEST.json` is the
machine-readable inventory (name, size, sha256, licence, status
with the verdict record per file).

**`result/` holds locked files only: 49 files, all locked.**
Skipper's verdict 2026-12-28 17:31 WIB, "Sisakan yang udah
dikunci coba" (category 4 data-sheets exploration): the 29
test/UNSELECTED files still in `result/` were deleted the same
day — family-tree old test (6, incl. the Mongol tree JSON),
episode example cards T3/P3/A3 UNSELECTED (10), claim-sheet test
(2), vignette test (5), A3 uji (1), stale contact sheets (5).
They are recorded in `creator/support/superseded.md`, not kept as
candidates. The gate (`review-qc/scripts/data_sheets_check.py
--inventory`) FAILs any inventory entry that is not locked, so a
test/UNSELECTED file cannot return to `result/` silently.

The previous version of this catalog (compiled 2026-12-25 from v1)
claimed no asset files were copied into v2 and every item was
[UNSELECTED — awaiting Skipper selection]. That was stale
migration residue: the files had been migrated and 66 of them
locked on 2026-12-23/26. It is replaced by this file.

[LOCKED Skipper 2026-12-28 18:33 WIB "Iya boleh gitu. Lalu juga kartu tokoh selalu generate baru ketika tokoh berbeda namun konsisten di sepanhan video dengan kartu yang sama. Acuan qcnya adalah style dama dengan yang kita kunci. Begituoun dengan family tree"]
The kartu-tokoh/ and family-tree/ locked specimens are the QC
style reference (§9/§10, rules §11): a production card/tree is
generated new per figure/lineage, the same figure/lineage keeps
the same card/tree throughout the video, kartu tokoh is used
when an important figure is first introduced and family tree
when lineage determines the decision.

## Locked files in result/ (49) — three groups (current)

Skipper 2026-12-28 18:09 WIB: "Oke rapikan folder data sheet
sekatanh. Harisnya cuma ada 3 ya? Family tree, scroll fact dan
kartu tokoh?" The old `scroll/`, `scroll-variasi/`, `t3/` and
`contact-sheet/` folders were merged into the three groups
below (contact sheets live with their group); gate inventory
FAILs any entry outside them.

| Group | Files | Locked |
|---|---|---|
| `scroll-fact/` — scroll peletakan 1 (base gulungan, 8 border + 8 font alpha layers + contact sheet; coloured city still deleted 2026-12-28 18:07 magenta fringe), still contoh kota sepia example image rules §8, scroll border variatif + flow potong-jangan-scale (border/potong/font alpha set + contact sheet; 4 solid-magenta generate-raw deleted 18:02, 6 coloured stills deleted 18:07) | 38 | Skipper 2026-12-26 19:42/19:48/19:51 WIB |
| `kartu-tokoh/` — kartu tokoh dua variasi: panel lengkung + sketsa sepia samping + contact sheet | 3 | Skipper 2026-12-26 20:34 WIB |
| `family-tree/` — family tree visual model lima layer: base-parch, border, tree, portrait, name-border, hasil akhir + 2 contact sheets | 8 | Skipper 2026-12-26 23:02 WIB |

Rules for each group live in `creator/data-sheets-rules.md`
(§1 cards, §6–§8 scroll, §9 kartu tokoh, §10 family tree); this
catalog does not restate them.

## New data sheet, new folder (future)

[LOCKED Skipper 2026-12-28 18:13 WIB "Oke buat aturan. Jima nanti ada perlu data sheet. Bisa recrete baru dengan folder yang baru juga"] The
three groups above are not a closed set. A future data sheet
that fits none of them may be recreated new in a new group
folder under `result/`, not forced into an old group and not by
reviving a merged/deleted folder. The new folder requires
Skipper's verdict (proof locked by his eye before entering
`result/`) and is recorded here as a new group row with that
verdict, in `creator/data-sheets-rules.md` as its own section,
and in `result/MANIFEST.json` as locked entries; gate inventory
FAILs a new folder that CATALOG + rules do not record with a
Skipper verdict + date.

Shared furniture of the locked family: parchment plaque
(246,236,212), sepia frame (122,90,52), Cormorant SC + Italianno
primary sheet font (Alegreya documented additional option),
figure/event title in event red (154,44,36), shield token 50×61
from `../shield/result/` (locked CoA, no invented emblem). Fonts
are SIL OFL 1.1 (see `../typography/`); card designs and renderer
are project-proprietary. Per-file licence is in
`result/MANIFEST.json`.

## No test assets remain

The test types/model of the 2026-12-24 catalog exploration
(D-06 two opposing claims, D-07 one-block timeline, D-08
debt/money chain, D-09 two-city comparison, D-10 small map + name
list, D-11 Vox-classic-Atlas model, D-12 claim states, D-13
fullscreen sizing, D-14 inset anchor) keep their [TEST pending
Skipper] rules in `creator/data-sheets-rules.md` §3–§5, but they
have **no example/result files in this repo** after the
2026-12-28 deletion. A future proof for any of them is generated
fresh, shown to Skipper, and only enters `result/` once locked.

Family-tree content is per-episode data supplied by the shot plan
(rules §10); the deleted Mongol tree JSON was a test specimen,
not a template, and `creator/scripts/pohon_keluarga.py` no longer
has a default data file — it refuses to render without explicit
episode data.

## Explicitly not carried

- Coloured city stills with magenta fringe (peletakan1 still
  kota alpha + scroll-variasi still A–F) deleted 2026-12-28
  18:07 WIB — style reference is the sepia parchment example
  image, rules §8.
- Old T3/P3/A3 panel version (6 files) deleted 2026-12-28
  18:08 WIB, superseded by the sepia scroll.
- The 4 solid-magenta generate-raw scroll-variasi files
  (generate-c/d/e/f webp) deleted 2026-12-28 18:02 WIB —
  chroma-key intermediates, not style references; record in
  `creator/support/superseded.md`.
- The 29 test/UNSELECTED files deleted 2026-12-28 (above) —
  superseded record in `creator/support/superseded.md`.
- C3/C3c date chip — deleted 2026-12-27 20:03 WIB, Skipper:
  never locked by him; year chip is the code-drawn red-blip model
  (environment §1O).
- Raw Vox look (dark background, large sans, yellow highlight,
  collage/halftone) — comparison example only 2026-12-24; only its
  sequencing technique was borrowed into D-11.
- Inset over a still — judged "kurang oke" 2026-12-24; stills stay
  clean, inset belongs on data sheets (D-14).
