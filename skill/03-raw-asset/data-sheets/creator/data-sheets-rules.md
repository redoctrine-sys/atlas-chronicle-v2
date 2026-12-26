# Data-sheets rules

Selection made 2026-12-25 from `../CATALOG.md` under Skipper's
order "Langsung aja semua berurutan" (2026-12-25 16:25 WIB). Catalog
IDs are cited per rule so every classified item has a disposition.
One rule, one home: neighbouring folders are pointed at, not copied.

[LOCKED Skipper 2026-12-23] Shared furniture: parchment plaque (246,236,212), sepia frame
(122,90,52), event red (154,44,36), shield token 50×61 plain no
invented emblem (shield). Sheet font [LOCKED Skipper 2026-12-26
17:49 WIB]: Cormorant SC + Italianno primary (OFL files in
typography/result/font), Alegreya documented additional option
(font_opsi="alegreya" in every renderer), never deleted. Card
geometry of §1 unchanged by the font swap; rendered form stays
[TEST pending Skipper] until his eye passes it.

## §1 Locked variation-3 cards (D-01–D-04)

- [LOCKED Skipper 2026-12-23] T3 figure card (D-01): generative
  outline court-card portrait in plaque cream (symbolic token face,
  not a claim of the real face), name in event red, shield level
  with title+subtitle, portrait box flush cap-height to last data
  row, figure scaled with headroom, head/turban never cropped.
  The symbolic token face is a conscious exception to the still
  silhouette rule (still ST-13), recorded here so neither rule
  silently overrides the other.
  Placement gate required before production use.
- [LOCKED Skipper 2026-12-23] P3 event+consequence (D-02): title +
  chronology + consequence, same furniture.
- [LOCKED Skipper 2026-12-23] A3 numbers hedge-first (D-03):
  uncertainty is the headline, competing claims side by side with
  sources, weaker claim dimmed never struck through.
- [LOCKED Skipper 2026-12-23] C3c date chip (D-04): red ribbon +
  event + day-distance; C3 seal rejected.

## §2 Family tree (D-05)

- [LOCKED Skipper 2026-12-24] Approved type, "lower" style:
  house-coloured relation/house labels, dashed coloured lines for
  indirect/broken relations, red only conflict, grey only dead/
  departed, plain shield token per house (UI token, not arms).
  Main visual of its beat only, kinship beats only, state changes
  between appearances and follows shot story year, verified
  relations only, allies outside tree on dashed lines. Known v1
  example defects (wrong line attachment, card crossing frame,
  covered text) must be fixed before production — defect list is
  part of the lock, not optional.

## §3 Test types and model (D-06–D-14) — all [TEST pending Skipper]

- [TEST pending Skipper] Two opposing claims (D-06), one-block
  timeline (D-07), debt/money chain (D-08, unverified amounts not
  displayed), two-city comparison (D-09, verified figures only,
  empty stays empty), small map + name list (D-10, explicitly not
  inset over still).
- [TEST pending Skipper] Vox-classic-Atlas model (D-11, selected to
  try 2026-12-24, not final-locked): Vox technique (one highlighted
  phrase, empty container filled as words spoken, chart follows
  claim, running counter) in classic grammar — parchment, wash,
  Alegreya, Delacroix vignette one third (still ST-43), thin sepia
  rule, red highlight. Only two-claims implemented. Does not replace
  D-01–D-05. Raw Vox dark/yellow/collage look rejected.
- [TEST pending Skipper] Empty→filled→dimmed claim states (D-12,
  WARN, default filled so old data unchanged); fullscreen-by-
  information-amount sizing (D-13); data-sheet inset anchor readable
  territory crop (D-14, 586×330/44 px label is a proposal; distinct
  from map inset typography T-11).
- [TEST pending Skipper, beegnyc trial proposal] Empty container
  shown before its words are spoken is pre-training for data: the
  sheet's shape is introduced before its mechanism does work.
  Diagnosis only; never delays a locked card.

## §4 Density and negative space [TEST]

- [TEST 2026-12-25, Opus+Gemini four-style review, Skipper order
  21:28 WIB; priority 1 of 4] Secondary content is pruned first:
  a data sheet carries the claim the VO beat makes plus the minimum
  geographic/contextual anchor needed to place it, and negative
  space rises around that claim. Locked furniture T3/P3/A3/C3c
  (§1) is unchanged — density falls inside the furniture, the
  furniture itself is not redesigned by this test.
- [TEST 2026-12-25] Pruning order: duplicate labels, secondary
  rows, decorative vignette area, then secondary claims. Never
  pruned: the hedge on an A3 number, the source of a competing
  claim, the minimum place anchor, or a name the VO speaks.
- [TEST 2026-12-25] Evidence limit recorded with the rule: the
  measured edge density (Atlas 0.092 vs Vox 0.011) does not yet
  separate map content from texture/furniture, so this test claims
  readability relief, not a measured edge target. No numeric
  density gate until that separation is measured; a sheet pruned
  to a bare map with furniture dominating is a failed variant,
  judged by Skipper's eye, not by a score.

## §5 Five families, applied 2026-12-26 [TEST pending Skipper]

Applied on Skipper's order 2026-12-26 17:47 WIB ("Yaudah. Terapkan
saran mereka") from the Opus+Gemini data-sheet/raw-asset review.
Form is [TEST pending Skipper]; nothing here is locked by being
applied. No new type until status/source/renderer are consistent.

- [TEST] A data sheet carries only what map and ear carry badly:
  disputed/hedged numbers, kinship, parallel comparison, dense
  dates, cause-effect chains. Geographic movement is the map's;
  atmosphere is the still's.
- [TEST] Five families: Tokoh T3 (D-01); Peristiwa P3/C3c
  (D-02/D-04, quote-card inside this family, verified Juwayni
  only — quote text BELUM ADA in this folder, renderer refuses a
  quote without its source attached); Klaim & banding A3/D-06/D-09
  one two-column parameterised engine (lembar_klaim.gambar,
  before-after inside this family, not a loose type); Relasi D-05
  family tree (multi-state/multi-dynasty engine pohon_keluarga,
  not one Mongol picture); Rantai D-08 (lembar_klaim.gambar_rantai,
  cause/debt nodes, unverified nominal never displayed, a value
  without attached source is an error).
- [TEST] D-10 is map composition, D-11 style, D-12 claim states
  (kosong/terisi/redup, at most one terisi = sorot satu), D-13
  layout, D-07 timeline postponed (clashes with Rel). Vox/Fern
  contribution is rhythm — staged reveal, one highlight — not
  look: sterile white and dark ground rejected, parchment stays.
- [TEST] Density: max 2 columns, 4 rows per column, parchment
  negative space >=30% (kerapatan() gate). Sources attach to the
  number/claim they support. Silent truncation is a bug class:
  overflow raises/returns gate errors in every renderer
  (lembar_klaim, panel_datasheet, pohon_keluarga), never cuts.
- [TEST] Mongol tree defects fixed neutrally: Tolui explainer node
  connects Genghis to the four brothers, red only conflict,
  Ariq/Kublai colouring no longer takes sides, plaque clear of
  the subtitle zone; two Great Khans 1260 shown in retak state.
  Proof renders in result/family-tree/20261226-* (newer than JSON).
- Gaps recorded, not invented: border sobekan/kompas/scale bar
  alpha in environment/result/furniture/ [TEST]; siege tokens
  ponton/tanggul/mesin kepung in ../kepung/ [TEST]; panah-contact
  alpha in ../panah-contact/ [TEST form, locked mark rule];
  boundary masks + M1/M2 BELUM ADA (no source in repo, not drawn);
  T3 Hulagu portrait BELUM ADA (renderer refuses to invent one);
  Sicily debt chain sheet BELUM ADA (engine ready, sourced nodes
  not yet in repo; nominal never shown unverified).
