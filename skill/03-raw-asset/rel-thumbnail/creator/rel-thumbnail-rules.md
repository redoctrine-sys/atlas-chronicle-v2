# Rel Thumbnail rules

One rule, one home: canonical locked layers live in
textures-frames (T2a/T2b) and typography; `result/` here holds
the working copies grouped specific (Skipper 2026-12-26:
"kelompokkan, lalu tambah 1 folder yaitu gabungan"), each
manifest entry pointing at its canonical source with identical
sha256. The same copies also sit in rel-timeline/result/
(rel-background/, wash/, title/) for the rail collage.

- [LOCKED Skipper 2026-12-26] The first Rel Fullscreen screen —
  the episode-title parchment background — is renamed
  **Rel Thumbnail** and is the thumbnail surface. It is no longer
  called Rel Fullscreen; that name stays with the
  block-transition rail (Rel Timeline collage).
- [LOCKED Skipper 2026-12-26] Layers, grouped in `result/`:
  - `result/background/` — plain parchment locked in
    textures-frames T2a (no font, no map silhouette in the
    sheet): `20261226-umum-rel-thumbnail-background-parchment-polos.webp`
  - `result/wash/` — full blurred-brush wash map locked in
    textures-frames T2b:
    `20261226-umum-rel-thumbnail-wash-map-kuas-kabur-terkunci.webp`
  - `result/font/` — generative gradient old-style font locked
    in typography:
    `20261226-baghdad-rel-thumbnail-font-judul-terkunci.webp`
  - `result/gabungan/` — the composited cover (gabungan =
    background + wash + font multiplied):
    `20261226-baghdad-rel-thumbnail-gabungan-cover-terkunci.png`
  Font and wash layers are generated on white (generator emits
  no alpha), never patched — regenerate to change them.
- [LOCKED Skipper 2026-12-26] Composition: background + wash map
  multiplied over it + font multiplied over both, **centred and
  large**. Per episode, only the font layer is regenerated (new
  title/year, same locked lettering style, exact text verified
  letter by letter); background and wash map stay the locked
  layers. Code in `creator/`, images in `result/`.
