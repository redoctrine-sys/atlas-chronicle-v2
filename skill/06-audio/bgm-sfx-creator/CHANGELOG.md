# Changelog — bgm-sfx-creator


## [2.10.9] - 2027-01-01

- Who: Claude Sonnet 5.6; diperintah user 2027-01-01.
- What: hapus skrip sekali pakai yang tidak dipanggil kode mana pun.
- Why: user: "Hapus aja gapapa kalau tidak dipakai".

## [2.10.8] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: `creator/assets/README.md`: perintah ffmpeg ke wav, diturunkan dari kode, belum disetujui pemilik.
- Why: audit D8.

## [2.10.7] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: `review-qc/scripts/periksa_suara.py` (periksa rekaman VO kiriman luar terhadap lembar rekam), tes sintetis; ambang TEST.
- Why: pemilik meminta alat contoh episode 2 dijadikan alat resmi.

## [2.10.6] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: SKILL.md menyebut unduh_audio.py; konversi wav tetap tidak tercatat.
- Why: audit D8.

## [2.10.5] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: kredit_suara --manifest-rakit menghitung room tone, bed, SFX jembatan; tanpa itu exit 3 TIDAK DIUKUR.
- Why: audit E21.

## [2.10.4] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: batas keras narator di atas musik/bed 6 -> 10 LU (aturan, `suara_check.py`, checklist); room tone tidak lagi wajib, rekaman asli yang dipakai tetap berlisensi. Teks lama di superseded.md; tes narator 8 LU ditambah.
- Why: disetujui pemilik 2027-01-01 (R16, R06).

## [2.10.3] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: SKILL: id asal cue SFX disimpan di field cue_id; aturan assembly disebut tahap 07.
- Why: deep review

## [2.10.2] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31.
- What: perbaikan bug audit kode kelompok E di skill ini.
- Why: audit penuh menemukan jalur yang crash, lolos diam, atau memakai data basi.

## [2.10.1] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31 ("Perbaiki semua"
  atas review penuh aturan).
- What: Lagu per adegan; skema kredit di story-and-shots.
- Why: aturan basi atau saling bertentangan.

## 2026-12-30 musik menutup celah di FINAL

- Who: Claude Sonnet 5.6, Skipper 2026-12-30: "Buang" (suara ruang buatan mesin), lalu "A".
- What: aturan di output-contract bagian 5; pesan `suara_check` menyebut jalan keluarnya. Aturan hening digital tidak berubah.

## [2.10.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 17:31 WIB, "boleh" atas "Dua aturan lamamu bertentangan dengan gaya ini: suara tempat wajib ada, dan musik harus jauh lebih pelan. Kalau musiknya cocok, boleh dua aturan itu kuganti dengan gaya A2?".
- What: Target 18-22 LU diganti angka A2 (sekitar 13, paling dekat 10 LU); suara tempat tidak wajib. Teks lama di superseded.md. Batas keras 6 LU, room tone, dan larangan hening digital tidak berubah. Katalog ditambah bgm08 Lost Time dan bgm09 Long Road Ahead (CC BY 4.0, unduhan Muse, sha256 cocok). Awal klip dikecualikan dari cek batas frasa, sama seperti akhir klip.
- Why: Gaya klip A2 yang diterima Skipper bertentangan dengan dua aturan itu.
- Tests: test_suara 25, run_fixtures 73

## [2.9.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:57 WIB: "sfx dan bgmnya kurang halus transisinya. sfxnya juga aneh".
- What: Aturan "Musik mengalir" [TEST], `ukur_lagu.py`, dan tujuh pemeriksaan baru di `suara_check.py`; peta blok 5 v2.0.0 dengan satu lagu dan tanpa efek, diterima Skipper 17:13 WIB ("ini udah oke"); peta blok 4 v1.0.0 (UJI).
- Why: Versi A blok 5 ditolak telinga Skipper walau lulus angka lama.
- Tests: test_suara 25, run_fixtures 73

## [2.8.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:25 WIB: "untuk bgm dan sfx juga kurang polesan, kurang megah, kurang sedih dan kurang membawa emosi" dan "Boleh ganti"; 16:26 WIB: "yang penting creditnya tidak melanggar youtube".
- What: Musik mengikuti emosi adegan lewat peta suara; dua aturan lama dipindah ke superseded; syarat kredit YouTube; `suara_check.py`, `kredit_suara.py`; teks atribusi tujuh lagu disamakan dengan situs resminya; usul jarak musik 12 LU [TEST, menunggu Skipper], target 18-22 LU belum diganti.
- Why: Klip blok 5 datar: musik 20 LU di bawah suara, satu lagu per babak, 13,3 detik senyap digital.
- Penggabungan ke main: syarat YouTube dikunci sebatas kata Skipper, rinciannya [TEST]; FINAL menolak musik kurang dari 18 LU di bawah suara selama usul 12 LU belum diputuskan; `hening` di peta dibedakan dari cue `HENING`; teks lama aturan 2026-12-15 disimpan di superseded; peta versi A tidak dimasukkan karena Skipper menilai transisinya kurang halus dan efeknya aneh (16:57 WIB).
- Tests: test_suara 15, run_fixtures 73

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
