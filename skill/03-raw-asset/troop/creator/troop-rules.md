# troop rules

One rule, one home: neighbouring asset folders are pointed
at, not copied. This folder owns troop only; flag/coa assets
live in `../flag/` and `../coa/`, shield tokens in
`../shield/`, bases in `../environment/`, labels in
`../typography/`.

- [LOCKED Skipper 2026-12-26] Troop model, verdict on the
  per-asset troop image ("Aku kunci ini. Jadikan alpha png
  ya"): wash dot block, upright rectangle grid 5x13, one
  badge at the top-right corner — infantry no badge, leader
  solid shield (no banner at war/micro), cavalry/archer
  outline badge on a cream disc; vassal block in a
  different colour from its overlord, origin label declared
  in the shot (label is not part of the token). Locked
  variants are transparent alpha PNGs rendered by
  `creator/scripts/troop.py --alpha-dir result`, one file
  per variant (infanteri/leader/cav/arch/vassal), rerun
  byte-identical. Schematic candidates troop-maju/mundur/
  rout candidates were [UNSELECTED] and deleted 2026-12-26 cleanup (git history), NOT part of this lock.
- [LOCKED Skipper 2026-12-24] Acting-troops law (idle
  garrison not drawn, vassal block labelled, contact
  visible, castle exit only as scripted, legend only
  parties shown) lives in
  `../../05-video-creator/motion/creator/constraint-rules.md`,
  pointed to here, never restated. Micro block scale 0.70,
  logo 0.85 [LOCKED Skipper 2026-12-23]. Anti-stiffness
  rigging [TEST pending Skipper], default off.
- Troop appears only at war/micro, never together with the
  banner and never by morphing from it: environment §1A
  [LOCKED Skipper 2026-12-26], pointed to here.

## Kapan dipakai (lane A + Opus review 2026-12-26)

- Troop = blok titik war/micro saja; kain/pembawa panji di
  zoom jauh dan banner-nama milik `../banner-label/`.
- Varian ikut yang disebut VO: infanteri = pasukan tanpa
  jenis khusus disebut [TEST pending Skipper], cav =
  kavaleri disebut, arch =
  pemanah disebut; jangan menebak jenis yang tidak disebut.
  Leader = formasi dipimpin tokoh bernama/pihak utama,
  ada sejak frame pertama sesudah cut bersih. Vassal =
  kontingen vassal/subjek disebut VO dan beraksi, beda
  warna + label asal; varian vassal terkunci dirender
  dengan badge perisai leader. Vassal di zoom jauh
  [TEST pending Skipper, lihat ../banner-label/].
- PNG leader di `result/` memakai emblem contoh generik;
  di produksi lambang leader diambil dari token CoA
  `../shield/`, kredit ganda Paradox mengikuti
  `../flag/creator/flag-rules.md`.

## Superseded — aturan troop 19:02-19:03 direvert

Vonis Skipper 2026-12-28 19:12 WIB persis: "Revert kedua
aturan troop ini". Aturan troop 25% lebih kecil (banner kain
195px, blok war 0,75/micro 0,525) dan aturan titik awal
pasti/terduga (kepastian+dasar wajib) SUPERSEDED, tidak
berlaku. Ukuran kembali sebelumnya: banner kain 260px/1920,
blok micro skala 0,70 logo 0,85, war skala 1,0; shot-plan
kembali bentuk sebelumnya tanpa kewajiban kepastian/dasar
titik awal.
