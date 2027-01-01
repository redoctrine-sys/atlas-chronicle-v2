# Changelog — vo-production

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## 0.12.3 — 2027-01-01

- Who: Claude Sonnet 5.6.
- What: docs only. Contract: WAV or MP3 measured; `speed` field wording
  (blok05 v1.1.0 and v1.2.0 say 100, recorder says 88); notes go in one
  bracket with `TAHUN:`. vo-rules: same bracket rule; removed the stale
  claim that 05 does not read `kata_ts.mulai_s`. SKILL: `--leksikon` is
  optional.
- Why: deep review.


## [0.12.5] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: gvo_check dan asr_diff menuntut semua baris naskah (--naskah); transkrip wajib membawa sha256 audio; yang tak terbukti TIDAK DIUKUR dan gagal.
- Why: audit B19.

## [0.12.4] - 2027-01-01

- Who: Claude Sonnet 5.6; persetujuan Skipper 2027-01-01.
- What: episode 2: setiap [NAPAS] polos = 1,8 dtk (`--napas-dtk 1.8`); tetap tanpa default.
- Why: nilai episode 2 sebelumnya tertulis TEST pending.

## [0.12.2] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31 ("Perbaiki semua"
  atas review penuh aturan).
- What: Speed 88 dicatat disetujui; contoh nama manifest ditandai bukan berkas.
- Why: aturan basi atau saling bertentangan.

## [0.12.1] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 18:02 WIB "sudah".
- What: catatan saja: jeda napas 1,8 detik di 1:29 klip blok 5 (R-51) LOCKED. Skipper 18:02 WIB "sudah", atas "apakah jeda napas 1,8 detik di menit 1:29 klip blok 5 sudah pas?". Angka napas di vo-manifest tidak diubah.
- Why: menutup temuan R-51.
- Tests: teks saja.

## [0.12.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:11 WIB: "Jadi walaupun muse yang mengerjakan. Harusnya tetap bisa di record"; 16:20 WIB: "Selalu record dan update repo sehingga nanti agent lain seperti muse bisa recreafe video dengan kualitas yang sama untuk episode lainnya juga".
- What: Kepala vo-manifest membawa `catatan_kerja` (kontrak dan isinya); manifest blok05 v1.1.0 dan v1.2.0 (terikat naskah v2.11) mencatat perekam, suara, speed 88, dan putusan "Udah pas"; keterangan speed 100 dibetulkan.
- Why: Rekaman dibuat di luar repo; tanpa setelannya blok berikut tidak bisa disamakan.
- Tests: asset_manifest.py --cek-catatan 0 ditolak; gvo_check atas v1.2.0 lewat render_blok --cek.

## [0.11.0] - 2026-12-29

- Who: Claude (sesi cloud), review klip blok 5 yang diminta Skipper 2026-12-29 13:10 WIB ("Kamu review sendiri videomu?") dan 13:12 WIB (repo supaya agent lain bisa menghasilkan hasil yang mirip), dijelaskan sejelas-jelasnya di repo (13:13 WIB).
- What: vo_manifest.py mengisi kata_ts dari jeda rekaman (metode A1, ts_sumber estimated), --isi-kata-ts untuk manifest yang sudah ada, waktu_kartu(); vo-manifest blok05 v1.1.0
- Why: waktu subtitle dibagi menurut jumlah huruf, sampai 0,9 detik mendahului suara
- Tests: tests/run_fixtures.py PASS; tes_waktu_kata_dari_jeda

## [0.10.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Rekaman MP3 diterima selain WAV (`audio_vo.py`, satu pembaca untuk 02 dan 07); STATUS naskah berbahasa Indonesia dikenali; manifest memakai folder dan nama relatif; vo-manifest blok 5 masuk result (rekamannya tidak masuk git).
- Why: Rekaman blok 5 hanya ada sebagai MP3 dan manifest awal memuat jalur mesin lain.
- Tests: tests/test_rekaman_mp3.py dan fixture 02 lulus.

## [0.9.1] - 2026-12-26

- Who: Kowalski, applying Opus fix-review findings (lane B
  round 2), on Skipper's order 2026-12-26 23:05 WIB.
- What: marker without bullet (`[NAPAS] — …`, v2.9 shape)
  fails hard; bracket residue in VO text fails. Inter-unit
  pad coverage matches the candidate model: ordinary units
  only, never after JN or a directed gap; aggregate sums the
  per-unit fields. Writer refuses `--target-pace` without
  `--target-asal`; SKILL commands completed (target-asal,
  napas, antarunit, gate `--naskah`). G-VO gains `--naskah`
  sha check; pace-test deviation recorded, not gated; duration
  line prints inter-unit total. Retake on unchanged WAV
  fails; batch_id reused from previous manifest when flag
  absent. Checklist 0.50 claim removed. Downstream OPEN
  recorded in vo-rules: 05/07 do not yet read
  `jeda_antarunit_dtk`, 07 parses plain `[NAPAS]` as 2.5 s,
  05 movement does not read `kata_ts.mulai_s` — antarunit
  manifests must not feed shot plan/assembly until readers
  land. One-line caller fix in 07 assembly fixture
  (`--napas-dtk 2.5` explicit; suite runs 85 checks, media
  NOT MEASURED in this VM). Fixtures 02 all PASS.
- Why: round-1 left a silent-drop shape, pad coverage wider
  than the candidate, and official commands that failed their
  own gate. Patch bump. Revert: this commit.

## [0.9.0] - 2026-12-26

- Who: Kowalski, applying Opus review findings, on Skipper's
  order 2026-12-26 23:05 WIB (loop review Opus per skill, fix,
  review the fix). Raw review outside repo:
  `your_files/loop-malam-20261227/lane-b-opus-02-voice-over-review.md`.
- What: P0 silent drops closed — marker lines with trailing
  text (`- **[HENING]** — …`, the v2.9 shape) and gap words as
  editorial flags (`[JEDA NAPAS]`) fail hard; stripped flags
  whitelisted. Stale voice closed — script text changed over
  an unchanged WAV fails the rewrite; `kata_ts` carries only
  when sha256 and both texts match. The 0.50 s inter-unit
  candidate enters the ruler only via new `--jeda-antarunit`
  (per-unit `jeda_antarunit_dtk`, aggregate, minimum film);
  unset = no inter-unit gap, assembly inserts none. Plain
  `[NAPAS]` default 2.5 s removed (episode 1 only);
  `--napas-dtk` required [TEST pending Skipper]. Header
  records `naskah_sha256`/`naskah_status`; full batch refuses
  an unlocked script. `batch_id` relabel and partial-over-full
  overwrite fail; `--retake` requires a reason. G-VO: partial
  manifest without `--uji-pace` FAILs, band >5% or empty
  target origin FAILs, silent WAV FAILs, retake without reason
  FAILs, what-if no longer claimed from sample count, kata_ts
  coverage reported. ASR: empty transcript and missing
  `_model` identity FAIL, multi-word lexicon names matched by
  token overlap, words without times skipped+counted. Docs:
  pace sample 2.322 vs film estimate separated, JN-over-rail
  lock without the 4.2 s measurement inside it, pace-test
  basis/verdict honesty, README position/pointers. Fixtures
  extended (all PASS).
- Why: the parser and gate could go green while gaps vanished
  or the voice was stale, and the timing ruler did not contain
  the gap candidate downstream assumed. Minor bump: manifest
  fields additive, gate behaviour changed. Revert: this commit.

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
