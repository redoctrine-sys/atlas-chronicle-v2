# banner-label rules

One rule, one home: neighbouring asset folders are pointed
at, not copied. This folder owns banner-label only; flag/coa assets
live in `../flag/` and `../coa/`, shield tokens in
`../shield/`, bases in `../environment/`, labels in
`../typography/`.

- Banner scope [LOCKED Skipper 2026-12-26 11:06 WIB]:
  "banner ini hanya menunjukan unit pasukan di peta world
  map, regional dan tactical, kalau di micro dan war udah
  ada unit troop dengan leader bershield COA itu". Banner
  only marks a troop unit on the world map, regional and
  tactical; micro and war use the troop unit whose leader
  carries the CoA shield, with no banner. Continuous-zoom
  equivalent (region/tactical stopped being frame
  categories 2026-12-25): banner at far/mid zoom of the
  world map, troop + leader CoA shield at close war/micro
  zoom. This replaces the banner-by-zoom-band [TEST].
- Banner form [SUPERSEDED 2026-12-26 by gonfalon below]:
  variant 3 — upright pole, top crossbar, gold finial,
  swallowtail cloth (`banner_troop.draw_banner`). Assets
  kept, not deleted; new banners use the gonfalon form.
- Gonfalon form, first pin [SUPERSEDED 2026-12-26 by vintage
  heraldic gonfalon below; LOCKED Skipper 2026-12-26 11:21 WIB]:
  pin https://id.pinterest.com/pin/1147925392571646656/
  "buat seperti itu aja". Tall narrow vertical hanging
  banner: straight square top, straight sides, bottom
  tapering to a sharp pointed V tip, hanging from a short
  horizontal brass/gold bar with diamond finials at both
  ends, cloth looped through three wide sleeve tabs in
  the cloth colour with gold trim, painted satin cloth
  with soft vertical folds, small gold bead + cloth-colour
  tassel at the pointed tip, thin gold line border, small
  gold diamond accents, emblem symmetrical in the centre.
  Only the base is generative (plain one-colour cloth, no
  emblem/text; base in `result/20261226-umum-banner-label-
  banner-base-pinterest-generatif.webp`, media.image_gen,
  prompt/model/log-usage in MANIFEST); the real CoA from
  the locked `../coa/` set (shield token, Mamluk/Teutonic
  EU4 flag) is stacked in the centre of the cloth, never
  drawn by the generator. A set of 10 cloth-colour bases
  (merah, biru, hijau, hitam, krem, emas, ungu, cokelat,
  abu, turkuois) lives in `result/` as alpha PNGs, cloth
  recoloured by code keeping the satin shading: pick the
  base whose cloth does not collide with the CoA under
  the anti-collision rule below, then stack the CoA.
  White background lifted by flood-fill from the edge,
  banner not patched. Render:
  `creator/scripts/banner_pinterest.py --alpha-dir result`.
- Vintage heraldic gonfalon form [LOCKED Skipper 2026-12-26
  11:29 WIB]: pin
  https://id.pinterest.com/pin/610519293262255902/
  "pakai ini aja" (pin 614319205478651557 before it was
  cancelled with "stop"). Vintage hand-drawn heraldic
  illustration style, like an old manuscript plate /
  antique heraldry catalogue: tall narrow vertical hanging
  fantasy-medieval gonfalon banner, rounded top, straight
  sides tapering to a long sharp pointed bottom tip,
  hanging from a horizontal crossbar with ornate finials
  at both ends, a thin vertical pole continuing from the
  pointed tip straight down below the banner, narrow gold
  trim along the cloth edges, small side ribbons and
  tassels, muted aged colours, thin ink outlines, lightly
  textured flat colouring. Only the base is generative
  (plain one-colour muted cloth, no emblem/text/figure;
  base in `result/20261226-umum-banner-label-banner-base-
  pinterest2-generatif.webp`, media.image_gen,
  prompt/model/log-usage in MANIFEST); the real CoA from
  the locked `../coa/` set (shield token, Mamluk/Teutonic
  EU4 flag) is stacked in the centre of the cloth, never
  drawn by the generator. A set of 10 cloth-colour bases
  (merah, biru, hijau, hitam, krem, emas, ungu, cokelat,
  abu, turkuois) lives in `result/` as alpha PNGs, cloth
  and side ribbons recoloured by code keeping the light
  texture: pick the base whose cloth does not collide
  with the CoA under the anti-collision rule below, then
  stack the CoA. White background lifted by flood-fill
  from the edge, banner not patched. This replaces the
  first-pin gonfalon form above as the banner model;
  older assets are kept, not deleted. Render:
  `creator/scripts/banner_pinterest2.py --alpha-dir result`.
- Plain cloth [LOCKED Skipper 2026-12-26 11:12 WIB, code banner; gonfalon satin folds above are the generative model]: "kok
  efek tekukan bannernya jadi jelek? atau benderanya polos
  aja coloringnya langsung ada COA diatasnya". The cloth
  is one flat colour — the anti-collision colour below —
  with no fold/bend lines and no shading; the CoA sits
  directly on that plain colouring. Variant-3 shape
  (swallowtail, pole + crossbar, gold finial) unchanged.
  The old vertical fold stripes in `draw_banner` are
  removed, not patched over.
- Banner logo/shield [LOCKED Skipper 2026-12-26 11:04 and
  11:07 WIB]: "banner ini nanti logo dan shieldnya pakai
  yang bersumber dari COA" and "banner ini tidak usah di
  fill 2 kali dengan shield lalu COA, langsung COA aja".
  The CoA itself sits directly on the cloth; no empty
  code shield is filled first and no invented emblem is
  drawn. Source is the locked CoA set in `../coa/`
  (Mamluk/Teutonic shield tokens come from the locked EU4
  flag set, as mapped in `../shield/`). Credit follows
  the locked credit rule in `../flag/creator/flag-rules.md`:
  attach the fan web source and the Paradox mention.
  Render: `creator/scripts/banner_coa.py --alpha-dir result`
  (example alpha PNGs for 8 parties in `result/`).
- Generative base, variant-3 shape [SUPERSEDED 2026-12-26 by gonfalon above; LOCKED Skipper 2026-12-26 11:17 and
  11:18 WIB]: "buat dengan generatif aja", "base
  bannernya, lalu ditumpuk dengan COA", "buat beberapa
  banner dengan colour berbeda, sehingga mudah
  menumpuknya nanti". Only the banner base is generative
  (variant-3 plain cloth, pole + crossbar, gold finial,
  no emblem; base in `result/20261226-umum-banner-label-
  banner-base-generatif.webp`, media.image_gen, prompt in
  MANIFEST); the real CoA from the locked `../coa/` set
  (shield token, Mamluk/Teutonic EU4 flag) is stacked on
  top, never drawn by the generator, so no invented
  emblem. A set of 10 cloth-colour bases (merah, biru,
  hijau, hitam, krem, emas, ungu, cokelat, abu, turkuois)
  lives in `result/` as alpha PNGs: pick the base whose
  cloth does not collide with the CoA under the
  anti-collision rule below, then stack the CoA. Cloth
  colour of a stacked example still follows
  `banner_coa.cloth_colour`. Generator emits no alpha;
  the white background is lifted by flood-fill from the
  edge in `creator/scripts/banner_generatif.py`, the
  banner itself is not patched. Render:
  `creator/scripts/banner_generatif.py --alpha-dir result`.
- Banner cloth colour [LOCKED Skipper 2026-12-26 11:08 WIB]:
  "buat aturan banner agar warna bendera di modifikasi agar
  tidak bertabrakan dengan COA nya, mungkin dominan
  colournya dirubah". The cloth is modified so it never
  collides with its CoA; the dominant colour is the one
  changed. Machine check in `banner_coa.py`
  (`coa_palette`/`collides`/`cloth_colour`): CoA palette from
  opaque interior pixels of the token (crop 20-80% width,
  15-85% height, channels quantised //32*32+16); significant
  colours are clusters >= 15% of interior pixels, the
  dominant is the largest cluster. Cloth collides with a
  significant colour when RGB distance < 55, or both are
  saturated (HLS saturation >= 0.25) with hue difference
  <= 30 degrees and lightness difference < 0.12, or both are
  near-neutral (saturation < 0.25) with lightness difference
  < 0.25. Cloth ladder, first candidate passing against
  every significant colour wins: party colour unchanged;
  dominant colour darkened (party hue/saturation kept,
  lightness set to 0.11); dominant colour lightened
  (lightness 0.82); neutral companion dark (58,46,34), then
  light (240,232,210). No passing candidate is an error,
  never a silently colliding cloth. Example outcome
  2026-12-26: Mongol, Byzantium, England, Castile and
  Teutonic cloth darkened (red-on-red and white-on-white
  collisions); Abbasid, Mamluk and Rum party cloth unchanged.
  Per-party dominant/significant/cloth values are recorded in
  `result/MANIFEST.json`.
- Legend shows drawn symbols/parties only, cross-checked
  with typography. Labels never cover the location they
  name. Code: `creator/scripts/banner_troop.py`,
  `banner_coa.py`, `label_kota_negara.py`, `wash_label.py`.
