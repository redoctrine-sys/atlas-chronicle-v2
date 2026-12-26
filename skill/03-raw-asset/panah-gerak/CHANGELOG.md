# Changelog — panah-gerak

## [1.1.0] - 2026-12-26

- Who: Kowalski (lane F2) menerapkan review Opus sungguhan
  per kelompok + laporan lane A kapan-pakai, atas perintah
  Skipper 2026-12-26 23:05-23:06 WIB. Model terkunci tidak
  diubah; yang belum divonis tetap [TEST pending Skipper];
  tidak ada file dihapus.
- What: Kapan-pakai + trigger VO per tipe, tembakan bukan rute, maks 2 [TEST], mars netral belum ada, fixture manifest baru.
- Why: status LOCKED/TEST/UNSELECTED dan aturan kapan-pakai
  harus konsisten antar SKILL/README/rules/MANIFEST/checker
  supaya perencana shot-plan tidak menebak dan aset
  superseded/NOT verified tidak lolos diam-diam.

## [1.0.0] - 2026-12-26

- Who: Kowalski, on Skipper's final order 2026-12-26 10:56
  WIB ("atau malah dihapus aja icon token, langsung
  spesifik, flag, troop dll"), replacing the grouping under
  icons-tokens ordered 10:55 WIB.
- What: panah-gerak became its own specific folder directly in
  `03-raw-asset/` when the icons-tokens container was
  deleted; creator/result/review-qc/SKILL/README/VERSION/
  CHANGELOG completed, code in `creator/scripts/`, images
  in `result/`, MANIFEST per folder. Locked rules for this
  asset kind carried over unchanged into
  `creator/panah-gerak-rules.md` (see there for lock dates and
  Skipper's words); no asset content changed by the move.
- Why: specific asset folders, no container, per Skipper.
- Status: as recorded in the rules file; candidate assets
  stay [UNSELECTED] unless a lock there says otherwise.
