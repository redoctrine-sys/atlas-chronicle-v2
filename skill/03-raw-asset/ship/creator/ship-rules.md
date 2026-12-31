# ship rules

One rule, one home: neighbouring asset folders are pointed
at, not copied. This folder owns ship only; flag/coa assets
live in `../flag/` and `../coa/`, shield tokens in
`../shield/`, bases in `../environment/`, labels in
`../typography/`.

- [LOCKED Skipper 2026-12-26 16:51 WIB] Single ship:
  one generative ship, alpha PNG
  `result/20261226-umum-ship-single-generatif-alpha.png`
  (1629x1344), plain sail with no logo and no CoA on the
  sail, cream fill behind the sail removed so the alpha is
  clean around sail, flag and rigging. This is the only
  ship asset. Multiple-ship versions were rejected by
  Skipper ("Dah lah single ship aja", 2026-12-26); a fleet
  is shown by placing this single ship, not by a separate
  multiple-ship asset.
- [SUPERSEDED + DELETED Skipper 2026-12-26] Ship v4 set
  (locked 2026-12-22: war48/micro86/besar300 per faction)
  and its code `ship.py` / `ship_venesia.py` were deleted
  from the repo on Skipper's order ("yang sebelumnya di
  repo dihapus"); they remain in git history at a0ef399
  and must not be used in production. Faction identity is
  not carried on the sail.

## Kapan dipakai (lane A + Opus review 2026-12-26)

- Pakai kapal hanya bila VO/shot plan menyebut armada,
  pelayaran, atau aksi laut ("sailed / fleet / ships /
  crossed the sea"); armada = tempatkan single berulang.
  Kapal tidak di darat/sungai sempit dan bukan hiasan laut.
- Unit laut yang sama tidak memakai banner kain
  [TEST pending Skipper]; identitas
  pihak lewat label pasukan/banner-nama di dekat kapal
  [TEST pending Skipper untuk bentuk penanda pihak].
- War [TEST pending Skipper]; micro ditolak; pemakaian di zoom
  kontinu world-to-theatre juga [TEST pending Skipper].

## Jalur produksi (vonis Skipper 2026-12-28 20:27 WIB)

- Satu definisi `scripts/ship_pakai.py`: gate 04, adapter, renderer. Hanya file single ship terkunci; `kata_pemicu` di VO dan menyebut armada/pelayaran/aksi laut.
- Armada = field `armada[]` 1..7 titik lonlat [TEST] yang mengulang satu file. Zoom kontinu dan war saja [TEST]; micro ditolak.
- Field `tinggi_frac`: kontinu 0.035..0.080 (anjuran 0.055), war 0.050..0.120 (0.080) — ship; angka [TEST], rumah `../../ikon_proporsi.py`.
- Pasukan `wujud: kapal` wajib punya simbol kapal pihak yang sama; bukan banner kain.
