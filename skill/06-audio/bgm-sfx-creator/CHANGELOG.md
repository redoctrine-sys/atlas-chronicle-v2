# Changelog — bgm-sfx-creator

## [2.7.1] - 2026-12-29

- Who: Claude (sesi cloud), catatan dari Muse (Kowalski, atlas-titipan 3b4e402), Skipper 2026-12-29 16:20 WIB: "Selalu record dan update repo".
- What: Catatan 15 efek suara diperbarui dari log Muse: perintah konversi, potongan, penguatan, dan versi ffmpeg tidak tersimpan; sha256, judul, dan alamat sumbernya cocok dengan katalog.
- Why: Alasan yang tercatat harus benar.
- Tests: asset_manifest.py --cek-catatan 0 ditolak; 15 sha256 cocok.

## [2.7.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:11 WIB: "Jadi walaupun muse yang mengerjakan. Harusnya tetap bisa di record"; 16:20 WIB: "Selalu record dan update repo sehingga nanti agent lain seperti muse bisa recreafe video dengan kualitas yang sama untuk episode lainnya juga".
- What: 22 entri asset-catalog membawa `catatan_kerja`; 15 efek suara jujur ditulis perintah konversinya tidak diketahui.
- Why: Catatan wajib untuk pekerjaan luar.
- Tests: asset_manifest.py --cek-catatan 0 ditolak; 22 berkas cocok sha256 katalog.

## [2.6.0] - 2026-12-28

- Who: Kowalski Lane C, paket 1 engine komponen C. Tanpa commit/push.
- What: output-contract cues.json `jenis_sfx`+`gain_db` sebagai kunci jembatan cue_sfx 05 {detik,jenis,momen} -> sfx_cues.json {fps:24,...} 07 (jenis asing ditolak, gain band -18..-14, merge <3 frame @24); §2b skema sfx_cues; cue_check docstring bentuk itu. Perilaku cue_check tidak berubah.
- Why: cue_sfx deklarasi 05 sebelumnya tidak dikonsumsi siapa pun.


## [2026-12-27] Catatan vonis 13 audio (Skipper 19:59)

- Audio satu-pass 30s hanya uji, generate ulang saat full; canonical §1O.

## [2.5.0] - 2026-12-26

- Who: Kowalski (lane C2) + Opus review, Skipper order 2026-12-26 23:05-23:06 WIB (loop review-perbaiki).
- What: build_audio_v4 inventory guard exit 2 (synth/mixing route locked off); cue_check ep2+ HENING exactly 3.0s + act_boundary/heaviest placement (--episode 1 legacy); BGM/SFX follow picture/VO rhythm locked sentence; fixtures 73/73.
- Why: silence lock and locked-off route were unenforced (Opus review lane C). Minor bump: gate behaviour tightened to locked rules, [TEST] stays [TEST pending Skipper].

## [2.4.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:21 WIB ("Oke coba pecah dulu" — split engine v1 per v2 stage).
- What: 1 engine v1 Python files moved into this skill
  (creator/scripts/, tests in tests/): build_audio_v4.py. Byte-identical
  copies from the v1 working tree (sha256 verified); no behaviour
  changed. Full split map: skill/00-tools/ENGINE-MAP.md.
- Why: engine v1 was one block per episode; v2 is split per stage
  01-08, so each module now lives with the skill that owns its
  rules. Minor bump: new scripts added, no rule meaning changed.

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## [2.3.1] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's approval 2026-12-25.
- What: Added `README.md`, `result/` (with `result/README.md`) and
  this `CHANGELOG.md`; bumped `VERSION` 2.3.0 -> 2.3.1
  (patch). No skill rule changed.
- Why: Repository-wide result/README/changelog structure approved
  by Skipper 2026-12-25, so every skill documents itself, stores its
  results under one naming rule, and records its own history.

## [2.3.0] - before 2026-12-25 (baseline)

- Who: not recorded here; this changelog starts 2026-12-25. See git
  history for earlier authorship.
- What: Version current when this changelog was introduced.
- Why: Baseline entry, so `VERSION` can be checked against this
  file from the start.
