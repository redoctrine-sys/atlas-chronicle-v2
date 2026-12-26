# Flag rules (EU4)

One rule, one home: neighbouring materials are pointed at,
not copied. CK3 coats of arms live in `../coa/`; shield
tokens that display these flags live in
`../shield/`; this folder owns only the copied
EU4 country flag images.

## Set and status

- [LOCKED Skipper 2026-12-26 11:02 WIB, "kunci 1 dan 2"]
  The full copied EU4 set — all 974 flags, one per country
  tag — is locked. Ordered by Skipper 2026-12-26 10:10 WIB
  ("Disalin gapapa. Ambil semua aset benderanya"), expanded
  10:14 WIB ("Kok cuma 18 flag. Semua flag aja"), split
  into its own folder 10:53 WIB ("flag, coa dll ini
  difolder sendiri sendiri").
- A game flag is a game invention until checked: it never
  proves a period charge, and the shield
  verified-charge note still records which charges are
  historically verified for 1251–1264.

## Source and licence, as found

- EU4 flags copied from eu4db.com `country-tags/` page
  (game version 1.37.5), `/img/flags/<TAG>.webp`, 64x64 as
  served with no alpha in the source, converted WebP to
  PNG. EU4DB creators page allows reuse in a guide, video,
  wiki or blog with the page named as source; the
  underlying game art belongs to Paradox Interactive.
- No licence beyond that statement is claimed anywhere in
  this folder. Per-file source URL and licence note are
  recorded in `result/MANIFEST.json` (`external-name:
  true`, specific name per tag). A party with no EU4 flag
  is reported as missing, never invented or substituted
  silently.

## Credit rule [LOCKED Skipper 2026-12-26]

Skipper's decision 2026-12-26 10:52 WIB on the CK3/EU4
flag licence: "gapapa lampirkan keduanya, web source fan
itu lalu juga mentioning" — attach both. Every use of an
EU4 flag from this folder must carry both credits, in the
video description and in the channel About:

1. eu4db.com, the fan web source it was copied from.
2. A mention of Paradox Interactive as the owner of the
   game art, and of Europa Universalis IV as inspiration.

Ready-to-paste description template (the only template,
for EU4 and CK3; drop the CK3 line when no coat is used
and the EU4 line when no flag is used):

```
Flag and coat-of-arms artwork: Paradox Interactive
(Crusader Kings III / Europa Universalis IV), which also
inspired this series' map presentation.
CK3 coats sourced via ck3db.com (unofficial fan reference):
https://ck3db.com/coat-of-arms
EU4 flags sourced via eu4db.com (unofficial fan reference):
https://eu4db.com/country-tags/
```

The About page carries the same two mentions in short
form: Paradox Interactive (CK3/EU4 art and inspiration)
plus ck3db.com and eu4db.com as the fan sources. A video
that uses a flag from this folder without both credits in
its description fails review; the per-file source URL and
licence note in `result/MANIFEST.json` are the record
behind the credit, not a substitute for it.

## How to refresh

Run `python3 creator/scripts/ambil_flag.py` from this
folder. It re-fetches eu4db.com, rewrites `result/` and
`result/MANIFEST.json`, and prints the total plus every
failure by tag. A failed fetch is reported, never filled
from another party.

## Kapan dipakai

Folder ini perpustakaan sumber, bukan simbol siap tayang.
Flag EU4 dipakai hanya bila CK3 tidak punya CoA pihak itu
(kini Mamluk dan Teutonic), dan di peta tampil lewat
`../shield/` atau `../banner-label/`; jangan tempel PNG
64x64 mentah ke frame atau menyebutnya bendera asli periode
itu. Template kredit di atas satu-satunya untuk EU4 dan CK3:
hapus baris CK3 bila tidak ada CoA, baris EU4 bila tidak ada
flag. Verified-charge record:
`../shield/creator/scripts/shield.py`. Refresh script hanya
mengunduh gambar yang belum ada; tarik objek LFS dulu.
