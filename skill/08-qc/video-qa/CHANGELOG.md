# Changelog — video-qa

## [1.16.4] - 2026-12-28

- Who: Kowalski Lane C, paket lima vonis terkunci Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu". Tanpa commit/push/hapus/render full.
- What: video-qa-rules/checklist/SKILL: lima vonis terkunci (fps 24, jalur render_frame_peta.py, burn-in 07-assembly segmen 05 bersih kecuali mode_uji, wash hilang sejak penuh, mask TEST/banner UJI belum dikunci); gate_aturan gate lima_vonis memanggil cek bersama model_30s.cek_lima_vonis, probe negatif tiap vonis di test_gate_20261227; contoh/fixture fps 24.
- Why: lima vonis sebelumnya tertunda/netral kini terkunci; propagasi ke rules/gate/checklist wilayah lane C.
## [1.16.3] - 2026-12-28

- Who: Kowalski lane C (teks/contoh), paket tanpa-vonis review Opus; Skipper 05:49 WIB "Boleh, lanjutkan proses repo itu".
- What: video-qa-rules skema kanonik 04-08 + furniture_tunggal satu subtitle pada satu waktu; checklist gate aturan diselaraskan.
- Why: teks/contoh basi mengajarkan hal yang sudah digantikan; lima vonis tertunda tidak dikunci.

## [1.16.2] - 2026-12-28

- Who: Kowalski lane A (Gate+Skema), paket tanpa-vonis review Opus disetujui Skipper 2026-12-28 05:37 WIB.
- What: gate_aturan membaca skema kanonik 04 (P0-5/P0-7): gate model 30s hanya zoom kontinu (war/micro tanpa deklarasi 30s lolos, kontinu tanpa deklarasi lengkap FAIL), environment dari environment_overlay terhitung checker (environment_persen deprecated cadangan, beda dari overlay FAIL), banner dari pasukan[].banner.layer1_ref/layer2_ref (banner[].layer1/layer2 deprecated; set banner UJI belum dikunci), subtitle_kartu[] detik tetap satu pada satu waktu (berganti boleh, tumpang tindih FAIL; pemilik burn-in tertunda, netral), deklarasi_warna.subtitle_fill bersarang dibaca, ambang merah satu konstanta bersama gate 04. Semua cek bersama model_30s.py, bukan salinan.
- Why: gate 08 menolak war/micro jujur dan plan sah 04; satu skema kanonik 04-08 di manifest-contract 04.
## [1.16.1] - 2026-12-27

- Who: Kowalski, audit mendalam konflik repo 2026-12-27 (konflik jelas, vonis Skipper sudah ada; renderer lane paralel tidak disentuh).
- What: Gate chip tahun §1O: tahun tetap parchment PASS (termasuk deklarasi bersarang deklarasi_warna), merah tetap FAIL, berganti wajib blip merah, fill hitam FAIL; deklarasi wash rules/checklist/gate docstring bentuk lengkap reveal/giliran/hilang + dunia tint.
- Why: salinan ringkasan/checklist/gate tertinggal dari aturan kanonik §1M/§1O; satu aturan satu rumah.

## [2026-12-27] Audit keputusan sesi (Skipper 20:00)

- Gate model_30s wajib beat peta (tanpa deklarasi FAIL) + gate banner_layer; fixture beat_sah deklarasi kanonik, FAILURES none.



## [2026-12-27] Catatan vonis 1-15 + bug mask QC (Skipper 19:59)

- Video-qa-rules penunjuk gate model_30s/wash_warna canonical §1O/§1M; deklarasi saja bukan PASS piksel temporal.

## [1.16.0] - 2026-12-27

- Wash opsi C [LOCKED Skipper 18:24, canonical home
  environment §1M]: gate wash_warna menolak motif D, tint
  bukan 0,20, border bukan tebal tinta warna area, dan dua
  area tanpa garis temu satu border bersama tinta gelap
  netral; fixture negatif baru test_gate_20261227.

## [1.15.0] - 2026-12-27

- Gate layer_peta §1N [LOCKED Skipper 17:23]: deklarasi_layer
  urutan kanonik base-map..subtitle wajib beat peta, hilang/
  duplikat/asing/tertukar FAIL gate_aturan (satu modul
  layer_peta.py); fixture FAIL/PASS.

## [1.14.0] - 2026-12-27

- Gate label_font §1H (font/ukuran/kelas label/kota 87,
  chip sans FAIL) atas audit prolog v2 Skipper 17:19;
  wash biru laut FAIL wash_warna [17:18 motif D].

## [1.13.0] - 2026-12-27

- Who: Kowalski (lane QC), atas perintah Skipper 2026-12-27
  16:31 WIB soal prolog full cacat: "Perbaiki dong. Buat
  aturan qc juga tentang ini. Jangan sampai lolos qc."
  Tidak push dari lane ini (push digabung koordinator).
- What: empat gate FAIL terukur baru di gate_aturan
  cek_beat_aturan [LOCKED Skipper 2026-12-27 16:31], aturan
  tertulis + skema beat di creator/video-qa-rules.md:
  wash_bentuk (highlight lokasi wash wajib
  highlight_lokasi{jenis:"poligon-polity",
  bentuk_wash:"poligon", sumber Cliopatria, polity};
  elips/skematik/lingkaran FAIL walau lengkap, termasuk
  field lepas bentuk_wash; tanpa wash karena poligon tidak
  ada sah hanya jenis:"tanpa-wash-poligon-tidak-ada"+alasan);
  furniture_tunggal (chip tahun + subtitle tepat 1 per beat,
  furniture_tunggal{chip_tahun:1,subtitle:1} alias
  *_jumlah, tanpa deklarasi/jumlah≠1/entri furniture dobel
  FAIL); sfx_terpasang (sfx{direncanakan:[{cue,detik,file}],
  terpasang:true} atau sfx_alasan_tanpa; kosong tanpa
  alasan/terpasang bukan true/cue tanpa detik/file FAIL);
  transisi_timing_vo (zoom/match-zoom wajib
  {mulai_detik,selesai_detik,vo_mulai_detik,
  vo_selesai_detik} numerik, mulai<selesai, tumpang tindih
  VO, mulai dalam [vo_mulai-0,5, vo_selesai],
  selesai<=vo_selesai+0,5; cut bebas). Fixture
  test_gate_20261227: beat lengkap lolos semua gate, tiap
  gate FAIL+PASS terbukti; run_fixtures beat audit sah
  dilengkapi deklarasi baru.
- Why: cacat prolog P03-P04/P08-P17 (wash elips, furniture
  dobel, SFX belum terpasang, match-zoom lepas timing VO)
  lolos QC karena belum ada gate-nya; kini tidak bisa lolos
  tanpa deklarasi terukur yang benar.

## [1.12.0] - 2026-12-27

- Who: Kowalski, atas aturan Skipper 2026-12-27 15:55 WIB
  (label power/city/river boleh tampil, highlight di wash,
  wash jangan mendekati land/sea). Audit mandiri; Opus kuota
  habis sampai 18:50 WIB — utang review Opus dicatat.
- What: gate_aturan gate baru wash_warna (preflight/audit/
  pixel metadata): beat peta ber-wash/mask wajib
  deklarasi_warna.wash=[{negara,rgb}] per negara wash;
  kosong/bukan rgb/ΔE CIE76 pigmen < 35 terhadap ramp
  darat/sea/inti sungai palet v4 FAIL (environment §1M
  [LOCKED], satu definisi wash_warna.py diimpor bersama gate
  04, salinan di luar repo gagal tertutup NOT MEASURED).
  video-qa-rules + review-checklist + docstring
  preflight/audit menunjuk §1M. Fixture test_gate_20261227:
  Abbasid PASS, dekat sea/land FAIL, tanpa deklarasi/kosong/
  bukan rgb FAIL, label power/city/river tanpa wash PASS.
- Why: pintu QC 08 tidak boleh meloloskan wash menyatu
  land/sea yang gate 04 tolak, dan sebaliknya.

## [1.11.0] - 2026-12-27

- Who: Kowalski (lane C rescan P0 17-21), atas aturan terkunci
  Skipper 2026-12-27. Tidak commit/push dari lane ini.
- What: gate_aturan.py baru dipakai preflight.cek_beat +
  audit_shotplan_qc + pixel_qc metadata: palet v4 §1L sea
  hangat (204,195,169) menolak sea biru (172,199,217)/opsi B;
  api/crossfade/dissolve ERROR bukan WARN; zoom kontinu
  frame_km bukan region->tactical; wash hanya negara VO/area
  event, non-wash sah; inventaris_aset per beat semua kategori
  raw-asset; tile prolog world map; environment <=5%; subtitle
  light; tahun merah saat berganti; landmark/jangkar lokasi;
  kompas world saja; inset/legend kondisional war/micro.
  preflight config parchment/regrading lama tidak dituntut
  lagi (deklarasi lama = ERROR superseded), sea config menerima
  field kontinu/world asal v4. pixel_qc default level kontinu,
  envelope land ramp v4, SEA_BIRU_SUPERSEDED piksel,
  SUBTITLE_HITAM + TAHUN_BUKAN_MERAH piksel, kompas/inset/
  legend terlarang di kontinu. visual_gate legend wash hanya
  bila wash VO/event digambar, legend kondisional war/micro.
  Fixture baru tests/test_gate_20261227.py (FAIL/PASS) dijalankan
  run_fixtures; test_pixel_qc/test_gate_ep2 lama tetap NOT RUN
  (butuh mapstyle/engine v1, bukan PASS).
- Why: gate lama menolak config palet v4 yang benar dan
  meloloskan api/crossfade/wash-semua sebagai WARN (rescan
  2026-12-27 P0 17-21).

## [1.10.0] - 2026-12-27

- Who: Kowalski, atas kunci palet v4 + preventif Skipper
  2026-12-27 15:03 WIB.
- What: preflight gate sea_region tidak lagi mewajibkan sea biru
  (172,199,217 opacity 0,75 + sea D): kini wajib model
  sea-palet-v4-hangat-terkunci-1L, warna/target sea
  [204,195,169] world+region, opacity_wash 0.98, border oval
  tetap tidak ada (environment §1L). Fixture test_gate_ep2
  config sah + cek sea layer diperbarui palet v4; kasus negatif
  sea biru lama tetap ERROR. Catatan jujur: harness
  test_gate_ep2 di layout clone ini gagal pra-ada (mencari
  preflight.py/mapstyle di tests/, warisan layout engine-block)
  sebelum sampai cek sea; unit sea_region diverifikasi manual.
- Why: gate QC tidak boleh memaksa resep yang sudah dicabut.

## [1.9.0] - 2026-12-27

- Who: Kowalski (lane perbaikan P0 review ulang Opus 20261227-opus-review-ulang-preventif-prolog), atas aturan Skipper 2026-12-27. Tidak ada file dihapus, tidak push.
- What: preflight.py aturan beat_api dibalik: world tanpa api adalah keadaan benar (bukan WARN), api menyala di beat/visual/inset mana pun tanpa pengecualian P01a/P12 = WARN beat_api terlarang; kewajiban label api (beat_api_label) dicabut. ukur_ms_frame_efek.py kasus api-berdenyut dicabut, kasus ukur = efek_beat.JENIS persis (16/16). Fixture test_gate_ep2 disesuaikan (beat sah tanpa api, beat rusak api menyala).
- Why: preflight lama mewajibkan api menyala, kebalikan aturan api dihapus semua [LOCKED Skipper 2026-12-27] (P0-2 ulang + P1 ukur).

## [1.8.0] - 2026-12-27

- Who: Kowalski (lane perbaikan gate), review Opus 20261227-opus-review-preventif-prolog, atas aturan Skipper 2026-12-27. Tidak ada file dihapus, tidak push.
- What: preflight --asal-aset-manifest memanggil cek_asal_aset.py (environment §1J) sebagai gate asal_aset ERROR (review Opus 2026-12-27 P1-4); checker asal-aset bukan lagi yatim. Fixture integrasi di environment run_fixtures_asal_aset.py.
- Why: checker/gate tidak boleh meloloskan insiden plain-tier atau api yang sudah dihapus Skipper.

## [1.7.0] - 2026-12-26

- Integrasi lane G: lane C dan lane D sama-sama 1.6.0;
  gabungan dicatat 1.7.0, isi kedua lane dipertahankan
  (entri C lalu entri D di bawah).
- Who: Kowalski (lane C2) + Opus review, Skipper order 2026-12-26 23:05-23:06 WIB (loop review-perbaiki).
- What: pixel_qc furniture lock: scale_bar forbidden, compass world-only, banner world-only, inset/legend conditional-declared, region/tactical LEVEL_SUPERSEDED; preflight accepts world-only/alias config forms (legacy colour locks kept); audit_shotplan_qc LOCKED vs TEST status, TEST WARN never holds, panel<480 WARN pending, tactical superseded ERROR; cek_qc_log pixel-only coverage --final NOT MEASURED + mapstyle-absent fallback; runner prints inventory tests NOT RUN + audit/cek probes.
- Why: correct frames FAILed and [TEST] held gates (Opus review lane C). Minor bump: gate behaviour tightened to locked rules, [TEST] stays [TEST pending Skipper].

- Who: Kowalski (lane D2), Opus gate review 612bd25, Skipper
  loop order 2026-12-26 23:05 WIB (no file deleted).
- What: preflight aligned with environment §1A — _shot_level
  honours declared zoom.jenis/frame_km and derives war at the
  locked 350 km frame (was 150 km, war-350 read as kontinu);
  camp_region now runs on kontinu (was dead on deleted region
  level); war/micro inset absence is no longer ERROR (inset+
  legend conditional brief after cut then fade §1A, permanent
  inset ERROR, undeclared sifat WARN). G-SHOT bukti:
  --gshot-manifest/--gshot-bukti pair verified via
  shotplan_check --cek-bukti, required on --final ep2+.
  Runtime NOT MEASURED in v2 clone: preflight still imports
  mapstyle.* which is absent here (known engine inventory gap);
  syntax-compiled only.
- Why: preflight contradicted the newer §1A lock and never
  called the shot-plan gate. Minor: gate alignment + bukti.

## [1.5.0] - 2026-12-26

- Who: Kowalski (subagent lane shot-plan gate), Opus pre-render
  gate review, Skipper approved 2026-12-26 21:48 WIB.
- What: preflight aligned with current rules: shield model
  ...-ring-emas-city-pin (no-ring model rejected, event_ring emas
  stays), zoom_kontinu_terkunci war350/micro20 replaces
  lima_level region2000/tactical1000 demand (legacy config/level
  ERROR superseded), inset keymap war/micro, banner wording §1A.
  Test config/probes aligned. NOTE: test_gate_ep2.py was already
  unrunnable in this clone before this change (preflight path +
  mapstyle legacy deps absent); not claimed passing.
- Why: preflight demanded both no-ring and gold event ring, and
  deleted region/tactical categories.

## [1.4.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:21 WIB ("Oke coba pecah dulu" — split engine v1 per v2 stage).
- What: 18 engine v1 Python files moved into this skill
  (creator/scripts/, tests in tests/): accept_region_v17.py, audit_routes.py, audit_shotplan_qc.py, buat_contact_sheet_rel.py, build_asset_tree.py, bukti_efek_blok21.py, bukti_perf_layers.py, cek_qc_log.py, compare_frames.py, fallback_baghdad_1258.py, panel_gate.py, pixel_qc.py, preflight.py, qa_sea_as_land.py, test_gate_ep2.py, test_pixel_qc.py, ukur_ms_frame_efek.py, visual_gate.py. Byte-identical
  copies from the v1 working tree (sha256 verified); no behaviour
  changed. Full split map: skill/00-tools/ENGINE-MAP.md.
- Why: engine v1 was one block per episode; v2 is split per stage
  01-08, so each module now lives with the skill that owns its
  rules. Minor bump: new scripts added, no rule meaning changed.

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## [1.3.2] - 2026-12-25

- Who: Kowalski (lane C), Opus full-repo review fix steps 6+7, on Skipper's order.
- What: Region/tactical retirement [LOCKED] in superseded; Rel + loudness deduped to pointers; [TEST] gate header aligned.
- Why: close false-green gates, one rule one home, stale text/pointers; taste decisions stay pending Skipper. Patch bump: gate honesty/pointers, no rule meaning changed.

## [1.3.1] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's approval 2026-12-25.
- What: Added `README.md`, `result/` (with `result/README.md`) and
  this `CHANGELOG.md`; bumped `VERSION` 1.3.0 -> 1.3.1
  (patch). No skill rule changed.
- Why: Repository-wide result/README/changelog structure approved
  by Skipper 2026-12-25, so every skill documents itself, stores its
  results under one naming rule, and records its own history.

## [1.3.0] - before 2026-12-25 (baseline)

- Who: not recorded here; this changelog starts 2026-12-25. See git
  history for earlier authorship.
- What: Version current when this changelog was introduced.
- Why: Baseline entry, so `VERSION` can be checked against this
  file from the start.
