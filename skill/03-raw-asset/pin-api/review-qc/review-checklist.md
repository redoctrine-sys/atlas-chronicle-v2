# pin-api review checklist

> **[SUPERSEDED Skipper 2026-12-27] Api dihapus semua, termasuk
> Baghdad** (canonical home: shot-plan shot-rules Prolog section).
> Checklist ini MENOLAK api, bukan meloloskan api yang rapi.

Rules in `../creator/pin-api-rules.md` (sejarah kunci 2026-12-26).

- FAIL: api/fire marker apa pun di frame produksi — di atas pin
  kota, standalone, opacity berapa pun, Baghdad termasuk,
  prolog termasuk. Kota terbakar/dijarah diceritakan VO/still/
  keadaan peta, bukan api.
- FAIL: `inventaris_aset['pin-api']` dipakai, furniture
  `pin-api`, simbol `api`, efek `api-berdenyut` di shot plan
  (checker 04 menolak ketiganya tanpa syarat).
- Lolos hanya: pin-api tidak-dipakai dengan alasan api dihapus.
- FAIL: raw fire pin (frame api apa pun) ada lagi di
  `result/` — 6 frame dihapus Skipper 2026-12-28 17:20 WIB,
  MANIFEST.json ikut dihapus; jangan dipakai ulang tanpa vonis
  baru Skipper.
- Ownership checker PASS with `pin-api` registered; code only
  in `creator/scripts/`, images only in `result/`.
