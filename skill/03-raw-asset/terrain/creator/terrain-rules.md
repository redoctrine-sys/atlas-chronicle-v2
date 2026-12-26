# terrain rules

One rule, one home: neighbouring asset folders are pointed
at, not copied. This folder owns terrain only; flag/coa assets
live in `../flag/` and `../coa/`, shield tokens in
`../shield/`, bases in `../environment/`, labels in
`../typography/`.

- [REJECTED Skipper 2026-12-26] Code-drawn terrain
  glyphs do not suit ("Glyph terrain aku ga cocok.
  Sepertinya better generatif"): tree/clump/rock/house/
  church/castle glyph illustration is NOT locked and not
  for production frames; replacement direction is
  generative, no new generative terrain asset until
  Skipper orders it. Glyph code/assets stay, not deleted.
- Pine-tree logo prohibited, forest is terrain texture;
  close-zoom trees/mountains from generative base
  (environment). Compass + scale bar final form/timing
  [TEST pending Skipper] (micro scale 0-2-4 km starting
  value). Map frame/region code (`frame_peta.py`,
  `peta_region.py`, `kota_kecil_region.py`) is history/test
  beside the locked world-map base in `../environment/`.
