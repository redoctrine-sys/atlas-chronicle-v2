# Data Sheets — Raw Asset Catalog (Atlas Chronicle v2)

Classification only, compiled 2026-12-25 from the v1 sources named in
each row. No asset files are copied into v2 by this catalog. A
"locked" or "test" status below is the item's **v1** status; it does
not select the item for v2. Every item is
**[UNSELECTED — awaiting Skipper selection]** until Skipper picks it.

Shared furniture of the locked family (v1): parchment plaque
(246,236,212), sepia frame (122,90,52), Alegreya / AlegreyaSC-Bold,
figure/event title in event red (154,44,36), shield token 50×61
(plain, no invented emblem). Fonts are SIL OFL 1.1 (see
`../typography/CATALOG.md`); the card designs and renderer are
project-proprietary under the v1 repository `LICENSE`
(`~/workspace/engine-lanjut-20261218/LICENSE`).

Primary v1 sources for this whole catalog:
`~/workspace/engine-lanjut-20261218/skills/map-timeline/PANEL-DATA-SHEET.md`
and
`~/workspace/engine-lanjut-20261218/docs/PANEL-DATA-SHEET-TERKUNCI.md`,
renderer
`~/workspace/engine-lanjut-20261218/engines/atlas-chronicle-1204/engine-block/mapstyle/panel_datasheet.py`,
config
`~/workspace/engine-lanjut-20261218/engines/atlas-chronicle-1258/engine-block/configs/panel-data-sheet.json`.

## Locked variation-3 cards (4)

| # | Name | v1 source (exact) | Type | v1 status | Licence | Selection |
|---|---|---|---|---|---|---|
| D-01 | T3 — figure card | `~/workspace/engine-lanjut-20261218/skills/map-timeline/PANEL-DATA-SHEET.md`; `~/workspace/engine-lanjut-20261218/docs/PANEL-DATA-SHEET-TERKUNCI.md`; `~/workspace/engine-lanjut-20261218/engines/atlas-chronicle-1204/engine-block/mapstyle/panel_datasheet.py` | Data-sheet card (figure) | **Locked** (Skipper 2026-12-23 11:01 "Nice. Kunci ini", variation 3): generative outline court-card portrait in plaque-matching cream (symbolic token face, not a claim of the real face), name title in event red, shield 50×61 level with title+subtitle block; portrait box top flush with the name's cap height, bottom flush with the last data row; figure scaled proportionally with headroom, head/turban never cropped (crop only the lower figure). Wired into the production renderer `ep2_frame.compose_ep2` from `shot.panel_data`, with placement gate `cek_peletakan_t3` | Project-proprietary (font OFL 1.1; portrait assets are per-episode generated material, not in this catalog) | [UNSELECTED — awaiting Skipper selection] |
| D-02 | P3 — event + consequence card | Same three sources as D-01 | Data-sheet card (event) | **Locked** variation 3 (2026-12-23): event title + chronology + consequence, same parchment furniture | Project-proprietary (font OFL 1.1) | [UNSELECTED — awaiting Skipper selection] |
| D-03 | A3 — numbers, hedge-first card | Same three sources as D-01 | Data-sheet card (figures) | **Locked** variation 3 (2026-12-23): uncertainty is the headline, competing claims side by side with sources, the weaker claim dimmed, never struck through. The empty→filled column behaviour layered on A3 later is a separate test item (D-12) | Project-proprietary (font OFL 1.1) | [UNSELECTED — awaiting Skipper selection] |
| D-04 | C3c — date chip card | Same three sources as D-01 | Data-sheet card (date chip) | **Locked** variation 3 (2026-12-23): red date ribbon above the plaque + event + day-distance note; C3 seal variant rejected. Typographic entry: `../typography/CATALOG.md` T-12 | Project-proprietary (font OFL 1.1) | [UNSELECTED — awaiting Skipper selection] |

## Approved additional type (1)

| # | Name | v1 source (exact) | Type | v1 status | Licence | Selection |
|---|---|---|---|---|---|---|
| D-05 | Family tree (kinship sheet) | `~/workspace/engine-lanjut-20261218/skills/map-timeline/PANEL-DATA-SHEET.md` §"Pohon keluarga" | Data-sheet type (kinship) | **Approved new type** (Skipper 2026-12-24), style = the "lower" variant: house-coloured relation/house labels, dashed coloured lines for indirect/broken relations, red only for conflict, grey only for dead/departed, house-coloured card sublabels, plain shield token per house (UI token, not a coat of arms). Rules: main visual of its beat only, appears only on kinship beats, state changes between appearances, state follows the shot's story year, only verified relations, allies outside the tree on dashed lines. Known defects in the v1 example frames (wrong "cousins — at war" line attachment, card crossing the frame, covered text) must be fixed before production use — recorded in the source | Project-proprietary (font OFL 1.1) | [UNSELECTED — awaiting Skipper selection] |

## Test types from the 2026-12-24 catalog exploration (5)

All five: one furniture family (parchment, Alegreya, event red),
**test — awaiting Skipper's eye verdict before production use**
(source: `~/workspace/engine-lanjut-20261218/skills/map-timeline/PANEL-DATA-SHEET.md`
§"Katalog tipe — eksplorasi 2026-12-24").

| # | Name | v1 source (exact) | Type | v1 status | Licence | Selection |
|---|---|---|---|---|---|---|
| D-06 | Two opposing claims (parallel claims, two places) | `~/workspace/engine-lanjut-20261218/skills/map-timeline/PANEL-DATA-SHEET.md` §"Katalog tipe" item 5 | Data-sheet type (comparison) | Test; columns empty→filled following the spoken words (example P06 Tunis vs Castile). The only type implemented in the Vox-classic model D-11 | Project-proprietary (font OFL 1.1) | [UNSELECTED — awaiting Skipper selection] |
| D-07 | One-block timeline (sequential block dates, moving marker) | `~/workspace/engine-lanjut-20261218/skills/map-timeline/PANEL-DATA-SHEET.md` §"Katalog tipe" item 7 | Data-sheet type (timeline) | Test; not yet built in the D-11 model | Project-proprietary (font OFL 1.1) | [UNSELECTED — awaiting Skipper selection] |
| D-08 | Debt / money chain (who owes whom, arrow per beat) | `~/workspace/engine-lanjut-20261218/skills/map-timeline/PANEL-DATA-SHEET.md` §"Katalog tipe" item 8 | Data-sheet type (chain) | Test; unverified amounts are not displayed; not yet built in the D-11 model | Project-proprietary (font OFL 1.1) | [UNSELECTED — awaiting Skipper selection] |
| D-09 | Two-city comparison (two parallel columns) | `~/workspace/engine-lanjut-20261218/skills/map-timeline/PANEL-DATA-SHEET.md` §"Katalog tipe" item 9 | Data-sheet type (comparison) | Test; figures only when verified, empty stays empty | Project-proprietary (font OFL 1.1) | [UNSELECTED — awaiting Skipper selection] |
| D-10 | Small map + name list beside it | `~/workspace/engine-lanjut-20261218/skills/map-timeline/PANEL-DATA-SHEET.md` §"Katalog tipe" item 10 | Data-sheet type (map + list) | Test; explicitly not an inset over a still (inset over still judged "kurang oke", 2026-12-24) | Project-proprietary (font OFL 1.1) | [UNSELECTED — awaiting Skipper selection] |

## Test model and display rules (4)

| # | Name | v1 source (exact) | Type | v1 status | Licence | Selection |
|---|---|---|---|---|---|---|
| D-11 | "Vox style, classic Atlas version" model (two-claims sheet) | `~/workspace/engine-lanjut-20261218/skills/map-timeline/PANEL-DATA-SHEET.md` §"Model terpilih"; engine `~/workspace/engine-lanjut-20261218/engines/atlas-chronicle-1204/engine-block/mapstyle/lembar_klaim.py` | Display model for new types | **Selected test model** (Skipper 2026-12-24), not final-locked: Vox technique (one highlighted phrase, empty container shown then filled as its words are spoken, chart built following the claim, running counter) in classic Atlas grammar — parchment, wash, Alegreya, Delacroix-style generative vignette on one third of the panel at the title side (data text two thirds, never fully generative), thin sepia rule without torn edge, red phrase highlight, fullscreen by amount of information. Covers D-06/D-07/D-08 and before→after; only two-claims is implemented. Does not replace locked D-01–D-04 or D-05; not the dark/yellow/collage Vox look | Project-proprietary (font OFL 1.1; vignette assets per-episode generated) | [UNSELECTED — awaiting Skipper selection] |
| D-12 | Empty → filled → dimmed column states (X3) | `~/workspace/engine-lanjut-20261218/skills/map-timeline/PANEL-DATA-SHEET.md` §"Keputusan 24 Des" | Claim-state behaviour | **Test rule (WARN), no official verdict yet**: each A3/two-claims claim has state empty/filled/dimmed, default filled so old data is unchanged; first test P06 | Project-proprietary | [UNSELECTED — awaiting Skipper selection] |
| D-13 | Fullscreen-by-information-amount sizing | `~/workspace/engine-lanjut-20261218/skills/map-timeline/PANEL-DATA-SHEET.md` §"Ukuran tampilan" | Display-size rule | **Test rule, not final-locked**: a data sheet may go fullscreen; the reference is amount of information (much detail → fullscreen, little → panel over map/still), not a fixed size per type; applies to D-01–D-10 alike | Project-proprietary | [UNSELECTED — awaiting Skipper selection] |
| D-14 | Data-sheet inset anchor (readable territory crop) | `~/workspace/engine-lanjut-20261218/skills/map-timeline/PANEL-DATA-SHEET.md` §"Keputusan 24 Des" (inset anchor) | Inset on data sheet | **Test rule (prologue), not locked**: inset appears on data sheets, disappears on the family tree; on a fullscreen sheet it is a crop of the claimed territory, not the whole world; 586×330 px with 44 px label is a test proposal. Distinct from the locked 272×154 map inset (`../typography/CATALOG.md` T-11) | Project-proprietary (font OFL 1.1) | [UNSELECTED — awaiting Skipper selection] |

**Total: 14 items** (4 locked cards, 1 approved type, 5 test types,
4 test model/display rules).

## Explicitly not carried as candidates

- C3 date seal — rejected 2026-12-23 in favour of C3c (D-04).
- Raw Vox look (dark background, large sans, yellow highlight,
  collage/halftone) — comparison example only 2026-12-24; only its
  sequencing technique was borrowed into D-11.
- Inset over a still — judged "kurang oke" 2026-12-24; stills stay
  clean, inset belongs on data sheets (D-14).
- Whole-world 272×154 inset on a fullscreen data sheet — replaced by
  the readable territory crop proposal (D-14); the 272×154 inset
  remains locked on maps only.
