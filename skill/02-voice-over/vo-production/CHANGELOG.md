# Changelog — vo-production

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).


## [0.8.0] - 2026-12-25

- Who: Kowalski (subagent lane B), on Skipper's order 2026-12-25
  (repair steps 2+5 from the Opus whole-repo review).
- What: Sequential gap markers (01 template act boundary:
  `[NAPAS — hening 3 s]` then `[QUOTE 7 s — ...]`) now record each
  marker in the additive `penanda_jeda_rinci[]` field
  (`{jenis, durasi_dtk, label}`, script order); the designed gap
  still totals 10 s, but `jeda_jenis` stays `null` for a mixed-kind
  sequence instead of labelling the whole gap `silence`. Contract
  and vo-rules documented; fixture added.
- Why: P0-3 — parser summed hening+quote into a 10 s silence, so
  the locked template pattern could never PASS assembly.
## [0.7.2] - 2026-12-25

- Who: Kowalski (lane C), Opus full-repo review fix steps 6+7, on Skipper's order.
- What: Loudness numbers removed; pointer to 07-assembly home only.
- Why: close false-green gates, one rule one home, stale text/pointers; taste decisions stay pending Skipper. Patch bump: gate honesty/pointers, no rule meaning changed.

## [0.7.1] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's approval 2026-12-25.
- What: Added `README.md`, `result/` (with `result/README.md`) and
  this `CHANGELOG.md`; bumped `VERSION` 0.7.0 -> 0.7.1
  (patch). No skill rule changed.
- Why: Repository-wide result/README/changelog structure approved
  by Skipper 2026-12-25, so every skill documents itself, stores its
  results under one naming rule, and records its own history.

## [0.7.0] - before 2026-12-25 (baseline)

- Who: not recorded here; this changelog starts 2026-12-25. See git
  history for earlier authorship.
- What: Version current when this changelog was introduced.
- Why: Baseline entry, so `VERSION` can be checked against this
  file from the start.
