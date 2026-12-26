# Icons & tokens rules

Selection made 2026-12-25 from `../CATALOG.md` under Skipper's
order "Langsung aja semua berurutan" (2026-12-25 16:25 WIB). Catalog
IDs are cited per rule so every classified item has a disposition.
One rule, one home: neighbouring folders are pointed at, not copied.

## §1 Shields, ships, castles (I1–I5)

- [LOCKED Skipper, date unknown] Shield token (I1): charge drawn
  only when verified for entity + date (source in registry);
  otherwise plain shield in documented dynastic/wash colour. Cross
  is not a default; generic crescent and Saladin/Zengid eagle
  prohibited. Light fields need contrasting outline. Example size
  50×61 px at 1080p retained as starting value; zoom-band sizing
  [TEST pending Skipper]. Solid leader shield beside war/micro
  formations, no banner there.
- [UNSELECTED candidate, awaiting Skipper verdict 2026-12-26]
  Shield set enriched with CK3/EU4-referenced heraldic data
  (Skipper: "Shield ini. Coba kamu perkaya dengan menggunakan
  ck3 atau eu4 data shield"): 18 party alpha PNGs in
  `result/shield/` (`*-ck3eu4-alpha.png`), redrawn by
  `creator/scripts/shield.py --alpha-dir result/shield`.
  Licence discipline: no Paradox game asset copied — CK3/EU4
  game content is copyright Paradox Interactive; Paradox Wikis
  article text is CC BY-SA 3.0 but images may carry a different
  licence. Only heraldic facts (field, pattern, charge) are
  taken, cross-checked historically. Verified charge for
  1251–1264: Byzantium (Palaiologos tetragrammatic cross, 1261),
  Castile (quarterly castle/lion), England (three lions),
  Georgia (five crosses, roots disputed), Latin Empire (cross
  between crosslets in annulets), Mamluk (Baybars panther, from
  1260), Rum (Seljuk double-headed eagle), Teutonic (black cross
  on white). BELUM VERIFIED, plain party colour, no invented
  charge: Abbasid, Dai Viet, Dali, Delhi, Goryeo, Iceland,
  Mongol, Nizari, Novgorod, Song. Per-party source notes live
  in `creator/scripts/shield.py` (`PARTIES`) and MANIFEST.
  Not locked until Skipper verdicts the comparison sheet.
- [LOCKED Skipper 2026-12-22] Ship v4 (I2): stored PNG set war48/
  micro86/besar300, wooden-brown hull #7A4F2B, cream sail +35%,
  eight gold oval oars over hull, faction colour on sail lines/
  pennant/hull band. Faction colours are production colours, not
  historical flags; Mongol sea-ship variant anachronistic for 1258,
  only if story needs it. Sizes re-derived by zoom band [TEST
  pending Skipper]. Venice symbol (I3) is geometry predecessor,
  superseded as displayed token.
- [LOCKED Skipper 2026-12-23] Castle flat-plan denah (I4) at any
  zoom (form locked; micro 20 km zoom locked 2026-12-23): wall footprint, square towers, gate, roof blocks,
  streets, flat bridge; garrison tight against inner wall, centre
  clean. Pictorial 3D castle retired. The ship-v4 README tension
  (castle "still wrong" 2026-12-22) is older than the denah lock
  2026-12-23; newer wins, denah stands.
- [LOCKED Skipper, date unknown] Castle disc logo + place marks
  (I5): important city = castle disc only, ring removed; anchor-in-
  disc ports, gold star faction-blue disc capitals, bridge/island-
  fort where narrated. Zoom-band thresholds [TEST pending Skipper].

## §2 Arrows, pins, troops, banners (I6–I9)

- [LOCKED Skipper, date unknown] Arrows gradient A, five types
  (I6): attack solid gradient, flank thin curved, retreat dashed+
  gradient, rout hollow reversed, fire growing dots; route arrows
  follow real path (sea at sea, land historic corridors). Arrows
  only for actual travel, never world/prolog (applying that to the
  zoomed-out continuous frame is [TEST pending Skipper] 2026-12-25),
  max 2 per side in
  battle. Route geometry is per-episode data; unverified routes
  marked schematic, never claimed exact.
- [LOCKED Skipper 2026-12-26] Panah-gerak model (I6), verdict on
  the per-asset panah-gerak image ("Kumci" = kunci): the five
  gradient-A types — serang solid gradient tail-transparent to
  head-opaque, flank thin curved, mundur dashed + gradient, rout
  hollow with reversed gradient, tembakan growing dots — drawn by
  `creator/scripts/panah_gerak.py` (locked recipe
  `war_anim._draw_arrow_gradasi`, one source). Locked types are
  delivered as transparent alpha PNGs rendered by
  `creator/scripts/panah_gerak.py --alpha-dir result/panah-gerak`,
  one file per type (serang/flank/mundur/rout/tembakan) in
  `result/panah-gerak/`, rerun byte-identical. Example colour/path
  in the alpha files are specimen only; production colour, route
  geometry and width stay shot data.
- [LOCKED Skipper, date unknown] Pins (I7): one point per city, pin
  on land, ship/sea-route marks at sea, name beside pin never
  covering location. Prolog fire pin accumulation (all fires lit
  together at end, Baghdad same size) is [TEST pending Skipper]
  Vox-classic prolog rule 2026-12-24.
- [LOCKED Skipper 2026-12-24] Troop blocks (I8): the
  acting-troops law (idle garrison, vassal block, contact,
  castle exit, legend) lives in
  `05-video-creator/motion/creator/constraint-rules.md`, pointed
  to here, never restated. Token consequence only: a block token
  exists per acting party, in that party's declared colour
  (readable faction colours: home `05-video-creator/scene`
  color-rules, pointed to here). [LOCKED Skipper
  2026-12-23] micro block scale 0.70, logo 0.85.
  Anti-stiffness rigging [TEST pending Skipper], default off.
- [LOCKED Skipper 2026-12-26] Troop model (I8), verdict on the
  per-asset troop image ("Aku kunci ini. Jadikan alpha png ya"):
  wash dot block, upright rectangle grid 5×13, one badge at the
  top-right corner — infantry no badge, leader solid shield
  (no banner at war/micro), cavalry/archer outline badge on a
  cream disc; vassal block in a different colour from its
  overlord, origin label declared in the shot (label is not part
  of the token). Locked variants are delivered as transparent
  alpha PNGs rendered by `creator/scripts/troop.py`
  (`--alpha-dir result/troop`), one file per variant
  (infanteri/leader/cav/arch/vassal) in `result/troop/`,
  rerun byte-identical. The schematic candidate images
  troop-maju/mundur/rout stay [UNSELECTED] and are NOT part of
  this lock.
- Banner (I9): region/tactical-only scope superseded by continuous
  zoom 2026-12-25. [TEST pending Skipper] banner by zoom band when
  shot declares acting troops at far/mid zoom; no banner at close
  zoom (blocks + leader shield) or world/prolog.

## §3 Contact, compass, glyphs (I10–I11)

- [LOCKED Skipper, date unknown] Contact mark (I10): large red
  circled ✕ at contact point, not covering place name; battle
  without ✕ fails. Compass + scale bar final form/timing not locked
  in v1: [TEST pending Skipper] (micro scale 0–2–4 km starting value).
- Terrain glyphs (I11): pine-tree logo prohibited, forest is terrain
  texture; no tree/mountain glyphs at far/mid zoom; close-zoom trees/
  mountains from generative base (environment E11). Glyph code is
  history/test, retired as production symbols — see superseded.
  [REJECTED Skipper 2026-12-26] On the per-asset glyph-terrain image
  Skipper's verdict: "Glyph terrain aku ga cocok. Sepertinya better
  generatif" — code-drawn terrain glyphs (tree/clump/rock/house/
  church/castle illustration, `glyph_terrain.py`/`banner_troop.py`)
  do not suit and are NOT locked; the replacement direction is
  generative. No new generative terrain asset is made until Skipper
  orders it; glyph code/assets stay in place, not deleted.
