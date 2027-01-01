# Changelog — assembly-and-delivery

## [2.20.10] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: assemble_ep2 memeriksa batas narator (suara_check; tanpa laporan = tidak diukur); bed string tidak crash; FINAL memverifikasi deklarasi_sha256, status deklarasi dan font Alegreya; credits tidak lagi menambah bgm07 sendiri (wajib tercantum di daftar bgm).
- Why: audit C12, E20, E22, E29.

## [2.20.9] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: manifest klip yang memuat seluruh naskah (atau cakupannya tak terukur) wajib --skipper-order; bukti burn-in diukur (frame file final saat subtitle + warna plak); path manifest tidak lagi dibaca dari folder kerja; gain akhir yang dicetak; apostrof concat; bab di detik tampil yang sama ditolak.
- Why: audit B16, B17, E30.

## [2.20.8] - 2027-01-01

- Who: Claude Sonnet 5.6; disetujui user 2027-01-01.
- What: JN boleh berlanjut di atas gambar diam bila didahului gerak rel; kutipan diteruskan ke states.
- Why: keputusan 10 dan 13.

## [2.20.7] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: buat_gate_inputs menulis effects.json, sync.json (hanya kata_ts asr), dan states.json berkutipan dari catatan render; susun_manifest --blok.
- Why: persetujuan Skipper 2027-01-01 (berkas gate FINAL dari pipeline).

## [2.20.6] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: Jenis FINAL blok (cakupan "blok", keluaran _BLOK); room tone opsional di FINAL; mode_uji ditolak di FINAL.
- Why: persetujuan Skipper 2027-01-01 (review R01, R06).

## [2.20.5] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: Rujukan output contract dan ledger_check dibetulkan ke 06; field cue_id di daftar sfx_cues; verdict visual 05/08; pesan resolusi FINAL di manifest_check dibetulkan.
- Why: deep review

## [2.20.4] - 2027-01-01

- Who: Claude Sonnet 5.6 (dan sub-agen).
- What: manifest_check --final menjalankan sendiri pemeriksanya; susun_manifest menulis gate_inputs; kredit lagu dan sfx.
- Why: audit kode kelompok C dan rancangan QC.

## [2.20.3] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31.
- What: perbaikan bug audit kode kelompok E di skill ini.
- Why: audit penuh menemukan jalur yang crash, lolos diam, atau memakai data basi.

## [2.20.2] - 2026-12-31

- Who: Claude Opus 5.6; permintaan user 2026-12-31 (audit kode, kelompok A dan B).
- What: Musik peta_suara diperiksa lisensinya walau ada bed; perintah rakit wajib menyebut episode; credits.py --video tidak lagi crash.
- Why: audit kode 2026-12-31.

## [2.20.1] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31 ("Perbaiki semua"
  atas review penuh aturan).
- What: Produksi ulang 1204 = episode 3; ledger_check milik 06; font chip tahun sudah ada.
- Why: aturan basi atau saling bertentangan.

## [2.20.0] - 2026-12-31

- Who: Claude Sonnet 5.6; keputusan user 2026-12-31.
- What: render uji tetap 1920x1080 seperti final (aturan "960x540 only" dicabut). Label pojok UJI pindah ke kanan atas. `vo_file` ditulis bergaya posix sehingga manifest_check lolos di Windows.
- Why: cap UJI menimpa tag "AI generated"; susun_manifest selalu FAIL di Windows.
- Tests: tests/test_assembly_ep2.py.

## [2.19.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 17:31 WIB, "boleh" atas "Dua aturan lamamu bertentangan dengan gaya ini: suara tempat wajib ada, dan musik harus jauh lebih pelan. Kalau musiknya cocok, boleh dua aturan itu kuganti dengan gaya A2?".
- What: `manifest_check.py` di FINAL menolak peta suara yang meminta musik lebih dekat dari 10 LU, menggantikan batas 18 LU.
- Why: Aturan 06 berubah.
- Tests: test_assembly_ep2 23, run_fixtures 109

## [2.18.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:57 WIB: "sfx dan bgmnya kurang halus transisinya. sfxnya juga aneh".
- What: `campur_suara.py`: gerak volume dihaluskan 3 detik, `lengkung` menggantikan `naik`, gema buatan dibuang, batas frasa lagu dicatat di laporan, `selaras` menaruh detik lagu di jangkar kata, `halus_s` per cue.
- Why: Versi A blok 5 ditolak telinga Skipper walau lulus angka lama.
- Tests: test_assembly_ep2 20, run_fixtures 109

## [2.17.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:25 WIB: "untuk bgm dan sfx juga kurang polesan, kurang megah, kurang sedih dan kurang membawa emosi" dan "Boleh ganti"; 16:26 WIB: "yang penting creditnya tidak melanggar youtube".
- What: `campur_suara.py` dan `audio.peta_suara` di manifest; jalur `beds[]` tidak berubah. FINAL menolak musik peta suara yang kurang dari 18 LU di bawah suara (target terkunci) selama usul 12 LU masih [TEST].
- Why: Lagu, suara tempat, dan hening ditempel ke kata narasi, bukan detik.
- Tests: test_assembly_ep2 (peta suara, 12 LU ditolak di FINAL, 18 LU tidak), run_fixtures

## [2.16.0] - 2026-12-29

- Who: Claude (sesi cloud), dari review klip per frame oleh koordinator 2026-12-29 13:56 WIB; dasarnya aturan Skipper 11:44 WIB "Itu wajib" (tulisan AI) dan 12:31 WIB "Tambahkan ketiganya" (pengepungan).
- What: gain master dikoreksi dari hasil ukur bila di luar 0,5 LU
- Why: limiter membuat suara blok 5 berakhir -17,0 LUFS
- Tests: test_review_klip_prolog.py 6 kelompok, test_angka_tampilan 30 angka; test_assembly_ep2

## [2.15.4] - 2026-12-29

- Who: Claude (sesi cloud), izin Skipper 2026-12-29 13:34 WIB: "Boleh hapus" (mesin lama yang terbukti tidak dipakai dan 14 tesnya, di branch perbaikan).
- What: Hapus tests/test_rel_fullscreen_engine.py
- Why: tidak diimpor atau dipanggil jalur render, gate, maupun tes yang lulus, dan tidak bisa berjalan di repo ini; riwayat: git show 105712d:<path>; daftar lengkap di 00-tools/ENGINE-MAP.md
- Tests: tes penuh: semua yang tadinya lulus tetap lulus

## [2.15.3] - 2026-12-29

- Who: Claude (sesi cloud), review klip blok 5 yang diminta Skipper 2026-12-29 13:10 WIB ("Kamu review sendiri videomu?") dan 13:12 WIB (repo supaya agent lain bisa menghasilkan hasil yang mirip), dijelaskan sejelas-jelasnya di repo (13:13 WIB).
- What: volume bawaan musik dan suara ruang jadi konstanta bernama
- Why: semua angka tampilan di satu daftar
- Tests: test_assembly_ep2 PASS

## [2.15.2] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Menerima pembuka blok tanpa peta dunia bila beat berikutnya bukan peta (rel_blok.urutan_sah).
- Why: Ikut rel-timeline.
- Tests: test_sisa_aset, test_pembuka_blok_layar_penuh, test_preflight_plan PASS

## [2.15.1] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Aturan label AI kembali: di dalam gambar, kredit, dan deskripsi.
- Why: Skipper 2026-12-29 11:44 WIB ("Itu wajib").
- Tests: fixture dan tes terkait PASS (rincian di LOG-KERJA)

## [2.15.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: susun_manifest.py; pembuka blok diukur dari akhir pembuka; napas dari vo-manifest.
- Why: R-25, R-28, R-51.
- Tests: fixture dan tes terkait PASS (rincian di LOG-KERJA)

## [2.14.1] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Durasi VO dibaca lewat pembaca 02 (WAV atau MP3).
- Why: Rekaman MP3 ditolak 07 walau 02 menerimanya.
- Tests: run_fixtures 109.

## [2.14.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: manifest_check: bila ada still generatif, deskripsi dan kartu kredit wajib menyebut AI (FINAL FAIL, ANIMATIC WARN). Aturan 1,4 detik dihapus. tulis_segments menunjuk render .mp4 war/micro.
- Why: Keputusan Skipper 2026-12-29 10:37 WIB: label AI cukup di kredit dan deskripsi.
- Tests: tests/test_tulis_segments.py

## [2.13.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: manifest_check menerima pembuka blok rel_blok sebagai pengganti rel_in bila deklarasi render 05 membuktikannya tepat di awal blok (R-25).
- Why: Dua rumah pembuka blok: 07 mewajibkan rel_in, 04/05 mewajibkan rel_blok.
- Tests: test_tulis_segments: 1 kasus lolos, 4 kasus FAIL (tanpa bukti, blok lain, urutan salah, detik salah); test_assembly_ep2 PASS.

## [2.12.1] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: tulis_segments.py: aset `penanda` tercatat PENANDA di status_aset; segmennya tetap UJI.
- Why: laporan segmen harus membedakan kotak penanda dari aset uji.
- Tests: motion/tests/test_penanda_uji.py.

## [2.12.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: tulis_segments.py: LOCKED hanya bila deklarasi memuat bukti_final dari renderer; mask berstatus TEST/UJI yang dipakai wash membuat segmen UJI.
- Why: beat.json tulisan tangan yang mengaku aset "locked" keluar sebagai segmen LOCKED dan lolos cek FINAL (R-10); mask TEST di wash hilang dari status segmen.
- Tests: motion/tests/test_beat_tangan_final.py, tests/test_tulis_segments.py.

## [2.11.3] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: penulisan frame ke ffmpeg lewat helper bersama motion/creator/scripts/ffmpeg_pipa.py.
- Why: satu tempat untuk pencegahan render macet; sebab gagal ffmpeg kini tampil (lihat motion 1.21.2).
- Tests: motion/tests/test_ffmpeg_pipa.py.

## [2.11.2] - 2026-12-29

- Who: Claude Sonnet, perintah Skipper 2026-12-29 03:31 WIB: "Terapkan perbaikan tanpa vonis, review Sonnet sekali, lalu push". Tanpa commit/push oleh lane ini.
- What: tulis_segments.py; urutan Rel pembuka blok menunjuk shot-rules.
- Why: review Opus repo keseluruhan 2026-12-29 (`644a94a`).
- Tests: test_tulis_segments.

## [2.11.1] - 2026-12-28

- Who: Kowalski, vonis Skipper 15:13 WIB persis: "Kunci ini. Perbaiki reponya juga jika ada". Tanpa commit/push, paket siap push menunggu perintah Skipper.
- What: catatan kunci model prolog 15:13; kartu subtitle 28 px terkunci.
- Why: kunci model prolog bukti sha 18b48f32e45ddee4610bf5346fe9c1a34693f4cec610da8933f7f617c89ae7cd (checklist 28/28, gate 08 nol); propagasi + recheck 3x acuan terkunci.
- Tests: gate/tes terkait + recheck tertulis di laporan paket; aset UJI/TEST tidak ikut terkunci.

## [2.11.0] - 2026-12-28

- Who: Claude Sonnet, vonis Skipper 13:27 WIB persis: "Lalu aku merasa border kota besar lebih baik diberi highlighter seperti tahun itu. Lalu subtitle bagian bawah lebih besar sedikit". Tanpa commit/push.
- What: kartu subtitle 28 px; assembly_qc menolak Fontsize lama pada jalur render_frame_peta.py; fixture disesuaikan.
- Why: vonis mata Skipper atas bukti 4956d023.
- Tests: tes terkait dan gate; hasil di asal-aset bukti UJI. Belum lolos mata Skipper.

## [2.10.0] - 2026-12-28

- Who: Claude Sonnet, perintah Skipper 13:26 "Minta sonnet perbaiki sekalian". Tanpa commit/push.
- What: Kartu subtitle vektor satu kesatuan (subtitles.card); BorderStyle 3 dua baris FAIL builder dan QC.
- Why: checklist pra-tampil FAIL 4 butir dan gate 08 6 temuan pada bukti c5a837b3.
- Tests: tes negatif cacat + tes terkait; hasil di asal-aset bukti UJI. Belum lolos mata Skipper.

## [2.9.0] - 2026-12-28

- Who: Claude Sonnet, tugas perbaikan cacat visual prolog. Tanpa commit/push.
- What: build_subtitles: kartu berbingkai berbayang opsional; assembly_qc abaikan layer bingkai.
- Why: review ulang bukti 3a49451c vs klip 30s.
- Tests: test_cacat_visual_20261228 + tes terkait; hasil di asal-aset bukti UJI. Belum lolos mata Skipper.

## [2.8.1] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 11:31 "Perbaiki mengikuti daftar Sonnet urut nomor 1". Push ditahan, tanpa commit/push.
- What: subtitle burn-in plaque padding/shadow dari format (shadow_px) mendekati kartu krem 30s; font Alegreya 24 terkunci tetap, konflik ukuran font 30s dicatat eksplisit.
- Why: Sonnet membuktikan bukti paket 1 masih beda klip 30s pada nama-pin, sungai, gelombang, label wilayah, wash, artefak, pin, subtitle/chip, world furniture.
- Tests: lihat asal-aset bukti UJI Sonnet 1-9 (gate/tes/render/contact sheet per waktu).

## [2.8.0] - 2026-12-28

- Who: Kowalski Lane C, paket 1 engine komponen C (rencana 20261228-rencana-paket1-engine-prolog.md), lima vonis terkunci b681e7c. Tanpa commit/push/render full episode.
- What: assembly ep2+ satu jalur manifest input render tunggal (assemble_ep2.py via assemble_full_episode --episode>=2; ep1 legacy terpisah, default config tak-ada dihapus): hold FINAL/episode-penuh = gerbang file perintah tertulis {tanggal,kutipan} (hash di report, tidak mem-bypass gate; bentuk file tertunda), klip ANIMATIC/UJI berlabel boleh; manifest segments[] divalidasi manifest_check (sha/deklarasi/onset/durasi, bersih vs deklarasi, TEST/UJI blokir FINAL saja [usulan tertunda], gates[] terikat input_sha256+perintah+tanggal) + probe assert 1920x1080@24 yuv420p FINAL; burn-in 07 sesudah concat ass=+fontsdir preset medium crf17 existing [tertunda], kartu subtitle detik tetap verbatim, build_subtitles tanpa default fps/ukuran senyap; loudness satu gain (ukur VO+premaster, premaster stem, retry SFX maks 3x), room tone file bukan anullsrc, beds anchor/fade/volume, AAC 320k existing [tertunda vs ep1 192k]; jembatan cue_sfx 05 -> sfx_cues 06 fps24 + cue_check --onsets (cue asing/gain band/merge <3 frame); sfx_cues.fps wajib == manifest; efek_assembly/buat_config ditandai bukan produsen segmen ep2+; credits --font-dir eksplisit; assembly_qc segmen senyap ep2+ + kartu kontigu. Fixture tests/test_assembly_ep2.py 17 cek.
- Why: komponen C audit Opus: assembler ep1 menolak ep>=2 tanpa syarat, manifest hanya token gate, tidak ada burn-in, cue_sfx tidak terkonsumsi.

## [2.7.2] - 2026-12-28

- Who: Kowalski Lane C, paket lima vonis terkunci Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu". Tanpa commit/push/hapus/render full.
- What: assembly-rules/support-subtitles/template manifest: fps ep2+ 24 (30 lama superseded), jalur_renderer render_frame_peta.py, burn-in subtitle pemilik 07-assembly, segmen masuk 05 bersih subtitle kecuali mode_uji; manifest_check + assembly_qc gate lima-vonis memakai cek bersama model_30s.cek_lima_vonis/FPS_KANONIK (lane B), fixture media/probe negatif lima vonis; default fps creator scripts 24.
- Why: lima vonis sebelumnya tertunda/netral kini terkunci; propagasi ke rules/gate/checklist wilayah lane C.
## [2.7.1] - 2026-12-28

- Who: Kowalski Lane C, paket perbaikan tanpa-vonis review Opus repo keseluruhan, persetujuan Skipper 2026-12-28 05:49 WIB. Tanpa commit/push/hapus/unduh; lima vonis tertunda tidak dikunci.
- What: kewajiban font menunjuk typography-rules + pengecualian chip §1O, bukan Alegreya Sans umum. FPS tidak diubah (vonis tertunda).
- Why: review Opus P2.
## [2026-12-27] Catatan vonis 1-15 assembly (Skipper 19:59)

- Encode medium, subtitle detik tetap, audio generate ulang, tanpa bingkai pucat; canonical §1O.

## [2.7.0] - 2026-12-27

- Who: Kowalski (lane B rescan P0 15-16), atas vonis Skipper
  2026-12-27. Tidak commit/push.
- What: rel_fullscreen_engine zoom kontinu frame_km
  (region/tactical ditolak), tile prolog world map wajib, collage
  24 tile seragam 124px@1920 leader stop 10px dot+cincin,
  background Rel Thumbnail berlayer multiply dikecualikan palet
  v4; cue_rules masalah_warna_subtitle dipakai build_subtitles +
  manifest_check menolak plaque hitam/gelap (subtitle light).
  Fixture tests/test_p0_lane_b.py.
- Why: P0 rescan 15-16 menolak zoom kontinu dan meloloskan
  subtitle hitam.
## [2.6.0] - 2026-12-26

- Who: Kowalski (lane C2) + Opus review, Skipper order 2026-12-26 23:05-23:06 WIB (loop review-perbaiki).
- What: assemble_full_episode: ep>=2 render held exit 2 before ffmpeg (held + ep1 720p/loudnorm path), --manifest required and manifest_check --final must PASS before ffmpeg; manifest_check FINAL gates[] upstream evidence (missing NOT MEASURED exit 3, FAIL/sha mismatch FAIL), silence fase needs script marker, subtitle Alegreya 24px value check, 06 ledger naming; assembly_qc [TEST] av-diff/freeze/silence WARN, gross FAIL.
- Why: P0: full-episode assembler ran gateless and ep2 render hold was prose only (Opus review lane C). Minor bump: gate behaviour tightened to locked rules, [TEST] stays [TEST pending Skipper].

## [2.5.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:21 WIB ("Oke coba pecah dulu" — split engine v1 per v2 stage).
- What: 6 engine v1 Python files moved into this skill
  (creator/scripts/, tests in tests/): assemble_full_episode.py, buat_config_baghdad_v29.py, credits.py, efek_assembly.py, rel_fullscreen_engine.py, test_rel_fullscreen_engine.py. Byte-identical
  copies from the v1 working tree (sha256 verified); no behaviour
  changed. Full split map: skill/00-tools/ENGINE-MAP.md.
- Why: engine v1 was one block per episode; v2 is split per stage
  01-08, so each module now lives with the skill that owns its
  rules. Minor bump: new scripts added, no rule meaning changed.

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).


## [2.4.0] - 2026-12-25

- Who: Kowalski (subagent lane B), on Skipper's order 2026-12-25
  (repair steps 2+5 from the Opus whole-repo review).
- What: JN summary keeps script membership as the last line of the
  finished block while the destination block's `rel_in.jn_line_id`
  points back at it, destination onset is the transition start,
  and the destination jn/gerak fase must cover the whole JN
  interval (JN over rail movement enforced, unreferenced script
  JN FAILs). Sequential hening 3 s + quote 7 s markers are judged
  per sub-gap from 02 `penanda_jeda_rinci`, in marker order.
  Fixture rewritten to the 01 template shape as written, VO
  manifest produced by the real 02 writer; break-one-thing probes
  added for JN reference/rail coverage and silence/quote fase.
- Why: P0-2/P0-3 — the locked JN-over-Rel pattern and the
  act-boundary hening+quote sequence could not PASS together.
## [2.3.2] - 2026-12-25

- Who: Kowalski (lane C), Opus full-repo review fix steps 6+7, on Skipper's order.
- What: [TEST] items WARN (potong_kata, digital-silence 0.5s interval); integration items split [LOCKED]/[TEST]; stale stage numbers (06 ledger, SIAP after 08, thumbnail home 03) fixed.
- Why: close false-green gates, one rule one home, stale text/pointers; taste decisions stay pending Skipper. Patch bump: gate honesty/pointers, no rule meaning changed.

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
