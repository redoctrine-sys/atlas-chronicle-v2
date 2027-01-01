# Changelog — data-sheets


## [4.23.8] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: pohon_keluarga.validasi: field kartu/relasi/keadaan yang dipakai render jadi wajib.
- Why: sisa audit yang baru sebagian beres.

## [4.23.7] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: Audit D9: scroll_border_variatif menyebut semua berkas masukan yang belum ada lalu berhenti (exit 2) sebelum menulis.

## [4.23.6] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: pengecualian teks tercetak pada kartu tokoh baru; pohon_keluarga satu gambar diterima [TEST] untuk episode baru; `uji/` dipindah (git mv) ke `09-block-result/uji/`.
- Why: disetujui pemilik 2027-01-01; check_ownership menolak gambar di luar `result/`.

## [4.23.5] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: F01 guard --timpa di buat_family_tree_layer.py; F13 README menunjuk rumah aturan; F14 acuan still scroll.
- Why: deep review.

## [4.23.4] - 2027-01-01

- Who: Claude Sonnet 5.6 (dan sub-agen).
- What: pembuat family tree episode 2 menolak episode lain.
- Why: audit kode kelompok C dan rancangan QC.

## [4.23.3] - 2027-01-01

- Who: Claude Sonnet 5.6 (dan sub-agen).
- What: CLI dan format JSON pohon keluarga.
- Why: audit kode kelompok C dan rancangan QC.

## [4.23.2] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31.
- What: perbaikan bug audit kode kelompok E di skill ini.
- Why: audit penuh menemukan jalur yang crash, lolos diam, atau memakai data basi.

## [4.23.1] - 2026-12-31

- Who: Claude Opus 5.6; permintaan user 2026-12-31 (audit kode, kelompok A dan B).
- What: Pemeriksa: gambar penunjuk LFS = HELD, bukan PASS. buat_family_tree_base_parch tidak menimpa keluaran tanpa --timpa. Letak kartu al-Tusi v2 di aturan dibetulkan.
- Why: audit kode 2026-12-31.

## [4.23.0] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31 ("Perbaiki semua"
  atas review penuh aturan).
- What: Tanpa halo menang atas cakram 26 Des; checklist memeriksa halo; kartu al-Tusi v2 keluar dari result/ ke uji/ (halo samar).
- Why: aturan basi atau saling bertentangan.

## [4.22.0] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31.
- What: kartu tegak al-Tusi tanpa halo v2 (Muse 257cc43), ditandai `tanpa_halo`.
- Why: kartu lama berhalo, dilarang.

## [4.21.1] - 2026-12-31

- Kartu kutipan: selama hening, baris sumber sudah tampil (tidak ada perkamen kosong). Test: test_quote_hening.py.

## [4.21.0] - 2026-12-31

- Who: Claude Sonnet 5.6; keputusan user 2026-12-31.
- What: kartu tokoh tanpa halo. Detektor `magenta_fringe` hanya menghitung piksel r >= 130 (bingkai merah tua family-tree bukan tepi magenta); tepi pink aset terkunci dasar gulungan di-despill (sha256 dan catatan_kerja diperbarui, disetujui user); gambar yang masih penunjuk LFS dilaporkan NOT MEASURED.
- Why: tes data-sheets gagal; review klip 2026-12-31.
- Tests: review-qc/tests/test_magenta_fringe.py, run_fixtures.py.

## [4.20.0] - 2026-12-29

- Who: Claude (sesi cloud, blok 4), Skipper 2026-12-29: 17:07 WIB "terlalu banyak hening di openingnya"; 17:13 WIB "ini gak lebih baik menggunakannya pada map world zoomed?"; 17:25 WIB "oke boleh, kunci" (baris 1 sampai 3 blok 4); 17:52 WIB "Kunci banner"; masuk main atas 18:48 WIB "Setuju semua".
- What: `kutipan.tahan_detik`: pengecualian per beat untuk lama kutipan, wajib `vonis_tahan`, paling pendek 4 kata per detik. Bawaan 7 detik tidak berubah.
- Why: pembuka blok 4 dipendekkan Skipper.
- Tests: tes lengkap repo.

## [4.19.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 15:30 WIB: "Aku ganti kartu tokoh pakai 2 ini". Geraknya [UJI], belum dikunci.
- What: KartuMendatar (kartu 16:9 dengan nama dan deskripsi tercetak) dan kartu tegak utuh di peta; letak tulisan per kartu di MANIFEST kotak_kartu, jadi kartu baru cukup ditukar; gate konsistensi mengenal dua model per tokoh.
- Why: Desain kartu diganti Skipper; tulisannya tidak boleh dobel, tertutup subtitle, atau kehilangan AI generated.
- Tests: test_kartu_tokoh: 9 tes; frame terakhir sama dengan gambar kiriman.

## [4.18.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 11:55 WIB: "full kartu tokoh, dan kartu tokoh di map. Ini akan 2 model berbeda. Kamu fokus membuat transisi dan shot plannya sehingga mulus". [UJI], belum dikunci.
- What: kartu_tokoh.py: waktu, letak, dan gerak kartu-layar-penuh dan kartu-di-peta, satu definisi; aturan di data-sheets-rules §9 [UJI]. Pelat AI kartu layar penuh memakai still_pakai.pelat_layar.
- Why: Skipper mengganti desain kartunya sendiri; yang dibuat di sini hanya geraknya. Commit ini berdiri sendiri supaya mudah dilepas.
- Tests: 05/motion test_kartu_tokoh, test_beat_data, test_scroll_deskripsi hijau.

## [4.17.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 14:46 WIB: "Revisi dikit untuk positiining dari data sheet. Jangan menyentuh bagian gulunagn. Dan fontnya terlalu besar. Minta juga deskripsi sehingga bagian deskripsi tidak terlalu kosong".
- What: letak gambar scroll dihitung dari gulungan dan border, tepi melebur, judul kecil, deskripsi
- Why: gambar masuk ke gulungan, bingkai kosong
- Tests: test_scroll_deskripsi.py (8 border), test_beat_data, test_angka_tampilan 33 angka

## [4.16.0] - 2026-12-29

- Who: Claude (sesi cloud), dari review klip per frame oleh koordinator 2026-12-29 13:56 WIB; dasarnya aturan Skipper 11:44 WIB "Itu wajib" (tulisan AI) dan 12:31 WIB "Tambahkan ketiganya" (pengepungan).
- What: cek_nama_subtitle; aturan tulisan AI sepanjang kartu
- Why: nama tokoh tertutup subtitle
- Tests: test_review_klip_prolog.py 6 kelompok, test_angka_tampilan 30 angka

## [4.15.1] - 2026-12-29

- Who: Claude (sesi cloud), review klip blok 5 yang diminta Skipper 2026-12-29 13:10 WIB ("Kamu review sendiri videomu?") dan 13:12 WIB (repo supaya agent lain bisa menghasilkan hasil yang mirip), dijelaskan sejelas-jelasnya di repo (13:13 WIB).
- What: kartu turun sampai 90% beat; pelat AI di kartu
- Why: kartu berhenti di tengah kalimat lalu diam
- Tests: test_beat_data PASS

## [4.15.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: 20 bingkai scroll ditandai akan_diganti; dua model kartu tokoh (kartu-layar-penuh, kartu-di-peta) sebagai slot.
- Why: Skipper 2026-12-29 11:46 dan 11:55 WIB.
- Tests: fixture dan tes terkait PASS (rincian di LOG-KERJA)

## [4.14.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: data_pakai.py: satu definisi beat data untuk gate 04, adapter, renderer (tokoh, scroll, lembar, quote).
- Why: R-04.
- Tests: fixture dan tes terkait PASS (rincian di LOG-KERJA)

## [4.13.1] - 2026-12-28

- Who: Kowalski lane A, review Sonnet raw asset 1-5 (main 2f541d0), vonis Skipper 2026-12-28 18:42 WIB "Perbaiki". Tanpa push.
- What: D1 card_type T3/P3/A3 ditolak gate data_sheets_check (panel mati dihapus 18:08), fixture GOOD scroll + negatif T3/P3/A3; panel_datasheet header SUPERSEDED + draw menolak T3/P3/A3 (POHON jalan), test_panel_pohon negatif; rules/checklist status mati.
- Why: kartu T3/P3/A3 bertentangan: panel dihapus tetapi gate masih menerima sebagai pilihan LOCKED dan fixture GOOD memakai T3.
## [4.13.0] - 2026-12-28

- Who: Kowalski atas vonis Skipper 2026-12-28 18:33 WIB persis: "Iya boleh gitu. Lalu juga kartu tokoh selalu generate baru ketika tokoh berbeda namun konsisten di sepanhan video dengan kartu yang sama. Acuan qcnya adalah style dama dengan yang kita kunci. Begituoun dengan family tree". Tanpa push sebelum laporan.
- What: rules §11 kapan dipakai + generate baru + konsisten +
  acuan QC style terkunci (kartu tokoh perkenalan pertama
  tokoh penting, family tree silsilah menentukan keputusan);
  gate data_sheets_check FAIL field hilang/acuan bukan style
  terkunci/tokoh-silsilah sama kartu-tree beda/berbeda kartu-tree
  sama/tanpa tepat satu perkenalan-pertama; checklist butir 13;
  propagasi shot-plan + QC registri xx/checklist 37.
- Why: model terkunci belum punya aturan pakai; kartu/tree
  tidak drift dan tidak dipakai ulang antar tokoh/silsilah.

## [4.12.0] - 2026-12-28

- Who: Kowalski atas vonis Skipper 2026-12-28 18:13 WIB persis: "Oke buat aturan. Jima nanti ada perlu data sheet. Bisa recrete baru dengan folder yang baru juga". Tanpa push sebelum laporan.
- What: aturan folder baru — tiga kelompok family-tree/
  scroll-fact/kartu-tokoh bukan himpunan tertutup; data sheet
  masa depan yang tidak muat boleh recreate baru di folder
  kelompok baru result/, tidak dipaksa kelompok lama, tidak
  menghidupkan folder merged/deleted. Folder baru wajib vonis
  Skipper (bukti terkunci mata sebelum result/, locked-only
  tetap) dan tercatat paket yang sama di CATALOG (baris
  kelompok + vonis), rules (seksi sendiri), MANIFEST locked.
  Gate inventory mengenali kelompok baru hanya dari catatan
  CATALOG + rules ber-vonis Skipper + tanggal; folder baru
  belum tercatat FAIL, folder lama tetap FAIL. Checklist
  butir 12; propagasi shot-plan + QC registri tt/checklist 33.
- Why: kebutuhan data sheet berikutnya tidak terjebak struktur
  tiga kelompok hari ini, dan folder baru tidak muncul diam-diam
  tanpa vonis/catatan.

## [4.11.0] - 2026-12-28

- Who: Kowalski atas vonis Skipper 2026-12-28 18:09 WIB "Oke
  rapikan folder data sheet sekatanh. Harisnya cuma ada 3 ya?
  Family tree, scroll fact dan kartu tokoh?" Tanpa push
  sebelum laporan.
- What: result/ dirapikan jadi tepat tiga kelompok —
  family-tree/ (8: lima layer + hasil akhir + 2 contact sheet),
  scroll-fact/ (38: peletakan 1 + border variatif + contoh kota
  sepia + 2 contact sheet), kartu-tokoh/ (3: dua variasi +
  contact sheet). Folder lama scroll/, scroll-variasi/, t3/,
  contact-sheet/ dilebur ke kelompoknya, nama file tidak
  berubah. MANIFEST 49 entri diperbarui path-nya; CATALOG,
  rules, README, SKILL, checklist butir 11, result/README,
  script pembangun (scroll_peletakan1, scroll_border_variatif,
  kartu_tokoh_sheet, buat_family_tree_*) diselaraskan. Gate
  inventory FAIL entri di luar tiga kelompok + tes negatif
  folder lama scroll/ dan cek hitungan 8/38/3.
- Why: tiga kelompok yang Skipper sebut adalah struktur
  result/; folder tipe lama sisa migrasi membingungkan agent
  berikutnya.

## [4.10.0] - 2026-12-28

- Who: Kowalski atas vonis Skipper 2026-12-28 18:07 WIB "Oke
  lakukan" (still berwarna tepi magenta) dan 18:08 WIB "Hapus"
  (panel T3/P3/A3 versi lama). Tanpa push sebelum laporan.
- What: still kota alpha berwarna yang Skipper kirim
  (peletakan1-still-kota-alpha, fringe pink 22,1% piksel tepi)
  + 6 still scroll-variasi A–F (still sama, fringe 22,7–23,0%)
  dihapus dari result/ + MANIFEST; panel T3/P3/A3 versi lama
  6 file (panel docs+config, acuan visual, portrait krem,
  contact sheet) dihapus, digantikan scroll sepia. MANIFEST
  62 → 49 entri locked. Gate inventory FAIL fringe magenta
  dan panel lama + tes negatif fixture keduanya. Rules §1/§7/§8,
  CATALOG, README, SKILL, checklist butir 11, superseded
  disesuaikan; scroll_peletakan1.py tidak lagi memuat still
  terhapus. Acuan style tetap contoh kota sepia perkamen §8.
- Why: still berwarna bukan acuan sepia dan tepinya sisa
  keying magenta; panel lama superseded scroll sepia. Aset
  superseded di result/ dihapus, bukan hanya ditandai.

## [4.9.1] - 2026-12-28

- Who: Kowalski atas vonis Skipper 2026-12-28 18:02 WIB "Lah?
  Yang magenta itu hapus deh. Terus image style yang buat acuan
  ini ga seperti iti" (sheet 66 terkunci kategori 4). Tanpa push
  sebelum laporan.
- What: 4 file generate-raw scroll-variasi solid-magenta
  (generate-c/d/e/f .webp) dihapus dari result/ + MANIFEST
  (66 → 62 entri locked); catatan di
  creator/support/superseded.md; rules §7, CATALOG, README,
  SKILL, checklist butir 11 disesuaikan. Gate inventory
  data_sheets_check.py FAIL entri magenta (pola nama
  generate-raw atau piksel magenta dominan) + tes negatif
  fixture (nama asli dan rename sama-sama FAIL, manifest asli
  62 locked, disk == manifest, file magenta absen).
- Why: magenta itu ground chroma-key langkah regenerate flow
  potong-jangan-scale, bahan mentah antara, bukan acuan style.
  Acuan style scroll: still spesimen + contoh image rules §8
  dan layer base/border sepia §6; layer alpha hasil key yang
  terkunci. Generate-raw masa depan tinggal di luar result/.

## [4.9.0] - 2026-12-28

- Who: Kowalski atas vonis Skipper 2026-12-28 17:31 WIB
  "Sisakan yang udah dikunci coba" (eksplorasi kategori 4
  data-sheets). Tanpa push sebelum laporan.
- What: 29 file test/UNSELECTED dihapus dari result/ (family-tree
  lama test 6 termasuk pohon-mongol.json, contoh episode
  T3/P3/A3 UNSELECTED 10, claim-sheet test 2, vignette test 5,
  A3 uji 1, contact sheet basi 5); result/ tersisa 66 file
  terkunci, MANIFEST.json disaring ke 66 entri locked.
  CATALOG.md ditulis ulang sesuai keadaan sebenarnya (versi lama
  basi migrasi v1: mengklaim tidak ada aset disalin ke v2 dan
  semua UNSELECTED). Catatan penghapusan di
  creator/support/superseded.md. Gate inventory
  data_sheets_check.py FAIL entri tidak terkunci + tes negatif
  fixture (test/UNSELECTED FAIL, manifest asli 66 locked,
  disk == manifest, file terhapus absen). Script bukti test
  creator/scripts/uji_terkecil.py dihapus; pohon_keluarga.py
  tidak lagi punya data bawaan (isi per episode eksplisit dari
  shot-plan, muat tanpa berkas ditolak jelas), tes pohon memakai
  fixture sintetis kecil. Checklist review butir 11 locked-only.
- Why: aset superseded/test di folder result yang sama dihapus,
  bukan hanya ditandai; katalog basi menyesatkan agent berikutnya.
  Aturan [TEST] D-06–D-14 tetap di rules §3–§5 tanpa file contoh;
  bukti baru masuk result/ hanya sesudah dikunci Skipper.

## [4.8.1] - 2026-12-28

- Who: Kowalski Lane C, paket perbaikan tanpa-vonis review Opus repo keseluruhan, persetujuan Skipper 2026-12-28 05:49 WIB. Tanpa commit/push/hapus/unduh; lima vonis tertunda tidak dikunci.
- What: status 6 entri result/MANIFEST.json tidak lagi menyebut C3c terkunci (C3c tidak pernah dikunci, dihapus 2026-12-27 20:03 §1O); VERSION disamakan ke changelog teratas 4.8.0 lalu patch ini.
- Why: review Opus P2.
## [4.8.0] - 2026-12-27

- Who: Kowalski atas vonis Skipper 2026-12-27 20:03 WIB.
- What: C3c date chip deleted (result/c3c 2 PNG + MANIFEST, catalog D-04, panel_datasheet model, checker variant); locked cards now T3/P3/A3 only. Year chip = code red-blip 30s model, environment §1O.
- Why: Skipper: C3c was never locked by him.

## [4.7.1] - 2026-12-26

- Who: Kowalski (lane D2), Opus gate review 612bd25, Skipper
  loop order 2026-12-26 23:05 WIB (no file deleted).
- What: uji_terkecil.py no longer references the deleted
  scale-bar alpha asset (caption + token list); compass token
  stays (world zoom only, then fade, §1A).
- Why: the script would fail opening a PNG removed with the
  §1A scale-bar removal. Patch: reference fix only.
- Integrasi lane G: digabung sesudah lane F 4.7.0; isi kedua
  lane dipertahankan, versi 4.7.1 (patch D di atas minor F).

## [4.7.0] - 2026-12-26

- Who: Kowalski (lane F2) menerapkan review Opus sungguhan
  per kelompok + laporan lane A kapan-pakai, atas perintah
  Skipper 2026-12-26 23:05-23:06 WIB. Model terkunci tidak
  diubah; yang belum divonis tetap [TEST pending Skipper];
  tidak ada file dihapus.
- What: Kapan-pakai kartu/family-tree/scroll, lisensi border/kartu/family NOT verified ditegaskan pending, status tetangga diperbarui, checker menerima card_type scroll + fixture.
- Review perbaikan Opus: temuan lanjutan diterapkan di paket yang sama.
- Why: status LOCKED/TEST/UNSELECTED dan aturan kapan-pakai
  harus konsisten antar SKILL/README/rules/MANIFEST/checker
  supaya perencana shot-plan tidak menebak dan aset
  superseded/NOT verified tidak lolos diam-diam.

## [4.6.0] - 2026-12-26

- Who: Kowalski, on Skipper's verdict 2026-12-26 23:02 WIB
  ("Oke kunci") over the family-tree base-parch sheet.
- What: rules §10 locks the family-tree visual model: genealogical
  layout after the Queen Victoria reference (general layout only,
  licence NOT verified), five aligned 1920x1080 RGBA layers stacked
  base-parch -> border -> tree -> portrait -> name-border; base =
  locked Rel Thumbnail parchment one whole sheet (2048x1152,
  sha256 d9bf14a4...) resized 1920x1080 no crop/patch + title text,
  plain parchment base superseded and not in repo; border = double
  gold frame + baroque filigree four corners + ornamental gold
  crown inside the border above the title; portrait = oval
  medallions clipped from kartu tokoh variation B sepia sketch,
  symbolic token faces, clean supersample+feather masking;
  name-border = name plaques + JOCHI/HIS PRINCES nodes + relation
  pills (cousins, sons of Tolui — brothers, his sons, of Jochi's
  house) + closing plaque, neat labelling; Cormorant SC + Italianno
  code text, never generator lettering; content per episode from
  data, Mongol 1257 specimen not a content template. §2 visual form
  superseded where it conflicts, §2 content rules stay; the
  multi-state/multi-dynasty engine stays [TEST pending Skipper],
  nothing else locked by this package. Five layers + final
  composite in result/family-tree/, two proof sheets in
  result/contact-sheet/, builders creator/scripts/
  buat_family_tree_layer.py + buat_family_tree_base_parch.py
  (generative bust/crown/corner sources outside repo, recorded
  honestly in §10), 8 MANIFEST entries locked, review checklist
  item 10 added. Verified: recompositing repo layers = final
  composite max diff 0/255, alpha corners 0 on the four alpha
  layers, base opaque.
- Why: the judged sheet becomes a reusable locked model with
  separable layers instead of one flattened picture, so the next
  episode's tree is built from data in the same form.

## [4.5.0] - 2026-12-26

- Who: Kowalski, on Skipper's verdict 2026-12-26 20:34 WIB
  ("Oke kunci keduanya sebagai variasi") over the kartu tokoh
  revision sheet, plus his 20:35 WIB addition that the rules be
  written down ("aturan-aturannya juga ditulis ya").
- What: rules §9 locks the kartu tokoh in two variations, both
  locked as variations (neither replaces the other; §1 T3
  variation-3 unchanged): A panel lengkung Art Nouveau, thin soft
  light-brown outline, slight colour only (parchment cream,
  dusty-rose wash, faded tan), pale sun halo, curved lines cutting
  the panel, skyline below, ribbon plaque; B sketsa sepia handbook,
  fine sepia ink on cream parchment, four-corner filigree, brown
  wing-emblem disc, figure somewhat side-on, ornamented plaque.
  Face may face viewer or turn aside on this card (§1 symbolic
  token exception to still ST-13), facial detail simplified (A
  more indistinct, B a little clearer) while the artwork stays
  sharp — the blurred version was rejected; name/title set in code
  (Cormorant SC + Italianno) on the generated empty plaque, never
  generator lettering; Qutuz specimens are form examples, not a
  face/costume template; reference licence NOT verified.
  Specimens in result/t3/, proof sheet in result/contact-sheet/,
  builder/checker creator/scripts/kartu_tokoh_sheet.py (rebuild
  byte-identical to the judged sheet), 3 MANIFEST entries locked,
  review checklist item 9 added.
- Why: a locked model without written rules drifts at the next
  figure; §9 makes the two variations reusable for the next
  figure/episode and records what is forbidden (firm outline and
  many colours in A, overall blur, realistic portrait detail,
  generator letters, licence claims).

## [4.4.2] - 2026-12-26

- Who: Kowalski, on Skipper's correction 2026-12-26 19:54 WIB
  ("Beda" — the 4.4.1 example was the wrong image; attach a crop
  to the city image only).
- What: §8 example image replaced — now cropped to the city image
  only (panel A, box 88,118,602,482, 514x364) from the placement
  sheet A-F Skipper sent, same file
  `result/scroll/20261226-baghdad-data-sheets-scroll-still-contoh-kota.png`;
  rules caption and MANIFEST entry (size/sha256/status/source)
  updated. Production alpha specimen unchanged.
- Why: the example in the rule must be the image Skipper actually
  pointed at, city only, no border/panel/scroll.

## [4.4.1] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 19:52 WIB
  ("Contoh imagenya lampirkan ya").
- What: example city image attached inside rules §8 — the locked
  Baghdad still specimen cropped to its alpha bbox and composited
  on parchment cream (246,236,212) at
  `result/scroll/20261226-baghdad-data-sheets-scroll-still-contoh-kota.png`
  (1208x726), embedded in `creator/data-sheets-rules.md` so the
  colouring, medium, and feathered edge are visible where the
  rule is read; MANIFEST entry added (locked, §8). Presentation
  crop only: the full-canvas alpha production specimen is
  unchanged, and the faint pink keying fringe stays recorded as
  a defect, not style.
- Why: a style rule without its specimen image drifts; the
  example must sit in the rule itself, not only be named by path.

## [4.4.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 19:51 WIB
  ("Setelah itu buat aturan visual still data sheet menggunakan
  pewarnaan dan style seperti ini. Fokus ke image kotanya bukan
  ke bordernya ya").
- What: rules §8 locks the scroll data-sheet still's city-image
  colour and style — translucent watercolour + fine sepia ink on
  aged parchment, cream sky, sandstone/ochre/muted-gold
  architecture, muted teal/sage accents only, panoramic layered
  skyline with a foreground place anchor, irregular feathered
  alpha edge dissolving into the scroll, no baked border/text,
  pink keying fringe recorded as a defect, mandatory generation
  style block, palette anchors measured from the locked Baghdad
  specimen (median opaque (209,176,124)) as description, not a
  numeric gate. Scope is the still layer inside §6/§7 only; the
  Delacroix episode-still style (still ST-01–ST-05) is unchanged.
  Review checklist item 8 and recurring-defects entries added.
- Why: the city image carries the sheet's place and mood; without
  a written style each new city still drifts (photoreal, saturated,
  hard-edged) and stops sitting on the parchment scroll.

## [4.3.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 19:48 WIB
  ("Nice. Ini border typenya cuma 1 macam kan? Ada beberapa
  lainnya. Buat aturan untuk menggunakan secara variatif dan
  flow memotong jangan scale tadi").
- What: rules §7 locks variative border use (eight surviving
  types in rotation R1C1->R1C5->R2C1->R2C3->R2C4->R2C5->R3C3->
  R3C4, never one type everywhere, never same type twice in a
  row) and the flow potong-jangan-scale (regenerate the chosen
  type at the panel ratio on magenta, key to alpha sepia/opacity
  80%, cut to ornament bbox, place as-is without resize, shift
  font to border centre). Applied to placements A-F with six
  different types (A=R1C1, B=R1C5 as-is; C=R2C1, D=R2C3 wide;
  E=R2C5; F=R3C3 regenerated+cut); result/scroll-variasi/ holds
  generate raw + still/border/border-potong/font alpha layers,
  creator/scripts/scroll_border_variatif.py builds and checks
  (6/6 PASS), contact sheet in result/contact-sheet/, 29
  MANIFEST entries locked, border licence NOT verified.
- Why: one border type everywhere is monotonous, and scaling a
  border to a panel flattens/stacks its ornaments; regenerating
  at ratio and cutting keeps ornaments round and uncrowded.

## [4.2.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 19:42 WIB
  ("Oke kunci ini untuk data sheet peletakan 1. Pastikan
  1. Peletakan font tengah dari border text 2. Pisah font,
  base gulungan, still, dan border text sebagai layer").
- What: scroll peletakan 1 locked in creator/data-sheets-rules.md
  §6; result/scroll/ holds the four separate 2048x1152 alpha
  layers (base gulungan, Baghdad still specimen, 8 surviving
  border variants sepia/scale 80%/opacity 80%/+80px, one font
  layer per border centred on that border's bbox cx within
  0.5 px); creator/scripts/scroll_peletakan1.py centres any new
  text layer and verifies layers/alpha/centres (8/8 PASS);
  locked contact sheet in result/contact-sheet/; 19 MANIFEST
  entries locked, border licence recorded NOT verified
  (Pinterest clipart).
- Why: Skipper's eye verdict locks the model; font centring and
  layer separation are part of the lock, not optional.

## [4.1.1] - 2026-12-26

- Who: Kowalski, manifest label repair alongside Skipper's
  2026-12-26 17:59 WIB environment decision.
- What: 6 locked T3/P3/A3/C3c entries in result/MANIFEST.json no
  longer carry the lagging "; UNSELECTED — awaiting Skipper
  selection" tail (it made classify_status read them unselected,
  contradicting the 2026-12-23 11:01 lock). Test/UNSELECTED
  entries untouched.
- Why: manifest status must match the locked verdict.

## [4.1.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 17:47-17:51 WIB
  ("Yaudah. Terapkan saran mereka", "Kalau perlu generatif
  gapapa", font Cormorant+Italianno utama Alegreya opsi tambahan,
  "Lanjutkan keduanya juga"), applying the Opus+Gemini
  data-sheet/raw-asset review. Form [TEST pending Skipper]
  unless a lock is named.
- What: five families in creator/data-sheets-rules.md §5;
  lembar_klaim one two-column engine (A3/D-06/D-09, before-after
  and quote inside families) + gambar_rantai D-08; panel/pohon
  overflow gates, no silent truncation; Cormorant SC + Italianno
  primary font, Alegreya documented option; Mongol tree Tolui
  node, neutral colour, subtitle-safe plaque, fresh 20261226
  proof renders + Aleppo-Damascus, A3 korban, rantai khalifah,
  contact sheets (uji_terkecil.py).
- Why: one rule one home; gaps closed with proof renders, missing
  sourced material recorded BELUM ADA instead of invented.

## [4.0.1] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 09:34 WIB
  (script/code in creator/, jpg/image results in result/,
  for all raw-asset folders).
- What: code files moved from `result/` to `creator/scripts/`;
  their entries removed from `result/MANIFEST.json`. Canonical
  rule in `../../README.md`, enforced by ownership checker.
- Why: one kind of material, one home.

## [4.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:38 WIB ("Lakukan kanonikal ini di semua folder raw asset" —
  folder named for the asset type, no `calon xxx` folder).
- What: 17 file(s) regrouped by type: `locked/` and `test/` status folders dissolved into type folders (`t3/`, `panel/`, `contact-sheet/`, `claim-sheet/`, `vignette/`); `family-tree/code/` flattened into `family-tree/`.
  Status/episode stay in file names and `MANIFEST.json`
  (`old_name` records each previous path); file names unchanged.
- Why: one canonical folder grammar across all raw-asset
  skills — folder = type, never status, episode or candidacy.
  Ownership checker now FAILs `calon*`/`locked`/`test`/
  `*-terkunci`/`episode-*` folders and loose `result/` root files.

## [3.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:35 WIB ("rename menjadi jenisnya. Ga ada folder calon xxx").
- What: 13 file(s) renamed out of `calon-20261225/`
  into type folder(s) `result/a3/`, `result/c3c/`, `result/contact-sheet/`, `result/p3/`, `result/t3/`;
  `calon` also removed from file names (status stays in
  MANIFEST.json, `old_name` keeps the previous path).
- Why: folders are named by asset type, never `calon-xxx`.
  Major bump: asset paths changed (incompatible).

## [2.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:32 WIB ("Tata ulang isi folder bekas migrasi ... harusnya
  masuk ke result nih yang bekas migrasi").
- What: 35 migrated asset file(s) moved `assets/` -> `result/` (subfolders and file names unchanged, MANIFEST.json now in `result/`); `support/` -> `creator/support/`, `tests/` -> `review-qc/tests/`. This skill's folders are now only `creator/`, `result/`, `review-qc/`.
- Why: migrated material belongs in `result/`, not in a separate
  `assets/` folder; skill structure is creator/result/review-qc
  only. Major bump: asset paths changed (incompatible).

## [1.3.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:21 WIB ("Oke coba pecah dulu" — split engine v1 per v2 stage).
- What: 5 engine v1 Python files moved into this skill
  (creator/scripts/, tests in tests/): info.py, lembar_klaim.py, panel_datasheet.py, pohon_keluarga.py, test_panel_pohon.py. Byte-identical
  copies from the v1 working tree (sha256 verified); no behaviour
  changed. Full split map: skill/00-tools/ENGINE-MAP.md.
- Why: engine v1 was one block per episode; v2 is split per stage
  01-08, so each module now lives with the skill that owns its
  rules. Minor bump: new scripts added, no rule meaning changed.

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## [1.2.0] - 2026-12-25

- Who: Kowalski, on Skipper's order 2026-12-25 21:41 WIB.
- What: 12 generated candidate asset(s) [UNSELECTED calon] in
  `assets/calon-20261225/` (footage-finder: candidate list only, no
  external file) from Baghdad script v2.9 + map-classic style,
  manifest sha256/licence entries, contact sheet in `result/`.
- Why: Skipper asked for all raw-asset candidates generated before
  locking; schematic candidates only, nothing locked before his
  per-folder verdict. Minor bump: new candidate material.

## [1.1.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  21:28 WIB, applying the Opus + Gemini four-style review
  (map-based / Fern / Vox / Atlas classic, measured deconstructions
  in `reference/episode/umum/`).
- What: [TEST] §4 density and negative space: prune secondary content first, minimum geographic anchor stays, locked T3/P3/A3/C3c furniture unchanged, no numeric density gate (edge data does not yet separate content from texture).
- Why: Skipper ordered both reviewers' suggestions applied, in
  Gemini's priority order (data-sheets, shot-plan, motion stepped,
  ink trail last), all as [TEST] with Gemini's modifications; no
  locked rule changed, no score, no new gate. Minor bump: new test
  rules added.

## [1.0.2] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's order 2026-12-25 18:05 WIB.
- What: Renamed 17 migrated asset file(s) under `assets/` to
  `YYYYMMDD-<episode>-<skill>-<type>-<short-name>`; manifest entries
  record `old_name`, sha256 unchanged, LFS objects not re-uploaded.
  Python module files, `LICENSE-*` and `MANIFEST.json` keep their
  standard names (renaming them would break imports/licence/index).
- Why: Migrated v1 assets still carried v1 names; Skipper ordered
  all assets renamed to the naming rule.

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
