# pin-api rules

One rule, one home: neighbouring asset folders are pointed
at, not copied. This folder owns pin-api only; flag/coa assets
live in `../flag/` and `../coa/`, shield tokens in
`../shield/`, bases in `../environment/`, labels in
`../typography/`.

- [LOCKED Skipper, date unknown] Pins: one point per
  city, pin on land, ship/sea-route marks at sea, name
  beside pin never covering the location.
- [LOCKED Skipper 2026-12-26 15:32 WIB, "kunci apinya"]
  Fire model: generative stop-motion fire sitting **over
  the important-city pin of a burning city** — the fire is
  not a standalone pin and never replaces the city pin
  (Skipper 2026-12-26: the fire belongs on top of the
  burning city's marker, not standing alone). Paper-cut
  tongues of flame change frame to frame (6 frames),
  classic-medieval chronicle style, no digital glow.
- [LOCKED Skipper 2026-12-26] The fire's lower edge is
  wide, spreading across the top of the pin like burning
  parchment ("ujung bawahnya harus agak lebar sehingga
  seperti perkamen terbakar"), tongues rising above it.
- [LOCKED Skipper 2026-12-26] Fire frames are alpha PNG
  (transparent background, 480×480) at **70% opacity**
  (alpha max 178), lowered on Skipper's orders
  100% → 85% → 70%. Locked frames:
  `result/20261226-umum-pin-api-api-generatif-stop-motion-alpha-opacity70-frame-1.png`
  through `-frame-6.png`, per-file record in
  `result/MANIFEST.json`. Regenerating the fire means a
  new generative set judged by Skipper, not patching
  these frames.
- Prolog fire accumulation (all fires lit together at
  end, Baghdad same size) is [TEST pending Skipper]
  Vox-classic prolog rule 2026-12-24; the fire used there
  is the locked model above.
- Code lives in shared symbol modules under `../shield/`
  and `../banner-label/`; the old schematic standalone
  fire-pin candidate was [SUPERSEDED 2026-12-26] and deleted in the 2026-12-26 cleanup (git history), not for production. It sits over the round city pin in `../city-pin/`.
