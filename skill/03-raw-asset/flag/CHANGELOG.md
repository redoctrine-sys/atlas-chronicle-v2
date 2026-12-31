# Changelog — flag

## [2.4.5] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: F04 'How to refresh': hanya mengunduh yang belum ada, MANIFEST digabung.
- Why: deep review.

## [2.4.4] - 2026-12-31

- Who: Claude Opus 5.6; permintaan user 2026-12-31 (audit kode, kelompok A dan B).
- What: ambil_flag tidak membuang entri MANIFEST lama saat unduhan gagal; test_ambil_manifest.
- Why: audit kode 2026-12-31.

## [2.4.3] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31 ("Perbaiki semua"
  atas review penuh aturan).
- What: Checklist flag anakronistik berlaku semua episode.
- Why: aturan basi atau saling bertentangan.

## [2.4.2] - 2026-12-31

- Who: Claude Sonnet 5.6.
- What: gate flag anakronistik tidak menilai `wash_rencana`/`wash_dibuang` (catatan pihak yang tidak digambar).
- Why: B24-08 ditolak karena mencatat wash Yuan yang dibuang.

## [2.4.1] - 2026-12-29

- Who: Claude Sonnet, perintah Skipper 2026-12-29 03:31 WIB: "Terapkan perbaikan tanpa vonis, review Sonnet sekali, lalu push". Tanpa commit/push oleh lane ini.
- What: periode flag dibaca dari tahun_episode/data episode.
- Why: review Opus repo keseluruhan 2026-12-29 (`644a94a`).
- Tests: 04 test_review_opus_20261229; test_flag_izin.

## [2.4.0] - 2026-12-28

- Who: Sonnet, vonis Skipper 2026-12-28 20:23 WIB persis: "Oke minta sonnet terapkan. Lalu buat aturan ukuran troop di war and micro ukuran troop maksimal 2 kali ukuran kastil di war. Dan maksimal 0.8 ukuran kastil di micro map". Tanpa commit/push.
- What: daftar izin flag = PARTIES eu4 + larangan PNG mentah di slot tampil (flag_izin.py), test_flag_izin; daftar tolak jadi lapis kedua.
- Why: flag pihak tak terpetakan lolos dan flag mentah bisa jadi pin.

## [2.3.1] - 2026-12-28

- Who: Kowalski lane B, review Sonnet ulang R4 (+ fixture R3 lisensi GPL di fixture flag). Tanpa commit/push.
- What: gate flag anakronistik episode 2 semua tahun ≤1264 (kilas balik 1219/762 FAIL), slug party egypt/korea/mongolia/persia ditolak, ref `USA-united-states` tanpa `.png` ditolak, wash negara Syria/Iraq/Arabia/Rus lolos (hanya ref flag ditolak); flag-rules + checklist + fixture disamakan.
- Why: celah dan salah tolak R4 — flag USA kilas balik lolos, wash wilayah periode ditolak.

## [2.3.0] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 18:42 WIB persis: "Perbaiki" (lane C kategori 6 flag). Tanpa push.
- What: alpha sesuai ukur 964 RGB + 10 RGBA bernama (checklist/rules/ambil_flag docstring, fixture FAIL drift); gate flag anakronistik beat periode 1251-1264 daftar tolak eksplisit 49 tag modern/formable (USA/AUS/CAN/MEX dst) satu definisi creator/scripts/flag_periode.py dipakai gate 04+08.
- Why: checklist "no alpha" salah ukur dan flag negara modern bisa lolos beat Baghdad diam-diam.

## [2.2.0] - 2026-12-26

- Who: Kowalski (lane F2) menerapkan review Opus sungguhan
  per kelompok + laporan lane A kapan-pakai, atas perintah
  Skipper 2026-12-26 23:05-23:06 WIB. Model terkunci tidak
  diubah; yang belum divonis tetap [TEST pending Skipper];
  tidak ada file dihapus.
- What: Kapan-pakai perpustakaan sumber, template kredit tunggal EU4+CK3, docstring set terkunci, fixture manifest baru.
- Why: status LOCKED/TEST/UNSELECTED dan aturan kapan-pakai
  harus konsisten antar SKILL/README/rules/MANIFEST/checker
  supaya perencana shot-plan tidak menebak dan aset
  superseded/NOT verified tidak lolos diam-diam.

## [2.1.0] - 2026-12-26 (set locked)

- Who: Kowalski, on Skipper's verdict 2026-12-26 11:02 WIB
  ("kunci 1 dan 2" — 1 = flag EU4 974, 2 = coa CK3 1,807).
- What: the full EU4 flag set is [LOCKED Skipper
  2026-12-26]; all 974 MANIFEST entries changed from
  UNSELECTED candidate to locked status. Rules, checklist,
  README and SKILL updated; fetcher STATUS constant updated
  so a refresh keeps the locked status.
- Unchanged: locked credit rule — attach both the fan web
  source (eu4db.com) and a Paradox Interactive mention.
  A game flag is a game invention until checked and never
  proves a period charge.
## [2.0.0] - 2026-12-26 (specific-folder move)

- Who: Kowalski, on Skipper's final order 2026-12-26 10:56
  WIB ("atau malah dihapus aja icon token, langsung
  spesifik, flag, troop dll").
- What: flag sits directly in `03-raw-asset/` as a specific
  folder (no icons-tokens container); code in
  `creator/scripts/ambil_flag.py`, images flat in `result/`,
  MANIFEST names flattened. Locked credit rule unchanged:
  attach fan source + Paradox mention.
- Status: set candidate [UNSELECTED]; credit rule [LOCKED
  Skipper 2026-12-26].

## [2.0.0+2] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 10:53 WIB
  ("oke, flag, coa dll ini difolder sendiri sendiri, shield
  kita ganti pakai yang ini").
- What: split into own folders — this folder now owns EU4
  country flags only (`result/eu4/`, 974 files, MANIFEST
  split per game); CK3 coats of arms moved to the new
  `../coa/` folder (`result/ck3/`, 1,807 files). Fetcher
  split with it: `ambil_flag.py` fetches EU4 only,
  `../coa/creator/scripts/ambil_coa.py` fetches CK3 only.
  Rules, checklist, SKILL and README rewritten for the EU4
  lane; the locked credit rule (attach fan source +
  Paradox mention) applies here for eu4db.com and in coa
  for ck3db.com. Shield tokens in icons-tokens now render
  from these flag/coa assets (icons-tokens changelog).
- Why: flag and coa are different asset kinds and get
  their own homes, per Skipper.
- Status: set remains candidate [UNSELECTED] awaiting
  Skipper's lock verdict; credit rule stays [LOCKED
  Skipper 2026-12-26]. Major bump: folder scope and paths
  changed.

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
