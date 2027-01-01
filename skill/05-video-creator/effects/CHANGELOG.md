# Changelog — effects

## [1.7.4] - 2027-01-01

- Who: Claude Sonnet 5.6; persetujuan Skipper 2027-01-01.
- What: state-rules/checklist: rangkuman di atas still beku sah bila didahului gerak rail/match-zoom; urutan pembuka blok timeline lalu still (durasi TEST); tahan kutipan 7 dtk kecuali vonis blok; state_check.py menghormati `kutipan.vonis_tahan` + `kutipan.tahan_detik`, dengan fixture.
- Why: menutup konflik dengan aturan 04/03.

## [1.7.3] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31 (audit kode, kelompok D).
- What: efek_beat menambahkan rumah paket mapstyle ke sys.path.
- Why: skrip gagal di clone bersih.

## [1.7.2] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:11 WIB: "Jadi walaupun muse yang mengerjakan. Harusnya tetap bisa di record"; 16:20 WIB: "Selalu record dan update repo sehingga nanti agent lain seperti muse bisa recreafe video dengan kualitas yang sama untuk episode lainnya juga".
- What: Jalur font `animasi_efek.py` menunjuk typography/result; tanpa scipy memakai `ndimage_np.py`; tes api kini memeriksa penolakannya (api dihapus semua [LOCKED Skipper 2026-12-27]).
- Why: Dua tes gagal karena scipy tidak ada, font yang sudah pindah, dan tes yang masih menuntut api tergambar.
- Tests: test_animasi_efek dan test_animasi_wilayah lulus.

## [1.7.1] - 2026-12-29

- Who: Claude (sesi cloud), izin Skipper 2026-12-29 13:34 WIB: "Boleh hapus" (mesin lama yang terbukti tidak dipakai dan 14 tesnya, di branch perbaikan).
- What: Hapus creator/scripts/contoh_animasi_efek.py, creator/scripts/contoh_belah_b21_02.py, tests/test_cut_scene_uji.py, tests/test_efek_beat.py
- Why: tidak diimpor atau dipanggil jalur render, gate, maupun tes yang lulus, dan tidak bisa berjalan di repo ini; riwayat: git show 105712d:<path>; daftar lengkap di 00-tools/ENGINE-MAP.md
- Tests: tes penuh: semua yang tadinya lulus tetap lulus

## [1.7.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Batas masuk peta 1,4 detik dicabut di state-rules dan checklist.
- Why: Keputusan Skipper 2026-12-29 10:37 WIB.
- Tests: teks aturan saja

## [1.6.1] - 2026-12-27

- Who: Kowalski, audit mendalam konflik repo 2026-12-27 (konflik jelas, vonis Skipper sudah ada; renderer lane paralel tidak disentuh).
- What: Sisa fire dibersihkan: vfx-checklist item 1 no-fire, effects README + support classification/pointer; vfx-rules wash reveal/giliran/hilang + dunia tint saja.
- Why: salinan ringkasan/checklist/gate tertinggal dari aturan kanonik §1M/§1O; satu aturan satu rumah.

## [1.6.0] - 2026-12-27

- Who: Kowalski (lane perbaikan gate), review Opus 20261227-opus-review-preventif-prolog, atas aturan Skipper 2026-12-27. Tidak ada file dihapus, tidak push.
- What: efek_beat api-berdenyut dinonaktifkan/ditolak (review Opus 2026-12-27 P1-10): keluar dari JENIS/WAJIB (16 jenis), validasi_efek menolak bernama, dispatcher raise GalatEfek, ada_api_berdenyut selalu False. Test negatif TestApiDihapus; kasus api di test_semua_jenis dicabut.
- Why: checker/gate tidak boleh meloloskan insiden plain-tier atau api yang sudah dihapus Skipper.

## [1.5.0] - 2026-12-26

- Who: Kowalski (lane C2) + Opus review, Skipper order 2026-12-26 23:05-23:06 WIB (loop review-perbaiki).
- What: state_check quote-at-heaviest [TEST pending Skipper] WARN exit 0, no longer HELD exit 2; checklist quote placement status corrected (verified+7s LOCKED, placement TEST).
- Why: [TEST] must not hold the gate (Opus review lane C). Minor bump: gate behaviour tightened to locked rules, [TEST] stays [TEST pending Skipper].

## [1.4.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:21 WIB ("Oke coba pecah dulu" — split engine v1 per v2 stage).
- What: 11 engine v1 Python files moved into this skill
  (creator/scripts/, tests in tests/): animasi_efek.py, animasi_wilayah.py, contoh_animasi_efek.py, contoh_belah_b21_02.py, cut_scene_uji.py, efek_beat.py, regrading_war_micro.py, test_animasi_efek.py, test_animasi_wilayah.py, test_cut_scene_uji.py, test_efek_beat.py. Byte-identical
  copies from the v1 working tree (sha256 verified); no behaviour
  changed. Full split map: skill/00-tools/ENGINE-MAP.md.
- Why: engine v1 was one block per episode; v2 is split per stage
  01-08, so each module now lives with the skill that owns its
  rules. Minor bump: new scripts added, no rule meaning changed.

## [1.3.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  21:28 WIB, applying the Opus + Gemini four-style review
  (map-based / Fern / Vox / Atlas classic, measured deconstructions
  in `reference/episode/umum/`).
- What: [TEST] ink trail look for acting parties: temporary, fading, distinct from borders/wash/contact, dropped where it would cover contact; acting-party law itself unchanged in constraint-rules.
- Why: Skipper ordered both reviewers' suggestions applied, in
  Gemini's priority order (data-sheets, shot-plan, motion stepped,
  ink trail last), all as [TEST] with Gemini's modifications; no
  locked rule changed, no score, no new gate. Minor bump: new test
  rules added.

## [1.2.0] - 2026-12-25

- Who: Kowalski (subagent lane), applying the 2026-12-25
  video-creator deepening research report on Skipper's order.
- What: Deepening [TEST 2026-12-25] from the video-creator research report: timeline-record export + cut justification (state), seeded-wobble leader-line candidate [NOT IN ENGINE] (vfx); state rows 11–12 as post-render audit surface (script concept, not in checker); synthesis adopted/rejected recorded per discipline.
- Why: close the gaps the research found (unnamed zoom path, label
  anchor method, rendered-join audit, aligner weight licence,
  explanatory-motion grammar, small-screen readability) as [TEST]
  report-only rules. Locked rules unchanged and winning every
  conflict; no score, no new gate or threshold; beegnyc stays a
  trial proposal, not an Atlas rule. Minor bump: new test rules and
  checklist rows added, no locked meaning changed.

## [1.1.1] - 2026-12-25

- Who: Kowalski (lane C), Opus full-repo review fix steps 6+7, on Skipper's order.
- What: Rel/JN deduped to 04/01/07 pointers; quote-placement conflict recorded pending Skipper; dead pointers fixed.
- Why: close false-green gates, one rule one home, stale text/pointers; taste decisions stay pending Skipper. Patch bump: gate honesty/pointers, no rule meaning changed.

## 1.1.0 — 2026-12-25
- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25 17:12 WIB.
- What: merged vfx-shaders, state-machine into the single function skill
  `effects`; rule files, checklists, gate scripts and fixtures moved
  unchanged, namespaced by former discipline.
- Why: video-creator had grown too fat (ten discipline skills plus
  four pointer folders); slimming by function keeps one rule, one
  home with four skills instead of fourteen folders. Minor bump:
  structure changed, rule meaning did not.

## History before the merge

### Former skill: vfx-shaders

# Changelog — vfx-shaders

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

### Former skill: state-machine

# Changelog — state-machine

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## [1.0.1+2] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's approval 2026-12-25.
- What: Added `README.md`, `result/` (with `result/README.md`) and
  this `CHANGELOG.md`; bumped `VERSION` 1.0.0 -> 1.0.1
  (patch). No skill rule changed.
- Why: Repository-wide result/README/changelog structure approved
  by Skipper 2026-12-25, so every skill documents itself, stores its
  results under one naming rule, and records its own history.

## [1.0.0+2] - before 2026-12-25 (baseline)

- Who: not recorded here; this changelog starts 2026-12-25. See git
  history for earlier authorship.
- What: Version current when this changelog was introduced.
- Why: Baseline entry, so `VERSION` can be checked against this
  file from the start.
