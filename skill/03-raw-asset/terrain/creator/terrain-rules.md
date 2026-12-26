# terrain rules

One rule, one home: neighbouring asset folders are pointed
at, not copied. This folder owns terrain only; flag/coa assets
live in `../flag/` and `../coa/`, shield tokens in
`../shield/`, bases in `../environment/`, labels in
`../typography/`.

- [LOCKED Skipper 2026-12-26 12:49 WIB] Terrain uses
  the base map only ("terrain ini menurutku pakai base
  map aja ya, gausah diberi pohon dan gunung ya"): no
  added trees or mountains on the map — neither
  code-drawn glyphs nor a generative terrain layer.
  The base map in `../environment/` (world parchment
  DEM base; war/micro bases) carries whatever relief it
  already has; nothing terrain-like is drawn or
  generated on top of it. This supersedes the earlier
  same-day direction ("Glyph terrain aku ga cocok.
  Sepertinya better generatif", 2026-12-26): glyph
  terrain stays rejected and generative terrain is
  NOT the replacement. Glyph code/assets stay in the
  folder as history, not deleted, not for production.
- Pine-tree logo prohibited. Compass + scale bar final form/timing
  [TEST pending Skipper] (micro scale 0-2-4 km starting
  value). Map frame/region code (`frame_peta.py`,
  `peta_region.py`, `kota_kecil_region.py`) is history/test
  beside the locked world-map base in `../environment/`.
