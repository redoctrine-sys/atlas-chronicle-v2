# Changelog — banner-label

## [1.20.4] - 2027-01-01

- Who: Claude Sonnet 5.6; diminta user 2027-01-01.
- What: rapikan temuan check_ownership (satu rumah per aturan, folder result/). Isi aturan tidak berubah.
- Why: permintaan user.

## [1.20.3] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: F03 perintah render lama ditandai SUPERSEDED; F09 path plan_ke_beat; F10 deskripsi SKILL/README.
- Why: deep review.

## [1.20.2] - 2027-01-01

- Who: Claude Sonnet 5.6 (dan sub-agen).
- What: membaca pihak tambahan dari data shield.
- Why: audit kode kelompok C dan rancangan QC.

## [1.20.1] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31.
- What: perbaikan bug audit kode kelompok E di skill ini.
- Why: audit penuh menemukan jalur yang crash, lolos diam, atau memakai data basi.

## [1.21.0] - 2026-12-30

- Who: Claude Sonnet 5.6 (Claude Code), Skipper 2026-12-30: "A" (pilihan "plakat netral tanpa lambang" untuk negara yang lambangnya tidak ada).
- What: plakat netral `banner_nama.tanpa_lambang` di gate 04, adapter, dan renderer. Sekalian dari render uji blok 6: path filter ffmpeg dan `-X utf8` di `assemble_ep2.py` (perakitan gagal di Windows), meta UTF-8 di `render_panel_dem.py` (crash pada nama sungai non-latin), `render_blok --serentak` bawaan mengikuti memori bebas.
- Why: label Sisilia, Jerman, Maroko, Palestina, Afrika hilang; rakit dan panel gagal di Windows; 9 beat serentak menghabiskan memori.
- Tests: motion/tests/test_plakat_netral_serentak.py.

## [1.20.0] - 2026-12-29

- Who: Claude (sesi cloud, blok 4), Skipper 2026-12-29: 17:07 WIB "terlalu banyak hening di openingnya"; 17:13 WIB "ini gak lebih baik menggunakannya pada map world zoomed?"; 17:25 WIB "oke boleh, kunci" (baris 1 sampai 3 blok 4); 17:52 WIB "Kunci banner"; masuk main atas 18:48 WIB "Setuju semua".
- What: bagian baru "Kapan banner kain dipakai": banner di zoom peta dunia untuk pasukan yang bergerak jauh, dengan alasan tertulis bila tidak dipakai; kolom jejak `henti` dan `busur_balik` [UJI]. Contoh blok 4 baris 14 LOCKED.
- Why: banner kain sudah ada tetapi tidak pernah dipanggil.
- Tests: motion/tests/test_jejak_banner.py.

## [1.19.10] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 17:10 WIB "lalu logo banner kain ga pernah dipakai?", 17:13 WIB "ini gak lebih baik menggunakannya pada map world zoomed?", 17:14 WIB "Boleh" (mengganti pembawa banner menjadi prajurit Mongol).
- What: catatan saja, tidak ada berkas atau aturan yang berubah. Pembawa banner Mongol sedang diganti: berkas v0.1.0 menggambar ksatria Eropa, dua versi prajurit Mongol 1258 diminta ke Muse (v0.2.0-a dan -b, UJI, belum ada hasil). Banner kain dipakai di zoom peta dunia, sesuai aturan terkunci 2026-12-26 11:06 WIB; peta war dan micro tetap memakai blok pasukan. Aturan umum kapan banner wajib dipakai menyusul dari pekerjaan blok 4.
- Why: model banner dan mesinnya sudah ada, tetapi prolog, blok 4, dan blok 5 tidak memanggilnya. Alur dan teks permintaannya: `../asset-manifest-contract.md` "Contoh: pembawa banner Mongol".
- Tests: teks saja.

## [1.19.9] - 2026-12-29

- Who: Claude (sesi cloud), review klip blok 5 yang diminta Skipper 2026-12-29 13:10 WIB ("Kamu review sendiri videomu?") dan 13:12 WIB (repo supaya agent lain bisa menghasilkan hasil yang mirip), dijelaskan sejelas-jelasnya di repo (13:13 WIB).
- What: banner_layers menemukan pemilik nama token perisai tanpa bergantung urutan import
- Why: test_banner_layers gagal bila dijalankan sendiri
- Tests: test_banner_layers PASS

## [1.19.8] - 2026-12-29

- Who: Claude (sesi cloud), izin Skipper 2026-12-29 12:29 WIB ("boleh betulkan, kamu review juga kalau ada yang lain perlu dan bisa ditambahkan") dan 12:31 WIB ("Tambahkan ketiganya").
- What: nama file token perisai diambil dari shield_flag_coa.out_name, bukan ditulis ulang.
- Why: plakat pihak UJI (Venice, Genoa, Ayyubid) gagal karena nama filenya beda
- Tests: test_prolog_versi_2 4/4; gate 04 atas plan versi 2: 0 FAIL, sisanya HELD aset UJI

## [1.19.7] - 2026-12-28

- Who: Kowalski lane A banner, review ulang Sonnet paket perbaikan (main aaddf24) R1/R2/B2/R5. Tanpa commit/push.
- What: R1 assert nama shield baru di test_banner_layers; R2 cloth_bbox mengeluarkan baris sempit tiang/finial terdepan (<=1% baris terlebar) + test check_layers 4 composite asli 20261227-baghdad-* (centering lulus semua, England hanya FAIL tabrakan warna); B2/R5 anti-tabrakan kain (cek_tabrakan_kain/file satu definisi) + validasi PARTIES coa_id/sumber_coa banner kain dijalankan gate 04, adapter plan_ke_beat.pasukan, renderer grammar _validasi_banner_sekuens — Mamluk berlabel coa FAIL, England bertabrakan FAIL render; file tak terukur di gate 04/adapter dinyatakan NOT MEASURED.
- Why: cek sebelumnya hanya di build_layers sehingga composite England bertabrakan dan Mamluk salah label lolos jalur render; bbox alpha polos menggeser pusat kain 1,5px melewati toleransi centering 1px.

## [1.19.6] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 18:42 WIB persis: "Perbaiki" (lane C kategori 6 flag). Tanpa push.
- What: referensi shield banner_coa/banner_name + MANIFEST ikut nama baru 20261226-baghdad-shield-<party>-flag-coa-alpha.png.
- Why: nama lama icons-tokens kategori terhapus dibetulkan lane C flag.



- Who: Kowalski lane A, review Sonnet raw asset 1-5 (main 2f541d0), vonis Skipper 2026-12-28 18:42 WIB "Perbaiki". Tanpa push.
- What: B2 gate aktif banner_layers.check_layers menjalankan anti-tabrakan warna kain dominan layer1 vs warna signifikan CoA layer2 (collides); B5 checklist menghapus butir set gemini-detail terhapus (crest/pita/bearer sketsa) jadi riwayat; rules cloth-colour + banner-nama/pasukan coa_id+sumber_coa cocok PARTIES; fixture X1/X2 lisensi kata utuh + belum terkunci.
- Why: aturan terkunci anti-tabrakan belum dijalankan jalur dua layer aktif dan checklist menuntut set yang sudah dihapus; contoh UJI England merah-di-atas-merah kini FAIL gate sampai kain diganti.
## [1.19.4] - 2026-12-28

- Who: Kowalski, vonis kunci Skipper 2026-12-28 17:15 WIB persis: "Oke kunci dan push" atas contoh banner-nama country label +20% klip sha256 95874f5ae76af3ef9668ab309fddb925540454478304ee740ee8fa9bd744699f.
- What: banner-label-rules seksi banner-nama country label TERKUNCI; ukuran plakat +20% dari ukuran 50% (prolog 336/270/336px) terkunci.
- Why: propagasi kunci ke skill/shot-plan/renderer/gate/QC + recheck 3x; set banner kain 87 file tetap UJI belum terkunci asetnya.

## [1.19.3] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 16:52-17:06 WIB: banner-nama dipakai sebagai country label world map zoom, plakat 50% lebih kecil lalu dibesarkan 20%, raw asset banner di-link ke positioning nama negara sebelumnya mengganti font teks polos. Tanpa push, contoh +20% UJI menunggu vonis mata.
- What: banner-label-rules seksi banner-nama country label world map zoom + skema banner_nama per label negara.
- Why: country label terbaca sebagai plakat + CoA di positioning label negara yang sama; wilayah/laut tetap teks polos; lebar prolog 336/270/336px di data label lingkup L.

## [1.19.2] - 2026-12-28

- Who: Kowalski, Vonis Skipper 2026-12-28 16:44 WIB persis: "Aturannya juga. Penggunaan banner type harus udah checklist dengan COA nya dan pastikan unit dengan bannernya konsisten sepanjang episode. Dan harus berbeda antara unit 1 dan lainnya. Jkka ada 2 unit dari negara atau vassal yang sama pastikan colour benderanya sama namun logonya beda"; lalu "Push dong dan beri catatan" 16:44 WIB.
- What: seksi banner type + CoA + konsistensi unit terkunci; set 87 file tetap UJI.
- Why: banner type terchecklist CoA, konsisten per unit sepanjang episode, berbeda antar-unit, negara/vassal sama warna sama logo beda; set 87 file tetap UJI belum terkunci asetnya.

## [1.19.1] - 2026-12-28

- Who: Kowalski, Vonis kunci Skipper 2026-12-28 16:42 WIB persis: "Nice kunci" atas klip contoh banner kain jejak dotted dua jenis UJI sha256 608daf7138f9d0347a8589a13f6a1d075c15cbaac65444b345a7b34476bded66 (6,0 dtk 1920x1080@24; (a) Hamadan->Baghdad kota utama, (b) Hamadan->Khuzistan wilayah naskah). Tanpa push.
- What: model banner kain + jejak dotted terkunci; angka 9/31/0,12 terkunci dari contoh; set 87 file tetap UJI belum terkunci asetnya.
- Why: propagasi kunci ke skill/shot-plan/renderer/QC + recheck 3x; jangan klaim set banner 87 file terkunci.

## [1.19.0] - 2026-12-28

- Who: Kowalski, vonis Skipper 16:32 WIB persis soal banner kain world map zoom + jejak dotted kota utama/wilayah naskah. Desain UJI, belum vonis mata, tanpa push.
- What: banner-label-rules seksi Banner kain + jejak dotted; set banner tetap UJI.


## [1.18.2] - 2026-12-28

- Who: Kowalski Lane C, paket lima vonis terkunci Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu". Tanpa commit/push/hapus/render full.
- What: banner-label-rules/checklist: status set banner dua layer status_kunci UJI belum dikunci (keputusan terkunci vonis 5), klaim terkunci FAIL; fixture manifest menolak entri -uji- berstatus locked / status_kunci bukan UJI.
- Why: lima vonis sebelumnya tertunda/netral kini terkunci; propagasi ke rules/gate/checklist wilayah lane C.
## [1.18.1] - 2026-12-27

- Who: Kowalski, audit mendalam konflik repo 2026-12-27 (konflik jelas, vonis Skipper sudah ada; renderer lane paralel tidak disentuh).
- What: Guard banner_generatif.py: render set generatif terhapus ditolak tanpa menulis output, helper lift_white/BASE_COLOURS tetap importable; classifier episode-material regression (test/locked + materi episode bukan UNSELECTED) + guard fixture.
- Why: salinan ringkasan/checklist/gate tertinggal dari aturan kanonik §1M/§1O; satu aturan satu rumah.


## [1.18.0] - 2026-12-27

- Who: Kowalski, atas perintah Skipper 2026-12-27 19:50 WIB
  ("Hapus aja").
- What: 80 file banner kain lama 20261226 gemini-detail
  DIHAPUS dari result/ + entri MANIFEST-nya. Tersisa banner-nama
  9 file terkunci + set troop generatif dua layer 20261227
  87 file UJI (MANIFEST 96 entri). README/rules/checklist
  diperbarui menunjuk set aktif itu saja.
- Why: File lama superseded di result/ yang sama membingungkan
  agent saat produce (Skipper 19:50 WIB).


## [1.17.0] - 2026-12-27

- Who: Kowalski, atas perintah Skipper 2026-12-27 19:35 WIB.
- What: Aset layer1/layer2 troop generatif di-upload ke result/
  (87 file: 65 base variasi + 10 contoh pihak + 4 pihak x
  layer1/layer2/composite, status UJI v0.1.0, MANIFEST lengkap).
  Set banner kain 20261226 (80 file) ditandai SUPERSEDED di
  README + MANIFEST; banner-nama 9 file tetap terkunci.
- Why: Menghilangkan rancu versi lama vs baru di result/.


## [1.16.0] - 2026-12-27

- Who: Kowalski, atas perintah Skipper 2026-12-27 19:24 WIB.
- What: Struktur banner dua layer terkunci — layer 1 base
  pasukan pemegang bendera + bendera troop generatif fill
  di atas alpha transparan bersih, layer 2 CoA saja dari
  aset CoA terkunci (shield token), centered + margin
  >=8px, composite = alpha_composite(layer1, layer2),
  tidak ada CoA baked. Build/gate baru
  `creator/scripts/banner_layers.py`, test
  `review-qc/tests/test_banner_layers.py` PASS. Sheet bukti
  CoA aset lama dihapus atas perintah Skipper 19:25 WIB,
  diganti bukti variasi troop generatif layer1+layer2.
- Why: CoA harus bisa diganti per pihak tanpa regenerate
  base, dan pemegang bendera harus alpha bersih.

## [1.15.0] - 2026-12-27

- Who: Kowalski, atas perintah Skipper 2026-12-27 19:23 WIB.
- What: Aturan penempatan CoA di bendera terkunci — selalu
  centered (pusat bbox CoA = pusat bbox kain, toleransi 1px),
  tidak beririsan border bendera, margin minimal 8px semua
  sisi pada resolusi aset akhir; CoA melanggar diperkecil,
  tidak digeser. Gate baru `creator/scripts/coa_placement.py`
  dipakai `banner_coa.py` + `banner_gemini_detail.py`
  (margin diskala ke OUT_H), test
  `review-qc/tests/test_coa_placement.py` PASS.
- Why: CoA contoh sebelumnya bisa dekat/menyentuh border
  bendera dan tidak persis di tengah kain.

## [1.14.0] - 2026-12-26

- Who: Kowalski (lane F2) menerapkan review Opus sungguhan
  per kelompok + laporan lane A kapan-pakai, atas perintah
  Skipper 2026-12-26 23:05-23:06 WIB. Model terkunci tidak
  diubah; yang belum divonis tetap [TEST pending Skipper];
  tidak ada file dihapus.
- What: Kapan-pakai banner kain vs banner-nama (enam tugas), checklist model lama dibersihkan ke SUPERSEDED, kredit ganda Paradox dilengkapi di MANIFEST (12 entri), fixture manifest baru.
- Review perbaikan Opus: temuan lanjutan diterapkan di paket yang sama.
- Why: status LOCKED/TEST/UNSELECTED dan aturan kapan-pakai
  harus konsisten antar SKILL/README/rules/MANIFEST/checker
  supaya perencana shot-plan tidak menebak dan aset
  superseded/NOT verified tidak lolos diam-diam.

## [1.13.0] - 2026-12-26

- Who: Kowalski (subagent lane shot-plan gate), Skipper approved
  2026-12-26 21:48 WIB.
- What: draw_city_pin in label_kota_negara.py replaces castle-disc
  drawing; old name delegates to the pin.
- Why: castle disc superseded by round city pin [LOCKED 2026-12-26].

## [1.12.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 20:48 WIB
  ("Kunci. Pisah COA, banner, alpha dan fontnya. Lampirkan
  gambar jadi sebagai contoh peletakannya. Setelah itu push"),
  after his CoA sizing sequence that evening (+30%, +30% lagi,
  -10%, -10% lagi) on the generative Kowalski banner-nama model.
- What: banner-nama locked. Generative torn-parchment plaque
  base (1999x410 alpha, empty) + three separate alpha layers on
  one aligned canvas (banner / CoA / font, Abbasid specimen
  1771x539) + finished placement example attached in
  creator/banner-label-rules.md (Banner-nama section) + judged
  contact sheet in result/. CoA locked size x1.5879 plaque
  height, real locked shield token, swap per party; label
  Cormorant SC SemiBold centred right of CoA, left of the
  swallowtail notch. New creator/scripts/banner_name.py renders
  any label/party/width and --check verifies corner alpha 0,
  aligned canvas, stack reproduces the example (max diff 1/255).
  6 MANIFEST entries locked; 3 earlier candidate sheets marked
  SUPERSEDED, kept as history, not deleted.
- Why: Skipper judged the model and ordered it locked with
  separated layers and the finished image attached as the
  placement example.

## [1.11.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 17:18 WIB
  ("Oke bersihkan. Yang belum masuk repo di push").
- What: deleted 129 superseded banner files from result/ + MANIFEST (variant-3 code CoA set, Pinterest gonfalon, Pinterest-2 vintage, Gemini 4-form set, generative-base set) and 3 old renderer scripts (banner_pinterest.py, banner_pinterest2.py, banner_gemini.py). Kept only the final model: alpha-clean 5-form twist set (gemini-detail, 80 files incl. 5 generative base webp, package bbf3c67); banner_coa.py/banner_generatif.py kept as helpers imported by the final renderer. Added 3 banner-nama (name plaque) candidate sheets as [UNSELECTED — awaiting Skipper verdict] (code pita+tag, Gemini-lane code plaque ribbon shield-left, Opus-lane code plaque shield-left); no banner-nama version is locked. Deleted files remain in git history (49aa713).
- Why: one banner model only; banner-nama entered unjudged, not locked.

## [1.10.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 13:46 WIB
  ("Oke. Kunci deh untuk furniture").
- What: Banner per-zoom behaviour/dynamic scale pointed to environment §1A [LOCKED Skipper 2026-12-26]; banner scope/form unchanged.
- Why: one rule, one home — environment §1A is canonical,
  neighbouring folders point there instead of restating.

## [1.9.0] - 2026-12-26

- Who: Kowalski, on Skipper's orders 2026-12-26 12:02 WIB
  ("fill colournya belum bersih di pasukan, ada warna
  putihnya, padahal seharusnya alpha, kecuali bagian
  bendera"), 12:03 WIB ("seharusnya ada 5 macam flag kan
  di referensi") and 12:04 WIB ("twist sedikit agar tidak
  mirip 100 persen dengan referensi").
- What: clean bearer alpha in
  `creator/scripts/banner_gemini_detail.py`
  (`clean_bearer_alpha`): white fill inside the bearer
  figure becomes alpha (near-white alpha 0, shading alpha
  by darkness, ink opaque, banner untouched); render
  check opaque-white in bearer zone = 0 for all five
  forms. Fifth Hravenian form added via Gemini
  Antigravity (long crossbar spear finials, wide cloth
  top, dark shield device upper centre, diamond, two-tone
  pointed lower cloth, long red side ribbons, heavily
  armoured bearer) with 10 colours + textures + real CoA
  examples. Twist: shield and Hravenian regenerated by
  Gemini with changed crest/ornament; swallowtail,
  rounded and V-point regeneration hit Gemini quota
  RESOURCE_EXHAUSTED 429, so those three are code-twisted
  (width proportion, red side ribbons to gold), crests not
  yet regenerated, recorded as such. Sheet on checker:
  `11-banner-gemini-alpha.png` (your_files).
- Why: Skipper judged the bearer fill not clean alpha,
  counted five banner forms in the reference, and asked
  for a slight twist from the reference.

## [1.8.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 11:43 WIB
  ("kurang detail cek ulang" with reference image attached;
  "nanti beri gambar pasukan atau orangnya sekalian").
- What: audit found the 11:33 Gemini set lacking crest
  ornament above the crossbar, beaded/diamond gold trim,
  long ribbons, tip pattern and any bearer figure.
  Regenerated by Gemini via Antigravity (agy,
  gemini-helium-high, reference shown, emblems/labels not
  copied): four shapes each with crest detail (gold
  scrollwork / crowned bust / red tree / gold figures),
  rich gold trim, side ribbons, tassels/interlace tip,
  and the pale ink-sketch bearer soldier holding the pole
  generated together with the banner. Each shape: 10
  cloth-colour bases + texture variations + real CoA
  stacked centre (8 examples, anti-collision cloth).
  Rendered by `creator/scripts/banner_gemini_detail.py`;
  older Gemini set kept, not deleted.
- Why: Skipper judged the previous set lacking detail
  against the reference and asked for the troop/bearer
  figure included.

## [1.7.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 11:33 WIB
  ("lah? minta gemini aja yang generate via antigravity",
  "buat berapa variasi bentuk dan bendera", "sesuai dengan
  referensi, nanti tiap bentuk tambahkan variasi warna dan
  texture benderanya").
- What: banner bases generated by Gemini via Antigravity
  CLI (agy, gemini-helium-high, image-generator subagent;
  1 session, 4 shapes, prompt/model/log-usage in
  MANIFEST), replacing the media.image_gen bases as the
  model (older assets kept, not deleted). Four shape
  variations after pin 610519293262255902: swallowtail,
  shield, rounded long-point, rectangular V-point. Each
  shape: 10 cloth-colour bases (code recolour keeping
  watercolour texture) + texture variations cat-air
  (Gemini original), tua, satin, tenun (code over cloth
  mask) + real CoA stacked centre (8 examples, 2 per
  shape, anti-collision cloth). Rendered by
  `creator/scripts/banner_gemini.py`; white background
  flood-filled, banner not patched.
- Why: Skipper asked Gemini to generate via Antigravity,
  with several banner shapes, each with colour and cloth
  texture variations.

## [1.6.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 11:29 WIB
  (Pinterest pin 610519293262255902, "pakai ini aja"; pin
  614319205478651557 before it was cancelled with "stop").
- What: vintage heraldic gonfalon banner form locked,
  replacing the first-pin gonfalon as the banner model
  (older assets kept, not deleted): vintage hand-drawn
  heraldic illustration, tall narrow hanging banner,
  rounded top, long sharp pointed bottom tip, horizontal
  crossbar with ornate finials, thin vertical pole below
  the tip, gold edge trim, side ribbons/tassels, muted
  aged colours, thin ink outlines, lightly textured flat
  colouring. Only the base is generative (media.image_gen,
  1 generate, plain muted crimson cloth no emblem, base
  webp + prompt/model/log-usage in MANIFEST); set of 10
  cloth-colour bases recoloured by code keeping the light
  texture, plus 8 examples with the real CoA stacked in
  the centre, cloth colour passing the anti-collision
  rule. Rendered by `creator/scripts/banner_pinterest2.py`;
  white background lifted by flood-fill, banner not
  patched.
- Why: Skipper named the new pin as the model to use.

## [1.5.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 11:21 WIB
  (Pinterest pin 1147925392571646656, "buat seperti itu
  aja").
- What: gonfalon banner form locked, replacing variant 3
  as the banner model (variant-3 assets kept, not
  deleted): tall narrow hanging banner, pointed V tip,
  horizontal brass/gold bar with diamond finials, three
  sleeve tabs, satin cloth with soft vertical folds, thin
  gold border, gold diamond accents, bead + tassel at the
  tip. Only the base is generative (media.image_gen,
  1 generate, plain crimson cloth no emblem, base webp +
  prompt/model/log-usage in MANIFEST); set of 10
  cloth-colour bases recoloured by code keeping satin
  shading, plus 8 examples with the real CoA stacked in
  the centre, cloth colour passing the anti-collision
  rule. Rendered by `creator/scripts/banner_pinterest.py`;
  white background lifted by flood-fill, banner not
  patched.
- Why: Skipper named the Pinterest gonfalon as the model
  to make.

## [1.4.0] - 2026-12-26

- Who: Kowalski, on Skipper's orders 2026-12-26 11:17 and
  11:18 WIB ("buat dengan generatif aja", "base bannernya,
  lalu ditumpuk dengan COA", "buat beberapa banner dengan
  colour berbeda, sehingga mudah menumpuknya nanti").
- What: generative banner base locked — only the base
  (variant-3 plain cloth, pole + crossbar, gold finial,
  no emblem) is generated (media.image_gen, 1 generate,
  base webp + prompt/model/log-usage in MANIFEST); the
  real CoA from the locked coa set is stacked on top by
  `creator/scripts/banner_generatif.py`, never drawn by
  the generator. Set of 10 cloth-colour bases (merah,
  biru, hijau, hitam, krem, emas, ungu, cokelat, abu,
  turkuois) as alpha PNGs in `result/` plus 8 stacked
  party examples; cloth colour still passes the
  anti-collision rule. White background lifted by
  flood-fill, banner not patched.
- Why: code-drawn banner read plain; generative base with
  real CoA stacked keeps the emblem honest and stacking
  easy per cloth colour.

## [1.3.0] - 2026-12-26

- Who: Kowalski, on Skipper's correction 2026-12-26 11:12
  WIB ("kok efek tekukan bannernya jadi jelek? atau
  benderanya polos aja coloringnya langsung ada COA
  diatasnya").
- What: plain-cloth rule locked — the banner cloth is one
  flat colour (the anti-collision colour of 1.2.0) with
  no fold/bend lines and no shading; the CoA sits
  directly on the plain colouring. The vertical fold
  stripes were removed from `banner_troop.draw_banner`
  in code, not patched over in the image; variant-3
  shape (swallowtail, pole + crossbar, gold finial)
  unchanged. Example alpha PNGs for 8 parties re-rendered
  by `banner_coa.py`, MANIFEST updated.
- Why: the fold effect read ugly on the darkened cloth;
  plain colouring with the CoA on top is the model.

## [1.2.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 11:08 WIB
  ("buat aturan banner agar warna bendera di modifikasi agar
  tidak bertabrakan dengan COA nya, mungkin dominan
  colournya dirubah").
- What: banner cloth-colour rule locked — cloth is modified
  so it never collides with its CoA, the dominant colour is
  the one changed. Machine check in `banner_coa.py`
  (`coa_palette`/`collides`/`cloth_colour`): significant CoA
  colours are interior clusters >= 15%; collision is RGB
  distance < 55, or saturated hue within 30 degrees with
  lightness difference < 0.12, or near-neutral lightness
  difference < 0.25. Cloth ladder: party colour unchanged,
  dominant darkened (lightness 0.11), dominant lightened
  (0.82), neutral companion; no passing candidate errors.
  Example alpha PNGs re-rendered: Mongol, Byzantium,
  England, Castile, Teutonic cloth darkened; Abbasid,
  Mamluk, Rum unchanged. MANIFEST records
  dominant/significant/cloth per party.
- Why: red cloth under red CoA and white cloth under white
  CoA merged; the CoA must read on the cloth.

## [1.1.0] - 2026-12-26

- Who: Kowalski, on Skipper's orders 2026-12-26 11:04,
  11:06 and 11:07 WIB.
- What: banner rule locked — banner only marks troop units
  on world/regional/tactical (far/mid zoom in continuous
  zoom); war/micro uses troop + leader CoA shield, no
  banner. Banner logo/shield comes from the CoA set and
  the CoA sits directly on the cloth, no empty shield
  filled first ("langsung COA aja"). Variant-3 form lock
  of 2026-12-21 unchanged. `banner_troop.draw_banner`
  gained `charge='coa'`; new `banner_coa.py` renders
  example alpha PNGs for 8 parties into `result/` with
  MANIFEST source/licence; credit rule pointed at flag.
- Why: Skipper's banner verdicts; replaces the
  banner-by-zoom-band [TEST].

## [1.0.0] - 2026-12-26

- Who: Kowalski, on Skipper's final order 2026-12-26 10:56
  WIB ("atau malah dihapus aja icon token, langsung
  spesifik, flag, troop dll"), replacing the grouping under
  icons-tokens ordered 10:55 WIB.
- What: banner-label became its own specific folder directly in
  `03-raw-asset/` when the icons-tokens container was
  deleted; creator/result/review-qc/SKILL/README/VERSION/
  CHANGELOG completed, code in `creator/scripts/`, images
  in `result/`, MANIFEST per folder. Locked rules for this
  asset kind carried over unchanged into
  `creator/banner-label-rules.md` (see there for lock dates and
  Skipper's words); no asset content changed by the move.
- Why: specific asset folders, no container, per Skipper.
- Status: as recorded in the rules file; candidate assets
  stay [UNSELECTED] unless a lock there says otherwise.
