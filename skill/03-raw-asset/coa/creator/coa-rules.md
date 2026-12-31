# Coa rules (CK3)

One rule, one home: neighbouring materials are pointed at,
not copied. EU4 flags live in `../flag/`; shield tokens
that display these coats live in `../shield/`;
this folder owns only the copied CK3 coat-of-arms images.

## Set and status

- [LOCKED Skipper 2026-12-26 11:02 WIB, "kunci 1 dan 2"]
  The full copied CK3 set — all 1,807 coats, one per title
  with a written coat of arms — is locked. Copied on
  Skipper's order 2026-12-26 10:10 WIB ("Disalin gapapa.
  Ambil semua aset benderanya"), expanded 10:14 WIB ("Kok
  cuma 18 flag. Semua flag aja"), given its own folder
  10:53 WIB ("flag, coa dll ini difolder sendiri
  sendiri").
- A CK3 coat is a game invention until checked against
  history: it never proves a period charge, and the
  shield verified-charge note still records which
  charges are historically verified for 1251–1264.

## Source and licence, as found

- CK3 coats copied from ck3db.com dataset
  `raw/coats-of-arms.json` (patch 1.21.0, titles from
  `game/common/coat_of_arms/coat_of_arms`), one image per
  record, 128x128 RGBA as served, converted WebP to PNG
  with alpha preserved. Site terms in the dataset:
  unofficial fan reference, not affiliated with Paradox
  Interactive, game data and art belong to Paradox
  Interactive, free to read and quote with a link to the
  page.
- No licence beyond that statement is claimed anywhere in
  this folder. Per-file source URL and licence note are
  recorded in `result/MANIFEST.json` (`external-name:
  true`, specific name per title). A party with no CK3
  coat is reported as missing, never invented or
  substituted silently.

## Credit rule [LOCKED Skipper 2026-12-26]

The locked credit rule's canonical home is
`../flag/creator/flag-rules.md` (Skipper 2026-12-26
10:52 WIB, "gapapa lampirkan keduanya, web source fan itu
lalu juga mentioning"); it applies to coats from this
folder exactly as written there, with ck3db.com as the fan
source to attach and Crusader Kings III as the game to
mention beside Paradox Interactive. Template lives there;
missing either credit fails review here too.

## How to refresh

Run `python3 creator/scripts/ambil_coa.py` from this
folder. It re-fetches ck3db.com, downloads only missing images into
`result/` and merges `result/MANIFEST.json` (a re-fetched
entry is replaced; only its old `status` is kept), and prints the total plus every
failure by title key. A failed fetch is reported, never
filled from another party.

## Kapan dipakai

Inventaris shot-plan jujur soal bahan sumber (vonis Skipper 2026-12-28 17:26 WIB persis: "Betulkan"):
beat yang menampilkan token shield turunan CoA ini
(banner-nama `sumber_coa: "coa"`, banner kain
`sumber_coa: "coa"`, shield) wajib mencatat kategori
`coa` dipakai+ref file sumbernya, bukan tidak-dipakai;
turunan flag EU4 (`sumber_coa: "flag"`) mencatat
kategori `flag`. Gate 04 FAIL bila turunan tampil tapi
kategori sumbernya dinyatakan tidak-dipakai, dan FAIL
bila `sumber_coa` tidak dinyatakan. Kategori itu juga
dicocokkan dengan `PARTIES` di
`../shield/creator/scripts/shield_flag_coa.py`
(`validasi_coa_party`), bukan hanya dinyatakan: turunan
flag EU4 (Mamluk/Teutonic) berlabel `sumber_coa: "coa"`
FAIL, dan `coa_id` banner-nama wajib file sumber/token
shield party itu (B4/C1 review Sonnet raw1-5, vonis
Skipper 2026-12-28 18:42 "Perbaiki").

Folder ini perpustakaan sumber, bukan simbol siap tayang.
Di peta CoA tampil lewat `../shield/` (token leader/layer
banner-nama) atau `../banner-label/` (kain/banner-nama);
jangan tempel PNG 128x128 mentah ke frame. Trigger dan zoom
ikut folder pemakai. Verified-charge record:
`../shield/creator/scripts/shield.py`. Refresh script hanya
mengunduh gambar yang belum ada; tarik objek LFS dulu,
pointer LFS akan dilaporkan GAGAL dan hilang dari MANIFEST.
