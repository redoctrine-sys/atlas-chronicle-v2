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
  charged / rode out"); flank = memutar ke sisi ("flanked /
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

## Jalur produksi (vonis Skipper 2026-12-28 20:27 WIB)

- Satu definisi `scripts/panah_pakai.py`: gate 04, adapter plan_ke_beat, renderer (beat still war/micro dan sekuens kontinu lewat `05-video-creator/motion/creator/scripts/ikon_gambar.py`).
- Wajib per simbol: `kata_pemicu` di VO dan semantik geraknya, `pihak`, `rute` >=2 lonlat, `warna_rgb`, `schematic` true|false (false wajib `sumber_rute`), `aset_ref` spesimen terkunci persis tipenya. Rout wajib kontak di beat. Maksimal 2 per pihak.
- Field `lebar_frac` (lebar badan / tinggi frame): kontinu 0.005..0.016 (anjuran 0.010), war 0.008..0.022 (0.013), micro 0.010..0.028 (0.017) — panah-gerak; angka [TEST], rumah `../../ikon_proporsi.py`.
- Panah di beat pasukan bergerak ditulis `panah: true` di
  `pasukan[].langkah[]`, bukan `simbol[]`: jalurnya jalur pasukannya
  (troop-rules "Gerak peta"). Kata serang "rode out"
  [LOCKED, Skipper 2026-12-29 17:34 WIB "video uji mu keduanya oke"].
  "closed on" masih usulan: bisa diuji (HELD), final ditolak.
