# Changelog — coa


## [1.2.4] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: F04 'How to refresh': hanya mengunduh yang belum ada, MANIFEST digabung.
- Why: deep review.

## [1.2.3] - 2026-12-31

- Who: Claude Opus 5.6; permintaan user 2026-12-31 (audit kode, kelompok A dan B).
- What: ambil_coa tidak membuang entri MANIFEST lama saat unduhan gagal.
- Why: audit kode 2026-12-31.

## [1.2.2] - 2026-12-28

- Who: Kowalski lane A, review Sonnet raw asset 1-5 (main 2f541d0), vonis Skipper 2026-12-28 18:42 WIB "Perbaiki". Tanpa push.
- What: C1 coa-rules: sumber_coa+coa_id dicocokkan PARTIES shield_flag_coa (validasi_coa_party), Mamluk/Teutonic wajib flag.
- Why: inventaris sumber jujur hanya memeriksa kategori, bukan file sumber sebenarnya.
## [1.2.1] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 17:26 WIB persis: "Betulkan". Tanpa push.
- What: aturan inventaris bahan sumber jujur di coa-rules (sumber_coa=coa wajib kategori coa dipakai+ref).
- Why: CoA tampil lewat token shield banner-nama tapi inventaris prolog menyatakan tidak-dipakai.

## [1.2.0] - 2026-12-26

- Who: Kowalski (lane F2) menerapkan review Opus sungguhan
  per kelompok + laporan lane A kapan-pakai, atas perintah
  Skipper 2026-12-26 23:05-23:06 WIB. Model terkunci tidak
  diubah; yang belum divonis tetap [TEST pending Skipper];
  tidak ada file dihapus.
- What: Kapan-pakai perpustakaan sumber (tampil lewat shield/banner), pointer template kredit ke flag, docstring set terkunci, fixture manifest baru.
- Why: status LOCKED/TEST/UNSELECTED dan aturan kapan-pakai
  harus konsisten antar SKILL/README/rules/MANIFEST/checker
  supaya perencana shot-plan tidak menebak dan aset
  superseded/NOT verified tidak lolos diam-diam.

## [1.1.0] - 2026-12-26 (set locked)

- Who: Kowalski, on Skipper's verdict 2026-12-26 11:02 WIB
  ("kunci 1 dan 2" — 1 = flag EU4 974, 2 = coa CK3 1,807).
- What: the full CK3 coat-of-arms set is [LOCKED Skipper
  2026-12-26]; all 1,807 MANIFEST entries changed from
  UNSELECTED candidate to locked status. Rules, checklist,
  README and SKILL updated; fetcher STATUS constant updated
  so a refresh keeps the locked status.
- Unchanged: locked credit rule — attach both the fan web
  source (ck3db.com) and a Paradox Interactive mention.
  A game coat is a game invention until checked and never
  proves a period charge.
## [1.0.0] - 2026-12-26 (specific-folder move)

- Who: Kowalski, on Skipper's final order 2026-12-26 10:56
  WIB ("atau malah dihapus aja icon token, langsung
  spesifik, flag, troop dll").
- What: coa sits directly in `03-raw-asset/` as a specific
  folder (no icons-tokens container); code in
  `creator/scripts/ambil_coa.py`, images flat in `result/`,
  MANIFEST names flattened. Locked credit rule unchanged:
  attach fan source + Paradox mention.
- Status: set candidate [UNSELECTED]; credit rule [LOCKED
  Skipper 2026-12-26].

## [1.0.0+2] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 10:53 WIB
  ("oke, flag, coa dll ini difolder sendiri sendiri, shield
  kita ganti pakai yang ini").
- What: new skill folder `03-raw-asset/coa/` split out of
  `../flag/` (which keeps EU4 flags only): creator/,
  result/, review-qc/, beside flag and icons-tokens,
  registered in the ownership checker and ownership maps.
  All 1,807 CK3 coats of arms moved `flag/result/ck3/` →
  `coa/result/ck3/` unchanged (git rename, LFS pointers
  identical); MANIFEST split per game with per-file source
  URL and licence note as found (ck3db.com patch 1.21.0).
  Fetcher split: `creator/scripts/ambil_coa.py` fetches
  CK3 only, `../flag/creator/scripts/ambil_flag.py` EU4
  only. Locked credit rule (attach fan source + Paradox
  mention, Skipper 2026-12-26 10:52 WIB) recorded here for
  ck3db.com, in flag for eu4db.com. Shield tokens in
  icons-tokens now render from these coa/flag assets
  (icons-tokens changelog).
- Why: flag and coa are different asset kinds and get
  their own homes, per Skipper.
- Status: candidate [UNSELECTED], awaiting Skipper's lock
  verdict; credit rule [LOCKED Skipper 2026-12-26]. Game
  art (c) Paradox Interactive; no licence beyond the
  source page's statement is claimed.
