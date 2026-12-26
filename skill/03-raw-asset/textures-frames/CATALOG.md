# Textures & frames — raw-asset catalog (Atlas Chronicle v2)

New raw-asset kind, created because these materials are real and
distinct in v1: the paper/parchment surfaces, watercolour wash,
torn edges, borders, dividers and plaque furniture that give every
frame its classic Atlas surface. They are neither environment (the
geographic base under them), icons/tokens (symbols on top), stills,
typography nor footage.

Classification only. No asset files are copied into v2 by this catalog,
and nothing here is selected for v2 yet. Every entry is
**[UNSELECTED — awaiting Skipper selection]**.

- V1 source root: `~/workspace/engine-lanjut-20261218/` (paths below are
  relative to that root unless stated otherwise).
- Status words describe the v1 state only: **locked** = locked by
  Skipper in v1, **test** = in use as a test rule, not locked,
  **history** = superseded. A v1 lock does not select the item for v2.
- Boundary: font files and type rules belong to the typography lane;
  plaque shapes are catalogued here, the Alegreya type on them is not.
  The still/map layer under the thumbnail border belongs to the
  still/environment lanes; only the border frame is catalogued here.
- Zoom-model conflict (five locked levels vs Vox continuous zoom) is
  recorded in `../environment/CATALOG.md`; per-level furniture sizes
  below (inset 272×154, legend 272, title at y62) assume the five
  levels and would need re-derivation under continuous zoom. Not
  decided here.

## Entries

### T1. Parchment paper surface (world / region) — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/engine-block/mapstyle/world_parchment.py`,
  `engines/atlas-chronicle-1204/engine-block/mapstyle/region_parchment.py`,
  `engines/atlas-chronicle-1204/engine-block/mapstyle/regrading_war_micro.py`;
  baked into `engines/atlas-chronicle-1204/peta/peta-dunia-1204-plain-v4.png`
  (environment E1)
- Type: code-generated parchment: cream paper sea (238,229,208),
  olive-sage land at world level (B parchment olive, sea D tonality
  matched to micro land, not bluish), foxing spots, 8% sepia, burnt
  edge, antique graticule and water-lining in the v4 world style.
  Grading is applied once on the base layer (paper+terrain), never
  patched on top.
- Status: **locked** looks in v1 — world v4 style lock L12
  (2026-12-08) for episode 1; episode-2 world B parchment olive +
  sea D locked 2026-12-23 (`skills/map-timeline/ATURAN-AKTIF.md`,
  row "World"). Wash must never resemble the parchment (T5).
- Licence: own code/artwork over public-domain relief inputs
  (environment E5).
- Files: 3 code files + baked raster counted in environment E1

### T2. Rel Fullscreen parchment background sheet — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/rel-fullscreen-engine/contoh/background-baghdad.png`,
  `engines/rel-fullscreen-engine/contoh/background-baghdad-judul-episode.png`,
  `engines/rel-fullscreen-engine/contoh/ATURAN-BACKGROUND.md`,
  `engines/rel-fullscreen-engine/contoh/rel-model-terkunci-20261223.webp`,
  `engines/rel-fullscreen-engine/contoh/ATURAN-REL.md`,
  `engines/rel-fullscreen-engine/contoh/MANIFEST-ASAL-USUL.json`,
  `engines/rel-fullscreen-engine/contoh/mockup-baghdad-30.json`;
  engine `engines/rel-fullscreen-engine/rel_fullscreen_engine.py`
  (+ builder/contact-sheet scripts and configs in the same folder)
- Type: one whole generated parchment sheet per episode (torn/deckled
  edges, faint antique world map + compass printed in the paper,
  episode title generated inside the sheet) carrying the arc-coloured
  rail, still cards and leader lines of the block transition.
- Status: background **locked** (Skipper, 2026-12-23 "Oke. Kunci");
  rail model **locked** the same day. Hard rules in v1: regenerate
  the whole sheet per episode, never patch/stack code title or
  elements over the locked background. The two PNGs are the Baghdad
  example/reference, not a reusable blank.
- Licence: generated imagery; provenance manifest in the folder;
  no third-party asset licence identified.
- Files: 15 in the engine folder excluding `__pycache__`
  (7 in `contoh/`, 8 engine/config/test files)

### T3. Torn book-plate frame border — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/engine-block/mapstyle/frame_furniture.py`
  (`draw_plain_border` and furniture drawing),
  `engines/atlas-chronicle-1204/engine-block/mapstyle/ep2_frame.py`
- Type: frame border torn like a book plate: the border itself is
  torn, outside the tear is pure white, edge outline is a soft
  gradient (8 px inside + 5 px outside, peak alpha 0.52, ink
  116,84,50), no separate line/wash edge. One furniture language at
  all five levels; no timeline bar in episode-2+ frames.
- Status: **locked** in v1 (`skills/map-timeline/ATURAN-AKTIF.md`,
  rows "Border" / "Timeline").
- Licence: own code.
- Files: 2 shared modules

### T4. Thumbnail floral border frame — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/thumbnail-engine/aset-terkunci/border-thumbnail-terkunci-20261222.png`
  (RGBA 1280×720, transparent centre, sha256 `0349a7fc…`),
  previews `20261222-umum-thumbnail-jpg-border-thumbnail-terkunci-preview-cream.jpg` and
  `20261222-umum-thumbnail-jpg-border-thumbnail-terkunci-preview-checker.jpg`,
  `20261225-umum-thumbnail-md-readme-aturan-border-thumbnail.md`,
  `20261222-umum-thumbnail-json-config-engine-thumbnail-terkunci.json`;
  engine `engines/thumbnail-engine/thumbnail_engine.py`,
  `engines/thumbnail-engine/README-engine-thumbnail.md`
- Type: stored floral border + title/shield layer composited over a
  full-bleed still/map; never redrawn in code, never squashed.
- Status: **locked** flow and episode-1 asset (Skipper, 2026-12-22);
  for a new episode the border is regenerated from this reference
  (year/city text and the episode's polity shield change; shield
  checked for correctness, not generic) and judged by Skipper.
  The cream-outline variant was cancelled the same day and is not in
  the locked set.
- Licence: own/generated artwork; no third-party licence identified.
- Files: 7 listed here of 15 in the engine folder (the locked map
  source and result examples in `aset-terkunci/` belong to the
  environment/still side and are not counted as frame material)

### T5. Watercolour wash (dose +1, strong gradient) — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/engine-block/mapstyle/region_v17.py`,
  `engines/atlas-chronicle-1204/engine-block/mapstyle/tactical_v17.py`,
  `engines/atlas-chronicle-1204/engine-block/mapstyle/animasi_wilayah.py`,
  `engines/atlas-chronicle-1204/engine-block/mapstyle/partition.py`;
  masks it colours are environment E6/E7
- Type: translucent watercolour territory colouring under the relief
  shadow, pigment pooling at the wash edge (the border is the wash
  edge, not a solid line): 16 px gradient, peak active 0.80 /
  background 0.55 / vassal 0.65 / grey 0.44, centre fill 0.24;
  land regrading dose +1 per level. Disputed land gets diagonal
  hatching only; vassals take the overlord's colour at lower opacity.
- Status: **locked** in v1 — wash dose +1 (2026-12-23 07:10), strong
  wash gradient locked 2026-12-23 20:55, explicitly **not** HARD H3;
  standing rule from the same lock: region/tactical wash must not
  resemble or merge into the parchment base, it must read as different
  from parchment. Re-render the base to change it, never patch.
- Licence: own code over Cliopatria geometry (CC BY 4.0, environment E4).
- Files: 4 shared modules

### T6. Sea wash and flood wash — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/engine-block/mapstyle/sea_region.py`,
  flood form in `engines/atlas-chronicle-1204/engine-block/mapstyle/movement.py`
  and `mapstyle/animasi_efek.py` (same folder)
- Type: paper-toned sea at world/region/tactical (cream, uncoloured,
  one tone to the frame edge, no Robinson oval border at world);
  irregular bluish flood wash that follows terrain/canals from a
  breached dyke over a camp, gradient edge like sea wash — geometric
  circle/oval flood shapes are prohibited.
- Status: sea look **locked** in v1 (sea D, 2026-12-23); flood-wash
  form **locked** 2026-12-24 after a geometric blue circle read as
  geometry, not water; the Baghdad flood site points remain
  schematic/unverified in v1 data.
- Licence: own code.
- Files: 3 shared modules

### T7. Acanthus divider ornament — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/engine-block/mapstyle/assets/divider-acanthus-sepia.png`;
  placement code `draw_divider_title_panel` / `draw_judul_atas_teks`
  in `engines/atlas-chronicle-1204/engine-block/mapstyle/frame_furniture.py`
- Type: stored sepia acanthus ornament above the top title text, line
  only below, no side borders or rectangular panel; scale 90%,
  y62 at 1080p under the border, ornament raised to 58 px with aspect
  kept (not squashed). Title shows for the first seconds of a block,
  then fades leaving the year in the corner (3.0 s + 0.5 s fade is a
  test number, not locked).
- Status: ornament placement **locked** in v1
  (`skills/map-timeline/ATURAN-AKTIF.md`, row "Judul atas"); fade
  timing **test**.
- Licence: own/stored artwork; no third-party licence recorded in v1
  for this PNG — provenance to confirm before any v2 selection.
- Files: 1 stored PNG + shared module

### T8. Parchment plaques (subtitle / legend / inset furniture) — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/engine-block/mapstyle/frame_furniture.py`
  (`draw_subtitle_style_panel`, `draw_legend_panel`,
  `draw_inset_border`, `draw_inset_panel`, `inset_rect`, `legend_rect`),
  `engines/atlas-chronicle-1204/engine-block/mapstyle/subtitle_plakat.py`,
  `engines/atlas-chronicle-1204/engine-block/mapstyle/inset_keymap.py`
- Type: one plaque language for subtitle, legend and inset: parchment
  plaque, rounded corners radius 8, outer sepia line (116,84,50) 2 px,
  inner line inset 4 px alpha 140, cream gradient
  (250,242,222)→(232,214,178), soft shadow. Inset 272×154 top-right
  showing the true parent map; legend width 272 under the inset,
  contextual (only symbols actually drawn, no Shield entry), world
  has no legend; subtitle plaque bottom-centre.
- Status: **locked** in v1 (`skills/map-timeline/ATURAN-AKTIF.md`,
  rows "Subtitle" / "Inset" / "Legend"); floral legend border was
  cancelled in favour of the subtitle-plaque border (2026-12-22).
  Inset placement on data sheets only is a **test** rule.
- Licence: own code. (Type on the plaques: typography lane.)
- Files: 3 shared modules

### T9. Torn-paper UI plates (tags, cards, year chip) — [UNSELECTED — awaiting Skipper selection]

- Source (exact): drawn in
  `engines/atlas-chronicle-1204/engine-block/mapstyle/kit.py`,
  `mapstyle/info.py`, `mapstyle/panel_datasheet.py`,
  `mapstyle/frame_furniture.py` (same folder);
  rules in `skills/map-creator/SKILL.md` §4.5–§4.7
- Type: jagged torn-paper plates with shadow and no straight outline
  for place tags beside pins, fact cards, legend and year labels;
  paper pad (238,229,208), grey pads fail; active tag text in the
  faction colour with a pointer to its point.
- Status: **locked** language in v1 for episode 1 and carried into
  episode-2 furniture (T8 is its plaque refinement); data-sheet panel
  variants T3/P3/A3/C3c are locked as panels, but their portrait/
  content side belongs to the still lane.
- Licence: own code.
- Files: 4 shared modules; 0 stored assets

### T10. War/tactical card and banner-ribbon furniture — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/engine-block/mapstyle/war_v18.py`,
  `engines/atlas-chronicle-1204/engine-block/mapstyle/tactical_v17.py`,
  `engines/atlas-chronicle-1204/engine-block/mapstyle/frame_furniture.py`;
  definitions in `skills/map-creator/SKILL.md` §4.13/§4.15
- Type: date card top-right (month + year, parties as subtitle,
  faction-colour accent lines), parchment ribbon banners carrying
  place names beside their points, double thin sepia map frame at
  tactical/war, scale bar bottom-right (see `../panah-contact/` + `../terrain/`).
- Status: **locked** styling in v1 via the v17/v18 reference sets
  (environment E12); these card/ribbon forms replace torn-paper
  plates for those elements at tactical/war.
- Licence: own code.
- Files: 3 shared modules

## Counts

- Entries: 10, all [UNSELECTED — awaiting Skipper selection].
- Stored asset files: 6 (2 Rel backgrounds + 1 rail model image in
  T2, 1 thumbnail border + 2 previews in T4, 1 acanthus divider in
  T7), plus 9 further Rel engine/config/rule files in T2.
  Everything else is drawing code in shared `mapstyle/` modules.
- Provenance gap flagged: T7 divider PNG has no recorded licence/
  origin in v1.
