# banner-label review checklist

Rules in `../creator/banner-label-rules.md`.

- Banner only marks troop units at world/regional/tactical
  (far/mid zoom) [LOCKED 2026-12-26]; war/micro frames show
  troop + leader CoA shield and no banner.
- Banner is the vintage heraldic gonfalon form [LOCKED
  Skipper 2026-12-26 11:29 WIB, pin 610519293262255902]:
  rounded top, long sharp pointed bottom tip, horizontal
  crossbar with ornate finials, thin vertical pole below
  the tip, gold edge trim, side ribbons/tassels, muted
  aged colours, thin ink outlines; first-pin gonfalon or
  variant-3 shape in a new banner fails review (old
  assets kept).
  The CoA sits
  directly on the cloth, no empty shield filled first, no
  invented emblem [LOCKED 2026-12-26]; fan-source +
  Paradox credit attached wherever the banner is used.
- Code banner cloth is plain flat colour, no fold stripes
  [LOCKED Skipper 2026-12-26 11:12 WIB]; vintage gonfalon cloth is
  generative lightly textured flat colouring, CoA stacked
  in the centre.
- Cloth colour never collides with its CoA [LOCKED
  2026-12-26]: `banner_coa.cloth_colour` check passes
  against every significant CoA colour (>= 15% interior
  cluster); colliding party cloth is modified by changing
  the dominant colour (darkened lightness 0.11, then
  lightened 0.82, then neutral companion), and the
  dominant/cloth values are in `result/MANIFEST.json`.
- Banner base is generative, CoA is the real locked asset
  stacked on top [LOCKED Skipper 2026-12-26 11:17-11:18
  WIB]; a generator-drawn emblem fails review. Base cloth
  colour comes from the 10-colour base set and passes the
  anti-collision check against its CoA.
- Legend = drawn parties only; labels uncovered.
- Ownership checker PASS with `banner-label` registered; code only
  in `creator/scripts/`, images only in `result/`.
