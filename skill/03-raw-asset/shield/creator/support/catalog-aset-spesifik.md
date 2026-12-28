> RIWAYAT katalog v1. Status di bawah bukan status v2; status berlaku ada di rules dan MANIFEST folder masing-masing.

# Icons & tokens — raw-asset catalog (Atlas Chronicle v2)

New raw-asset kind, created because these materials are real and
distinct in v1: small code-drawn (and one stored-PNG) symbols that sit
on top of map bases — shields, ships, castle marks, arrows, pins,
troop blocks and banners. They are neither environment (the base
under them), stills, typography nor footage.

Classification only. No asset files are copied into v2 by this catalog,
and nothing here is selected for v2 yet. Every entry is
**[UNSELECTED — awaiting Skipper selection]**.

- V1 source root: `~/workspace/engine-lanjut-20261218/` (paths below are
  relative to that root unless stated otherwise).
- Status words describe the v1 state only: **locked** = locked by
  Skipper in v1, **test** = in use as a test rule, not locked,
  **history** = superseded. A v1 lock does not select the item for v2.
- Most entries are drawing code, not stored images; where a symbol is
  drawn inside a shared module, the module is named and the file count
  says so, so one module can appear under several entries without
  double-counting stored assets.
- Zoom-model conflict (five locked levels vs Vox continuous zoom) is
  recorded in `../environment/CATALOG.md`; several entries below are
  sized or permitted per level (banner region/tactical only, ship
  war/micro sizes, shield 50×61 at region 2000) and would need
  re-sizing rules under continuous zoom. Not decided here.

## Entries

### I1. Shield token (polity / leader shield) — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/engine-block/mapstyle/label_hierarki.py`
  (registry `SHIELD_NEGARA`),
  `engines/atlas-chronicle-1204/engine-block/data/shield-kinds.json`,
  `engines/atlas-chronicle-1204/engine-block/data/shield-removed.json`,
  `engines/atlas-chronicle-1258/engine-block/data/shield-kinds.json`;
  drawing code also in `mapstyle/region_v17.py`, `mapstyle/micro_dot.py`
  (`badge`, leader shield), `mapstyle/kit.py` (same folder)
- Type: flat heraldic shield token placed inside/near its polity;
  example locked size 50×61 px at 1080p (region 2000); solid leader
  shield next to war/micro formations, no banner there.
- Status: rules **locked** in v1 — a charge is drawn only when
  verified for that entity and date (source in the registry);
  otherwise a plain shield in the documented dynastic/wash colour.
  [v2 SUPERSEDED 2026-12-26: shield = locked flag/CoA game asset
  per party, shield-rules; plain token is history only.]
  Cross is not a default; generic crescent and Saladin/Zengid eagle
  are prohibited (`skills/map-timeline/ATURAN-AKTIF.md`, row
  "Shield negara"). Light fields need a contrasting outline.
- Licence: own code and registry data; individual charges rest on
  their recorded historical sources, not on a third-party asset licence.
- Files: 4 data/registry files listed + shared drawing modules

### I2. Ship v4 token set — [SUPERSEDED + DELETED Skipper 2026-12-26; replaced by single generative ship, LOCKED 2026-12-26 16:51, home ../../ship]

- Source (exact): `engines/ship-v4-terkunci/` — `png/ship-<faction>-war48.png`,
  `png/ship-<faction>-micro86.png`, `png/ship-<faction>-besar300.png`
  for factions bizantium, genoa, latin, mamluk, mongol, venesia;
  `creator/scripts/ship.py`, `result/ship/20261222-umum-icons-tokens-ship-sheet-v4.png`,
  `result/ship/20261225-umum-icons-tokens-ship-aturan-v4.md` (names in this folder since 2026-12-26; v1 source names above unchanged)
- Type: stored transparent PNG ship tokens at three sizes (war 48,
  micro 86, large 300) plus the generator code: wooden-brown hull
  `#7A4F2B`, cream sail raised +35%, eight gold oval oars drawn over
  the hull, faction colour on sail lines/pennant/hull band.
- Status: **locked** by Skipper 2026-12-22 ("Kunci") as the war/micro
  ship. Faction colours are production colours, not historical flags;
  the Mongol sea-ship variant is flagged anachronistic for 1258 and
  used only if the story needs it (README in the folder).
- Licence: own asset/code (geometry based on the existing engine
  Venice symbol, I3); no third-party licence.
- Files: 21 (18 PNG + 1 sheet + 1 code + 1 readme)

### I3. Venice ship symbol (predecessor geometry) — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/engine-block/mapstyle/venice_symbol.py`
- Type: code-drawn ship (`_HULL/_SAILS/_SPARS/_PENNANT`) that is the
  geometry base of I2 and the older in-engine ship mark.
- Status: superseded as the displayed war/micro ship by I2
  (**history** as a token, still the geometry source of the locked set).
- Licence: own code.
- Files: 1

### I4. Castle flat-plan token (micro denah) — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/engine-block/mapstyle/micro_dot.py`
  (`denah_castle`)
- Type: top-down flat plan of a fortified city at micro zoom: wall
  footprint, square towers, gate, roof blocks, streets, flat bridge;
  garrison blocks tight against the inner wall, city centre clean.
- Status: form **locked** in v1 at any zoom
  (`skills/map-timeline/ATURAN-AKTIF.md`, row "Micro denah"); the
  pictorial 3D castle with standing towers/orange roofs is explicitly
  retired. Note the tension recorded in v1: the ship-v4 README
  (2026-12-22) says the war/micro castle was still wrong per Skipper
  and untouched by that lock, while the denah form was locked
  2026-12-23 — both statements stand in v1; which castle form v2
  keeps is part of selection.
- Licence: own code.
- Files: shared module (counted under I1/I6 drawing code)

### I5. Castle disc logo and place marks — [SUPERSEDED Skipper 2026-12-26; denah castle/jangkar pelabuhan/bintang emas ibu kota DIHAPUS Skipper 2026-12-28 17:19-17:20 WIB; important city = round city pin besar gold ring, home ../../city-pin]

- Source (exact): `engines/atlas-chronicle-1204/engine-block/mapstyle/symbols.py`
  (`castle_illus`, `house`, `church`),
  `skills/map-creator/SKILL.md` §4.13/§4.15 (mark definitions)
- Type: small flat castle logo in a disc at the castle point
  (region/tactical), anchor-in-disc for ports, gold star in a
  faction-blue disc for capitals, bridge + island-fort marks where
  narrated.
- Status: **locked** in v1 — important-city mark is the castle disc
  only, ring removed entirely
  (`skills/map-timeline/ATURAN-AKTIF.md`, row "Kota penting");
  red-circle castle logo at region/tactical unchanged by the ship lock.
- Licence: own code.
- Files: 1 shared module + rule text

### I6. Arrows (gradient A, five types; route arrows) — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/engine-block/mapstyle/micro_dot.py`
  (`draw_arrow_gradasi_a`),
  `engines/atlas-chronicle-1204/engine-block/mapstyle/sym16.py`
  (`faded_arrow`, `arc_through`),
  `engines/atlas-chronicle-1204/engine-block/mapstyle/movement.py`
- Type: movement arrows with transparent tail → solid head gradient;
  five war/micro types (attack solid gradient, flank thin curved
  gradient, retreat dashed+gradient, rout hollow reversed gradient,
  fire growing dots); region/tactical route arrows follow the real
  path (sea arrows stay at sea, land arrows follow historic corridors).
- Status: gradient A and the five types **locked** in v1
  (`skills/map-timeline/ATURAN-AKTIF.md`, row "Panah"); arrows only
  for actual travel, never on the world map/prolog, max 2 per side in
  battle (`skills/map-creator/SKILL.md` §4.10). Route geometry itself
  is per-episode data and partly unverified in v1.
- Licence: own code.
- Files: 3 shared modules

### I7. Pins (city pin, event pin, prolog fire pin) — [UNSELECTED — awaiting Skipper selection]

- Source (exact): drawn in
  `engines/atlas-chronicle-1204/engine-block/mapstyle/kit.py`,
  `mapstyle/info.py`, `mapstyle/ep2_frame.py` (same folder);
  rules in `skills/map-creator/SKILL.md` §3.5/§4 and
  `skills/map-timeline/ATURAN-AKTIF.md` (prolog fire beats)
- Type: single-point city pin (gold star disc + name beside it, never
  covering the location), event pin, and the code-drawn fire point
  that accumulates place by place in the episode-2 prolog (all fires
  lit together at the end; Baghdad pin same size as the others).
  No standalone pin image files exist in the v1 tree.
- Status: pin rules **locked** in v1 (one point per city, pin on land,
  ship/sea-route marks at sea); prolog fire behaviour is a **test**
  rule of the Vox-classic prolog (2026-12-24).
- Licence: own code.
- Files: 0 stored assets; 3 shared modules

### I8. Troop blocks and dots (war/micro units) — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/engine-block/mapstyle/micro_dot.py`
  (`wash_dot`, `wash_dot_block`, `warna_titik_terbaca`),
  `engines/atlas-chronicle-1204/engine-block/mapstyle/symbols.py`
  (`draw_block`)
- Type: small flat round blocks/dots in wash colour with outline unit
  logo (infantry without) and leader shield; micro block scale 0.70,
  logo 0.85; readable faction colour enforced (Mongol red
  (168,52,42), Abbasid blue (45,105,185), no black/near-black dots).
- Status: **locked** in v1, including the acting-troops rule
  (2026-12-24): blocks only when acting/moving; a still garrison that
  makes no contact is not drawn; a vassal contingent named in VO gets
  its own labelled, differently coloured block; contact shots must
  show contact. Movement loop (Ain Jalut/Cannae model) integrated;
  anti-stiffness rigging is **test**, default off.
- Licence: own code.
- Files: 2 shared modules

### I9. Banner token (region/tactical only) — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/engine-block/mapstyle/symbols.py`
  (`draw_banner`, `banner_size`, `banner_size_region`)
- Type: faction banner shown when a shot declares acting troops at
  region/tactical level.
- Status: **locked** scope in v1 — banner only at region and tactical
  (Skipper, 2026-12-23); war/micro/world have no banner (units use I8
  blocks + leader shield). Directly affected by the zoom-model
  conflict: under continuous zoom the region/tactical category that
  permits banners disappears.
- Licence: own code.
- Files: shared module (counted under I5)

### I10. Contact mark, compass and scale bar — [UNSELECTED — awaiting Skipper selection]

- Source (exact): contact ✕ drawn in
  `engines/atlas-chronicle-1204/engine-block/mapstyle/war_v18.py` /
  `mapstyle/movement.py`; compass rose baked into the world base
  (`../environment/CATALOG.md` E1) and as ornament in the Rel
  background (rel-timeline T2); scale bar in
  `engines/atlas-chronicle-1204/engine-block/mapstyle/frame_furniture.py`
  and `mapstyle/ep2_frame.py`
- Type: large red circled ✕ at the contact point (not covering the
  place name); compass rose; scale bar (micro 0–2–4 km).
- Status: contact mark **locked** in v1 (battle without ✕ fails the
  map-creator gate); compass + scale-bar final form/timing were still
  **not locked** at the last v1 record (open items list), so they are
  test material.
- Licence: own code/artwork.
- Files: shared modules; 0 stored assets

### I11. Terrain glyphs (mountain, tree, rock, hachure) — [REJECTED Skipper 2026-12-26]

- Source (exact): `engines/atlas-chronicle-1204/engine-block/mapstyle/sym16.py`
  (`mountain`, `hill`, `tree_ink`, `peak`, clusters),
  `engines/atlas-chronicle-1204/engine-block/mapstyle/symbols.py`
  (`tree`, `tree_cluster`, `rock_cluster`, `hachure`, `tuft`)
- Type: ink terrain glyphs for closer zooms.
- Status: mixed — pine-tree logo is **prohibited** in v1 (removed,
  Skipper's verdict; forest is terrain texture instead,
  `skills/map-creator/SKILL.md` §4.11) and region/tactical show no
  tree/mountain glyphs; micro trees/mountains/contours come from the
  generative base (environment E11), not glyph code. Retired
  explicitly 2026-12-26: glyph terrain rejected, terrain is
  base map only with no added trees/mountains, canonical home
  environment §1C; terrain folder deleted whole that day,
  glyph code is git history at a8933f5.
- Licence: own code.
- Files: 2 shared modules

## Counts

- Entries: 11, all [UNSELECTED — awaiting Skipper selection].
- Stored asset files: 21 (the ship v4 set, I2). Everything else is
  drawing code in shared `mapstyle/` modules (45 Python modules in
  that folder in total, shared with environment/textures entries) plus
  4 shield data files (I1).
