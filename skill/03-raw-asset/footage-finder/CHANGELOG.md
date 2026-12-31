# Changelog — footage-finder

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## [4.4.1] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: F12 side profile pada baris generative; F13 README menunjuk rumah aturan.
- Why: deep review.

## [4.4.0] - 2026-12-30

- Who: Claude Sonnet 5.6, Skipper 2026-12-30 "B".
- What: tokoh bernama boleh terlihat menyamping (frontal/tiga perempat tetap dilarang). Berkas: footage-rules (orang nyata sebagai subjek).
- Why: still B6-04 gagal: raja membelakangi, tidak berhadapan dengan pemberi mahkota.

## [4.3.0] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 19:09 WIB persis: "Perbaiki yang basi. Sebenarnta footage ini sebagai data aja ga sih? Jadi tidak diterapkan secara langsung ke video?". Tanpa push.
- What: footage-finder data saja di footage-rules Position + README + SKILL; README stage 03 basi panel T3/P3/A3 dan legend typography dibetulkan.
- Why: daftar calon + bukti lisensi bukan aset tayang; still terpilih masuk video lewat kategori still.

## [4.2.0] - 2026-12-26

- Who: Kowalski (lane F2) menerapkan review Opus sungguhan
  per kelompok + laporan lane A kapan-pakai, atas perintah
  Skipper 2026-12-26 23:05-23:06 WIB. Model terkunci tidak
  diubah; yang belum divonis tetap [TEST pending Skipper];
  tidak ada file dihapus.
- What: Kapan-pakai artefak/bukti, keterangan panel-route basi diperbaiki, status footage-list bukan pustaka terkunci, rumah aturan README.
- Review perbaikan Opus: temuan lanjutan diterapkan di paket yang sama.
- Why: status LOCKED/TEST/UNSELECTED dan aturan kapan-pakai
  harus konsisten antar SKILL/README/rules/MANIFEST/checker
  supaya perencana shot-plan tidak menebak dan aset
  superseded/NOT verified tidak lolos diam-diam.

## [4.1.0] - 2026-12-26

- Who: Kowalski, on Skipper's decision 2026-12-26 13:03 WIB
  ("Footage finder juga gausah. Yang penting udah ada skill
  pencariannya kan?").
- What: recorded that footage assets are not locked as a set;
  what carries over is the search skill (source map, licence
  verification, quality floor, gap ladder, G-FOOTAGE gate).
  The stored Baghdad candidate list stays unselected. No asset
  locked, moved, or deleted by this entry; [TEST] items
  (CC BY-SA, frontal named-figure photo, reuse budget, legacy
  manifest, beegnyc trials) stay [TEST] pending Skipper.
- Why: each episode searches its own assets; the durable part
  is the finding-and-proving skill, not a locked asset library.

## [4.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:38 WIB ("Lakukan kanonikal ini di semua folder raw asset" —
  folder named for the asset type, no `calon xxx` folder).
- What: 2 file(s) regrouped by type: `creator/assets/` (source-route catalog) moved into `creator/support/`; no `assets/` folder anywhere in raw-asset.
  Status/episode stay in file names and `MANIFEST.json`
  (`old_name` records each previous path); file names unchanged.
- Why: one canonical folder grammar across all raw-asset
  skills — folder = type, never status, episode or candidacy.
  Ownership checker now FAILs `calon*`/`locked`/`test`/
  `*-terkunci`/`episode-*` folders and loose `result/` root files.

## [3.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:35 WIB ("rename menjadi jenisnya. Ga ada folder calon xxx").
- What: 1 file renamed into type folder `result/footage-list/`;
  `calon` also removed from file names (status stays in
  MANIFEST.json, `old_name` keeps the previous path).
- Why: folders are named by asset type, never `calon-xxx`.
  Major bump: asset paths changed (incompatible).

## [2.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:32 WIB ("Tata ulang isi folder bekas migrasi ... harusnya
  masuk ke result nih yang bekas migrasi").
- What: `support/` -> `creator/support/`, `tests/` -> `review-qc/tests/` (no `assets/` folder existed here). This skill's folders are now only `creator/`, `result/`, `review-qc/`.
- Why: migrated material belongs in `result/`, not in a separate
  `assets/` folder; skill structure is creator/result/review-qc
  only. Major bump: asset paths changed (incompatible).

## [1.3.0] - 2026-12-25

- Who: Kowalski, on Skipper's order 2026-12-25 21:41 WIB.
- What: 0 generated candidate asset(s) [UNSELECTED calon] in
  `assets/calon-20261225/` (footage-finder: candidate list only, no
  external file) from Baghdad script v2.9 + map-classic style,
  manifest sha256/licence entries, contact sheet in `result/`.
- Why: Skipper asked for all raw-asset candidates generated before
  locking; schematic candidates only, nothing locked before his
  per-folder verdict. Minor bump: new candidate material.

## [1.2.3] - 2026-12-25

- Who: Kowalski (lane C), Opus full-repo review fix steps 6+7, on Skipper's order.
- What: Stale 'not migrated' text removed; panel/still homes pointed to (03 still + 04 shot-plan).
- Why: close false-green gates, one rule one home, stale text/pointers; taste decisions stay pending Skipper. Patch bump: gate honesty/pointers, no rule meaning changed.

## [1.2.2] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's order 2026-12-25 18:05 WIB.
- What: Renamed 2 migrated asset file(s) under `assets/` to
  `YYYYMMDD-<episode>-<skill>-<type>-<short-name>`; manifest entries
  record `old_name`, sha256 unchanged, LFS objects not re-uploaded.
  Python module files, `LICENSE-*` and `MANIFEST.json` keep their
  standard names (renaming them would break imports/licence/index).
- Why: Migrated v1 assets still carried v1 names; Skipper ordered
  all assets renamed to the naming rule.

## [1.2.1] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's approval 2026-12-25.
- What: Added `README.md`, `result/` (with `result/README.md`) and
  this `CHANGELOG.md`; bumped `VERSION` 1.2.0 -> 1.2.1
  (patch). No skill rule changed.
- Why: Repository-wide result/README/changelog structure approved
  by Skipper 2026-12-25, so every skill documents itself, stores its
  results under one naming rule, and records its own history.

## [1.2.0] - before 2026-12-25 (baseline)

- Who: not recorded here; this changelog starts 2026-12-25. See git
  history for earlier authorship.
- What: Version current when this changelog was introduced.
- Why: Baseline entry, so `VERSION` can be checked against this
  file from the start.
