# city-pin rules

One rule, one home: neighbouring asset folders are pointed
at, not copied. This folder owns city pins only; flag/coa assets
live in `../flag/` and `../coa/`, shield tokens in
`../shield/`, bases in `../environment/`, labels in
`../typography/`.

- [LOCKED Skipper 2026-12-23] Castle flat-plan denah at
  any zoom (micro 20 km zoom locked 2026-12-23): wall
  footprint, square towers, gate, roof blocks, streets,
  flat bridge; garrison tight against inner wall, centre
  clean. Pictorial 3D castle retired.
- [SUPERSEDED Skipper 2026-12-26] Castle disc logo (important
  city = castle disc only, ring removed) is replaced by the round
  city pin below (besar = gold ring); do not draw the castle disc
  for an important city. Place marks anchor-in-disc ports, gold
  star faction-blue disc capitals, bridge/island-fort where
  narrated stay as narrated marks. Zoom-band thresholds
  [TEST pending Skipper].
- Code lives in `../shield/creator/scripts/shield_castle_banner.py`
  (`city_pin_icon`, shared symbol module; scene kit copy in
  05-video-creator) and label modules (`draw_city_pin` in
  typography/banner-label). The four legacy renderers
  (region_v17/tactical_v17/war_v18/build_war16) draw this pin since
  2026-12-26; old `castle_icon`/`draw_kastil_lingkaran_merah` names
  delegate to the pin and draw no castle.

- [LOCKED Skipper 2026-12-26] Round city pin: simple round pin,
  hierarchy besar (important city, gold ring) / sedang / kecil,
  generative alpha in `result/`; not a castle shape. Basis:
  Skipper ordered the round pin, locked the fire over it
  (pin-api, 15:32 WIB), then ordered cleanup + push of what had
  not entered the repo (17:18 WIB) and the folder rename
  castle -> city-pin (17:19 WIB). For a burning city the locked
  pin-api fire (6 frames, opacity 70%) sits over this pin.
