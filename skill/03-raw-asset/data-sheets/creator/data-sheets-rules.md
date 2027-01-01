# Data-sheets rules

Selection made 2026-12-25 from `../CATALOG.md` under Skipper's
order "Langsung aja semua berurutan" (2026-12-25 16:25 WIB). Catalog
IDs are cited per rule so every classified item has a disposition.
One rule, one home: neighbouring folders are pointed at, not copied.

[LOCKED-only result, Skipper 2026-12-28 17:31 WIB "Sisakan yang
udah dikunci coba"] `result/` holds the 49 locked files only; the
29 test/UNSELECTED example files were deleted (record:
`creator/support/superseded.md`). The [TEST] rules below (§3–§5)
remain rules awaiting Skipper's eye, but they have no example
files in this repo; a proof enters `result/` only once locked.
Gate inventory FAILs any non-locked entry.
[LOCKED Skipper 2026-12-28 18:09 WIB "Oke rapikan folder data
sheet sekatanh. Harisnya cuma ada 3 ya? Family tree, scroll fact
dan kartu tokoh?"] `result/` currently has three groups:
`family-tree/` (8), `scroll-fact/` (38: peletakan 1 + border
variatif + contoh kota sepia + contact sheets), `kartu-tokoh/`
(3). The old `scroll/`, `scroll-variasi/`, `t3/` and
`contact-sheet/` folders were merged into their group; gate
inventory FAILs old merged folders and unrecorded new folders
(new-folder rule next).
[LOCKED Skipper 2026-12-28 18:13 WIB "Oke buat aturan. Jima nanti ada perlu data sheet. Bisa recrete baru dengan folder yang baru juga"] The three
groups are the current locked structure, not a closed set. If a
future episode needs a data sheet that fits none of them, it may
be recreated new in a NEW group folder under `result/` — never
forced into family-tree/scroll-fact/kartu-tokoh, and never by
reviving a merged/deleted folder (scroll/, scroll-variasi/, t3/,
contact-sheet/, panel/, claim-sheet/, vignette/). A new folder
requires Skipper's verdict first: the proof is shown to his eye
and locked before anything enters `result/` (locked-only rule
above stands; UJI/test proof stays outside `result/`). The new
group is recorded in the same package in `CATALOG.md` (group row
+ verdict), here in the rules (its own section), and
`result/MANIFEST.json` (locked entries carrying the verdict);
gate inventory recognises a new group only when CATALOG and
these rules both record it with a Skipper verdict + date, and
FAILs an unrecorded new folder. Shot-plan data beats reference
the new group in the data-sheets inventory (dipakai + ref) like
any locked group.

[LOCKED Skipper 2026-12-23] Shared furniture: parchment plaque (246,236,212), sepia frame
(122,90,52), event red (154,44,36), shield CoA terkunci 50×61 dari `../shield/result/`
(no invented emblem; shield kartu = CoA terkunci, rescan 2026-12-27). Sheet font [LOCKED Skipper 2026-12-26
17:49 WIB]: Cormorant SC + Italianno primary (OFL files in
typography/result/font), Alegreya documented additional option
(font_opsi="alegreya" in every renderer), never deleted. Card
geometry of §1 unchanged by the font swap; rendered form stays
[TEST pending Skipper] until his eye passes it.

## §1 Variation-3 cards (D-01–D-04) — panel version superseded

[DELETED Skipper 2026-12-28 18:08 WIB "Hapus"] The old
T3/P3/A3 panel version files (panel docs+config, T3 visual
reference, cream portrait, before/after sheet) were deleted
from `result/` + MANIFEST, superseded by the sepia scroll
(§6–§8). The card content rules below remain as history of
the information shapes; no panel file is a locked asset or
style reference any more. Gate inventory FAILs old panel files.
Status mati ditegakkan (D1 review Sonnet raw1-5, vonis
Skipper 2026-12-28 18:42 "Perbaiki"): selection
`card_type` T3/P3/A3 ditolak gate data_sheets_check dan
renderer `panel_datasheet.draw_panel_data_sheet` menolak
model T3/P3/A3 (POHON tetap); pengganti kartu-tokoh-a/b,
scroll, family-tree.

- [SEJARAH, panel mati 2026-12-28; dulu LOCKED 2026-12-23] T3 figure card (D-01): generative
  outline court-card portrait in plaque cream (symbolic token face,
  not a claim of the real face), name in event red, shield level
  with title+subtitle, portrait box flush cap-height to last data
  row, figure scaled with headroom, head/turban never cropped.
  The symbolic token face is a conscious exception to the still
  silhouette rule (still ST-13), recorded here so neither rule
  silently overrides the other.
  Placement gate required before production use.
- [SEJARAH, panel mati 2026-12-28; dulu LOCKED 2026-12-23] P3 event+consequence (D-02): title +
  chronology + consequence, same furniture.
- [SEJARAH, panel mati 2026-12-28; dulu LOCKED 2026-12-23] A3 numbers hedge-first (D-03):
  uncertainty is the headline, competing claims side by side with
  sources, weaker claim dimmed never struck through.
- [DELETED Skipper 2026-12-27 20:03] C3c date chip: never
  locked by Skipper, removed; year chip = code red-blip
  30s model (environment §1O), not a data-sheet card.

## §2 Family tree (D-05)

- [LOCKED Skipper 2026-12-24] Approved type, "lower" style:
  house-coloured relation/house labels, dashed coloured lines for
  indirect/broken relations, red only conflict, grey only dead/
  departed, shield CoA terkunci per house (`../shield/`, UI token, not a period-arms claim).
  Main visual of its beat only, kinship beats only, state changes
  between appearances and follows shot story year, verified
  relations only, allies outside tree on dashed lines. Known v1
  example defects (wrong line attachment, card crossing frame,
  covered text) must be fixed before production — defect list is
  part of the lock, not optional. Visual form superseded by §10
  [LOCKED Skipper 2026-12-26 23:02 WIB] where the two conflict;
  this section's content rules remain in force (see §10).

## §3 Test types and model (D-06–D-14) — all [TEST pending Skipper]

- [TEST pending Skipper] Two opposing claims (D-06), one-block
  timeline (D-07), debt/money chain (D-08, unverified amounts not
  displayed), two-city comparison (D-09, verified figures only,
  empty stays empty), small map + name list (D-10, explicitly not
  inset over still).
- [TEST pending Skipper] Vox-classic-Atlas model (D-11, selected to
  try 2026-12-24, not final-locked): Vox technique (one highlighted
  phrase, empty container filled as words spoken, chart follows
  claim, running counter) in classic grammar — parchment, wash,
  Alegreya, Delacroix vignette one third (still ST-43), thin sepia
  rule, red highlight. Only two-claims implemented. Does not replace
  D-01–D-05. Raw Vox dark/yellow/collage look rejected.
- [TEST pending Skipper] Empty→filled→dimmed claim states (D-12,
  WARN, default filled so old data unchanged); fullscreen-by-
  information-amount sizing (D-13); data-sheet inset anchor readable
  territory crop (D-14, 586×330/44 px label is a proposal; distinct
  from map inset typography T-11).
- [TEST pending Skipper, beegnyc trial proposal] Empty container
  shown before its words are spoken is pre-training for data: the
  sheet's shape is introduced before its mechanism does work.
  Diagnosis only; never delays a locked card.

## §4 Density and negative space [TEST]

- [TEST 2026-12-25, Opus+Gemini four-style review, Skipper order
  21:28 WIB; priority 1 of 4] Secondary content is pruned first:
  a data sheet carries the claim the VO beat makes plus the minimum
  geographic/contextual anchor needed to place it, and negative
  space rises around that claim. Furniture panel T3/P3/A3 mati 2026-12-28;
  (§1) is not revived — density falls inside the furniture, the
  furniture itself is not redesigned by this test.
- [TEST 2026-12-25] Pruning order: duplicate labels, secondary
  rows, decorative vignette area, then secondary claims. Never
  pruned: the hedge on an A3 number, the source of a competing
  claim, the minimum place anchor, or a name the VO speaks.
- [TEST 2026-12-25] Evidence limit recorded with the rule: the
  measured edge density (Atlas 0.092 vs Vox 0.011) does not yet
  separate map content from texture/furniture, so this test claims
  readability relief, not a measured edge target. No numeric
  density gate until that separation is measured; a sheet pruned
  to a bare map with furniture dominating is a failed variant,
  judged by Skipper's eye, not by a score.

## §5 Five families, applied 2026-12-26 [TEST pending Skipper]

Applied on Skipper's order 2026-12-26 17:47 WIB ("Yaudah. Terapkan
saran mereka") from the Opus+Gemini data-sheet/raw-asset review.
Form is [TEST pending Skipper]; nothing here is locked by being
applied. No new type until status/source/renderer are consistent.

- [TEST] A data sheet carries only what map and ear carry badly:
  disputed/hedged numbers, kinship, parallel comparison, dense
  dates, cause-effect chains. Geographic movement is the map's;
  atmosphere is the still's.
- [TEST] Five families (nama bentuk informasi; panel T3/P3/A3 mati 2026-12-28, wujud aktif kartu tokoh/scroll): Tokoh T3 (D-01); Peristiwa P3
  (D-02/D-04, quote-card inside this family, verified Juwayni
  only — quote text BELUM ADA in this folder, renderer refuses a
  quote without its source attached); Klaim & banding A3/D-06/D-09
  one two-column parameterised engine (lembar_klaim.gambar,
  before-after inside this family, not a loose type); Relasi D-05
  family tree (multi-state/multi-dynasty engine pohon_keluarga,
  not one Mongol picture); Rantai D-08 (lembar_klaim.gambar_rantai,
  cause/debt nodes, unverified nominal never displayed, a value
  without attached source is an error).
- [TEST] D-10 is map composition, D-11 style, D-12 claim states
  (kosong/terisi/redup, at most one terisi = sorot satu), D-13
  layout, D-07 timeline postponed (clashes with Rel). Vox/Fern
  contribution is rhythm — staged reveal, one highlight — not
  look: sterile white and dark ground rejected, parchment stays.
- [TEST] Density: max 2 columns, 4 rows per column, parchment
  negative space >=30% (kerapatan() gate). Sources attach to the
  number/claim they support. Silent truncation is a bug class:
  overflow raises/returns gate errors in every renderer
  (lembar_klaim, panel_datasheet, pohon_keluarga), never cuts.
- [TEST] Mongol tree defects fixed neutrally: Tolui explainer node
  connects Genghis to the four brothers, red only conflict,
  Ariq/Kublai colouring no longer takes sides, plaque clear of
  the subtitle zone; two Great Khans 1260 shown in retak state.
  Proof renders were deleted 2026-12-28 (test files, see
  superseded.md); the locked five-layer model is §10.
- Status aset tetangga dibaca di foldernya: ../environment/
  (§1A furniture: kompas LOCKED, scale bar tidak dipakai,
  border sobekan furniture dihapus 2026-12-28; §3 mask [TEST UNSELECTED]),
  ../kepung/ [LOCKED], ../panah-contact/ [LOCKED].
  Overlay M1/M2 BELUM ADA (no source in repo, not drawn);
  Sicily debt chain sheet BELUM ADA (engine ready, sourced nodes
  not yet in repo; nominal never shown unverified).

## §6 Scroll peletakan 1 [LOCKED Skipper 2026-12-26 19:42 WIB]

- [LOCKED Skipper 2026-12-26 19:42 WIB] Scroll data-sheet,
  peletakan 1: still left, text panel right, on a parchment scroll.
  Four separate alpha layers, all 2048×1152, stacked base gulungan
  (scroll) -> still -> border text -> font; never flattened into one
  image for production. Assets in `result/scroll-fact/`, checker and
  centring helper in `creator/scripts/scroll_peletakan1.py`.
- [LOCKED Skipper 2026-12-26 19:42 WIB] Font/text block centred
  horizontally on the chosen border's alpha bbox centre (font cx ==
  border cx within 0.5 px, verified per border by the checker);
  vertical placement as approved in the locked sheet. New text is
  rendered as its own font layer (Cormorant SC + Italianno) and
  centred with `centre_font()`, never baked into base/still/border.
- [LOCKED Skipper 2026-12-26] Eight border variants survive
  (R1C1, R1C5, R2C1, R2C3, R2C4, R2C5, R3C3, R3C4); the seven
  Skipper marked (R1C2, R1C3, R1C4, R2C2, R3C1, R3C2, R3C5) are
  deleted and not revived. Border form: vintage ornamental recreated
  from Pinterest pin 665688388649108498 pixels, sepia ink matching
  the border-pisah sheet, scale 80%, opacity 80% (alpha max 204),
  shifted +80 px right. Licence of the pin clipart is NOT verified
  (recorded in MANIFEST.json); do not claim it as own artwork.
  AKAN DIGANTI (Skipper 2026-12-29 11:46 WIB, "Nanti ini aku
  ganti", "Tandai dulu di repo"): every border from that pin is
  marked `akan_diganti` in MANIFEST; test clips may use it, final
  render is refused until the marked files are replaced. Do not
  make a substitute border on your own.
- Still layer is per-episode (acuan gaya: contoh sepia §8); swapping the still does not unlock base/border/font
  geometry. Other placements (panel left, still top, ...) are not
  locked by this section.
- [Skipper 2026-12-29 14:46 WIB, "Jangan menyentuh bagian gulunagn.
  Dan fontnya terlalu besar. Minta juga deskripsi sehingga bagian
  deskripsi tidak terlalu kosong"] Berlaku untuk semua scroll:
  1. Tidak ada isi yang menyentuh gulungan atau bayangannya
     (`GULUNGAN_X`). Gambar ditaruh renderer di tengah ruang antara
     gulungan dan border, tepinya melebur (§8), dan berhenti di atas
     subtitle dua baris. Gambar boleh dikecilkan, border tidak.
  2. Judul kecil di atas (`JUDUL_SCROLL_PX`), deskripsi di bawahnya
     (`DESKRIPSI_PX`); keduanya tidak menyentuh hiasan border.
  3. Deskripsi wajib: `kartu.deskripsi {teks, sumber[]}` di shot plan.
     Isinya satu fakta tambahan yang menjelaskan judul, bersumber,
     bukan ulangan narasi. Judul dan deskripsi bersama paling banyak
     3 kata per detik lama adegan [TEST].
  Penolaknya: `scroll_peletakan1.cek_letak_scroll` (renderer) dan
  `data_pakai.kurang_deskripsi` (gate 04 dan adapter).

  Contoh benar: judul "The canals were already failing", deskripsi
  "The Nahrawan canal fed Baghdad. Breached in 937, it had mostly
  silted up by the 1220s, and its farms stood empty."
  Contoh salah: deskripsi "Baghdad's canals had been failing before
  Hulagu came" (mengulang narasi), atau judul saja.

## §7 Border variatif + flow potong-jangan-scale [LOCKED Skipper 2026-12-26 19:48 WIB]

- [LOCKED Skipper 2026-12-26 19:48 WIB] The eight surviving border
  types (§6) are used VARIATIVELY, in rotation: one type is never
  used for every placement, two consecutive data-sheets never use
  the same type, and the rotation continues across sheets until all
  eight have appeared before any repeats. Rotation order:
  R1C1 -> R1C5 -> R2C1 -> R2C3 -> R2C4 -> R2C5 -> R3C3 -> R3C4.
  A placement sheet showing one type everywhere fails this rule.
- [LOCKED Skipper 2026-12-26 19:48 WIB] A border is NEVER scaled or
  stretched to fit a panel box (ornaments go flat and stack up).
  Flow potong-jangan-scale: (1) fix the placement's panel ratio;
  (2) if the chosen type already has that ratio, use it as-is;
  (3) if not, REGENERATE that type at the panel ratio on solid
  magenta, same ornament style; (4) key magenta -> alpha, sepia
  ink ramp of §6, opacity 80% (alpha max 204); (5) CUT (crop) to
  the ornament alpha bbox; (6) place the cut result as-is, without
  resize, centred on the panel; (7) shift the font layer (never
  scale it) until its centre is the border centre (§6).
- Applied 2026-12-26: placements A-F use six different types
  (A=R1C1, B=R1C5 as-is; C=R2C1, D=R2C3 regenerated wide
  1248x384; E=R2C5 704x544; F=R3C3 768x640; all cut, none
  resized). R2C4 and R3C4 are next in rotation. Assets in
  `result/scroll-fact/` (border, border potong, font
  per placement; the six coloured still layers were deleted
  2026-12-28 18:07 WIB, magenta fringe, see §8; the solid-magenta generate-raw intermediates
  were deleted 2026-12-28 18:02 WIB on Skipper's verdict "Yang
  magenta itu hapus deh. Terus image style yang buat acuan ini ga
  seperti iti" — magenta is the chroma-key ground of step (3),
  never the style; the style reference is §8's locked specimen
  still + example image and the sepia border/base layers of
  §6, and a future regeneration's magenta raw stays outside
  `result/`), builder/checker
  `creator/scripts/scroll_border_variatif.py` (6/6 PASS: font-border
  centre offset <=0.5 px, corner alpha 0, alpha max 204), sheet in
  `result/scroll-fact/`. Four separate alpha layers (§6) still
  apply to every placement. Border licence remains NOT verified
  (§6) for the pin-derived types and their regenerations.

## §8 Scroll data-sheet still: city-image colour and style [LOCKED Skipper 2026-12-26 19:51 WIB]

Scope first: this section governs ONLY the still layer inside a
scroll data-sheet (§6/§7). It is about the city image itself, not
the border, base scroll, or font. It does not replace the episode
still style in `../../still/creator/still-rules.md` (Delacroix
ST-01–ST-05); a fullscreen/panel episode still keeps that style.
The former Baghdad city still specimen (formerly `result/scroll/`,
now deleted; the scroll group lives in `result/scroll-fact/`)
was deleted 2026-12-28 18:07 WIB on Skipper's verdict "Oke
lakukan": it was the coloured still with pink/magenta keying
fringe (22.1% of semi-transparent edge pixels pink; its six
scroll-variasi placement stills 22.7–23.0%, also deleted).
The style reference that remains is the sepia parchment
example image below; its architecture is Baghdad content,
not a template to copy onto other cities.

![Contoh still kota data-sheet scroll — Baghdad, watercolour sepia di perkamen, tepi alpha feather](../result/scroll-fact/20261226-baghdad-data-sheets-scroll-still-contoh-kota.png)

Example image (attached on Skipper's order 2026-12-26 19:52 WIB,
"Contoh imagenya lampirkan ya"; corrected 19:54 WIB — the first
attachment was the wrong image): cropped to the city image only
from panel A of the placement sheet A-F Skipper sent, so the city
image and its colouring read in this document without border,
panel, or scroll. Since the coloured alpha specimen was
deleted 2026-12-28 18:07, this sepia example is the style
reference; a production still layer is generated per
episode/place in this style, fringe-free.

- [LOCKED Skipper 2026-12-26 19:51 WIB] Medium: translucent
  watercolour with fine sepia ink linework on aged parchment.
  Visible paper grain, soft wash gradients, and atmospheric haze;
  architecture detailed enough to read as a real place, but never
  photoreal, 3D-rendered, flat vector, medieval miniature,
  engraving, or heavy oil impasto. Warm diffuse daylight, golden
  haze; smoke only when the story beat calls for it.
- [LOCKED Skipper 2026-12-26 19:51 WIB] Colouring follows the
  specimen: parchment-cream sky and highlights, sandstone / ochre /
  muted gold as the dominant architecture colours, sepia-brown ink
  and shadow, and muted teal-blue plus sage/olive only as accents
  (domes, water, foliage). Measured anchors from the specimen's
  opaque pixels, recorded as description, not a numeric gate:
  median (209,176,124); dominant cream ~(240,208,176), sandstone
  midtones ~(208,176,112) and ~(176,144,80), sepia shadow
  ~(112,80,48). Saturated modern colour, neon, mint/sterile white,
  and dark grounds fail. A pink/magenta fringe left by keying is a
  defect to clean (despill), never part of the style.
- [LOCKED Skipper 2026-12-26 19:51 WIB] Composition: a panoramic
  cityscape read at a distance — layered skyline with the place's
  own landmarks, a foreground anchor that places it (river, coast,
  road, plain, harbour), and parchment-negative sky above. The
  image dissolves into the scroll through an irregular feathered
  watercolour alpha edge; no hard rectangular photo edge, no frame
  or border baked into the still layer, no text/signage/glyphs.
  The still stays its own alpha layer in the §6 stack, generated
  per episode/place; swapping it does not unlock base/border/font.
- [LOCKED Skipper 2026-12-26 19:51 WIB] Content fidelity still
  binds inside this style: year + region in the brief, architecture,
  vegetation, vessels, and dress from a sourced period profile of
  that place (still ST-18/ST-20 pointed at, not copied); generic
  orientalist fantasy pasted onto any city fails. People, if any,
  are tiny and anonymous; named figures keep the still silhouette
  rule (ST-13); non-graphic consequence only (ST-17).
- Mandatory style block for generating this still (place/year and
  sourced details are added per brief, outside the block):
  "Historic cityscape vignette for a parchment scroll data sheet,
  translucent watercolour and fine sepia ink on aged parchment,
  warm sandstone, ochre and muted gold architecture, cream hazy
  sky, muted teal and sage accents only in water, domes and
  foliage, soft atmospheric depth, irregular feathered watercolour
  edge dissolving into transparency, no rectangular frame, no
  border, no text, no letters, no signage, not photoreal, not 3D,
  not flat vector, no saturated modern colour."

## §9 Kartu tokoh dua variasi [LOCKED Skipper 2026-12-26 20:34 WIB]

Locked on Skipper's verdict 2026-12-26 20:34 WIB over the proof
sheet `result/kartu-tokoh/20261226-umum-data-sheets-contact-sheet-kartu-tokoh-dua-variasi.png`:
"Oke kunci keduanya sebagai variasi" — and his 20:35 WIB addition
that the rules must be written down ("aturan-aturannya juga ditulis
ya"), which is what this section is. Both variations are locked AS
VARIATIONS: neither replaces the other. Panel T3 dihapus
Skipper 2026-12-28 18:08 (status mati); kartu tokoh ini
pengganti aktifnya. A kartu tokoh is the Tokoh family card
used when a named figure is introduced or re-anchored for the viewer; for a new
figure, pick variation A or B per placement (the two may alternate
across figures/episodes) and generate that figure in the chosen
variation's form — the locked specimens below are the form
reference, not artwork to reuse for another person.

- [2026-12-29 13:56 WIB] Untuk kartu apa pun, sekarang dan sesudah
  desainnya diganti: (1) "AI generated" terlihat sepanjang kartu
  tampil, bukan hanya di akhir geseran; (2) pelat nama tidak pernah
  berada di belakang subtitle yang sedang tampil
  (`data_pakai.cek_nama_subtitle`: FAIL di final, HELD di uji).
- [Skipper 2026-12-29 11:55 WIB] Two separate models:
  `kartu-layar-penuh` (the card is the whole screen) and
  `kartu-di-peta` (the card sits on a map beat). The picture always
  comes from `kartu_ref`, so a new design replaces the ref, not the
  code.
- [Skipper 2026-12-29 15:30 WIB "Aku ganti kartu tokoh pakai 2 ini"]
  Tiap tokoh punya dua gambar:

  | Model | Bentuk | Isi gambarnya |
  |---|---|---|
  | `kartu-layar-penuh` | mendatar 16:9, minimal 1920x1080 (2560x1440 lebih tajam) | tokoh di kiri; nama dan deskripsi di langit kanan atas; 160 px terbawah (pada tinggi 1080) tanpa teks untuk subtitle; "AI generated" |
  | `kartu-di-peta` | tegak 768x1984 | pelat nama di atas, tokoh dari samping, "AI generated" di kanan bawah |

  Gambarnya masih UJI dan belum ada di `result/`; kartu tegak
  al-Tusi v2 ada di
  `skill/09-block-result/uji/` (halo samar). Nama dan deskripsi sudah
  tercetak, jadi kode tidak menulis teks kedua; ini pengecualian aturan
  pelat kosong di bawah. Wajah boleh terlihat dari samping, pilihan
  Skipper; tokoh yang sama memakai wajah dan busana yang sama di semua
  gambarnya. Kartu tegak layar penuh (variasi A) hanya isian sementara.
- [LOCKED user 2026-12-31] Kartu tokoh tanpa halo: tidak ada
  lingkaran cahaya, cakram, atau matahari di belakang kepala, di
  model dan variasi mana pun (untuk tokoh Muslim bisa jadi bahan
  komentar). Kartu lama yang berhalo diganti kartu baru; kartu dari
  `dari-muse/kartu-tanpa-halo/` menang atas yang lama.
- Menambah atau menukar kartu: simpan gambarnya tanpa diubah, lalu
  catat letaknya di MANIFEST dalam piksel gambar itu sendiri:
  `kotak_kartu.nama`, `kotak_kartu.deskripsi[]` satu kotak tiap baris,
  `kotak_kartu.wajah` (mendatar); `kotak_kartu.pelat` (tegak); dan
  `label_ai.kotak`. Kode dan aturannya tidak perlu disentuh.
- [UJI, menunggu nilai Skipper] Transisi kedua model, satu definisi
  di `scripts/kartu_tokoh.py`. Shot plan hanya mencatat kapan nama
  dan kota diucapkan (detik beat, diukur dari jeda rekaman); detik
  masuk, tahan, dan keluar dihitung dari situ:

  | Model | Masuk | Tahan | Keluar |
  |---|---|---|---|
  | `kartu-layar-penuh` mendatar | mulai 1,3 kali di dekat tokoh, mundur sampai 1,015 kali tepat 0,2 detik sesudah nama; nama dan tiap baris deskripsi tampil saat diucapkan | minimal 2 detik sesudah baris terakhir; kamera masih mundur pelan sampai kalimat selesai | potong langsung |
  | `kartu-layar-penuh` tegak (sementara) | kartu utuh minimal 0,5 detik; lalu satu gerakan 2,4-4 detik: kartu ke sisi, zoom menyusul sebelum geserannya habis, sampai 0,2 detik sesudah nama; nama tampil saat diucapkan | minimal 2 detik, kamera turun pelan | potong langsung |
  | `kartu-di-peta` | 0,2 detik sebelum nama, selama 0,6: membesar dari sisi arah kota; garis ke titik kota mulai 0,1 detik sebelum kota diucapkan, selama 0,5 | minimal 2 detik, sampai kalimat selesai | 0,45 detik, lalu peta kosong lagi 0,15 detik |

  Kartu layar penuh tidak pernah berhenti di tengah gerakan dan tidak
  bertumpuk dengan subtitle. Nama terlalu awal: kartu langsung dekat di
  sisi, tanpa gerakan.
  Kartu mendatar: `kartu_tokoh.cek_mendatar` menolak nama, deskripsi,
  atau wajah yang terpotong, mepet tepi (30 px), atau tertutup
  subtitle. Bila
  deskripsinya sampai y 937, bagi `subtitle_kartu` supaya satu baris.
  Kartu di peta menunggu kamera peta diam. Ukurannya satu angka
  (`LEBAR_PETA`), mengecil sendiri hanya bila sempit. Letaknya dicari
  sendiri: tidak menutupi kota, jalan, pasukan, panah, plakat, chip
  tahun, atau subtitle; nama alam minggir. Garisnya sampai ke titik
  kota, berbelok di bawah atau atas nama kotanya, dan menghindari
  jalan. Tidak ada tempat = ditolak, bukan menutupi. Bila sisi dekat
  kota terisi plakat negara, geser plakatnya di plan beat itu.
- "AI generated" terlihat di setiap frame dan tidak pernah dobel. Yang
  sudah tercetak dipakai apa adanya: di kartu mendatar ditahan di
  tempat akhirnya; di peta tetap di pojok kartu, diperbesar ke 28 px.
  Pelat nama kartu tegak juga diperbesar di peta (minimal 300 px) dan
  menjulur keluar kartu, tidak menutupi tokoh. Kartu sementara memakai
  pelat dari kode.

- Model yang dipakai shot plan sekarang: `kartu-layar-penuh` dan
  `kartu-di-peta` (tabel di atas, 2026-12-29). Variasi A/B di bawah
  adalah gaya gambar lama (2026-12-26), acuan gaya saja.

- [LOCKED Skipper 2026-12-26 20:34 WIB] Variation A — panel
  lengkung: a tall Art Nouveau arched panel; outline thin and soft
  in light brown, deliberately NOT as firm/heavy as the first
  reference; colour kept slight — parchment cream, a dusty-rose
  wash, and faded tan only (saturated red, blue, bright gold, and
  teal are removed, not merely muted); ~~a pale sun halo behind the
  figure~~ (dicabut 2026-12-31, lihat di bawah); flowing curved lines cutting across the panel; a city
  skyline along the bottom; a ribbon plaque carrying the name.
  Specimen: `result/kartu-tokoh/20261226-baghdad-data-sheets-t3-kartu-tokoh-panel-lengkung.png`
  (740×2448).
- [LOCKED Skipper 2026-12-26 20:34 WIB] Variation B — sketsa sepia
  samping: a sepia handbook sketch — fine sepia ink on cream
  parchment; filigree in all four corners; an ornamented plaque
  carrying the name; no disc behind the figure (the brown winged disc
  is SUPERSEDED by the no-halo lock of 2026-12-31; the specimen still
  shows one and is no reference for it); the figure turned somewhat to the side (body three-quarter, head
  almost in profile). Specimen:
  `result/kartu-tokoh/20261226-baghdad-data-sheets-t3-kartu-tokoh-sketsa-sepia-samping.png`
  (1216×1904).
- [LOCKED Skipper 2026-12-26 20:34 WIB] Face rule: on this card the
  face may face the viewer (A) or turn somewhat aside (B) — this is
  the §1 symbolic-token-face exception to the still silhouette rule
  (still ST-13), which stays in force everywhere else. The face is
  a symbolic token, never a claim of the person's real face. Facial
  detail is simplified and not fully clear: in A the face is the
  more indistinct of the two (eyes as curved lines, nose–mouth a
  one-line gesture, no detailed pupils, no portrait shading; in the
  specimen the eyes read as downcast/closed); in B the face is a
  little clearer (small readable pupils, brows, a profile nose
  line, light hatched moustache/beard) but still a simple sketch,
  never a realistic portrait. The artwork as a whole stays sharp
  at normal contrast — an earlier blurred version was rejected by
  Skipper ("Terlalu blur... detail wajahnya ga terlalu jelas");
  only the facial detail is simplified, nothing else is blurred.
- [LOCKED Skipper 2026-12-26 20:34 WIB] Name/text rule: the card is
  generated with an EMPTY plaque; the name and title are set in
  code with the sheet fonts — name in Cormorant SC, title line in
  Italianno (OFL files in `../../typography/result/font/`, §1 font
  lock) — never letters invented by the generator baked into the
  artwork. In the specimens "QUTUZ / Sultan of Egypt" is that code
  text over the generated empty plaque.
  **Exception [Disetujui pemilik 2027-01-01]:** new character cards may carry a printed
  name and description in the picture; code then writes no second
  text (the two card models of 2026-12-29 15:30 above). Old wording:
  `support/superseded.md`.
- The Qutuz specimens are examples of the two forms only, not a
  face or costume template for other figures: the next figure's
  dress, headgear, and attributes follow that figure's own sourced
  period profile. Honest record: the A and B faces are not
  identical (generated separately); that is accepted in the locked
  specimens and is not a licence to let one figure drift between
  appearances.
- Forbidden in this card: a firm/heavy outline or many colours in
  variation A; overall blur or ghosting; a detailed realistic
  portrait face; generator-invented lettering; presenting the
  symbolic face as the person's real face; claiming the reference
  model (an image Skipper sent, via Pinterest) as own artwork or
  licence-clean — its licence is NOT verified, recorded as such in
  `result/MANIFEST.json`.
- Locked assets: the two specimens and the proof contact sheet
  in `result/kartu-tokoh/` above, and the builder/
  checker `creator/scripts/kartu_tokoh_sheet.py`, which rebuilds
  the sheet from the two repo PNGs (repo-relative paths, Cormorant
  SC from typography) and checks both inputs at their locked sizes.

## §10 Family tree visual model, five layers [LOCKED Skipper 2026-12-26 23:02 WIB]

Locked on Skipper's verdict 2026-12-26 23:02 WIB ("Oke kunci") over
the base-parch sheet
`result/family-tree/20261226-umum-data-sheets-contact-sheet-family-tree-base-parch.png`
(final composite on top, plain base vs parch base below); layer
contact sheet
`result/family-tree/20261226-umum-data-sheets-contact-sheet-family-tree-layer.png`.
This locks the family-tree VISUAL MODEL (form). It supersedes the
visual form of the §2 "lower" style example (shield CoA terkunci per
house, house-coloured label form) where the two conflict — newer
[LOCKED] beats older — while §2's content rules stay in force:
kinship beats only, verified relations only, state follows the shot
story year, allies outside the tree on dashed lines, known v1
defects fixed before production. It does NOT lock anything else:
the multi-state/multi-dynasty engine (`pohon_keluarga`, §5) stays
[TEST pending Skipper] exactly as it was, and the Mongol 1257
specimen below is one state of one episode, not a locked engine.

![Hasil akhir family tree terkunci — Mongol 1257, base parch + border + tree + portrait + name-border](../result/family-tree/20261226-baghdad-data-sheets-family-tree-hasil-akhir.png)

Example: the locked final composite (Mongol family, 1257 specimen),
stacked from the five layers below; recompositing the repo layers
reproduces it pixel-for-pixel (max diff 0/255, verified 2026-12-26).

- [LOCKED Skipper 2026-12-26 23:02 WIB] Layout: a genealogical-tree
  layout after the Queen Victoria family-tree reference Skipper
  supplied — general layout only. The reference licence is NOT
  verified (recorded in `result/MANIFEST.json`); do not claim it as
  own artwork or licence-clean. Content per episode comes from
  data: the Mongol 1257 specimen (who is in the tree, names,
  relations, closing plaque) is NOT a content template for another
  episode/family.
- [LOCKED Skipper 2026-12-26 23:02 WIB] Five separate layers, all
  aligned 1920×1080 RGBA, stacked in this order and never flattened
  into one image for production:
  1. base — parch style: the locked Rel Thumbnail parchment, one
     whole sheet (2048×1152, sha256 d9bf14a4…,
     `../../rel-thumbnail/result/background/20261226-umum-rel-thumbnail-background-parchment-polos.webp`),
     resized 1920×1080 (same 16:9, no crop, no patch) + title text
     (GENEALOGICAL TREE OF / THE MONGOL FAMILY / one family, one
     empire — 1257 in the specimen); opaque. The earlier plain
     parchment base is superseded and is not a locked asset.
  2. border — double gold frame + baroque filigree in all four
     corners + ornamental gold crown INSIDE the border, centred
     above the title; alpha, centre transparent.
  3. tree — right-angle genealogical lines + dashed lines (cousins
     etc.) + end dots; alpha.
  4. portrait — oval medallions of the figures (8 in the specimen):
     bust clip in the kartu tokoh variation B sepia-sketch style
     (§9), gold ring + bead, no name plaque; alpha. Faces are
     simple symbolic tokens, never a claim of the real face (§1/§9
     exception; still ST-13 stays in force elsewhere).
  5. name-border — every figure's name plaque + text nodes (JOCHI,
     HIS PRINCES in the specimen) + relation pills (cousins, sons
     of Tolui — brothers, his sons, of Jochi's house) + closing
     plaque; alpha.
  Specimen layers and final composite in `result/family-tree/`
  (`20261226-baghdad-data-sheets-family-tree-layer-*.png`,
  `…-family-tree-hasil-akhir.png`); builders
  `creator/scripts/buat_family_tree_layer.py` (border/tree/
  portrait/name-border) and
  `creator/scripts/buat_family_tree_base_parch.py` (base-parch +
  composite + proof sheet).
  **KHUSUS EPISODE 2:** kedua builder menanam silsilah Mongol
  1257 dan menolak `--episode`/`--plan` episode lain
  (`creator/scripts/khusus_episode2.py`). Episode lain: JSON
  silsilah sendiri, dirender `creator/scripts/pohon_keluarga.py
  DATA.json --keadaan NAMA --out pohon.png` (format:
  `creator/support/contoh-pohon-keluarga.json`, data sintetis).
  **[Disetujui pemilik 2027-01-01]:** untuk episode baru, family tree satu gambar dari
  `pohon_keluarga.py` diterima dengan status TEST sampai ada versi
  lima layer. Bunyi lama: `support/superseded.md`.
- [LOCKED Skipper 2026-12-26 23:02 WIB] Masking/labelling: oval
  portrait masking clean (supersample + feather, no ragged or
  fringed edge), name plaques and relation pills neat and aligned
  to their medallion/line — a plaque or pill crossing the frame,
  covering text, or attached to the wrong line fails (§2 defect
  list).
- [LOCKED Skipper 2026-12-26 23:02 WIB] Type: title and labels set
  in code with Cormorant SC + Italianno (OFL files in
  `../../typography/result/font/`, §1 font lock), never generator
  lettering baked into artwork.
- Honest record: the generative source assets the layer builder
  clips from (bust sheet, crown, corner ornament) live outside this
  repo (`~/workspace/your_files/family-tree-*/`, override
  `ATLAS_FAMILY_TREE_SRC`); from a clean clone the builder cannot
  rerun until those are supplied — the locked layers in `result/`
  are the production assets. Reference licence NOT verified (above)
  applies to every file of this package in `result/MANIFEST.json`.

## §11 Kapan dipakai + generate baru + konsisten + acuan QC style [LOCKED Skipper 2026-12-28 18:33 WIB]

[LOCKED Skipper 2026-12-28 18:33 WIB "Iya boleh gitu. Lalu juga kartu tokoh selalu generate baru ketika tokoh berbeda namun konsisten di sepanhan video dengan kartu yang sama. Acuan qcnya adalah style dama dengan yang kita kunci. Begituoun dengan family tree"]

- [LOCKED] Kartu tokoh (§9) dipakai saat tokoh penting pertama
  diperkenalkan. Family tree (§10) dipakai saat silsilah
  menentukan keputusan (keputusan/tahta; §2 content rules tetap:
  kinship beats only, verified relations only, state follows
  story year).
- [LOCKED] Kartu tokoh selalu di-generate baru ketika tokohnya
  berbeda: satu tokoh = satu kartu hasil generate untuk tokoh
  itu, tidak memakai kartu tokoh lain dan tidak memakai
  spesimen terkunci Qutuz sebagai kartu tokoh lain. Tokoh yang
  sama konsisten memakai kartu yang sama sepanjang video —
  kemunculan berikutnya memakai kartu yang sama persis, bukan
  generate ulang yang bisa drift. Variasi A/B dipilih sekali
  untuk tokoh itu (§9) dan tidak berganti di tengah video.
- [LOCKED] Begitu juga family tree: di-generate baru per
  silsilah (satu silsilah = satu family tree hasil generate
  untuk silsilah itu, spesimen Mongol 1257 bukan template
  konten silsilah lain), dan silsilah yang sama konsisten
  memakai family tree yang sama sepanjang video; perubahan
  state mengikuti story year (§2) di atas tree yang sama,
  bukan tree baru yang drift.
- [LOCKED] Acuan QC-nya adalah style yang sama dengan yang
  kita kunci: kartu tokoh baru di-QC terhadap style terkunci
  §9 (variasi A panel lengkung / B sketsa sepia samping,
  spesimen di `result/kartu-tokoh/`), family tree baru di-QC
  terhadap style terkunci §10 (lima layer base-parch, spesimen
  di `result/family-tree/`;
  pengecualian episode baru, status TEST: §10, disetujui pemilik 2027-01-01). Cakram/halo pada spesimen lama bukan
  acuan (tanpa halo, 2026-12-31). Style menyimpang dari acuan
  terkunci gagal QC, bukan variasi baru diam-diam.
- Manifest selection entry kartu tokoh wajib menyatakan
  `tokoh_id`, `kartu_ref` (identitas kartu hasil generate
  tokoh itu), `pemakaian`
  (`perkenalan-pertama` tepat sekali per tokoh, kemunculan
  berikutnya `pengulangan`), dan `acuan_qc_style` menunjuk
  spesimen/style terkunci §9. Family tree wajib
  `silsilah_id`, `tree_ref`, `alasan_pakai:
  silsilah-menentukan-keputusan`, dan `acuan_qc_style`
  menunjuk spesimen/style terkunci §10. Gate
  `data_sheets_check.py` FAIL: field hilang, acuan QC bukan
  style terkunci, tokoh/silsilah sama dengan kartu/tree
  berbeda (tidak konsisten), tokoh/silsilah berbeda dengan
  kartu/tree sama (tidak generate baru), kartu tanpa tepat
  satu `perkenalan-pertama` per tokoh, family tree tanpa
  alasan silsilah-menentukan-keputusan.

## Kapan dipakai (lane A + Opus review 2026-12-26)

- [LOCKED Skipper 2026-12-28 18:33 WIB "Iya boleh gitu. Lalu juga kartu tokoh selalu generate baru ketika tokoh berbeda namun konsisten di sepanhan video dengan kartu yang sama. Acuan qcnya adalah style dama dengan yang kita kunci. Begituoun dengan family tree"]
  Tokoh penting pertama diperkenalkan = kartu tokoh §9,
  generate baru per tokoh, tokoh sama kartu sama sepanjang
  video, acuan QC style terkunci §9 (§11). Orang disebut di
  tengah aksi peta = pop-up still (`../still/`); negara =
  banner-nama/label wilayah. T3 panel mati, bukan pilihan;
  pilih kartu A vs B per tokoh sekali,
  konsisten sepanjang video (§11). Wajah token simbolik,
  tidak diklaim wajah asli; lisensi reference kartu NOT
  verified.
- [LOCKED Skipper 2026-12-28 18:33 WIB] Family tree §10:
  dipakai saat silsilah menentukan keputusan/tahta
  ("son of / brother / cousin / heir"), generate baru per
  silsilah, silsilah sama tree sama sepanjang video, acuan
  QC style terkunci §10 (§11); relasi tak terverifikasi
  tidak digambar; lisensi reference NOT verified. Engine
  multi-state [TEST].
- A3 = angka diperselisihkan/hedge; rantai = mekanisme
  sebab/utang [TEST], node Sicily BELUM ADA; P3 =
  peristiwa+akibat
  [TEST pending Skipper].
- Scroll §6–§8: tempat + informasi teks satu sheet;
  border berotasi, tidak sama dua berurutan, dipotong
  bukan di-scale. Bentuk border LOCKED tetapi lisensi
  sumber clipart Pinterest/creativemarket NOT verified:
  bingkainya akan diganti Skipper (2026-12-29 11:46 WIB); sampai
  itu hanya klip uji. Kapan scroll dipilih
  dibanding kartu biasa [TEST pending Skipper].
- Shield pada kartu: shield CoA terkunci dari `../shield/`
  (token polos superseded untuk kartu, lane A rescan
  2026-12-27); kredit ganda ck3db/eu4db + Paradox Interactive
  wajib (`../flag/creator/flag-rules.md`); CoA game bukan
  bukti lambang periode untuk pihak BELUM VERIFIED.
- Quote card: hanya kutipan terverifikasi; teks Juwayni
  belum ada di folder ini, jangan karang.

## Kartu kutipan: masa hening tidak kosong (2026-12-31)

- Selama hening sebelum kutipan, baris sumbernya sudah tampil di
  tempatnya; kalimat kutipan menyusul. Perkamen kosong tidak boleh.
