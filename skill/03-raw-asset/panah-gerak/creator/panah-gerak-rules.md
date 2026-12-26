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

## Kapan dipakai (lane A + Opus review 2026-12-26)

- Panah-gerak menunjukkan arah gerak; titik temu pasukan
  memakai `../panah-contact/`.
- Trigger per tipe: serang = maju menyerang ("attacked /
  charged"); flank = memutar ke sisi ("flanked /
  encircled"); mundur = mundur teratur ("withdrew /
  retreated"); rout = pecah dan lari sesudah kontak
  ("broke / fled"), tidak sebelum kontak; tembakan =
  proyektil/volley yang dinarasikan ("shot / volley"),
  bukan rute pasukan. Bila VO tidak menyatakan gerak,
  jangan gambar panah.
- Serang/flank/mundur/rout hanya gerak pasukan nyata.
  Maksimal 2 panah per pihak pada saat yang sama
  [TEST 2026-12-23; rumah aturan rigging-rules di
  05-video-creator]. Panah di zoom kontinu
  [TEST pending Skipper]; tidak di prolog/world.
- Rute tak terverifikasi wajib `schematic: true`, tidak
  diklaim persis. Panah/garis mars netral belum ada
  asetnya; jangan pakai panah serang untuk mars netral
  [TEST pending Skipper].
