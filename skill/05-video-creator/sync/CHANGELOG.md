# Changelog — sync

## [1.4.3] - 2026-12-29

- Who: Claude (sesi cloud), izin Skipper 2026-12-29 13:34 WIB: "Boleh hapus" (mesin lama yang terbukti tidak dipakai dan 14 tesnya, di branch perbaikan).
- What: Hapus creator/scripts/apply_selingan.py, tests/test_teks_selingan.py
- Why: tidak diimpor atau dipanggil jalur render, gate, maupun tes yang lulus, dan tidak bisa berjalan di repo ini; riwayat: git show 105712d:<path>; daftar lengkap di 00-tools/ENGINE-MAP.md
- Tests: tes penuh: semua yang tadinya lulus tetap lulus

## [1.4.2] - 2026-12-28

- Who: Kowalski Lane C, paket lima vonis terkunci Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu". Tanpa commit/push/hapus/render full.
- What: sync-rules/checklist: burn-in subtitle pemilik 07-assembly, segmen 05 bersih kecuali mode_uji; frame timing ep2+ fps 24.
- Why: lima vonis sebelumnya tertunda/netral kini terkunci; propagasi ke rules/gate/checklist wilayah lane C.
## [1.4.1] - 2026-12-28

- Who: Kowalski Lane C, paket perbaikan tanpa-vonis review Opus repo keseluruhan, persetujuan Skipper 2026-12-28 05:49 WIB. Tanpa commit/push/hapus/unduh; lima vonis tertunda tidak dikunci.
- What: pengecualian onset wash menunggu kamera settle (§1O/§1M) dari batas onset maksimal 1 detik.
- Why: review Opus P2.
## [1.4.0] - 2026-12-26

- Who: Kowalski (lane C2) + Opus review, Skipper order 2026-12-26 23:05-23:06 WIB (loop review-perbaiki).
- What: sync_check planned visual onset = INCOMPLETE exit 3 NOT MEASURED (never PASS); cue text required, split cues joined in order vs locked VO line; fixtures planned/missing-text/split.
- Why: adapter always writes planned onsets, so PASS proved no sync (Opus review lane C). Minor bump: gate behaviour tightened to locked rules, [TEST] stays [TEST pending Skipper].

## [1.3.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:21 WIB ("Oke coba pecah dulu" — split engine v1 per v2 stage).
- What: 2 engine v1 Python files moved into this skill
  (creator/scripts/, tests in tests/): apply_selingan.py, test_teks_selingan.py. Byte-identical
  copies from the v1 working tree (sha256 verified); no behaviour
  changed. Full split map: skill/00-tools/ENGINE-MAP.md.
- Why: engine v1 was one block per episode; v2 is split per stage
  01-08, so each module now lives with the skill that owns its
  rules. Minor bump: new scripts added, no rule meaning changed.

## [1.2.0] - 2026-12-25

- Who: Kowalski (subagent lane), applying the 2026-12-25
  video-creator deepening research report on Skipper's order.
- What: Deepening [TEST 2026-12-25] from the video-creator research report: aligner model/weight-licence record (MMS CC-BY-NC weights excluded), digit normalisation copy, delta distribution instead of a score; checklist rows 9–11 (script concepts marked not in checker); synthesis adopted/rejected recorded.
- Why: close the gaps the research found (unnamed zoom path, label
  anchor method, rendered-join audit, aligner weight licence,
  explanatory-motion grammar, small-screen readability) as [TEST]
  report-only rules. Locked rules unchanged and winning every
  conflict; no score, no new gate or threshold; beegnyc stays a
  trial proposal, not an Atlas rule. Minor bump: new test rules and
  checklist rows added, no locked meaning changed.

## [1.1.1] - 2026-12-25

- Who: Kowalski (lane C), Opus full-repo review fix steps 6+7, on Skipper's order.
- What: Dead superseded pointer fixed.
- Why: close false-green gates, one rule one home, stale text/pointers; taste decisions stay pending Skipper. Patch bump: gate honesty/pointers, no rule meaning changed.

## 1.1.0 — 2026-12-25
- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25 17:12 WIB.
- What: merged audio-visual-sync into the single function skill
  `sync`; rule files, checklists, gate scripts and fixtures moved
  unchanged, namespaced by former discipline.
- Why: video-creator had grown too fat (ten discipline skills plus
  four pointer folders); slimming by function keeps one rule, one
  home with four skills instead of fourteen folders. Minor bump:
  structure changed, rule meaning did not.

## History before the merge

### Former skill: audio-visual-sync

# Changelog — audio-visual-sync

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## [1.0.1] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's approval 2026-12-25.
- What: Added `README.md`, `result/` (with `result/README.md`) and
  this `CHANGELOG.md`; bumped `VERSION` 1.0.0 -> 1.0.1
  (patch). No skill rule changed.
- Why: Repository-wide result/README/changelog structure approved
  by Skipper 2026-12-25, so every skill documents itself, stores its
  results under one naming rule, and records its own history.

## [1.0.0] - before 2026-12-25 (baseline)

- Who: not recorded here; this changelog starts 2026-12-25. See git
  history for earlier authorship.
- What: Version current when this changelog was introduced.
- Why: Baseline entry, so `VERSION` can be checked against this
  file from the start.
