# panah-gerak rules

One rule, one home: neighbouring asset folders are pointed
at, not copied. This folder owns panah-gerak only; flag/coa assets
live in `../flag/` and `../coa/`, shield tokens in
`../shield/`, bases in `../environment/`, labels in
`../typography/`.

- [LOCKED Skipper 2026-12-26] Panah-gerak model, verdict
  on the per-asset image ("Kumci" = kunci): five gradient-A
  types — serang solid gradient tail-transparent to
  head-opaque, flank thin curved, mundur dashed + gradient,
  rout hollow with reversed gradient, tembakan growing
  dots — drawn by `creator/scripts/panah_gerak.py` (locked
  recipe `war_anim._draw_arrow_gradasi`, one source).
  Locked types are transparent alpha PNGs via
  `--alpha-dir result`, one file per type, rerun
  byte-identical. Specimen colour/path only; production
  colour, route geometry and width stay shot data.
- Arrows only for actual travel, never world/prolog
  (continuous-zoom application [TEST pending Skipper]),
  max 2 per side in battle, route follows real path;
  unverified routes marked schematic, never claimed exact.
