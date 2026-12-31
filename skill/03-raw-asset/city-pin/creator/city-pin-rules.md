# city-pin rules

One rule, one home: neighbouring asset folders are pointed
at, not copied. This folder owns city pins only; flag/coa assets
live in `../flag/` and `../coa/`, shield tokens in
`../shield/`, bases in `../environment/`, labels in
`../typography/`.

- [SUPERSEDED Skipper 2026-12-26] Castle disc logo (important
  city = castle disc only, ring removed) is replaced by the round
  city pin below (besar = gold ring); do not draw the castle disc
  for an important city.
- [DIHAPUS Skipper 2026-12-28 17:19 WIB persis: "Denah castle, jangkar dan bintang emas ini kan emang udah dihapus. City pin ini bukannta sudah dipakai ya?"; 17:20 WIB persis: "Oke hapus. Hapus juga raw asset fire pin ini"] Denah castle micro sebagai penanda
  kota, jangkar pelabuhan, dan bintang emas ibu kota sudah
  dihapus — ketiganya bukan penanda kota lagi, tidak digambar
  di zoom mana pun. Penanda kota hanya pin bulat terkunci di
  bawah ini. Aturan lama ketiganya superseded, jangan
  dihidupkan dari changelog/katalog sejarah.
- Pin home is this folder: locked generative alpha in
  `result/` + these rules. `../shield/creator/scripts/shield_castle_banner.py`
  is a LEGACY base-render kit (region/tactical wash/palette per
  level, rescan P0-6) — not the pin home and not a production
  base; its `city_pin_icon`/`draw_city_pin` code serves the four
  legacy renderers (region_v17/tactical_v17/war_v18/build_war16)
  only. Old `castle_icon`/`draw_kastil_lingkaran_merah` names
  delegate to the pin and draw no castle.

- [LOCKED Skipper 2026-12-26] Round city pin: simple round pin,
  hierarchy besar (important city, gold ring) / sedang / kecil,
  generative alpha in `result/`; not a castle shape. Basis:
  Skipper ordered the round pin, locked the fire over it
  (pin-api, 15:32 WIB), then ordered cleanup + push of what had
  not entered the repo (17:18 WIB) and the folder rename
  castle -> city-pin (17:19 WIB). [SUPERSEDED Skipper
  2026-12-27] The pin-api fire over this pin is removed — api
  dihapus semua termasuk Baghdad (shot-plan shot-rules
  Prolog); no flame marker on any city pin. [DIHAPUS Skipper 2026-12-28 17:19 WIB persis: "Denah castle, jangkar dan bintang emas ini kan emang udah dihapus. City pin ini bukannta sudah dipakai ya?"; 17:20 WIB persis: "Oke hapus. Hapus juga raw asset fire pin ini"]
  Raw asset fire pin (6 frame pin-api) dan contact sheet
  berapi di result/ folder ini dihapus dari repo; folder
  pin-api tinggal tombstone superseded tanpa frame.

## Kapan dipakai (lane A + Opus review 2026-12-26)

- Pin bulat = satu-satunya penanda lokasi kota di semua
  pita zoom; tidak ada pergantian bentuk penanda.
- Pakai pin hanya untuk kota yang disebut VO atau
  dibutuhkan shot plan; jangan pasang pin tanpa fungsi
  memenuhi frame. Besar = kota penting/event kota, sedang =
  kota cerita, kecil = kota tambahan/jangkar; kriteria
  tingkat per beat [TEST pending Skipper].
- Satu titik per kota, pin di darat, nama di samping pin
  tidak menutup lokasi [LOCKED Skipper, date unknown —
  dipindah dari pin-api 2026-12-26, label utuh]. Shield
  faksi di label kota penting = shield CoA terkunci
  (typography T-09, ../shield/ shield-rules).
- PNG di `result/` acuan bentuk terkunci dan rumah pin;
  `city_pin_icon`/`draw_city_pin` gambar kode legacy untuk
  renderer lama saja (disetujui Skipper 2026-12-26 21:48 WIB),
  bukan rumah pin — base-render legacy di shield dipisah dari
  pin (rescan P0-6).

- [LOCKED Skipper 2026-12-27 19:58 vonis 14, canonical
  environment §1O] Marker kota = pin city-pin terkunci
  sejak level dunia, konsisten antar pita zoom; titik
  code dilarang, tidak ada handoff bentuk marker di span
  tertentu. Pin+labelnya satu alpha ramp §1O, label di
  layer atas pin (§1N). "Hanya kota disebut VO" di atas
  dibaca: pin yang tampil mengikuti daftar kota terkunci + fungsi
  beat, bentuknya selalu pin terkunci ini.


## Sonnet 1-9 (2026-12-28)

hierarki Sonnet 7 memakai tier terkunci; tier per peran dan tinggi satu rumah di environment-rules "Cacat visual prolog 2026-12-28" (`model_30s.peran_pin` / `SONNET_PIN_TINGGI` 58/30/28/22, subjek_world 14 — satu-satunya ukuran pin aktif; angka sheet 53/25/18 + 50/22/17 superseded, P1/E1 vonis Skipper 2026-12-28 18:42); target world merah-putih code tidak dikarang karena marker code dilarang.

## Highlighter nama kota besar (2026-12-28)

[Vonis Skipper 2026-12-28 13:27 WIB, persis: "Lalu aku merasa border kota besar lebih baik diberi highlighter seperti tahun itu. Lalu subtitle bagian bawah lebih besar sedikit"] — nama Baghdad dan kota regional penting diberi highlighter
gaya chip tahun; sekunder/lokal tidak. Canonical: environment
"Highlighter kota besar dan ukuran subtitle". Aset pin tidak
berubah.

Model prolog terkunci 2026-12-28 15:13 WIB ("Kunci ini. Perbaiki reponya juga jika ada", sha 18b48f32): highlighter kota besar di atas terkunci; Aleppo/Jerusalem sekunder tanpa highlighter menunggu vonis terpisah. Canonical: environment-rules.
