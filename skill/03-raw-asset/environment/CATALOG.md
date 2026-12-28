# Environment — raw-asset catalog (Atlas Chronicle v2)

**Riwayat v1, bukan status aset.** Judul status di katalog
ini ([UNSELECTED] dsb.) adalah klasifikasi v1 saat katalog
dibuat; sebagian isinya sudah terkunci/digantikan sesudahnya
(mis. base palet v4 §1L, wash opsi C §1M, model 30s §1O).
Status aset yang berlaku dibaca dari `result/MANIFEST.json`
+ aturan kanonik `creator/environment-rules.md`, bukan dari
katalog ini.

Classification only. No asset files are copied into v2 by this catalog,
and nothing here is selected for v2 yet. Every entry is
**[UNSELECTED — awaiting Skipper selection]**.

- V1 source root: `~/workspace/engine-lanjut-20261218/` (paths below are
  relative to that root unless stated otherwise).
- Status words describe the v1 state only: **locked** = locked by
  Skipper in v1, **test** = in use as a test rule, not locked,
  **history** = superseded, kept as record. A v1 lock does not select
  the item for v2.
- Boundary: stills, typography (including the Alegreya font files) and
  footage are catalogued by their own lanes and are not listed here.
  Code-drawn symbols live in the specific asset folders (`../shield/creator/support/catalog-aset-spesifik.md`); parchment,
  wash and frame furniture rules live in `creator/environment-rules.md` §Surfaces.
  This folder covers map bases, terrain, borders/masks and the
  geographic data under them.

## Zoom model — DECIDED continuous (five levels superseded)

[LOCKED Skipper 2026-12-25 + 2026-12-27] Continuous zoom won;
the five-level model below is history, not an open choice:

1. **Five locked levels (v1, locked 2026-12-22/23):** world / region
   2000 km / tactical 1000 km / war 350 km / micro 20 km, each with its
   own base, furniture and locked reference frame
   (`skills/map-timeline/ATURAN-AKTIF.md`, row "Lima level";
   `tools/acuan-terkunci.json`). Region→tactical is a locked 0.8 s zoom;
   war→micro is a locked clean cut.
2. **Vox-style continuous zoom (Skipper, 2026-12-25):** the Vox model is
   used for the world map and the differentiator is its zoom play;
   region and tactical are removed as frame categories and replaced by
   a continuous zoom level out of the world map. This decision is
   recorded in the production memory of 2026-12-25; it is **not yet
   written into the v1 files** checked for this catalog
   (`skills/map-timeline/ATURAN-AKTIF.md` still carries the five-level
   table and the Vox entry there is the data-sheet/prolog test rule of
   2026-12-24). An audit the same day found locked assets/furniture for
   only 1 of 152 map units under the continuous model.

Consequence: entries E3, E9, E10 and E12 organised by the
five levels are provenance only; production uses continuous
zoom frame_km (environment §1/§1N), region/tactical are not
frame categories.

## Entries

### E1. World base map v4 (episode 1) — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/peta/peta-dunia-1204-plain-v4.png`,
  `engines/atlas-chronicle-1204/peta/peta-dunia-1204-plain-v4-borderless.png`
- Type: rendered raster base map, 3840×2160, Robinson projection,
  watercolour wash style, paper sea, baked ocean labels and one
  compass rose.
- Status: **locked** in v1 (style lock L12, 2026-12-08; world v4 "do not
  change", `skills/map-creator/SKILL.md` §0.2). Episode 2+ world is a
  different locked look (B parchment olive, sea D) whose reference
  frame lives outside the v1 tree — see E12.
- Licence: derived from Cliopatria (CC BY 4.0) borders and Natural
  Earth SR_50M relief (public domain); attribution required, see E4/E5.
- Files: 2

### E2. World-map render scripts v1–v4 — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/peta/render_peta_dunia_1204.py`,
  `render_peta_dunia_1204_v2.py`, `render_peta_dunia_1204_v3.py`,
  `render_peta_dunia_1204_v4.py` (same folder)
- Type: Python/PIL renderer that produces E1 and the event masks;
  v4 is the reference implementation (944 lines per
  `skills/map-creator/support/data-peta.md` §3).
- Status: v4 **locked** as the style reference; v1–v3 **history**
  (do not overwrite, per data-peta §3).
- Licence: own code; inputs under E4/E5 licences.
- Files: 4

### E3. Terrarium DEM base pipeline (region / tactical / war) — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/engine-block/mapstyle/terrarium.py`,
  `engines/atlas-chronicle-1204/engine-block/mapstyle/terrain_layer.py`,
  `engines/atlas-chronicle-1204/engine-block/mapstyle/region_v17.py`,
  `engines/atlas-chronicle-1204/engine-block/mapstyle/tactical_v17.py`,
  `engines/atlas-chronicle-1204/engine-block/mapstyle/war_v18.py`,
  `engines/atlas-chronicle-1204/engine-block/mapstyle/build_region16.py`,
  `build_tactical16.py`, `build_war16.py` (same folder)
- Type: code that builds label-free elevation bases from AWS Terrain
  Tiles (Terrarium format): hillshade + hypsometric tint, one DEM for
  three levels, tile zoom per level. No tile cache is stored in the
  v1 tree; tiles are fetched per project.
- Status: **locked** — "Terrarium only" base for tactical/region/war
  (Skipper, 2026-12-15, `skills/map-creator/SKILL.md` §2); Copernicus
  GLO-30 explicitly not used; FABDEM excluded (CC BY-NC-SA).
  Level organisation is part of the open conflict above.
- Licence: per constituent source — SRTM/GMTED2010/3DEP/ETOPO1 public
  domain, EU-DEM under the Copernicus free-and-open data policy;
  the exact attribution text is mandatory in credits
  (`skills/map-creator/SKILL.md` §2.1, `engines/README.md`).
- Files: 8 code files listed; 0 stored tile files

### E4. Cliopatria historical borders dataset — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `peta/cliopatria.geojson.zip` (+ `peta/README.md`)
- Type: GeoJSON of historical polities with FromYear–ToYear, the main
  border source; snapshot filtered per episode year (146 entities
  cover 1204; clean filter = 134 polities, data-peta §2).
- Status: **locked** as the main border source in v1
  (`skills/map-creator/SKILL.md` §3); per-episode snapshots are rebuilt
  per year range, not inherited between episodes (Skipper,
  2026-12-21). Known caveat recorded in v1: modern coastline frame can
  read as modern; mitigated by wash-edge borders.
- Licence: CC BY 4.0 (Seshat Global History Databank); on-screen /
  description attribution required.
- Files: 2 (1 dataset zip, 1 readme)

### E5. Natural Earth coastline and rivers — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/peta/ne_110m_land.geojson`,
  `engines/atlas-chronicle-1204/peta/regional/ne_10m_land.zip`,
  `engines/atlas-chronicle-1204/engine-block/mapstyle/fonts/ne_10m_rivers_lake_centerlines.geojson`
  (stored inside the fonts folder in v1; it is geographic data, not a font)
- Type: vector coastline (110m and 10m land) and river/lake
  centerlines; rivers are smoothed (Chaikin) at render, path not moved.
- Status: in production use in v1; river-curve and sea-label precision
  rules **locked** (`skills/map-timeline/ATURAN-AKTIF.md`, rows
  "Sungai" / "Label laut"). The SR_50M shaded-relief raster named in
  data-peta §3 (`peta/SR_50M/SR_50M.tif`) is **not present** in the v1
  tree checked.
- Licence: Natural Earth, public domain.
- Files: 3

### E6. Polity wash masks (event territories) — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/peta/mask-*-v4.png`
  (26 files: angevin, angevin-empire-1206, ayyubid, byzantine,
  byzantine-empire-1279, champa, despotate-of-epirus,
  empire-of-trebizond, ghurid-dynasty, ghurid-dynasty-1206, great-jin,
  khmer-empire, khwarezmid, kingdom-of-france,
  kingdom-of-france-1206, latin-empire, mongol-empire-1206,
  mongol-empire-1241, mongol-empire-1258, mongol-empire-1279,
  nicaean-empire, second-bulgarian-empire,
  second-bulgarian-empire-1206, sena, song, western-xia) plus
  `engines/atlas-chronicle-1204/peta/mask-paket-a-metadata.json` and
  builder `engines/atlas-chronicle-1204/peta/buat-mask-paket-a.py`
- Type: soft alpha masks (3840×2160) per polity/year for the watercolour
  wash; a mask is a factual claim (direct rule / vassal / disputed)
  and must carry source + status before render.
- Status: episode-1/2 production assets in v1; the underlying rule
  (subject polity must have mask + colour + label) is **locked**
  (data-peta §3/§5). Successor-state masks dated 1206 are used for the
  1204 partition beat and are explicitly not exact-1204 borders
  (metadata file).
- Licence: derived from Cliopatria (CC BY 4.0) ∩ Natural Earth land
  (public domain).
- Files: 28 (26 masks, 1 metadata, 1 builder)
- Update 2026-12-26 (Skipper's order 22:04 WIB): Baghdad-episode
  polity masks entered the repo as new renders, not copies of the v1
  files above — `result/mask/` holds 24 soft-alpha PNGs (3840×2160,
  mode L, Robinson; 14 for the 1258 slice, 10 for 1264) for the
  VO-named parties of `tier_render.NEGARA_ALIAS`, plus source-polygon
  GeoJSON subset and metadata JSON, built by
  `creator/scripts/buat_mask_wilayah.py` from Cliopatria (CC BY 4.0).
  Status **`status_kunci:"TEST"`** — keputusan status
  terkunci [LOCKED Skipper 2026-12-28 07:03 WIB "Kunci
  kelimanya sesuai saranmu" vonis 5], asetnya belum
  dikunci; klaim mask terkunci FAIL.
  No polygon in Cliopatria, so no mask made: byzantium, georgia,
  nizari, novgorod (both slices) and abbasid, dali, goryeo, rum
  (1264 slice); reasons in the metadata `belum_ada` list. The v1
  mask files listed above remain uncopied.

### E7. Prolog masks — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/peta/mask-prolog-20261214/*.png`
  (almohad-1212, angevin, antioch-1204, aragon-1212, castile-1212,
  flanders-1204, france2, georgia, jerusalem-1204, navarre-1212, papal,
  qara-khitai-1204, toulouse, tripoli-1204, venice)
- Type: prolog wash masks, same construction as E6.
- Status: episode-1 production assets; prolog itself is locked plain
  (no wash) in v1, so these serve the event beats, not the prolog
  opening (data-peta §5).
- Licence: derived from Cliopatria (CC BY 4.0).
- Files: 15
- Update 2026-12-26: prolog masks not entered; the `result/mask/`
  entry under E6 covers Baghdad 1258/1264 VO-named polities only.

### E8. Border-line masks index (garis-v4) — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/peta/garis-v4/indeks.json`
- Type: index of per-polity border-line masks (position, event name,
  neighbours). Data-peta §3 describes 134 border masks in this folder;
  **only the index file is present** in the v1 tree checked — the mask
  rasters themselves are missing and would have to be regenerated or
  located before any selection.
- Status: mechanism **locked** in v1 (borders drawn only via these
  masks + the §3 formula; never baked into the base).
- Licence: derived from Cliopatria (CC BY 4.0).
- Files: 1 present (134 described, absent)
- Update 2026-12-26: border-line masks still not entered and the 134
  rasters still absent; `result/mask/` (E6 update) is wash masks,
  not border-line masks.

### E9. Regional map builders and experiments — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/peta/regional/`
  (23 files excluding `__pycache__`: 15 Python builders/renderers/gates
  including `render_peta_regional_uji90.py`, `palet_peta.py`,
  `gate_peta_putaran7_20261214.py`; JSON inventories/gates under
  `jalur-e-20261214/`, `r1-20261214/`, `r2-r6-20261214/`; the 10m land
  zip counted in E5)
- Type: region-level base builders, inset experiments and gate reports
  from the December 2026 regional-map rounds.
- Status: mixed **test/history**; the locked region look is defined by
  E12 references, not by these experiment files. Level organisation is
  part of the open conflict above.
- Licence: own code; data inputs under E4/E5 licences.
- Files: 23

### E10. Episode-2 world camera / zoom code — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1258/peta/api_world.py`,
  `base_zoom_1258.py`, `inset_anchor.py`, `kamera_world.py`,
  `render_peta_dunia_1258.py`, `test_api_inset.py`
- Type: world-map camera, zoom base and inset-anchor code for the
  Baghdad episode; `base_zoom_1258.py` is the closest v1 code to a
  continuous-zoom world base.
- Status: production code in v1; inset-anchor behaviour is a **test**
  rule (inset on data sheets only, stills clean —
  `skills/map-timeline/ATURAN-AKTIF.md` [G24-INSET]). Directly affected
  by the open conflict above.
- Licence: own code.
- Files: 6

### E11. War/micro terrain bases (generative landscape) — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/engine-block/landscape.py`,
  `engines/atlas-chronicle-1204/engine-block/landscape_sketch.py`;
  rule text in `skills/map-timeline/ATURAN-AKTIF.md` row "Base war/micro"
- Type: empty terrain/landscape bases for war (350 km) and micro
  (20 km): generative-representative terrain in the Cannae sepia
  language (grass hatch, soft-wash tree masses), anchored to the real
  place and moment; event-deciding terrain kept true; all moving
  objects remain code-drawn. No stored terrain image assets were found
  in the v1 tree — bases are generated per shot.
- Status: **locked** model in v1 (generative terrain only, code
  movers); landscape must always be present on the war map.
- Licence: generated imagery; per-shot provenance/ledger applies in v1
  practice. No third-party asset licence identified.
- Files: 2 code files; 0 stored terrain images

### E12. Locked reference frames and the single locked manifest — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `tools/acuan-terkunci.json`;
  `review-image/map-regen-1204-v17/` (23 files: region/tactical/war
  frames, keyframes, scripts, metrics);
  `review-image/map-regen-1204-v18-hybrid/` (28 files: war hybrid
  frames, keyframes, scripts);
  `review-image/region-tactical-ep2-terkunci-20261221/` (8 files:
  region-2000 / tactical-1000 contact sheet and frames)
- Type: the visual references every new map set is judged against,
  plus the one manifest (file + sha256 + traits per level) that is the
  sole locked reference since 2026-12-23.
- Status: **locked** references in v1 (region+tactical v17, war
  v18-hybrid, world v4; episode-2 per-level frames named in the
  manifest). Caveat: the manifest's episode-2 reference PNGs point to
  `~/workspace/your_files/…`, **outside the v1 tree**, so selecting
  this entry requires also securing those files. Per-level structure
  is part of the open conflict above.
- Licence: own renders from E3/E4/E5 inputs; input attributions apply.
- Files: 60 (1 manifest + 23 + 28 + 8)

### E13. Polity palette and geometry overrides — [UNSELECTED — awaiting Skipper selection]

- Source (exact): `engines/atlas-chronicle-1204/data-shot/palet-polity.json`,
  `engines/atlas-chronicle-1204/engine-block/data/polity-override.json`,
  `engines/atlas-chronicle-1204/engine-block/data/override-geom/`
  (latin-1206, mosul-1250, nicaea-1206, normandy-1204),
  `engines/atlas-chronicle-1204/engine-block/data/kota-kecil-region.json`,
  `engines/atlas-chronicle-1204/engine-block/mapstyle/straits.json`
- Type: per-polity wash colours (event colours formerly locked in
  data-peta §3, e.g. Angevin cobalt, Byzantine Tyrian purple,
  Southern Song dark forest green), hand geometry overrides and
  small-city/straits data.
- Status: event colours **superseded 2026-12-27 19:43 WIB** by
  environment-rules §1M (warna wash per pihak bebas; bersebelahan
  tidak boleh warna sama/mirip) — the old palette is example/
  history only, not a lock; overrides are episode data, rebuilt
  per episode.
- Licence: own data over Cliopatria (CC BY 4.0) geometry.
- Files: 8

### E14. Manual border patches M1/M2 (described, overlays absent) — [UNSELECTED — awaiting Skipper selection]

- Source (exact): described in
  `skills/map-creator/support/data-peta.md` §4; overlay rasters
  `overlay-m1-v4.png` / `overlay-m2-v4.png` named there are **not
  present** in the v1 tree checked.
- Type: M1 = Byzantine partition 1204 patch from Wikimedia
  `Byzantium1204-en.svg` (dashed = approximate borders, hidden by
  default); M2 = Kerait + Naiman zone estimate (umber hatch, labelled
  approximate). M3–M5 in the same table are arrows/snapshots, not
  environment assets.
- Status: patch policy **locked** in v1 (manual patches only for named
  cases; dashed/hatch + label for estimates).
- Licence: M1 source GFDL + CC BY-SA 3.0/2.5/2.0/1.0 (Wikimedia,
  Odejea 2008 / Akeosnhaoe) — attribution on screen + footer required;
  M2 is an own estimate.
- Files: 0 present (2 overlays described, absent)

## Counts

- Entries: 14, all [UNSELECTED — awaiting Skipper selection].
- V1 files referenced: 162 present in the tree
  (2+4+8+2+3+28+15+1+23+6+2+60+8; 161 unique, since E5's 10m zip is
  also inside E9's folder count), plus described-but-absent items
  flagged in E5, E8, E12 and E14.
- Mask rasters present: 41 (26 in E6 + 15 in E7); with the E6 metadata
  and E8 index that is the 43 mask-related files in the v1 tree.
