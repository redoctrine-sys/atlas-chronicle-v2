# Flag rules

One rule, one home: neighbouring materials are pointed at,
not copied. Shield tokens and the verified-charge rule live
in `../../icons-tokens/`; this folder owns only the copied
CK3/EU4 flag and coat images.

## Set and status

- [UNSELECTED 2026-12-26] The full copied set — every CK3
  title with a written coat of arms and every EU4 country
  tag flag — is a candidate awaiting Skipper's lock verdict.
  Ordered by Skipper 2026-12-26 10:10 WIB ("Disalin gapapa.
  Ambil semua aset benderanya"), expanded 10:14 WIB ("Kok
  cuma 18 flag. Semua flag aja"), own folder ordered the
  same minute ("Nanti buat folder sendiri namanya flag").
  Nothing in this folder is locked until Skipper verdicts
  it; production use before that verdict is not authorised
  by this file.
- A game coat/flag is a game invention until checked: it
  never proves a period charge. The verified-charge rule in
  icons-tokens still decides what may appear on a shield
  token; a copied flag does not override it.

## Sources and licence, as found

- CK3 coats copied from ck3db.com dataset
  `raw/coats-of-arms.json` (patch 1.21.0, titles from
  `game/common/coat_of_arms/coat_of_arms`), one image per
  record, 128x128 RGBA as served, converted WebP to PNG
  with alpha preserved. Site terms in the dataset:
  unofficial fan reference, not affiliated with Paradox
  Interactive, game data and art belong to Paradox
  Interactive, free to read and quote with a link to the
  page.
- EU4 flags copied from eu4db.com `country-tags/` page
  (game version 1.37.5), `/img/flags/<TAG>.webp`, 64x64 as
  served with no alpha in the source, converted WebP to
  PNG. EU4DB creators page allows reuse in a guide, video,
  wiki or blog with the page named as source; the
  underlying game art belongs to Paradox Interactive.
- No licence beyond those statements is claimed anywhere
  in this folder. Per-file source URL and licence note are
  recorded in `result/MANIFEST.json` (`external-name:
  true`, specific name per title/tag). A party with no
  asset in a game is reported as missing, never invented
  or substituted silently.

## How to refresh

Run `python3 creator/scripts/ambil_flag.py --sheet <path>`
from this folder. It re-fetches both sources, rewrites
`result/ck3/`, `result/eu4/` and `result/MANIFEST.json`,
prints totals per game and every failure by key, and
renders the summary sheet (count plus examples). A failed
fetch is reported, never filled from another party.
