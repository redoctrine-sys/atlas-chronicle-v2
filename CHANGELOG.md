# Changelog — repository root

## 2027-01-01: warp Bilinear, cadangan aset episode 1

- Who: Kowalski auto, perintah Skipper/Code 22:33 WIB.
- Banding frame zoom B19-04 frame ke-36 sama: Bilinear 41,2 dtk/36
  frame, Lanczos 47,1 dtk/36 frame; beda piksel rata-rata 0,696,
  piksel beda >10 hanya 0,06%; mata: tidak terbedakan pada crop
  tengah berdampingan. Keputusan: Bilinear dipakai (321dc492),
  render penuh Lanczos per frame terlalu lambat.
- Cadangan aset episode 1 belum di repo: arsip
  `~/workspace/recreate-eps1-auto/cadangan-aset-eps1.tar`
  (881 file, 1,2 GB, sha256
  d65395ccfb18795e6b8137fb4735214a38b558c007375e94a886d2d0acfa384f),
  daftar `cadangan-aset-eps1-daftar.txt` di folder sama. Pointer
  ini penunjuknya; arsip belum diunggah ke repo/titipan.
- Pratinjau 191 beat peta sesudah wash dimajukan (5891baae):
  0 gagal, 0 warn.

## 2027-01-01: penunjuk cadangan di atlas-titipan

- Who: Claude Sonnet 5.6; diminta user 2027-01-01: "Kenapa ga di push du atlas titipan dimana muse bisa akses dan mention aja di repo".
- What: MULAI-DI-SINI.md menunjuk cabang `claude/cadangan-20270101` di atlas-titipan (commit 87fc30c).
- Why: hasil kerja sesi lama hanya ada di folder sementara satu PC.
- Cara: bandingkan isi worktree lama dengan riwayat main dan titipan; yang belum ada di keduanya disalin, tanpa PNG panel peta.
- Periksa: `git ls-remote https://github.com/redoctrine-sys/atlas-titipan claude/cadangan-20270101`.
- Status: UJI.
- Belum: PNG panel peta (sekitar 1,7 GB) hanya ada di PC pemilik; isi cadangan belum dipilah.

## 2027-01-01: sisa audit E30 di asset_manifest

- Who: Claude Sonnet 5.6.
- What: skill/03-raw-asset/asset_manifest.py `--daftar` menolak path di luar folder juga bila berpemisah backslash.
- Why: sisa audit E30.

## 2026-12-31: aturan dan daftar per episode untuk buat_blok

- Who: Claude Sonnet 5.6; diminta user 2026-12-31.
- What: CHECKLIST-EPISODE-BARU.md bagian baru: aturan produksi blok dan 20 hal yang diganti per episode.
- Why: Muse akan memproduksi (ulang) episode dari repo ini.

## [2026-12-30] block-result menjadi 09-block-result, tiga folder status

- Who: Kowalski, perintah Skipper 2026-12-30 19:54 WIB: "edit block result menjadi 09. Block result dan update readmenya. Intinya itu adalah tempat untuk mengirim hasil render yang sudah dikunci"; tambahan Skipper: folder uji, blok-final, episode-final.
- What: `skill/block-result/` diganti nama `skill/09-block-result/` (git mv) sesudah tahap 08-qc; di dalamnya `uji/` (klip UJI/test), `blok-final/` (blok terkunci), `episode-final/` (episode final terkunci), tiap folder README aturan masuk. Isi lama (klip prolog 30s UJI v0.1.1 + contact sheet) pindah ke `uji/`; blok-final dan episode-final mulai kosong. Rujukan aktif diperbarui: README root, .gitignore, .gitattributes (LFS), scripts/check_ownership.py (folder + binary hanya di tiga subfolder itu), skill/03-raw-asset/README.md (kategori eksplorasi no. 9 tetap), environment-rules.md. Entri changelog lama yang menyebut path lama adalah riwayat, tidak diubah.
- Why: rak hasil render bernomor mengikuti tahap 01–08 dan status hasil terbaca dari foldernya; yang belum dikunci tidak tercampur yang final.

## [2026-12-30] Jalan di Windows, bahan blok 6, perapian

- Who: Claude Sonnet 5.6, Skipper 2026-12-30: "oke boleh" (atas usul perbaikan dan perapian dari analisis repo).
- What: `.gitattributes` menetapkan akhir baris LF dan tidak mengubah isi `result/`; semua baca/tulis teks menyebut utf-8, anak Python dipanggil `-X utf8`, keluaran skrip dipaksa utf-8; jalur di laporan memakai `/`; uji symlink dilewati bila mesin menolak. Bahan blok 6 (panel peta, mask, shot plan, vo-manifest, still UJI) masuk `result/`. `requirements.txt` baru. Nomor CHANGELOG dobel diberi akhiran `+2`.
- Why: di Windows 20 dari 100 berkas uji gagal; blok 6 tidak bisa diulang dari repo.
- Sisa: data-sheets menemukan satu gambar gulungan berpinggir magenta di `result/` (menghapus butuh vonis Skipper); uji video-qa TIDAK DIUKUR tanpa DejaVuSans; belum diuji di Linux sesudah perubahan ini.

## [2026-12-29] Alur kerja ikut dicatat, tidak hanya hasilnya

- Who: Claude (sesi cloud), Skipper 2026-12-29 17:17 WIB: "jangan lupa setiap flowmu dicatat dan dipush ya, seperti permintaan pasukan mongol ini".
- What: `asset-manifest-contract.md` "Meminta atau mengganti aset lewat agent lain" (tujuh langkah, daftar periksa, contoh banner Mongol dengan teks permintaan asli dan statusnya); MULAI-DI-SINI: meminta suara dan data peta mentah, repo titipan, "Mengirim paket ke main", bukti hasil bisa diulang; tabel "Sedang dikerjakan di luar repo" diperbarui. Paket tanpa catatan alur dikembalikan ke pembuatnya.
- Why: alurnya hanya ada di percakapan, jadi agent lain tidak bisa mengulanginya.
- Tests: `test_perintah_dokumen.py`, `test_angka_tampilan.py`, `--cek-catatan`, dan seluruh tes. Tidak ada kode, aset, atau aturan terkunci yang berubah.

## [2026-12-29] Setiap pekerjaan dicatat dan bisa diulang

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:11 WIB: "Jadi walaupun muse yang mengerjakan. Harusnya tetap bisa di record"; 16:20 WIB: "Selalu record dan update repo sehingga nanti agent lain seperti muse bisa recreafe video dengan kualitas yang sama untuk episode lainnya juga" dan "Boleh langsung push".
- What: `asset_manifest.py` `--daftar` dan `--cek-catatan`, daftar aset sebelum aturan (3068), kontrak "Catatan kerja"; MULAI-DI-SINI: urutan blok baru untuk episode mana pun, "Catat setiap pekerjaan", cara meminta pekerjaan ke agent lain; tabel "Sedang dikerjakan di luar repo" di MANIFEST-DATA-LUAR; petunjuk basi dibetulkan (naskah v2.10/v2.9, enam pihak UJI, scipy wajib, suara Helio tidak disebut).
- Why: hasil kerja Muse masuk tanpa prompt, setelan, atau versi, jadi tidak bisa dibuat ulang.
- Tests: `test_catatan_kerja.py` (aset tanpa catatan ditolak, dengan catatan lulus), `test_perintah_dokumen.py`, `test_angka_tampilan.py`; seluruh tes dibandingkan dengan sebelum perubahan.

## [2026-12-29] Perbaikan tanpa vonis dari review Opus

- Who: Claude Sonnet, perintah Skipper 2026-12-29 03:31 WIB: "Terapkan perbaikan tanpa vonis, review Sonnet sekali, lalu push". Lane ini tanpa commit/push.
- What: `render_frame_peta.py --kode`; data Rel Timeline per episode + cek lintas episode; `tulis_segments.py`; `preflight.py --plan`; kejujuran gate 04; bukti G-SHOT mengikat input; periode flag per episode; checklist menolak PASS ketikan; perintah MULAI/README; fixture e2e jalur sah. Daftar tahan menunggu vonis: `CHECKLIST-EPISODE-BARU.md`.
- Why: rantai putus sesudah adapter dan ada lolos palsu lintas episode.
- Tests: tercatat per skill; kegagalan lama disebut di laporan lane.

## [2026-12-28] Gabung panah-contact/flag/troop + sisa aset 11-19 + masukan Opus

- Who: Kowalski, vonis Skipper 2026-12-28 persis: "Aku mau tidur habis ini. Nanti jika ada masukan opus. Kamu terapkan. Dan minta review sekali hasilnya ke sonnet lalu push". Masukan Opus analisa shotplan-vs-rawasset 2026-12-28; hanya rekomendasi tanpa vonis mata yang diterapkan, sisanya tertunda tercatat.
- What: dua paket Sonnet digabung manual di atas fc7bc62 (konflik CHANGELOG/VERSION/shotplan/adapter/renderer/checklist/registri diselesaikan, ID registri sisa aad->aag, butir checklist 42-45); Opus rek.1-7+9: gate jujur kemampuan_renderer, field [TEST] hook/janji/aksi_cerita/payoff, jangkar kosong + pemicu ambigu WARN, contoh prolog v2.9 UJI, padanan kode still, MULAI-DI-SINI. Rek.8 (pindah data Baghdad) tidak dikerjakan: paling berisiko mengubah hasil kata Opus.
- Why: gate tidak lagi meloloskan aksi tak tergambar; hook/payoff masuk tanpa skor/rehook.
- Tests: test_kemampuan_renderer, test_sisa_aset, test_checklist_pra_tampil PASS; kegagalan lama disebut terbuka.

## [2026-12-28] Sisa aset kategori 11-19 diterapkan ke jalur produksi

- Who: Claude Sonnet, vonis Skipper 2026-12-28 20:27 WIB persis: "Untuknsisa asset. Aku minta sonnet terapkan saja sesuai rekomendasinya. Pastikan ukuran dari asset yang berupa icon seperti ship itu proporsional terhadsp frame. Dan juga aturan rel timeleine sebagai pembuka block dengan model transisi sama dengan ketika prolog." Tanpa commit/push.
- What: modul pakai panah-gerak/ship/shield/troop/rel-blok/still + ikon_proporsi.py; gate 04, adapter, renderer; pembuka blok Rel Timeline; still fullscreen; typography satu rumah; pin-api tetap tombstone (tidak diubah).
- Why: aturan pakai ditegakkan di produksi, bukan hanya tertulis. Angka ukuran [TEST] sampai vonis mata Skipper.

## [2026-12-28] block-result jadi kategori eksplorasi raw asset no. 9

- Who: Kowalski, vonis Skipper 2026-12-28 20:10 WIB persis: "Skills/block result ini jadikan no 9". Tanpa push.
- What: daftar eksplorasi raw asset bernomor 1–19 dicatat di `skill/03-raw-asset/README.md` (satu rumah daftar): block-result masuk no. 9 sesudah kepung (8), panah-contact geser 9→10 (sudah dieksplorasi sebagai no. 9 lama, tidak diulang), panah-gerak 11, pin-api 12, rel-thumbnail 13, rel-timeline 14, shield 15, ship 16, still 17, troop 18, typography 19. Penunjuk ditambah di `skill/block-result/README.md` dan README root.
- Why: urutan eksplorasi berikutnya jelas tertulis, bukan hanya di chat. Nomor ini urutan eksplorasi saja: block-result tetap rak root skill (output klip bukti), bukan folder tahap 03 dan tidak masuk inventaris 18 kategori shot-plan.

## [2026-12-28] Daftar izin flag, tutup flag mentah, batas ukuran troop

- Who: Sonnet, vonis Skipper 2026-12-28 20:23 WIB persis: "Oke minta sonnet terapkan. Lalu buat aturan ukuran troop di war and micro ukuran troop maksimal 2 kali ukuran kastil di war. Dan maksimal 0.8 ukuran kastil di micro map". Tanpa commit/push.
- What: flag_izin di gate 04/adapter/renderer/08; troop war <= 2,0x dan micro <= 0,8x kastil; registri aae/aaf, checklist 43-44.
- Why: flag anakronistik/mentah bisa masuk frame; ukuran troop belum berbatas.

## [2026-12-28] Tanda contact pedang silang masuk renderer

- Who: Sonnet, vonis Skipper 2026-12-28 20:07 WIB persis: "Oke. Minya sonnet terapkan ini dan saran penerapan flag". Tanpa commit/push.
- What: contact_pakai di gate 04/adapter/renderer; X merah engine lama gagal jelas; registri aad, checklist 42.
- Why: aset terkunci belum terpakai; ukuran, armada laut, lapisan menunggu vonis Skipper.

## [2026-12-28] Selidik 6 mask beda: versi Pillow, pin reproduce

- Who: Kowalski, vonis Skipper 2026-12-28 19:52 WIB persis: "Selidik dan perbaiki dong". Tanpa push.
- What: 6 mask beda uji HOME kosong = rasterisasi poligon Pillow 13.0.0 venv vs 10.2.0 pembuat mask repo (koordinat/globe/RNG identik, beda 1 px kanvas 2x latin/mongol/teutonic); `buat_mask_wilayah.py` pin numpy 1.26.4 + Pillow 10.2.0 fail-closed, versi tercatat metadata, jalan ulang = 24/24 identik oid LFS; MANIFEST-DATA-LUAR + environment 6.33.2.
- Why: reproduce mask byte-identik butuh versi library yang sama; selisih tidak lagi misteri.

## [2026-12-28] Fetch data luar sungguhan + uji HOME kosong

- Who: Kowalski, izin Skipper 2026-12-28 19:45 WIB persis: "Aku izinkan". Tanpa push.
- What: `fetch_data_luar.py --izinkan-unduh --tile 4/0-15/2-11` ke HOME kosong `~/workspace/uji-home-kosong-data-luar-20261228` exit 0 (160 tile sha gabungan sama meta repo, NE land/rivers, Cliopatria; road BELUM ADA); provenance tercatat; panel world + sungai identik sha repo; mask 24 terbangun, 18 identik oid LFS, 6 beda (latin/mongol/teutonic) dicatat jujur di MANIFEST-DATA-LUAR.
- Why: bukti fetch nyata + panel/mask dari clone bersih, penutup sebagian blocker 2 review Sonnet.

## [2026-12-28] Gate Robinson ditolak + script fetch data luar

- Who: Kowalski, vonis Skipper 2026-12-28 19:41 WIB persis: "Lah? Perbaiki dong". Tanpa push.
- What: panel `robinson1920` ditolak gate 04, adapter, renderer, QC 08 (termasuk semua-Robinson/panel tunggal; Mercator satu-satunya proyeksi panel); `fetch_data_luar.py` + tes (default nol unduhan exit 2, unduh hanya `--izinkan-unduh`, tile DEM set eksplisit, provenance sha256/atribusi, zip traversal ditolak, road BELUM ADA tidak diunduh); MANIFEST-DATA-LUAR diperbarui URL terverifikasi.
- Why: Robinson superseded world DEM Mercator tetapi gate masih menerimanya terdeklarasi; manifest data luar belum punya script ambil.

## [2026-12-28] Checklist episode baru + manifest data luar (blocker 2+5 review Sonnet episode berbeda)

- Who: Kowalski subagent, tugas blocker 2+5 laporan `20261228-review-sonnet-repo-cukup-detail-agent-episode-berbeda.md`; tanpa commit/push.
- What: `CHECKLIST-EPISODE-BARU.md` (PARTIES, alias, tahun mask, road, daftar kota, `data_blok`, collage Rel, thumbnail, leksikon, periode flag; contoh celah Venice) dan `MANIFEST-DATA-LUAR.md` (tile DEM Terrarium, NE land/rivers, Cliopatria, road builder BELUM ADA; URL/sha/lisensi hanya yang terbukti dari repo) di root, ditunjuk dari README root (ownership map + entry point). Root dipilih karena `reference/` hanya kartu sumber/temuan, bukan daftar produksi.
- Why: episode berbeda belum bisa diproduksi agent baru — data pihak/mask/road/gate masih khusus Baghdad dan data luar repo belum terinventaris satu tempat.

## [2026-12-28] Perbaiki review Sonnet raw1-5 lane A (tanpa push)

- Who: Kowalski lane A, review Sonnet 5 kategori raw asset main 2f541d0, vonis Skipper 2026-12-28 18:42 WIB "Perbaiki".
- What: X1 lisensi frasa kata utuh (limited bukan MIT) + fixture negatif, X2 "belum terkunci" bukan locked (asset_manifest + kontrak); B2 gate banner check_layers anti-tabrakan kain, B5 checklist set gemini-detail terhapus dibersihkan; B4/C1 coa_id+sumber_coa cocok PARTIES shield_flag_coa di gate 04/adapter/renderer/jejak; D1 T3/P3/A3 ditolak gate data-sheets + renderer panel guard mati, fixture GOOD scroll; P1/E1 ukuran pin sheet superseded satu ukuran aktif 58/30/28/22; P2 anchor/capital icon mati dihapus shield+scene kit. Versi banner 1.19.5 coa 1.2.2 shield 1.4.3 data-sheets 4.13.1 environment 6.32.1 city-pin 1.6.1 story-and-shots 2.16.11 motion 1.18.7 scene 1.11.2 video-qa 1.19.12; registri yy checklist 38.
- Why: aturan terkunci belum dijalankan gate/renderer dan aturan lama hidup berdampingan aturan baru.

## [2026-12-28] Lima vonis terkunci (lane A: README/reference/04-shot-plan)

- Who: Kowalski lane A, paket lima vonis; Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu".
- What: README entry point menyatakan kelima vonis terkunci (FPS 24 ep2+; jalur renderer sah ep2+ render_frame_peta.py, engine v1 riwayat/ep1 saja; burn-in subtitle assembly 07, segmen 05 bersih kecuali pratinjau UJI; wash hilang sejak wash penuh; mask TEST + banner UJI belum dikunci) menggantikan teks vonis tertunda; block-result menunjuk jalur sah + FPS 24. Propagasi gate/skema/contoh di 04-shot-plan story-and-shots 2.14.4 (lihat changelog skill itu). Entri lama yang menyebut tertunda adalah riwayat, tidak diubah.
- Why: review Opus 2026-12-27 P0-2 dan lima vonis tertunda selesai divonis Skipper.

## [2026-12-28] Entry point + bersih-bersih teks Lane C (paket tanpa-vonis)

- Who: Kowalski Lane C, persetujuan Skipper 2026-12-28 05:49 WIB; tanpa commit/push/hapus/unduh.
- What: README root entry point netral (git lfs pull, perintah yang ada, urutan QC; jalur renderer sah tetap vonis tertunda), angka 29 skills + 00-tools ENGINE-MAP, ownership tanpa icons/tokens+textures/frames; block-result daftar tiru/jangan tiru kanonik §1O; run_e2e_fixture 17 manifest + base world palet v4.
- Why: review Opus §3/P2 — agent baru tidak menemukan pintu masuk dan perintah.
## [2026-12-27] Audit keputusan sesi lanjutan (Skipper 20:00)

- Format aset dua bubble + pengecualian MP4 block-result di README root; classifier UJI=test; schema/gate banner dua layer di 04; guard script banner lama; blok_renderer ditandai bukan jalur model 30s.


## [2026-12-27] skill/block-result/ shelf (Skipper 19:32–19:33)

- Who: Kowalski, on Skipper's order.
- What: new `skill/block-result/` folder at the skill root for
  rendered block proof clips + contact sheets (result shelf, not a
  stage, holds no rules). First entry: Baghdad prologue 30-second
  proof clip (UJI) + its contact sheet, Git LFS. Ownership checker
  and `.gitattributes` updated to allow binaries there; root README
  structure tree updated.
- Why: Skipper ordered the 30-second prologue clip uploaded as a
  block result, in a folder named block-result at the root of
  `skill/`, not inside a stage skill.

## [2026-12-27] Pembersihan aturan bertentangan (Skipper 18:28)

- Audit semua skill: motif D sudah hanya disebut digantikan,
  tetapi pendahulunya masih aktif — T5/§1F wash dosis +1/
  gradasi/peak/fill/celah, color/vfx/keyframe/classification/
  checklist menunjuk model lama, skema deklarasi wash basi
  {negara,rgb} + klaim Abbasid biru PASS, tier crossfade,
  CATALOG konflik zoom belum diputuskan, animasi alpha peak/
  fill, densitas lord/vassal, sungai di bawah wash di
  blok_renderer.
- Bersih: semua ditandai SUPERSEDED oleh §1M opsi C / zoom
  kontinu, satu rumah kanonik environment §1M+§1N; skema
  deklarasi lengkap model/tint/border/garis_temu; alpha wash
  tint rata 0,20; sungai di atas wash; script legacy diberi
  guard provenance. Biru Abbasid shield/troop tetap sah,
  bukan wash. Vassal/disputed opsi C belum diputuskan
  Skipper — tidak dikarang.
- Gate: field wash lama dosis/peak/fill/gradasi/celah/
  densitas/opacity FAIL wash_warna + fixture negatif.

## 2026-12-27 — Paket P0 rescan semua skill (Skipper 15:18 WIB)

- Who: Kowalski, Skipper approved Kowalski recommendation +
  P1 decisions: red year only when year changes; Rel exempt
  from palette v4 (own locked parchment); card/label shield
  uses locked CoA, never redrawn.
- What: measurable gates (frame_km mandatory, environment
  overlay <=5% measured worst frame, light subtitle / red
  year-on-change colour checks, declared terrain landmark
  per zoom level, raw-asset inventory schema +
  episode-material class); engine cleaned of fire, black
  subtitle, crop-zoom, region/tactical categories, wash-all;
  preflight/pixel_qc reversed to locked palette v4 and
  wash-only-event. Fixtures prove FAIL/PASS per lane.
- Review: Opus quota exhausted until 18:50 WIB; independent
  audit only, Opus review owed.

## 2026-12-26 — 00-tools Opus fix-review corrections (lane B loop round 2)

- Who: Kowalski, applying Opus fix-review findings, on
  Skipper's order 2026-12-26 23:05 WIB.
- What: ENGINE-MAP — migration needs Skipper's explicit
  decision, not just a passing proof; Files column honestly
  described (sums 119, mixed 25/26 Dec rows, 98 recorded + 8
  inferred BELUM VERIFIED); specific-asset row 14/banner 7;
  live-dependency files separated from superseded experiments;
  diverged-copy list extended; open outside-lane items listed
  (executor/pin denial, e2e fixture, root README staleness,
  hardcoded clone paths, scene layout-rules, map home). TOOLS
  — NumPy/OpenCV/Shapely rows corrected from imports
  (rel-timeline out, shield in, sheet scripts in), 07 NumPy +
  efek_assembly, motion FFmpeg, agy scoped to banner-label at
  measured 1.6.4, Need column no longer mixes install status.
  This corrects the previous entry's "snapshot" and "corrected
  from real imports" overclaims. Revert: this commit.

## 2026-12-26 — 00-tools Opus review fixes (lane B loop)

- Who: Kowalski, applying Opus review findings, on Skipper's
  order 2026-12-26 23:05 WIB (loop review Opus per skill,
  fix, review the fix). Raw review:
  `your_files/loop-malam-20261227/lane-b-opus-00-tools-review.md`
  (outside repo).
- What: ENGINE-MAP now states STATUS inventory/not canonical,
  pinned v1 stays executor, copies not called; counts labelled
  2026-12-25 snapshot with 2026-12-26 measured counts; missing
  modules (`sym16`, `symbols`, `micro_dot`, `kota_region`,
  `mapstyle`, `render_peta_regional_uji90`) recorded so a path
  adapter is not claimed sufficient; re-entered
  `build_region16`/`build_tactical16` marked defect/do-not-call
  (no file deleted in this loop; re-deletion awaits Skipper);
  compass/scale-bar lock and duplicate script pairs recorded
  as adjustments. TOOLS: dependency map corrected from real
  imports (Pillow checker exceptions, scene/motion/effects,
  06/07/08 engine code, Shapely scope incl. venv gap, OpenCV
  direct importers), ship code removed from skill column,
  Cormorant SC + Italianno font rows and Antigravity CLI row
  added, FFmpeg/Pillow Required-for-mode, system-vs-venv
  versions noted. 00-tools README points at ENGINE-MAP.
- Why: the map read as canonical/runnable and the tool list
  understated real dependencies — both could send production
  to the wrong engine. Revert: this commit.

## 2026-12-26 — cleanup superseded/unselected, castle renamed city-pin, round pin + banner-nama entered

- Who: Kowalski, on Skipper's orders 2026-12-26 17:18 WIB
  ("Oke bersihkan. Yang belum masuk repo di push") and 17:19 WIB
  ("ganti nama castle jadi city pin").
- What: deleted superseded/unselected result files + MANIFEST
  entries: shield 39, troop 4, castle denah 1, panah-contact 1,
  pin-api 1, banner-label 129 (+3 old renderer scripts); kept
  only locked sets. Typography deleted nothing: Alegreya
  (T-01..T-04) + licence + acanthus divider (T-18) are still
  referenced by active locked rules, kept with corrected
  MANIFEST status. Folder castle/ renamed city-pin/ (checker,
  root/raw READMEs updated; history keeps the old name); round
  generative city pin alpha (besar gold ring/sedang/kecil) +
  proof sheet entered [LOCKED Skipper 2026-12-26]; 3 banner-nama
  candidate sheets entered [UNSELECTED — awaiting verdict].
  Still, rel-timeline still-cards, footage-finder candidates,
  data-sheets and environment maps untouched.
- Why: one locked model per folder, no stacked superseded sets;
  what had not entered the repo is now in it, unjudged material
  labelled unjudged.

## 2026-12-26 — terrain deleted, base-map rule rehomed

- Who: Kowalski, on Skipper's order 2026-12-26 13:53 WIB
  ("Hapus").
- What: `skill/03-raw-asset/terrain/` deleted whole (14 files,
  no result images; MANIFEST empty). Locked rule moved
  unchanged first: terrain = base map only, no added
  trees/mountains [LOCKED Skipper 2026-12-26 12:49 WIB], now
  canonical environment §1C; glyph terrain [REJECTED Skipper
  2026-12-26] and pine-tree-logo prohibition recorded there
  and in environment superseded; compass/scale bar stay with
  environment furniture §1A, final form [TEST pending
  Skipper]. Deleted code (glyph_terrain, frame_peta,
  peta_region, kota_kecil_region) is git history at a8933f5.
  Ownership checker, root/raw READMEs, TOOLS, ENGINE-MAP and
  the shield catalog I11 pointer updated.
- Why: the folder held only rejected glyph code and a rule
  whose home is the base map in environment; one rule, one
  home.
## 2026-12-26 — textures-frames deleted, locked surfaces rehomed

- Who: Kowalski, on Skipper's order 2026-12-26 13:51 WIB
  ("Hapus aja deh ini texture frames").
- What: `skill/03-raw-asset/textures-frames/` deleted whole.
  Locked material moved unchanged first: T2a parchment + T2b
  wash canonical in rel-thumbnail (copies already hash-identical
  in rel-thumbnail/rel-timeline), T2 Rel Fullscreen background
  rule + 7 files to rel-timeline, T1/T3/T5/T6/T10 rules + 2 T5
  wash references to environment, T7/T8/T9 plaque rules to
  typography. Its 16 creator scripts were byte-identical
  duplicates in environment/typography/data-sheets/scene/effects
  (frame_furniture differed only in one asset filename, scene
  copy kept). 11 schematic [UNSELECTED] candidates and the T1
  hybrid-C test parchment deleted with the folder. Ownership
  checker, root/raw READMEs, TOOLS and pointers updated.
- Why: the folder overlapped rel-thumbnail/rel-timeline/
  environment; one rule, one home.

Root-level changes only (README, structure). Skill changes
live in each skill's own `CHANGELOG.md`. Every entry records the
date, who changed it, what changed, and why.

## 2026-12-25 — raw-asset migrated files move assets/ -> result/

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:32 WIB.
- What: 384 migrated asset files across 7 raw-asset skills moved
  from `assets/` into the owning skill's `result/` (names and
  subfolders unchanged); raw-asset `support/` -> `creator/support/`,
  `tests/` -> `review-qc/tests/`, so each raw-asset skill's folders
  are only `creator/`, `result/`, `review-qc/`. Root README ownership
  map, `.gitattributes` LFS pattern, ownership checker (binary home
  + raw structure rule) and fixtures updated to the new paths.
- Why: migrated material belongs in `result/`; a separate `assets/`
  folder broke the creator/result/review-qc structure.

## 2026-12-25 — visual deepening tools installed

- Who: Kowalski (agent lane), Skipper order 2026-12-25 20:48 WIB.
- What: skill/00-tools/TOOLS.md rows updated — OpenCV, colorgram,
  ImageHash installed in visual venv, tesseract system package;
  reference-deconstructor measure scripts wired to them (0.7.0).
- Why: deepen visual style breakdown beyond histogram.

## 2026-12-25 — episode assets enter; ownership per rule item

- Who: Kowalski (lane C), Opus full-repo review fix steps 6+7.
- What: Root + stage/skill READMEs: episode assets enter under
  their owning skill (Skipper 2026-12-25 17:05); unreleased
  MP4/VO + credentials still never enter. Reference shelf
  README pointers fixed one level. check_ownership duplicate
  detection is per rule sentence (wrapped lines joined), not
  per physical line; fixtures 10/10.
- Why: README ban contradicted the 17:05 decision; duplicate
  rules re-wrapped in a second home passed the old checker.

## 2026-12-25 — skill references/ folders renamed to support/

- Who: Kowalski, on Skipper's approval (2026-12-25 18:14 WIB,
  "Boleh rename").
- What: All 47 `references/` folders inside `skill/` renamed to
  `support/` (111 files); every path pointer updated (83 text
  files). Root `reference/` untouched. Ownership checker now
  FAILs a `references/` folder inside `skill/`, with a
  break-one-thing fixture.
- Why: `references/` inside every skill was confused with root
  `reference/` (episode reference shelves); supporting documents
  are support, not references.

## 2026-12-25 — external-name exception to the naming rule

- Who: Kowalski, on Skipper's ruling (2026-12-25 18:06 WIB).
- What: Root README naming section gains the external-name
  exception: files from an external source/repository with
  prescribed naming under their licence/credit (Alegreya fonts,
  Cliopatria, Natural Earth, …) keep their original names, are
  marked `"external-name": true` in their asset MANIFEST.json,
  and must not be renamed to fit the rule. Note for the running
  asset-rename lane: `NOTE-external-name-exception.md`.
- Why: Skipper ruled naming may skip the rule when the source
  prescribes its own naming for credit.

## 2026-12-25 — ownership map + cross-folder checker

- Who: Kowalski, on Skipper's explicit approval (2026-12-25
  18:04 WIB, "Lanjut terapkan di repo v2").
- What: Ownership map added to root README (one kind of material,
  one home; similar-boundary rulings raw-asset/video-creator,
  shot-plan/sync, reference/skill, typography/sync/assembly,
  audio/assembly). `scripts/check_ownership.py` enforces it:
  duplicate rule lines across two skills' `creator/*-rules.md`
  FAIL, wrong-room files FAIL (unknown stage/skill/top-level,
  binary assets outside raw-asset `assets/`, rules outside
  `creator/`, reference cards/findings off their shelves,
  incomplete skill folders). Break-one-thing fixtures in
  `scripts/tests/run_fixtures.py` (8/8 pass). Checker on the
  current repo: PASS.
- Why: Skipper asked how wrong-foldering is prevented now that
  the repo is structured; map + machine check + naming the home
  before material enters.

## 2026-12-25 — skill/00-tools/ simplified to a list

- Who: Kowalski, on Skipper's order (2026-12-25 17:59 WIB).
- What: Removed `result/`, `VERSION`, and `CHANGELOG.md` from
  `skill/00-tools/`; the folder now holds only a short `README.md`
  and `TOOLS.md`, the list of tools used and the stage/skill each
  is used at. Root README pointer updated. List content unchanged.
- Why: Skipper: the tools folder needs no result/version/changelog
  machinery — it is only a list of which tools are used where.
  Tool-list changes are logged here in the root changelog again,
  superseding the note in the entry below.

## 2026-12-25 — TOOLS.md moved to skill/00-tools/

- Who: Kowalski, on Skipper's order (2026-12-25 17:38 WIB).
- What: Install list moved from root `TOOLS.md` to
  `skill/00-tools/TOOLS.md`, with `README.md`, `result/`,
  `CHANGELOG.md` and `VERSION` 0.1.0 in that folder; root README
  pointer and structure tree updated. List content unchanged.
- Why: Skipper asked for the tool list inside the skill root as
  `00-tools`, before the production stages, instead of a loose
  root file. Further tool-list changes are logged in
  `skill/00-tools/CHANGELOG.md`, not here.

## 2026-12-25 — TOOLS.md added

- Who: Kowalski, on Skipper's order (2026-12-25 17:37 WIB).
- What: `TOOLS.md` at the repository root — per stage/skill list
  of tools to install, with version, licence, install command,
  required/optional/concept-only status, and measured VM status;
  README points to it.
- Why: tool names were scattered across each skill's open-source
  synthesis file with no single install list; one rule, one home.
