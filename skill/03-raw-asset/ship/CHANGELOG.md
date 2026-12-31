# Changelog — ship

## [2.2.1] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: F19 war [TEST], micro ditolak.
- Why: deep review.

## [2.2.0] - 2026-12-28

- Who: Claude Sonnet, vonis Skipper 2026-12-28 20:27 WIB persis: "Untuknsisa asset. Aku minta sonnet terapkan saja sesuai rekomendasinya. Pastikan ukuran dari asset yang berupa icon seperti ship itu proporsional terhadsp frame. Dan juga aturan rel timeleine sebagai pembuka block dengan model transisi sama dengan ketika prolog." Tanpa commit/push.
- What: ship_pakai.py + armada 1..7 [TEST] + tinggi_frac [TEST].
- Why: aset terkunci belum punya jalur pakai yang ditegakkan; mencegah tampil salah ukuran/zoom atau hilang diam-diam.
- Tests: skill/05-video-creator/motion/tests/test_sisa_aset.py (positif + negatif).

## [2.1.0] - 2026-12-26

- Who: Kowalski (lane F2) menerapkan review Opus sungguhan
  per kelompok + laporan lane A kapan-pakai, atas perintah
  Skipper 2026-12-26 23:05-23:06 WIB. Model terkunci tidak
  diubah; yang belum divonis tetap [TEST pending Skipper];
  tidak ada file dihapus.
- What: Kapan-pakai kapal/armada + trigger VO, penanda pihak dan zoom jauh [TEST], fixture manifest baru.
- Review perbaikan Opus: temuan lanjutan diterapkan di paket yang sama.
- Why: status LOCKED/TEST/UNSELECTED dan aturan kapan-pakai
  harus konsisten antar SKILL/README/rules/MANIFEST/checker
  supaya perencana shot-plan tidak menebak dan aset
  superseded/NOT verified tidak lolos diam-diam.

## [2.0.0] - 2026-12-26

- Who: Kowalski, on Skipper's orders 2026-12-26 16:51 WIB
  ("Oke kunci ship pakai yang ini"; "yang sebelumnya di
  repo dihapus").
- What: locked the single generative ship alpha PNG
  (1629x1344, plain sail no logo/CoA, cream fill behind
  the sail removed) as the only ship asset; deleted the
  old ship v4 result set (21 files) and its code
  `ship.py` / `ship_venesia.py` from the repo. Multiple-
  ship versions rejected by Skipper, not entered.
- Why: Skipper liked the Kowalski generative ship on the
  map and chose single ship only with clean alpha.
- Status: [LOCKED Skipper 2026-12-26 16:51 WIB]; ship v4
  [SUPERSEDED + DELETED], git history at a0ef399.

## [1.0.0] - 2026-12-26

- Who: Kowalski, on Skipper's final order 2026-12-26 10:56
  WIB ("atau malah dihapus aja icon token, langsung
  spesifik, flag, troop dll"), replacing the grouping under
  icons-tokens ordered 10:55 WIB.
- What: ship became its own specific folder directly in
  `03-raw-asset/` when the icons-tokens container was
  deleted; creator/result/review-qc/SKILL/README/VERSION/
  CHANGELOG completed, code in `creator/scripts/`, images
  in `result/`, MANIFEST per folder. Locked rules for this
  asset kind carried over unchanged into
  `creator/ship-rules.md` (see there for lock dates and
  Skipper's words); no asset content changed by the move.
- Why: specific asset folders, no container, per Skipper.
- Status: as recorded in the rules file; candidate assets
  stay [UNSELECTED] unless a lock there says otherwise.
