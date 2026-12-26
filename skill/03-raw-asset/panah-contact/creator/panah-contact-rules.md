# panah-contact rules

One rule, one home: neighbouring asset folders are pointed
at, not copied. This folder owns panah-contact only; flag/coa assets
live in `../flag/` and `../coa/`, shield tokens in
`../shield/`, bases in `../environment/`, labels in
`../typography/`.

- [LOCKED Skipper 2026-12-26 20:00 WIB "Contact pakai yang A",
  20:08 WIB "Oke. Simpan dan kunci", push approved 20:12 WIB]
  Contact mark form: option A, two crossed vermilion swords
  inside a sepia ring — generative alpha symbol, general (not
  by-story), `result/20261226-umum-panah-contact-pedang-silang-alpha.png`
  (543x543 RGBA, corner alpha 0). It marks the contact point
  where two armies meet, not covering the place name; a battle
  shot without the contact mark fails. Contact must be visible
  in contact shots (acting-troops law, home in motion
  constraint-rules, pointed to from `../troop/`).
- The earlier red circled-X form (locked rule, date unknown;
  code-painterly alpha proof [TEST] 2026-12-26) is superseded
  by the crossed-swords lock above: its two [TEST] PNGs and
  renderer `panah_contact.py` were deleted in the same package
  (recoverable from git history before this lock) so the old
  form cannot return. `creator/scripts/panah_contact_check.py`
  fails if the locked file/manifest diverge or a superseded
  form reappears.
- Licence: generative artwork made for this project from the
  option sheet Skipper verdicted; prompt/model not recorded in
  generation metadata, recorded as-is in `result/MANIFEST.json`.

## Kapan dipakai (lane A + Opus review 2026-12-26)

- Meski bernama panah, aset ini bukan panah arah; panah
  arah ada di `../panah-gerak/`.
- Contact shot (dua pasukan bertemu/kontak terlihat,
  "clashed / met / fought / stormed") tanpa tanda contact
  gagal review. Shot sebelum kontak, pasukan yang hanya
  bergerak, atau pengepungan tanpa bentrokan tidak memakai
  tanda ini. Tidak menutup nama tempat.
- Kontak yang dinarasikan di zoom kontinu: cut/zoom ke war
  atau tanpa mark [TEST pending Skipper].
- Status integrasi (Opus review 2026-12-26): engine di
  05-video-creator masih menggambar X merah lama di
  beberapa renderer; frame dengan X merah gagal review
  sampai memakai PNG pedang silang terkunci ini. Checker
  folder ini hanya menjaga file di `result/`; X merah di
  kode renderer dicek terpisah.
