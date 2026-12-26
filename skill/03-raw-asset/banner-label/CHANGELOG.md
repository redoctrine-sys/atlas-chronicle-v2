# Changelog — banner-label

## [1.6.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 11:29 WIB
  (Pinterest pin 610519293262255902, "pakai ini aja"; pin
  614319205478651557 before it was cancelled with "stop").
- What: vintage heraldic gonfalon banner form locked,
  replacing the first-pin gonfalon as the banner model
  (older assets kept, not deleted): vintage hand-drawn
  heraldic illustration, tall narrow hanging banner,
  rounded top, long sharp pointed bottom tip, horizontal
  crossbar with ornate finials, thin vertical pole below
  the tip, gold edge trim, side ribbons/tassels, muted
  aged colours, thin ink outlines, lightly textured flat
  colouring. Only the base is generative (media.image_gen,
  1 generate, plain muted crimson cloth no emblem, base
  webp + prompt/model/log-usage in MANIFEST); set of 10
  cloth-colour bases recoloured by code keeping the light
  texture, plus 8 examples with the real CoA stacked in
  the centre, cloth colour passing the anti-collision
  rule. Rendered by `creator/scripts/banner_pinterest2.py`;
  white background lifted by flood-fill, banner not
  patched.
- Why: Skipper named the new pin as the model to use.

## [1.5.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 11:21 WIB
  (Pinterest pin 1147925392571646656, "buat seperti itu
  aja").
- What: gonfalon banner form locked, replacing variant 3
  as the banner model (variant-3 assets kept, not
  deleted): tall narrow hanging banner, pointed V tip,
  horizontal brass/gold bar with diamond finials, three
  sleeve tabs, satin cloth with soft vertical folds, thin
  gold border, gold diamond accents, bead + tassel at the
  tip. Only the base is generative (media.image_gen,
  1 generate, plain crimson cloth no emblem, base webp +
  prompt/model/log-usage in MANIFEST); set of 10
  cloth-colour bases recoloured by code keeping satin
  shading, plus 8 examples with the real CoA stacked in
  the centre, cloth colour passing the anti-collision
  rule. Rendered by `creator/scripts/banner_pinterest.py`;
  white background lifted by flood-fill, banner not
  patched.
- Why: Skipper named the Pinterest gonfalon as the model
  to make.

## [1.4.0] - 2026-12-26

- Who: Kowalski, on Skipper's orders 2026-12-26 11:17 and
  11:18 WIB ("buat dengan generatif aja", "base bannernya,
  lalu ditumpuk dengan COA", "buat beberapa banner dengan
  colour berbeda, sehingga mudah menumpuknya nanti").
- What: generative banner base locked — only the base
  (variant-3 plain cloth, pole + crossbar, gold finial,
  no emblem) is generated (media.image_gen, 1 generate,
  base webp + prompt/model/log-usage in MANIFEST); the
  real CoA from the locked coa set is stacked on top by
  `creator/scripts/banner_generatif.py`, never drawn by
  the generator. Set of 10 cloth-colour bases (merah,
  biru, hijau, hitam, krem, emas, ungu, cokelat, abu,
  turkuois) as alpha PNGs in `result/` plus 8 stacked
  party examples; cloth colour still passes the
  anti-collision rule. White background lifted by
  flood-fill, banner not patched.
- Why: code-drawn banner read plain; generative base with
  real CoA stacked keeps the emblem honest and stacking
  easy per cloth colour.

## [1.3.0] - 2026-12-26

- Who: Kowalski, on Skipper's correction 2026-12-26 11:12
  WIB ("kok efek tekukan bannernya jadi jelek? atau
  benderanya polos aja coloringnya langsung ada COA
  diatasnya").
- What: plain-cloth rule locked — the banner cloth is one
  flat colour (the anti-collision colour of 1.2.0) with
  no fold/bend lines and no shading; the CoA sits
  directly on the plain colouring. The vertical fold
  stripes were removed from `banner_troop.draw_banner`
  in code, not patched over in the image; variant-3
  shape (swallowtail, pole + crossbar, gold finial)
  unchanged. Example alpha PNGs for 8 parties re-rendered
  by `banner_coa.py`, MANIFEST updated.
- Why: the fold effect read ugly on the darkened cloth;
  plain colouring with the CoA on top is the model.

## [1.2.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 11:08 WIB
  ("buat aturan banner agar warna bendera di modifikasi agar
  tidak bertabrakan dengan COA nya, mungkin dominan
  colournya dirubah").
- What: banner cloth-colour rule locked — cloth is modified
  so it never collides with its CoA, the dominant colour is
  the one changed. Machine check in `banner_coa.py`
  (`coa_palette`/`collides`/`cloth_colour`): significant CoA
  colours are interior clusters >= 15%; collision is RGB
  distance < 55, or saturated hue within 30 degrees with
  lightness difference < 0.12, or near-neutral lightness
  difference < 0.25. Cloth ladder: party colour unchanged,
  dominant darkened (lightness 0.11), dominant lightened
  (0.82), neutral companion; no passing candidate errors.
  Example alpha PNGs re-rendered: Mongol, Byzantium,
  England, Castile, Teutonic cloth darkened; Abbasid,
  Mamluk, Rum unchanged. MANIFEST records
  dominant/significant/cloth per party.
- Why: red cloth under red CoA and white cloth under white
  CoA merged; the CoA must read on the cloth.

## [1.1.0] - 2026-12-26

- Who: Kowalski, on Skipper's orders 2026-12-26 11:04,
  11:06 and 11:07 WIB.
- What: banner rule locked — banner only marks troop units
  on world/regional/tactical (far/mid zoom in continuous
  zoom); war/micro uses troop + leader CoA shield, no
  banner. Banner logo/shield comes from the CoA set and
  the CoA sits directly on the cloth, no empty shield
  filled first ("langsung COA aja"). Variant-3 form lock
  of 2026-12-21 unchanged. `banner_troop.draw_banner`
  gained `charge='coa'`; new `banner_coa.py` renders
  example alpha PNGs for 8 parties into `result/` with
  MANIFEST source/licence; credit rule pointed at flag.
- Why: Skipper's banner verdicts; replaces the
  banner-by-zoom-band [TEST].

## [1.0.0] - 2026-12-26

- Who: Kowalski, on Skipper's final order 2026-12-26 10:56
  WIB ("atau malah dihapus aja icon token, langsung
  spesifik, flag, troop dll"), replacing the grouping under
  icons-tokens ordered 10:55 WIB.
- What: banner-label became its own specific folder directly in
  `03-raw-asset/` when the icons-tokens container was
  deleted; creator/result/review-qc/SKILL/README/VERSION/
  CHANGELOG completed, code in `creator/scripts/`, images
  in `result/`, MANIFEST per folder. Locked rules for this
  asset kind carried over unchanged into
  `creator/banner-label-rules.md` (see there for lock dates and
  Skipper's words); no asset content changed by the move.
- Why: specific asset folders, no container, per Skipper.
- Status: as recorded in the rules file; candidate assets
  stay [UNSELECTED] unless a lock there says otherwise.
