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
- Banner form [LOCKED Skipper 2026-12-21]: variant 3 —
  upright pole, top crossbar, gold finial, swallowtail
  cloth in the party colour (`banner_troop.draw_banner`,
  region scale 0.52x).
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
- Legend shows drawn symbols/parties only, cross-checked
  with typography. Labels never cover the location they
  name. Code: `creator/scripts/banner_troop.py`,
  `banner_coa.py`, `label_kota_negara.py`, `wash_label.py`.
