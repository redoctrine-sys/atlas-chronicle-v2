# Thumbnail rules

Selection made 2026-12-25 from `../CATALOG.md` under Skipper's
order "Langsung aja semua berurutan" (2026-12-25 16:25 WIB). Catalog
IDs are cited per rule so every classified item has a disposition.
One rule, one home: neighbouring folders are pointed at, not copied.

## §1 Locked set (H-01–H-07)

- [LOCKED Skipper 2026-12-22] Floral border (H-01, sha256
  `0349a7fc…` in CATALOG.md): mandatory reference, top layer exactly
  as-is, never code-redrawn, never squashed; new episode regenerated
  from this reference/model with year/city text and episode polity
  shield replaced, design/proportions unchanged. Cream/checker
  previews (H-02/H-03) are verdict/transparency proof, not assets
  to composite.
- [LOCKED Skipper 2026-12-22] Map requirement example (H-04,
  sha256 `0f1ebc0a…`): zoomed-out region base, no territory wash/
  border colour, no shield on map, cream grading, hardened texture,
  only event-city label firm (Alegreya Bold), other labels mid-faint
  (fainter rejected), other cities gold dots, event city small red
  disc 46 px at 1280×720 not castle logo. Map judged without border
  first. The "region 2000 km ×1.4 zoom-out" recipe wording is
  superseded by continuous zoom (2026-12-25); re-derived zoom for
  new episodes is [TEST pending Skipper], example H-04 stands.
  Natural Earth river licence not recorded in v1 thumbnail docs:
  verify before reusing recipe (environment E5: public domain).
- [LOCKED Skipper 2026-12-22] Composed result example (H-06) +
  320×180 checks (H-05/H-07): year, city name, event-city label and
  red disc readable at 320×180; engine reproduction byte-for-byte
  against locked result in v1.

## §2 Flow, configs, scripts (H-08–H-14)

- [LOCKED Skipper 2026-12-22] Two-source flow + compose engine
  (H-09/H-11/H-14): plain alpha composite, JPEG quality 95, rejects
  top layer not exactly 1280×720 and ep1 border with different
  bottom unless explicitly allowed. No box masking, no brushing
  over finished image.
- [LOCKED Skipper 2026-12-22] Map config (H-08) + render script
  (H-10) + rule docs (H-12/H-13) are the recipe record; ep1 centre/
  labels/city hardcoded in v1 script is a known gap — parameterising
  for new episodes is required work, [TEST pending Skipper] until a
  new-episode thumbnail passes his eye.
[LOCKED Skipper 2026-12-22] Bottom shield must be the discussed country's shield, checked
  correct; generic/compass shield rejected. Font bottom-left part
  of border layer (typography Alegreya, OFL 1.1).

## §3 Rel Thumbnail (2026-12-26)

- [LOCKED Skipper 2026-12-26] The first Rel Fullscreen screen —
  the episode-title parchment background (episode title, year
  range, "A WORLD IN ONE SLICE OF TIME") — is renamed
  **Rel Thumbnail** and is the thumbnail surface. It is no longer
  called Rel Fullscreen; that name stays with the block-transition
  rail. Composition verdict still open: as-is, or title enlarged
  with a large still/map filling the right side, versus keeping
  the episode-1 floral border + cream map (§1). No upload until
  Skipper verdicts the composition and the 320×180 proof passes.
- [LOCKED Skipper 2026-12-26] Rel Fullscreen itself is planned
  for a full teardown/rebuild; design verdict before building.
- [LOCKED Skipper 2026-12-26] Rel Thumbnail layers: plain
  parchment background locked in textures-frames T2a (no font,
  no map silhouette in the sheet); font and map silhouette are
  separate layers above it, styled in the current model. The
  font layer is **generative** — old-style lettering with a
  brown-to-gold gradient inside the letters, generated over the
  locked background per episode; exact title/year/kicker text
  must be verified letter by letter before use. Map-silhouette
  layer generative-or-code still open.

- [LOCKED Skipper 2026-12-26] Rel Thumbnail composition:
  locked plain parchment background (textures-frames T2a) +
  locked full blurred-brush wash map (T2b) multiplied over it +
  locked generative gradient old-style font (typography)
  multiplied over both, **centred and large**. Font and wash
  layers are generated on white (generator emits no alpha) and
  composited by multiply. Baghdad locked cover:
  `result/cover/20261226-baghdad-thumbnail-cover-rel-thumbnail-terkunci.png`.
  Per episode, only the font layer is regenerated (new
  title/year, same locked lettering style, text verified letter
  by letter); background and wash map stay the locked layers.
