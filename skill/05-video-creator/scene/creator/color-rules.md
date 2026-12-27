# Colour rules — Atlas Chronicle

Single canonical home for colour rules.
[LOCKED Skipper 2026-12-25] Newer wins only between [LOCKED] rules.
[TEST]/[PROPOSAL] never override [LOCKED]. An undated [LOCKED] rule
counts as older than any dated one; two undated rules in conflict go
to Skipper. Superseded/rejected items live in
`support/color-pipeline-superseded.md`, one line each.

## Wash and bases

- [LOCKED Skipper 2026-12-23 20:55] Wash dose/gradient/peak
  numbers: home `03-raw-asset/environment`
  environment-rules §Surfaces (T5), pointed to here, never restated.
  Colour consequence only: wash never resembles parchment — it
  must read clearly different from the parchment base, never
  merge into it. No verified pixel threshold exists for
  wash-vs-parchment, so the eye check is mandatory and no
  threshold is invented.
- [LOCKED Skipper 2026-12-27 15:03 WIB] Base palette is palet
  v4, one recipe for world + every continuous-zoom band, same
  colour family as locked micro/war: canonical home
  03-raw-asset/environment environment-rules §1L, pointed to
  here, numbers never restated. Colour consequence only: warm
  sea at every zoom, blue sea is a defect; no oval globe
  border, sea unbroken to frame edge. The 2026-12-23 parchment
  olive world feel, the region/tactical blue sea (172,199,217),
  opsi B §1E and the §1K sea proposal are SUPERSEDED by §1L
  and their maps deleted from the repo 2026-12-27; G-COLOR
  FAILs a frame/beat declaring an old recipe (`resep_base`
  other than `palet-v4`, gate in 04-shot-plan). Sea masking
  comes from the real land mask at base render, before
  coast/texture/labels/furniture.
- [LOCKED, date unknown] Nation colouring is translucent
  watercolour wash, never flat saturated fill; relief stays
  readable under wash (wash under relief shading, lighting).
  Vassal wash is the overlord's colour at peak per the dose +1 values above, no
  hatch/texture status unless the land itself is disputed;
  hatching is disputed land only, full and readable.
- [LOCKED 2026-12-23, war/micro only] Locked median targets:
  land war 242,215,167; land micro 245,218,170, measured on
  non-wash land only, tolerance ±(8,8,10). World/zoom base
  colour is palet v4 §1L (above), not a median target; a frame
  off-recipe is re-rendered at the base, not patched.

## Palette and readable colours

- [LOCKED 2026-12-24] Troop dots/blocks read as their side's
  colour, never black or near-black: Mongol red (168,52,42),
  Abbasid blue (45,105,185). Other sides' data colours are
  lifted to readable saturation/value keeping hue; dark
  achromatic troop colour is rejected by gate.
- [LOCKED, date unknown] Polity palette entries are data with a
  source; label colour follows the wash of the polity it names
  (layout). Neighbouring polities read different from each
  other; subject/event wash stronger, background muted (peak
  values above).
- [LOCKED 2026-12-23] Light shield fields carry dark sepia
  outline for contrast; cream-on-cream shield is a gate failure
  (layout owns shield geometry/verification).

## Regrading

- [LOCKED 2026-12-22] Grading re-renders the base layer once
  (paper+terrain) before sea wash, territory wash, labels, and
  furniture. Patching/cloning a finished frame, harmonising
  after furniture, or opening a sample frame as the builder
  input is forbidden. War/micro locked references are not
  regraded.
- [TEST 2026-12-25, beegnyc trial proposal] Grade order: colour
  management for the target screen first, shot matching before
  look, highlights held, environment muted, one (at most two)
  story hue pops, grain last and away from mid-tone. Tutorial
  slider numbers are never imported as recipes.
- [TEST 2026-12-25] Colour differences are judged in a
  perceptually uniform space (OKLab/OKLCH concept) when a
  numeric comparison is needed; RGB distance alone does not
  verdict wash separation. Tool adoption is synthesis-file
  material, not a rule.

- [TEST 2026-12-25] Neighbouring-polity separation is also reported
  under red-green colour-vision simulation (Okabe-Ito/Tol/ColorBrewer
  thinking, report only). Simulation never recolours a locked polity
  colour and never overrides the wash-vs-parchment eye check; a pair
  that collapses under simulation is flagged for Skipper with the
  frame, and direct labels remain the backup channel (colour is
  never the only carrier of identity).

## Forbidden

- HARD H3 wash, flat saturated nation fill, solid sea fill,
  forced sea recolour over finished frames, bluish world sea,
  wash that merges into parchment.
- Look presets/LUT packs and non-Atlas channel look profiles as
  colour law; emotion-to-colour mapping tables as rules.
- Inventing a pixel threshold for a judgement Skipper reserved
  to the eye.
