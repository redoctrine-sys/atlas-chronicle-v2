# Changelog — flag

## [1.1.0] - 2026-12-26

- Who: Kowalski, on Skipper's decision 2026-12-26 10:52 WIB
  on the CK3/EU4 flag licence ("gapapa lampirkan keduanya,
  web source fan itu lalu juga mentioning").
- What: locked credit rule recorded in
  `creator/flag-rules.md`, `review-qc/review-checklist.md`
  and `README.md`: every use of a flag/coat from this
  folder attaches both credits in the video description
  and the channel About — (a) the fan web source
  (ck3db.com for CK3, eu4db.com for EU4) and (b) a mention
  of Paradox Interactive as owner of the game art plus
  Crusader Kings III / Europa Universalis IV as
  inspiration. Ready-to-paste description template added
  to the rules. Per-file source URL and licence note
  already recorded in `result/MANIFEST.json` stay the
  record behind the credit.
- Why: the art is Paradox Interactive's and the copies came
  via unofficial fan references; Skipper decided both are
  credited wherever the flags are used.
- Status: credit rule [LOCKED Skipper 2026-12-26]; the flag
  set itself remains candidate [UNSELECTED] awaiting
  Skipper's lock verdict.

## [1.0.0] - 2026-12-26

- Who: Kowalski, on Skipper's orders 2026-12-26 10:10 WIB
  ("Disalin gapapa. Ambil semua aset benderanya") and 10:14
  WIB ("Kok cuma 18 flag. Semua flag aja"; "Nanti buat
  folder sendiri namanya flag").
- What: new skill folder `03-raw-asset/flag/` with creator/,
  result/, review-qc/, beside icons-tokens (not inside it),
  registered in the ownership checker and ownership maps.
  All flag assets copied: 1,807 CK3 coats of arms (every
  title with a written coat, ck3db.com patch 1.21.0,
  128x128 RGBA) in `result/ck3/` and 974 EU4 flags (every
  country tag, eu4db.com game version 1.37.5, 64x64) in
  `result/eu4/`; total 2,781, failures 0. Fetcher/converter
  `creator/scripts/ambil_flag.py`; per-file source URL and
  licence note as found in `result/MANIFEST.json`
  (external-name, specific name per title/tag). Summary
  sheet with count and examples shown to Skipper.
- Why: Skipper wants the complete CK3/EU4 flag set in its
  own folder, not only the 18 shield parties.
- Status: candidate [UNSELECTED], awaiting Skipper's lock
  verdict. Game art (c) Paradox Interactive; no licence
  beyond the source pages' statements is claimed. A copied
  game coat/flag does not prove a period charge;
  icons-tokens verified-charge rule still decides shield
  tokens.
