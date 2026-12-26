# Rel Thumbnail rules

One rule, one home: layer materials are pointed at, not copied.

- [LOCKED Skipper 2026-12-26] The first Rel Fullscreen screen —
  the episode-title parchment background — is renamed
  **Rel Thumbnail** and is the thumbnail surface. It is no longer
  called Rel Fullscreen; that name stays with the
  block-transition rail, planned for a full teardown/rebuild
  (design verdict before building).
- [LOCKED Skipper 2026-12-26] Layers: plain parchment background
  locked in textures-frames T2a (no font, no map silhouette in
  the sheet); full blurred-brush wash map locked in
  textures-frames T2b; generative gradient old-style font locked
  in typography. Font and wash layers are generated on white
  (generator emits no alpha), never patched — regenerate to
  change them.
- [LOCKED Skipper 2026-12-26] Composition: background + wash map
  multiplied over it + font multiplied over both, **centred and
  large**. Per episode, only the font layer is regenerated (new
  title/year, same locked lettering style, exact text verified
  letter by letter); background and wash map stay the locked
  layers. Baghdad locked cover:
  `result/cover/20261226-baghdad-rel-thumbnail-cover-terkunci.png`.
