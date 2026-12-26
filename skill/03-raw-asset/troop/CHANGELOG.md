# Changelog — troop

## [1.3.0] - 2026-12-26

- Who: Kowalski (lane F2) menerapkan review Opus sungguhan
  per kelompok + laporan lane A kapan-pakai, atas perintah
  Skipper 2026-12-26 23:05-23:06 WIB. Model terkunci tidak
  diubah; yang belum divonis tetap [TEST pending Skipper];
  tidak ada file dihapus.
- What: Kapan-pakai varian ikut VO, lambang leader dari shield + kredit ganda, vassal zoom jauh [TEST], fixture manifest baru.
- Review perbaikan Opus: temuan lanjutan diterapkan di paket yang sama.
- Why: status LOCKED/TEST/UNSELECTED dan aturan kapan-pakai
  harus konsisten antar SKILL/README/rules/MANIFEST/checker
  supaya perencana shot-plan tidak menebak dan aset
  superseded/NOT verified tidak lolos diam-diam.

## [1.2.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 17:18 WIB
  ("Oke bersihkan. Yang belum masuk repo di push").
- What: deleted 4 [UNSELECTED] files from result/ + MANIFEST: schematic maju/mundur/rout candidates and the old pasukan contact sheet. Kept: the 5 locked alpha troop tokens only. Deleted files remain in git history (49aa713).
- Why: folder cleaned to locked material only.

## [1.1.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 13:46 WIB
  ("Oke. Kunci deh untuk furniture").
- What: Troop war/micro-only, never with banner/no morph, pointed to environment §1A [LOCKED Skipper 2026-12-26].
- Why: one rule, one home — environment §1A is canonical,
  neighbouring folders point there instead of restating.

## [1.0.0] - 2026-12-26

- Who: Kowalski, on Skipper's final order 2026-12-26 10:56
  WIB ("atau malah dihapus aja icon token, langsung
  spesifik, flag, troop dll"), replacing the grouping under
  icons-tokens ordered 10:55 WIB.
- What: troop became its own specific folder directly in
  `03-raw-asset/` when the icons-tokens container was
  deleted; creator/result/review-qc/SKILL/README/VERSION/
  CHANGELOG completed, code in `creator/scripts/`, images
  in `result/`, MANIFEST per folder. Locked rules for this
  asset kind carried over unchanged into
  `creator/troop-rules.md` (see there for lock dates and
  Skipper's words); no asset content changed by the move.
- Why: specific asset folders, no container, per Skipper.
- Status: as recorded in the rules file; candidate assets
  stay [UNSELECTED] unless a lock there says otherwise.
