# kepung rules

One rule, one home: neighbouring asset folders are pointed at, not
copied. This folder owns siege symbols only; troop blocks live in
`../troop/`, contact mark in `../panah-contact/`, bases and map
furniture (kompas) in `../environment/`, labels in
`../typography/`.

- [LOCKED Skipper 2026-12-26 19:56 WIB] Ponton (boat bridge),
  tanggul (earth ramp/dike) and mesin kepung (trebuchet) are the
  generative alpha symbols in `result/`
  (`20261226-umum-kepung-*-alpha.png`), locked from the generative
  symbol sheet shown that evening. They are general symbols, not
  story-specific: the same three serve any siege, and they claim
  no exact historical form for a named siege. Alpha is separate
  per symbol (corner alpha 0, verified by
  `creator/scripts/kepung_check.py`).
- [LOCKED Skipper 2026-12-26 19:56 WIB] Scope of that verdict:
  panah-contact, kompas and scale-bar from the same sheet were
  explicitly excluded ("selain contact panah, kompas dan scale
  itu kunci") and are not locked by it.
- A shot using one names the action in the shot plan
  (acting-troops law home: motion constraint rules, pointed to
  from `../troop/`); an idle siege symbol with no narrated action
  is not drawn. Production scale/placement stay shot data; the
  locked PNGs are not redrawn per story.
- Superseded: the code-painterly tokens and
  `creator/scripts/kepung.py` (v1.0.0, [TEST]) are replaced by
  the locked generative symbols and deleted, recoverable from git
  history before this lock. Do not regenerate code tokens over
  the locked files.

## Kapan dipakai (lane A + Opus review 2026-12-26)

- War/micro, hanya bila aksinya dinarasikan: ponton hanya
  bila jembatan perahu disebut ("bridge of boats")
  [TEST pending Skipper], bukan
  untuk VO "crossed" saja (ford belum ada asetnya); tanggul
  hanya bila pekerjaan tanah kepung disebut; mesin kepung
  hanya bila mesin pelontar disebut. Kata "dikepung" saja
  tidak cukup untuk ketiganya.
- Simbol kepung tidak menggantikan ring pengepung; shot
  pengepungan tetap wajib tertutup (acting-troops law,
  home di motion constraint-rules).
- [Vonis Skipper 2026-12-28 19:26 WIB persis: "Aturan
  pakainya terapkan ke renderer"] Aturan kapan-pakai di
  atas kini ditegakkan mesin satu definisi
  `creator/scripts/kepung_pakai.py` di tiga pintu: gate
  04 `shotplan_check.py` (simbol ponton/tanggul/mesin-
  kepung wajib zoom war/micro, kata_pemicu semantik
  aksinya di VO — "dikepung"/"besieged"/"crossed" saja
  FAIL — lonlat sah, tinggi>0, aset_ref file terkunci
  persis jenisnya; ford hanya skematik tercatat belum
  ada, klaim aset terkunci FAIL), adapter
  `plan_ke_beat.py` (simbol kepung -> beat still
  kepung[] xy dari lonlat panel + asal_aset; beat
  kontinu ber-kepung ditolak jelas, tidak hilang
  diam-diam), dan renderer sah `render_frame_peta.py`
  (kepung[] digambar layer troop-banner §1N gabung
  kanvas banner, di atas pin di bawah label; validasi
  penuh fail-closed sebelum gambar termasuk alpha sudut
  bersih; deklarasi memuat kepung[] apa adanya).
  Ponton [TEST pending Skipper] di atas tetap statusnya:
  yang diterapkan vonis ini adalah aturan pakainya ke
  renderer, bukan penguncian baru.
- Vonis 19:56 hanya mengunci tiga simbol ini. Status
  terkini tetangga: contact terkunci di `../panah-contact/`,
  kompas terkunci di `../environment/` §1A; scale bar
  tidak dipakai [LOCKED Skipper 2026-12-26 19:57 WIB].
