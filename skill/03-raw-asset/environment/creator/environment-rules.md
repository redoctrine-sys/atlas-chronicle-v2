# Environment rules

Selection made 2026-12-25 from `../CATALOG.md` under Skipper's
order "Langsung aja semua berurutan" (2026-12-25 16:25 WIB). Catalog
IDs are cited per rule so every classified item has a disposition.
One rule, one home: neighbouring folders are pointed at, not copied.

## §1 Zoom model — newer wins

- [LOCKED Skipper 2026-12-25 10:28-10:29] Vox continuous-zoom
  model, region/tactical deleted as frame categories: home
  `04-shot-plan` shot-rules, pointed to here, never restated.
  Environment consequence only: this skill supplies the one Vox
  world base the zoom plays on; the old five-level table is
  superseded, see `support/superseded.md`.
- Furniture/label/token behaviour under continuous zoom is
  [LOCKED Skipper 2026-12-26 13:46 WIB] in §1A below (canonical
  home; audit 2026-12-25: locked assets/furniture for only 1 of
  152 map units). The numeric zoom bands are NOT locked: Gemini/
  Opus band proposals and zoom numbers per beat (1x world, 2–3x
  area, 5–8x local) stay [TEST pending Skipper] until the
  1,500 km still from the locked base proves sharpness, and
  motion feel awaits his eye verdict. The 1,500 km proof still
  was rendered 2026-12-26 from the locked base (§1D, measured
  156×87 native px, 12.3× upscale) and awaits his eye verdict;
  bands stay [TEST] until then. War/micro and
  troop blocks are NOT deleted (2026-12-25 wording): war 350 km /
  micro 20 km and war→micro clean cut stay [LOCKED Skipper
  2026-12-22/23]. Region→tactical 0.8 s zoom is superseded with its
  categories. "Far/mid/close zoom" in sibling folders means
  continuous-zoom bands (§1A behaviour locked 2026-12-26;
  numeric bands [TEST]), not the deleted region/tactical
  categories.
- [TEST pending Skipper] Episode-2 world camera/zoom code (E10,
  `base_zoom_1258.py` closest v1 code to continuous zoom) as the
  starting implementation; inset behaviour is locked in §1A,
  inset-anchor detail stays test (inset-anchor home:
  data-sheets D-14).

## §1A Furniture per zoom — canonical home

[LOCKED Skipper 2026-12-26 13:46 WIB] "Oke. Kunci deh untuk
furniture", after agreeing inset is not needed at regional/
tactical zoom, and the label, troop/banner and dynamic-scale
behaviour below. This section is the one canonical home for
furniture-per-zoom behaviour; typography (type), banner-label, shield and troop point here
and do not restate it. Numeric zoom bands (Gemini/Opus
proposals) stay [TEST pending Skipper] until the 1,500 km
still from the locked base is verdicted — no proposal number
is locked by this section.

- Inset is not permanent under continuous zoom: no inset at
  regional/tactical-equivalent zoom, because the camera zoom
  itself shows the journey and position is not lost. Inset +
  legend are conditional only: shown briefly for
  re-orientation after the clean cut into war/micro, then
  they fade out. A permanent inset/legend column fails review.
- Labels: territory labels sparse at world zoom, at most
  2-3 territory labels at close zoom (kelas wilayah saja;
  total label kaya 23-24 zoom menengah/dekat §1O vonis 3);
  important-city labels appear at close zoom. Label power
  (wilayah/negara), city, dan river boleh tampil saat zoom
  [LOCKED Skipper 2026-12-27 15:55 WIB, §1M]: highlight wilayah
  adalah wash, label bukan highlight — hierarki/kerenggangan
  label §1A/§1H ini tetap mengatur berapa yang tampil. Legend only for
  drawn symbols that carry no label of their own, never
  permanent. Year stays top-left; the date card replaces the
  year at war/micro. Subtitle always present (hidden only on
  quote cards, typography T-08).
- Banner marks troop units at world-to-theatre zoom only.
  Troop block + leader CoA shield appear only at war/micro.
  Banner and troop never appear together, and the banner does
  not morph into the troop block; the change happens at the
  clean cut into war.
- Scale is dynamic: banner, shield and label size follow the
  zoom but damped — they do not grow at the full map rate.
  Furniture itself (border, plaques, inset, legend, subtitle,
  date card, compass) stays fixed screen px.
  Elements fade at their zoom threshold; popping in/out
  fails review.
- Compass at world zoom only, then it fades out as the zoom
  closes. Compass form [LOCKED Skipper 2026-12-26 20:08 WIB
  "Oke. Simpan dan kunci"]: the tall sketch compass rose he
  supplied as reference — long north spike with arrowhead and
  ornamental N, long south spike with diamond and ornamental S,
  double ring, eight-point star, sepia-ochre ink, generative
  alpha `result/furniture/20261226-umum-environment-furniture-kompas-alpha.png`
  (1240x1759 RGBA, corner alpha 0; best used fairly large,
  filigree merges at small height). Reference licence NOT
  verified (Pinterest reference, recreated generatively).
- Legend adalah furniture peta, satu rumah dengan kompas di
  kategori ini [vonis Skipper 2026-12-28 18:31 WIB persis: "Pindahkan legend ke environment"]: plakat kosong
  `result/furniture/20261226-umum-environment-furniture-legend-plakat-kosong-alpha.png`
  + isi
  `result/furniture/20261226-umum-environment-furniture-legend-isi-alpha.png`
  (dua layer alpha terkunci Skipper 2026-12-26 17:06 WIB,
  pindah dari typography/result/plaque/) + proof
  `result/contact-sheet/20261226-umum-environment-contact-sheet-plakat-legend-inset-bersih.png`
  (terkunci 2026-12-26 17:17 WIB). Aturan tampil tetap §1A di
  atas: hanya simbol tampil yang tidak berlabel sendiri, entry
  Shield tidak masuk, frame world tanpa legend, kondisional
  sebentar sesudah cut war/micro lalu fade, tidak permanen di
  zoom kontinu. Font isi legend = Cormorant SC + Italianno
  [LOCKED Skipper 2026-12-26 17:06/17:10 WIB, model frame
  Opus]; aturan lama Alegreya Bold 19/Medium 18 + lebar
  272 px (T-10 era code-drawn) SUPERSEDED untuk permukaan
  legend ini, ukuran px font baru [TEST pending Skipper]
  sampai bukti beat legend divonis mata. Typography tetap
  rumah font-nya (file Cormorant SC/Italianno di sana),
  aset + aturan tampil legend di environment. Beat ber-legend
  mencatat inventaris `environment` dipakai+ref, bukan
  typography. Digambar renderer 05 lewat
  `creator/scripts/legend_pakai.py` (R-11, 2026-12-29):
  `furniture` `{jenis: legend, sifat: sementara, entri:
  [{pihak, teks}], mulai_detik, durasi_detik}`, paling banyak
  dua entri, tiap pihak punya blok pasukan di beat itu; warnanya
  warna blok. Lama tampil 4 detik [TEST pending Skipper].
  Scale bar is NOT used [LOCKED Skipper 2026-12-26 19:57 WIB
  "Scalenya gausah pakai" / "Scale ga perlu"]: no scale-bar
  asset, furniture, or rule; the earlier [TEST] scale-bar proof
  was deleted in the compass-lock package.

## §1B Zoom location anchor — canonical home

[LOCKED Skipper 2026-12-26 13:48 WIB] "Buat aturan zoom.
Ketika zoom pastikan ada kondisi yang bisa membuat penonton
tahu ini dimana. Contoh. Seperti pegunungan, laut dll"
This section is the one canonical home for the zoom
location-anchor rule; shot-plan and neighbouring folders
point here and do not restate it.

- Every zoom stop (the frame the zoom settles on before the
  beat plays) must carry at least one geographic anchor the
  viewer can read to know where this is: sea, river, mountain
  range, lake, coastline, a labelled city, or a labelled
  territory. The anchor must be visible in frame, and
  labelled where the shape alone does not name the place.
- A zoom never stops on an empty field with no location
  marker — plain parchment, blank wash, or featureless
  terrain with nothing to place it fails review, however
  correct the centre coordinates are.
- Where no natural anchor exists in frame (inland plain,
  featureless steppe/desert, deep zoom past the coastline),
  a city/territory label or the conditional inset (§1A) is
  mandatory, not optional — the label/inset is the anchor.
- The anchor is chosen at shot-plan time and named in the
  shot plan (which anchor, labelled or shape-read); a zoom
  beat with no named anchor is not ready to render.

## §1C Terrain: base map only — canonical home

[LOCKED Skipper 2026-12-26 12:49 WIB] "terrain ini menurutku
pakai base map aja ya, gausah diberi pohon dan gunung ya" —
moved here unchanged when the terrain folder was deleted on
Skipper's order 2026-12-26 13:53 WIB ("Hapus"). This section
is the one canonical home for the terrain rule.

- Terrain uses the base map only: no added trees or mountains
  on the map — neither code-drawn glyphs nor a generative
  terrain layer drawn/generated on top of the base. The base
  map here (world parchment DEM base; war/micro bases §2 E11)
  carries whatever relief it already has; nothing terrain-like
  is added over it. War/micro generative landscape is the base
  itself (E11), not a terrain layer on top of a base.
- Glyph terrain is [REJECTED Skipper 2026-12-26] ("Glyph
  terrain aku ga cocok. Sepertinya better generatif" — the
  "better generatif" direction was itself superseded the same
  day by the base-map-only lock above, so generative terrain
  is NOT the replacement). Pine-tree logo prohibited. The
  glyph/frame/region code deleted with the terrain folder
  (glyph_terrain, frame_peta, peta_region, kota_kecil_region)
  is history in git (last present at a8933f5), not production.
- Compass lives with furniture §1A: world zoom only then fade,
  form locked 2026-12-26 (sketch compass rose, §1A). Scale bar
  not used (Skipper 2026-12-26, §1A).

## §1D Plain base, separate layers, tier render — canonical home

[LOCKED Skipper 2026-12-26 17:59 WIB] plain base with separate
layers (wash/label/compass as layers), zoom rendered in tiers
from DEM/vector with a 1,500 km proof still, masks only for
polities named in the VO. This section is the one canonical home;
plan + measurements in `support/tier-render-plan.md`, script
`scripts/tier_render.py`. Newer wins over any older baked-layer
wording below (episode-1 v4 lock stands for ep1 only).

- Plain base = parchment + DEM relief + coastline only (rivers are
  their own alpha layer, §1N layer sungai-jalan above wash, never
  baked into the panel). Wash, territory/city/sea labels, compass,
  border, title, subtitle and credit are separate layers composited
  over it, never baked into a base. The §1L sheet/frame world v4 are
  reference look, not plain bases. Panel DEM per lokasi kini ada
  jalur rendernya status **UJI** (Lane A paket 1 2026-12-28, belum
  vonis mata Skipper): `scripts/render_panel_dem.py` (DEM Terrarium
  cache saja default, tile kurang = exit 2 BELUM ADA tanpa unduhan/
  pengisian median; zoom tile densitas ≥1,5×; bbox aktual diasert
  sama diminta) + `scripts/palet_v4_grade.py` (grade §1L persis,
  diekstrak dari script sheet lama yang tidak disentuh) + sungai
  alpha terpisah warna v4 + meta skema `panel-dem/1`. Panel pertama
  Baghdad span 24°/12° lebar 2560 (usulan rencana, keputusan lebar
  tertunda Skipper) terdaftar MANIFEST kind `base-map-panel-dem`,
  `jenis_base: polos`, `status_kunci: "UJI"` — ada ≠ terkunci,
  klaim panel terkunci sebelum vonis mata FAIL. `plain_tier.py`
  **superseded-untuk-base**: hanya sea v4 di atas kit lama +
  wash/sungai biru lama, bukan jalur panel polos lagi (header
  script ditandai). The old `--polos` render mode still bakes wash
  + sea labels + credit and does not satisfy this section.
- Zoom is rendered in tiers: each tier is a fresh DEM + vector
  render at full frame size for its span, swapped at matched scale
  during the continuous zoom (no crossfade/dissolve); one raster is never scaled through the zoom.
  Measured 2026-12-26: a 1,500 km frame on Baghdad is 156×87
  native px in the locked 3840 base (12.3× upscale to 1920) —
  proof still tier-proof-1500km (DIHAPUS dari repo 2026-12-27,
  §1L; angka ukur di atas tetap catatan). Tier spans/motion feel
  stay [TEST pending Skipper]; war 350 km / micro 20 km remain
  locked generative bases (E11), not tiers.
- Mask gate: wash-mask and border-line are drawn **only for
  polities named in the VO of that beat** (wash adalah highlight
  wilayah, §1M). Label power/city/river boleh tampil saat zoom
  per hierarki §1A/§1H — label bukan highlight dan tidak
  membuka wash untuk negara yang tidak disebut VO (§1M
  [LOCKED Skipper 2026-12-27 15:55 WIB]). Unnamed neighbours
  stay plain parchment — no background wash. A mask
  for a polity the VO does not name fails review
  (`tier_render.check_mask_gate`, alias table of the 18 locked
  Baghdad parties in the same script; wired into the shot-plan
  gate 2026-12-26: map beats declare `negara_vo[]`/`mask[]`,
  undeclared HELDs at render). Subject/vassal named in VO
  still must have mask + colour + label (§3). Baghdad masks
  entered `result/mask/` 2026-12-26, status `TEST`
  (`status_kunci:"TEST"`) — keputusan statusnya terkunci
  [LOCKED Skipper 2026-12-28 07:03 WIB "Kunci kelimanya
  sesuai saranmu" vonis 5], asetnya sendiri belum dikunci;
  klaim mask terkunci FAIL. Gate unchanged.
- Composite base gate (2026-12-26): shot-plan map beats declare
  `jenis_base: komposit|polos` (asset-manifest entry wins; the
  locked world PNG entries carry `jenis_base: komposit`).
  Composite HELDs a continuous-zoom sheet and FAILs render;
  `polos` sah hanya dengan entri MANIFEST `jenis_base: polos` +
  sha256 panel (gate 04, tidak dilonggarkan) — panel DEM UJI
  di atas memenuhi bukti itu, status UJI-nya tetap menghalangi
  klaim terkunci/FINAL sampai vonis mata. `resep_base` bila
  dideklarasikan wajib `palet-v4` (§1L); resep lama FAIL.

## §1L Base map palet v4 — canonical home [LOCKED Skipper 2026-12-27 15:03 WIB]

[LOCKED Skipper 2026-12-27 15:03 WIB "Oke nice. Kunci. Terus map
yang lama hapus. Sebagai preventif juga. Tulis pada dokumen yang
berkaitan sehingga tidak miss. Contoh shot plan dokumen."] atas
sheet v4 kurang-biru. This section is the one canonical home for
the base-map palette recipe; it **supersedes §1E opsi B and the
§1K [TEST] sea proposal** — both marked superseded below, never
two active. Map lama yang digantikan resep ini dihapus dari repo
pada paket yang sama (daftar di CHANGELOG environment 6.20.0):
panel opsi-b region/tactical, rapat-sheet, plain-tier proof,
tier-proof, world-map base 3840 lama. War/micro terkunci, rel,
still episode, mask, road, kota TIDAK dihapus.

- Satu resep untuk world + semua pita zoom kontinu, satu keluarga
  warna dengan micro/war terkunci (abu hangat sungai war/micro
  (206,191,161) acuannya, bukan disalin mentah ke sea seluas
  frame): sea hangat **(204,195,169)**, inti sungai
  **(194,184,157)**, tepi sungai (116,92,58), tinta pantai
  (124,84,34), label sungai/laut (92,96,82). Sea biru lama
  (172,199,217) opsi B/region-tactical DITOLAK di semua zoom.
- Ramp darat 6 stop Opus (luminansi sumber -> RGB, np.interp):
  0,50->(176,136,78), 0,60->(194,156,95), 0,68->(214,180,120),
  0,78->(238,208,157), 0,85->(247,223,175), 0,91->(252,229,182).
  Tekstur: relief sumber blur (1,2;0,6) + detail 0,25, serat
  kertas 4 oktaf seed tetap, noda kertas; pantai garis tinta
  alpha 0,62 + bayangan gradasi sisi darat/laut; sungai inti +
  tepi tinta; Kaspia dilubangi dari hole poligon NE 110m land
  (proyeksi Robinson sama renderer world).
- Script resmi `creator/scripts/base_map_palet_v4.py` (angka di
  atas persis konstanta script; dependensi luar repo dicatat di
  header script). Sheet terkunci
  `result/base-map/20261227-baghdad-environment-base-map-palet-v4-sheet.png`
  (byte-identik sheet yang divonis; label UJI di sheet adalah
  label saat vonis) + frame world v4
  `result/base-map/20261227-baghdad-environment-base-map-palet-v4-world.png`
  1920x1080 non-wash + asal-aset JSON di folder yang sama;
  MANIFEST status LOCKED. Frame world v4 adalah acuan world
  (§4 acuan manifest) dan tile prolog Rel Timeline; ia frame
  acuan, **bukan plain tier §1D** (plain tier resmi tetap BELUM
  ADA; zoom render dari sumber per pita §1I, bukan crop-zoom
  frame ini).
- Rel dikecualikan palet v4 [2026-12-27]: layer parchment/wash/
  font Rel Thumbnail + Rel Timeline terkunci 2026-12-26 tidak
  di-regenerate/di-regrade ke resep ini; §1L hanya base map.
- Wash politik tidak diubah resep ini: hanya area event/negara
  disebut VO (§1D), non-event non-wash, tanpa api, environment
  \u22645% screen. Pigmen wash jangan mendekati warna land/sea
  resep ini (§1M [LOCKED Skipper 2026-12-27 15:55 WIB]).
  War 350 km / micro 20 km generatif terkunci
  tetap (E11), bukan diganti resep ini.
- Preventif: shot-plan map beat yang mendeklarasikan
  `resep_base` wajib `palet-v4`; resep lama (opsi-b, plain-tier,
  sea biru 172,199,217) FAIL di gate shotplan_check (fixture
  break-one-thing story-and-shots). Dokumen berkaitan yang
  menunjuk section ini: shot-rules + review-checklist
  (04-shot-plan), color-rules (05 scene), camera-rules
  (05 motion), MANIFEST + acuan-terkunci.json (environment),
  rel-timeline tile prolog.

## §1M Wash highlight vs land/sea + label power/city/river — canonical home [LOCKED Skipper 2026-12-27 15:55 WIB]

[LOCKED Skipper 2026-12-27 15:55 WIB "Label power, city, river
boleh tampil. Kan highlightnya di wash itu. Aku ingin buat
aturan wash yaitu jangan mendekati warna land dan sea"] This
section is the one canonical home for the wash-pigment rule and
the power/city/river label permission; shot-rules (04),
review-checklist (04), continuity-rules + video-qa (08) point
here and do not restate the numbers.

- Wash politik adalah **highlight wilayah**. Pigmen wash tidak
  boleh mendekati warna land/sea palet v4 (§1L): wash yang
  menyatu dengan darat/laut gagal jadi highlight, seberapa pun
  benar mask-nya.
- Ambang terukur: jarak warna CIE76 ΔE (Lab D65) pigmen wash
  terhadap **setiap** stop ramp darat v4 (176,136,78),
  (194,156,95), (214,180,120), (238,208,157), (247,223,175),
  (252,229,182), sea (204,195,169), dan inti sungai
  (194,184,157) wajib **>= 35**. Jujur: ambang 35 adalah
  operasionalisasi checker, **bukan angka Skipper**; yang
  diukur pigmen deklarasi, bukan hasil blend fill 0,20 di atas
  darat (§1F) — blend di atas darat memang mendekati darat,
  pigmennya yang tidak boleh. Pigmen sama/nyaris sea atau
  stop darat FAIL.
- Wash **biru laut dilarang** walau ΔE-nya jauh [LOCKED
  Skipper 2026-12-27 17:18 WIB] (Abbasid biru 45,105,185
  superseded sebagai wash; shield/troop bukan wash, tidak
  ikut berubah): biru terbaca sea. Gate: pigmen
  biru-dominan (B>R+20 dan B>=G) FAIL di wash_warna.py.
- [LOCKED Skipper 2026-12-27 18:24 WIB "Okedeh boleh pakai
  opsi c dengan aturan temu tadi"] Model wash area aktif =
  **opsi C: border tebal tinta warna area + tint tipis
  0,20**, menggantikan motif D fill tepi tinta gradasi +
  parch (fill membuat font di dalam area tidak terlihat,
  keluhan Skipper 18:01). Border luar = tinta warna area;
  **garis temu dua area berdampingan = satu border bersama
  tinta gelap netral**, bukan dua tinta warna berdampingan
  (solusi disetujui sesudah uji 2 area bertemu + 4 area
  berdampingan). Warna area jauh dari land/sea dan bukan
  biru laut (di atas); contoh vermilion (196,64,38). Label
  power/city/river di atas wash (§1N layer label), terbaca
  penuh di dalam area. Mask poligon sumber supaya sungai
  tidak ikut menggelap.
- [QC, temuan Skipper 2026-12-28 06:36 WIB "tint wash
  area kok ga penuh ya?"] Tint 0,20 wajib merata di
  seluruh interior border; lubang tertutup di dalam mask
  = interior tanpa tint = cacat. Mask turunan selisih
  panel wash/non-wash dilarang sebagai mask produksi
  (terukur P04: 16 lubang, 9.959px = 1,87% interior,
  terbesar 2.392px; cakupan tint interior 98,13%).
  Mask dari poligon sumber (Cliopatria, status TEST —
  keputusan terkunci 2026-12-28 vonis 5, aset belum
  dikunci) tidak berlubang. Gate:
  `cek_cakupan_tint_mask` di renderer_opsi_c (dipanggil
  cek_piksel_opsi_c), lubang >0,2% interior FAIL
  (ambang angka checker). Enklave sah wajib dinyatakan
  eksplisit, bukan dilonggarkan diam-diam.
- [LOCKED Skipper 2026-12-27 18:41 WIB "wash level dunia
  bordernya malah mengganggu. Kalau level dunia pakai tint
  aja gaudah border"] **Level dunia: tint saja 0,20, tanpa
  border dan tanpa garis temu.** Border tebal opsi C hanya
  zoom lebih dekat. Ambang dunia `frame_km >= 8000` adalah
  operasionalisasi checker (sama `WORLD_FRAME_KM_MIN` gate
  08 yang sudah ada), bukan angka Skipper; di bawah 8000
  border opsi C + garis temu bersama berlaku. Deklarasi
  dunia: `border:"tanpa-border-tint-saja"`,
  `garis_temu:"tanpa-border-tint-saja"`; gate 04+08
  menerima/menolak menurut `frame_km` beat dari satu modul
  `wash_warna.py`, gate piksel menolak border di frame dunia.
- [LOCKED Skipper 2026-12-27 19:41 WIB "Opsi C", vonis
  pertanyaan 1 §1O] Wash model final = **opsi C border+tint
  di atas, dunia tint saja, dengan rasa reveal model 30s**:
  wash baru reveal sesudah kamera settle (hold non-wash
  lalu reveal, cue SFX terikat momen itu §1O), bukan sudah
  tampil sejak keyframe zoom pertama seperti prolog full.
  Motif D fill manual 30s TIDAK menang; yang diambil dari
  30s hanya rasa reveal-nya. Gate: tiap entri wash wajib
  `reveal:"sesudah-kamera-settle"` di `wash_warna.py`
  (gate 04+08), hilang/salah = FAIL.
- [LOCKED Skipper 2026-12-27 19:43 WIB, vonis pertanyaan 2
  §1O: "Wash colour per pihak tidak ada aturan harus warna
  gimana. Cuma emang perlu disepakati jika bersebalahan ga
  boleh warna yang sama. Itu aja"] **Warna wash per pihak
  bebas** — tidak ada daftar pigmen wajib per pihak (vermilion
  Abbasid/plum Mongol hanya contoh, bukan kunci). Syaratnya
  hanya: tetap jauh land/sea + bukan biru laut (di atas), dan
  **pihak bersebelahan tidak boleh warna sama/mirip**. Gate:
  `wash_warna.py` mengukur ΔE CIE76 antar semua pasangan
  pigmen wash yang tampil bersama satu beat (beat tidak
  menyatakan graf ketetanggaan; lebih ketat, tidak pernah
  lebih longgar), wajib >= 20 — ambang 20 operasionalisasi
  checker, bukan angka Skipper.
- [LOCKED Skipper 2026-12-27 19:45 WIB, vonis pertanyaan 7
  §1O: "Area yang disebutkan oleh VO bergantian dan beberapa
  S setelahnya hilang"] **Area wash flash = area yang
  disebutkan VO, bergantian mengikuti sebutan VO, lalu hilang
  beberapa detik setelahnya.** Bukan semua area VO di-wash
  menetap sepanjang beat/blok (full), bukan hanya area event
  utama (manual hanya Abbasid): tiap area disebut VO dapat
  giliran wash-nya, area berikutnya menggantikan, wash area
  sebelumnya hilang beberapa detik sesudah disebut. Area
  berdampingan yang disebut bersama boleh tampil bersama
  (garis temu bersama di atas), masing-masing tetap hilang
  beberapa detik sesudah sebutannya. Gate: tiap entri wash
  wajib `giliran:"bergantian-sesuai-vo"` +
  `hilang_setelah_detik` 2-5 di `wash_warna.py` (gate 04+08);
  rentang 2-5 detik operasionalisasi checker untuk "beberapa
  detik", bukan angka Skipper; hilang/menetap = FAIL.
  [LOCKED Skipper 2026-12-28 07:03 WIB "Kunci kelimanya
  sesuai saranmu" vonis 4] **Wash hilang dihitung sejak wash
  penuh**, bukan sejak mulai muncul/disebut VO:
  `hilang_setelah_detik` = detik dari `penuh_detik` (reveal
  selesai) ke `hilang_mulai_detik` (fade mulai), wajib
  `hilang_mulai_detik >= penuh_detik + 2` (durasi tampil
  minimum existing); hold wash penuh 0,5 dtk §1O di dalam
  rentang itu, bukan ditambah di atasnya. Deklarasi timing
  menyatakan `penuh_detik` + `hilang_mulai_detik`; gate
  `wash_warna.py` + cek bersama `model_30s.cek_lima_vonis`
  FAIL bila lebih awal/tidak konsisten.
- Link renderer ke produksi [Skipper 18:41 "Gimana cara
  link ini ke renderer?"; LOCKED Skipper 2026-12-28 07:03
  WIB "Kunci kelimanya sesuai saranmu" vonis 2: jalur
  renderer sah ep2+ `render_frame_peta.py`
  (`jalur_renderer:"render_frame_peta.py"`), engine v1
  hanya riwayat/ep1]: jalur sah =
  `05-video-creator/motion/creator/scripts/render_frame_peta.py`
  (beat JSON shot-plan -> `renderer_opsi_c.py` -> frame +
  `.deklarasi.json` berisi deklarasi_wash/layer,
  bukti_piksel, provenance; gate piksel+deklarasi FAIL =
  exit 1, frame tidak ditulis). Assembly (07) mengonsumsi
  frame/segmen silent + deklarasi itu; renderer tidak
  dipanggil sebagai script lepas di produksi.
- Deklarasi beat: beat peta yang punya wash/mask wajib
  `deklarasi_warna.wash = [{negara, rgb:[r,g,b],
  model:"opsi-c", tint:0.20,
  border:"tebal-tinta-warna-area" (dunia:
  "tanpa-border-tint-saja"),
  garis_temu:"satu-border-bersama-tinta-gelap-netral"
  (dunia: "tanpa-border-tint-saja"),
  reveal:"sesudah-kamera-settle",
  giliran:"bergantian-sesuai-vo",
  hilang_setelah_detik:2-5 (sejak penuh_detik, vonis 4),
  penuh_detik, hilang_mulai_detik}]`,
  satu entri per negara mask/wash (`garis_temu` wajib bila
  >=2 area wash berdampingan). Kosong/hilang, entri bukan
  bentuk itu, model bukan opsi-c (motif D FAIL), tint bukan
  0,20, border bukan tebal-tinta-warna-area, reveal bukan
  sesudah-kamera-settle, giliran bukan
  bergantian-sesuai-vo, hilang_setelah_detik bukan 2-5,
  garis temu
  bukan satu border bersama, rgb bukan [r,g,b] bilangan
  bulat 0–255, negara mask tanpa entri, atau ΔE < 35 =
  FAIL. Ditegakkan di
  kedua gate dari satu definisi bersama
  `creator/scripts/wash_warna.py` (konstanta acuan + ambang
  hanya hidup di sana): 04-shot-plan `shotplan_check.py` dan
  08-qc `gate_aturan.py` (gate `wash_warna`) mengimpor modul
  yang sama — jangan menyalin angka ke gate lain.
- Renderer sah wash ep2+ = `creator/scripts/renderer_opsi_c.py`
  [Skipper 2026-12-27 18:34 "Tulis ulang dong"]: render opsi C
  penuh di atas base palet v4, layer persis §1N (sungai/label
  di atas wash), zoom kontinu `frame_km`, menolak api/scale
  bar/crossfade/resep bukan palet-v4/pigmen biru laut di pintu
  masuk. Renderer legacy (kit dosis +1, plain-tier, region/
  tactical wash-semua, block_engine inventaris) superseded
  untuk wash, provenance saja. Deklarasi terikat piksel:
  `cek_piksel_opsi_c` mengukur interior tint 0,20, border
  tinta area, garis temu tinta gelap netral bersama, label
  utuh di atas wash; beat menyatakan `bukti_piksel`
  {frame, base, mask:{negara:path}} -> gate 08 `wash_piksel`,
  tak terbaca = FAIL tertutup. Fixture:
  review-qc/tests/test_renderer_opsi_c.py.
- Label power (wilayah/negara), city, dan river **boleh
  tampil saat zoom** per hierarki furniture §1A/§1H (renggang
  di world, maks 2–3 wilayah di zoom dekat, kota penting di
  zoom dekat, sungai "Nama R." mengikuti alur): highlight
  tetap wash, label bukan highlight, jadi label tampil tidak
  berarti wilayahnya di-highlight. Ini melonggarkan bacaan
  lama "label hanya negara disebut VO / label tempat hanya
  bila disebut VO" khusus tiga kelas label itu; wash/mask
  tetap hanya negara disebut VO/area event (§1D, shot-rules
  prolog), dan label tambahan lain tetap aturan lamanya bila
  tidak konflik. Subjek/vassal disebut VO tetap wajib
  mask + colour + label (§3).

## §1N Urutan layer peta — canonical home [LOCKED Skipper 2026-12-27 17:23 WIB]

[LOCKED Skipper 2026-12-27 17:23 WIB "Nah buat aturan layer
pada peta. Layer terbawah adalah base map, layer atasnya
adalah base wash, diatasnya lagi wash area aktif, lalu label
dll kamu tata deh"] This section is the one canonical home
for map layer order; shot-rules (04), video-qa-rules +
continuity-rules (08) point here and do not restate the stack.

Urutan kanonik terbawah -> teratas, sama di semua beat peta
(world, zoom kontinu, war, micro):

| # | Layer | Isi | Alasan posisi |
|---|---|---|---|
| 1 | `base-map` | terrain, daratan, garis pantai, relief (§1L/§1C; war/micro generatif terkunci) | fondasi geografi; semua yang lain menempel di atasnya, tidak ada yang boleh tertimpa terrain |
| 2 | `base-wash` | tint parchment/sea palet v4 (§1L) | menyatukan warna base jadi satu keluarga micro/war; di atas base supaya tint-nya merata, di bawah wash aktif supaya highlight tidak diredam tint |
| 3 | `wash-area-aktif` | highlight wilayah event opsi C border tebal tinta warna area + tint 0,20, garis temu satu border bersama tinta gelap netral (§1M), hanya negara VO/area event | highlight harus terbaca di atas base+base wash; di bawah garis/label supaya sungai, jalan, dan teks di dalam wilayah tetap terbaca |
| 4 | `sungai-jalan` | garis sungai + road (§1G, road hanya pita zoom menengah/dekat) | garis hidrografi/route tidak boleh ikut menggelap wash (mask poligon sumber, §1M) dan jadi jangkar baca sebelum pin |
| 5 | `pin-kota` | pin kota hierarki besar/sedang/kecil terkunci, daftar kota 87 | penanda titik di atas garis yang dilewatinya; di bawah pasukan supaya unit beraksi tidak tertutup pin |
| 6 | `troop-banner` | pasukan/banner/kapal/kepung/panah-gerak/contact (§1A: banner kontinu, troop+shield war/micro, tidak bersamaan) | objek beraksi adalah subjek beat; di atas pin/garis, di bawah label supaya nama pihak/kota tidak tertutup blok pasukan |
| 7 | `label` | label power/city/river/geografi/pegunungan/laut/danau (§1H font dynamic; power/city/river boleh tampil §1M) | teks tidak pernah di bawah wash/objek; label di atas pasukan/pin supaya selalu terbaca |
| 8 | `furniture` | inset/legend kondisional war/micro, kompas world, plakat, border (§1A) | furniture frame, bukan isi peta; di atas label peta supaya panelnya utuh, kondisional lalu fade |
| 9 | `chip-tahun` | chip tahun pop-up (merah hanya saat tahun berganti) | penanda waktu di atas furniture; tepat satu per beat |
| 10 | `subtitle` | subtitle light | paling atas, tidak pernah tertutup apa pun; tepat satu per beat |

- Deklarasi beat: beat peta wajib `deklarasi_layer` = daftar
  10 nama layer di atas persis urutan kanonik terbawah ->
  teratas. Layer boleh **kosong isinya** di beat itu (beat
  non-wash: `wash-area-aktif` kosong; beat tanpa pasukan:
  `troop-banner` kosong; world: `sungai-jalan` road kosong)
  tetapi tidak boleh hilang dari daftar, duplikat, asing,
  atau tertukar — stack yang sama di semua beat supaya tidak
  ada layer yang diam-diam tertimpa/hilang antar beat.
- Gate: satu definisi urutan di
  `creator/scripts/layer_peta.py` (`URUTAN_LAYER` +
  `cek_deklarasi_layer`), dipakai 04 `shotplan_check.py`
  (FAIL render, WARN sheet NOT MEASURED untuk deklarasi
  hilang) dan 08 `gate_aturan.py` (gate `layer_peta`, FAIL).
  Jangan menyalin daftar urutan ke gate/dokumen lain.
- Still/data-sheet/Rel bukan layer peta: still fullscreen
  atau panel data-sheet menggantikan frame peta beat itu
  (pop-up tokoh di atas peta duduk di layer `furniture`),
  Rel Thumbnail/Timeline terkunci sendiri (§1L pengecualian).
  Api tidak punya layer: api dihapus semua [LOCKED
  2026-12-27], pin-api tidak digambar di layer mana pun.
- Sheet diagram + contoh frame:
  `result/layer/20261227-baghdad-environment-layer-peta-sheet.png`
  (diagram stack + frame zoom Baghdad berlabel layer).

## §1O Model acuan prolog 30s manual — canonical home [Skipper 2026-12-27 19:38 WIB]

**Implementasi temporal [Skipper 2026-12-27 20:10 WIB "Lah
kenapa ga diterapkan?"]:** grammar §1O dijalankan per frame
oleh `05-video-creator/motion/creator/scripts/
grammar_temporal_30s.py` lewat `render_frame_peta.py
--beat beat.json --out segmen.mp4` (beat JSON berisi
`sekuens` -> mp4 preset medium
+ deklarasi cue SFX untuk assembly 07): settle kamera
6/7 frame, blend ujung zoom 7/8, wash alpha envelope
reveal sesudah settle + area VO bergantian hilang, label/
pin/jalan ramp span + kepadatan kaya, chip merah blip
0,6 dtk, subtitle detik tetap, SFX menempel momen.
Renderer opsi C menerima `alpha` per area wash untuk
envelope itu. Deklarasi saja tanpa jalur ini bukan bukti
grammar diterapkan.

**Lima vonis terkunci [LOCKED Skipper 2026-12-28 07:03 WIB
"Kunci kelimanya sesuai saranmu"]** (canonical home §1O ini
+ §1M vonis 4; cek bersama `model_30s.cek_lima_vonis`,
konstanta tunggal `FPS_KANONIK=24` di `model_30s.py`, gate
04+08 dan renderer 05 mengimpor/memanggil yang sama):
1. **FPS 24 ep2+** — field `fps` wajib 24; fps lain ditolak
   jelas di renderer, FAIL di gate.
2. **Jalur renderer sah ep2+ `render_frame_peta.py`** —
   `jalur_renderer:"render_frame_peta.py"`; engine v1 hanya
   riwayat/ep1, bukan jalur produksi ep2+.
3. **Burn-in subtitle pemilik assembly 07** —
   `subtitle_dibakar_di:"07-assembly"`, segmen 05
   `subtitle_terbakar:false` bersih; hanya pratinjau UJI
   eksplisit (`mode_uji:true`) yang membakar di 05.
4. **Wash hilang dihitung sejak wash penuh** — §1M:
   `hilang_mulai_detik >= penuh_detik + 2` dtk tampil.
5. **Mask TEST + banner UJI belum dikunci** —
   `status_kunci:"TEST"` (mask) / `"UJI"` (banner); yang
   terkunci keputusannya, bukan asetnya; klaim terkunci
   FAIL.

[Skipper 19:38 "Aku cocok dengan model 30s tadi. Yang full
kurang"; 19:38 "Rekap. Lalu buat aturan shot plan dan
renderer mengenai temuan ini. Kalau ada yang bertentangan
dengan keputusanku. Tanyakan. Contoh wash model dan colour"]
Acuan rasa shot-plan + renderer = uji prolog 30s manual
(`skill/block-result/`, HEAD d70abb7), BUKAN prolog full jalur
renderer. Rekap temuan: perbedaan wash/label-kota/jalan/
base/zoom/chip/subtitle/SFX/pin/frame/warna/encode.

Aturan mengikuti model 30s (tidak bertentangan keputusan
sebelumnya):
- Pin kota = aset city-pin terkunci berhierarki besar/sedang/
  kecil daftar 87, marker membesar mengikuti zoom; titik code
  r=8px full dilarang sebagai pengganti aset.
- Jalan dashed tampil zoom menengah/dekat (§1G), sungai tipis
  palet v4 + label sungai; jalan hilang di full = cacat.
- Furniture/label digambar segar per frame dari sumber;
  keyframe+warp yang menggeser label, strip tepi warp, dan
  border tipis mengelilingi frame dilarang; frame full-bleed.
  Warp hanya UJI terlabel, bukan jalur produksi.
- Wash reveal sesudah kamera settle (hold non-wash lalu
  reveal), bukan sudah tampil sejak keyframe zoom pertama;
  cue SFX wash/marker terikat momen reveal itu, satu reveal
  satu pasang cue, bukan cue dobel di awal beat.
- Chip tahun merah hanya bila angka tahun berganti dari beat
  sebelumnya; tanggal/bulan dalam tahun sama (10 Feb 1258,
  Feb 1258) chip parchment, flag tahun_berubah JSON lama yang
  memerahkan keduanya = cacat data, perbaiki di shot-plan.
- Subtitle light satu kartu; [LOCKED Skipper 2026-12-27
  19:45 WIB "Ikuti 30s", vonis pertanyaan 6 §1O] timing
  ganti kartu = detik tetap ala 30s manual: momen ganti
  kartu dinyatakan sebagai detik tetap di shot-plan per beat
  (manual P04 berganti di 19,3; P05 satu kartu sampai akhir
  beat), BUKAN dihitung bobot panjang teks ala prolog full
  (P05 full berganti 28,757). Renderer/assembly memakai
  detik shot-plan apa adanya, tidak menghitung ulang dari
  panjang teks dan tidak menggesernya diam-diam antar jalur.
  Deklarasi wajib `subtitle_timing:"detik-tetap"`, gate
  model_30s FAIL bila bobot-teks/hilang/berbeda. Burn-in
  subtitle pemilik assembly 07 [LOCKED 2026-12-28 vonis 3
  di atas]: segmen 05 bersih, pratinjau UJI saja membakar.
- Still ken-burns dinyatakan durasinya = durasi beat penuh.
- Encode 1920x1080 24fps CRF17 preset medium [FPS 24 ep2+
  terkunci 2026-12-28 vonis 1 di atas] (manual
  10,0 Mbps); veryfast full 4,66 Mbps ditolak untuk hasil
  yang divonis mata Skipper.
- Blend ujung zoom ala 30s = grammar [SELESAI Skipper
  2026-12-27 19:43 "Sesuai dengan yang 30s"]: blend 7 frame
  di awal zoom + 8 frame di akhir zoom (24fps) pada sambungan
  skala peta (world->zoom->menengah), bukan cacat manual dan
  bukan dissolve antar skala penuh; zoom bersih tanpa blend
  ujung menyimpang dari model acuan. Deklarasi wajib
  blend_awal_zoom_frame:7 + blend_akhir_zoom_frame:8, gate
  model_30s FAIL bila 0/hilang/berbeda. **Panel berikut
  dilarang tampil sebagai inset sepanjang zoom** (cacat
  Skipper 2026-12-28 frame 4s bukti prolog: kotak inset
  panel span24 kanan atas karena blend coverage sepanjang
  frac zoom bertepi keras): blend coverage panel berikut
  hanya jendela 7 frame awal / 8 frame akhir zoom
  (full-frame ke panel tetangga utuh) dan/atau jendela
  8 frame setara sebelum batas langkah panel internal
  (>2 panel); di luar jendela base = warp panel kini saja,
  settle akhir = panel terakhir utuh. Di dalam jendela
  coverage wajib feathered (blur alpha, warna tepi panel
  diperpanjang) sehingga tidak ada tepi kotak keras.
  Tepi terukur: renderer mencatat
  `tepi_panel:{maks_gradien_coverage,ambang_gradien_
  coverage,status,jendela,batas_panel}` per frame di
  info/deklarasi (qc_tepi_panel/cek_tepi_panel
  warp_cakupan.py; konstanta model_30s
  BLEND_AWAL/AKHIR_ZOOM_FRAME, FEATHER_TEPI_PANEL_PX_1920,
  AMBANG_GRADIEN_COVERAGE_TEPI_PANEL — feather+ambang
  angka checker, bukan angka Skipper); status FAIL
  (gradien coverage efektif > ambang; coverage keras
  = 1,0) wajib ditolak gate 08.
- Warna/relief mengikuti base palet v4 lembut manual; frame
  full lebih terang/keras = penyimpangan resep, cek §1L.
- [LOCKED Skipper 2026-12-27 19:43 WIB "DEM dong", vonis
  pertanyaan 4 §1O] **Base flash wajib DEM** (Terrarium,
  render dari sumber §1I) di tiap lokasi flash, sama seperti
  base zoom lain. NE 10m+SR_50M grade palet v4 prolog full
  DITOLAK sebagai base flash, termasuk bila terlabel UJI —
  label UJI tidak menghidupkan jalur non-DEM. Tile DEM lokasi
  flash belum ada di cache = BELUM ADA: ambil/render tile-nya
  dulu atau beat tidak dirender; jangan fallback diam-diam ke
  NE+SR. Deklarasi `base_sumber` wajib `"dem"`, gate
  `model_30s.py` FAIL nilai lain.
- Kepadatan label kaya ala 30s [SELESAI Skipper
  2026-12-27 19:45 WIB "Seperti 30s", vonis pertanyaan 3
  §1O]: zoom menengah/dekat **23-24 label** (terukur manual
  23 menengah, 24 dekat: wilayah + kota daftar 87 + sungai
  "Nama R." + geografi §1H, di atas wash §1N), bukan
  renggang 4-7 label full. Level dunia tetap renggang §1A.
  Batas maks 2-3 label wilayah zoom dekat (§1M) tetap untuk
  kelas wilayah saja, bukan total label. Deklarasi wajib
  kepadatan_label:"kaya-30s" + jumlah_label 23-24
  (frame_km<8000), gate model_30s FAIL di luar rentang/
  hilang. Rentang = operasionalisasi checker dari angka
  terukur 30s.
- Transisi label muncul/hilang ala 30s = acuan [LOCKED
  Skipper 2026-12-27 19:46 WIB "Transisi label muncul dll
  juga 30s itu ciamik"]. Terukur dari script klip 30s
  (720 frame 24fps): label/pin/jalan TIDAK pop dan TIDAK
  fade durasi waktu tetap; alpha ramp LINEAR terhadap span
  derajat frame saat zoom berjalan, digambar segar per frame
  mengikuti proyeksi, alpha <=0,02 tidak digambar. Ambang
  span (derajat, alpha 0->1 saat span mengecil): label
  wilayah/sungai/laut/geo region 32->25 lalu fade-out
  17,5->13,5; label tactical 18,5->14; label bersama
  region/tactical memakai alpha terbesar kedua ramp dan
  posisi/rotasi bermorfosis antar set; kota penting
  alpha 1 sejak world (pin ring kecil + label kanan pin
  membesar bertahap); kota cerita 32->25 (fade-out
  17,5->13,5 bila tidak ada di set tactical); kota
  tambahan 30->24 lalu fade-out 17,5->13,5; kota
  tactical 18,5->14; jalan region 32->25 fade-out
  17,5->13,5, jalan tactical 18,5->14. Kurva visual ini
  koreksi Skipper 2026-12-28 11:08 ("transisi munculnya
  kota kota... font nama kotanya... seperti ini juga"):
  hanya Baghdad terlihat sejak world sampai span +-35,
  kota lain/road/negara/sungai masuk bersama sangat
  akhir zoom; ramp lama 52->37/56->39/130->75 salah
  terhadap visual klip 30s dan FAIL gate deklarasi.
  Label kota default di samping pin baseline sejajar
  pusat pin, offset eksplisit dihormati; halo font kota
  1px (2px terlihat lebih tebal saat fade dari 30s).
  Pin kota memakai alpha yang sama dengan labelnya
  (pin+label masuk bersama, bukan pin dulu label
  menyusul). Prioritas tabrakan saat label masuk: negara >
  geo > laut/sungai > kota penting > cerita > tambahan;
  yang kalah tabrakan gugur frame itu, bukan digeser
  diam-diam. Ukuran font dinamis mengikuti frame_km
  selama ramp (tidak lompat ukuran saat alpha penuh).
  Selama wash reveal label tetap di atas wash dan tidak
  ikut fade wash. Deklarasi wajib label_transisi +
  ambang ramp per kelas + label_alpha_min +
  label_prioritas_tabrakan, gate model_30s FAIL bila
  pop/fade-waktu/hilang/berbeda. Gate menegakkan
  deklarasi; alpha piksel per frame belum diukur gate
  temporal.
- Analisa deep model 30s [Skipper 2026-12-27 19:48 WIB
  "Analisa deep lagi yang 30s itu yang bisa dijadikan
  aturan"; terukur script klip 30s 720 frame 24fps +
  manifest, bukan ingatan]: grammar berikut jadi aturan
  model acuan, deklarasi wajib di gate model_30s.
  * Kamera zoom: ease cubic-in-out (4t^3 / 1-(-2t+2)^3/2),
    skala interpolasi LOG-linear antar span, anchor kota
    tujuan lerp linear mengikuti e, satu proyeksi Mercator
    sepanjang leg zoom (world DEM Mercator terkunci Skipper
    2026-12-28 09:32 "Gapapa" + 10:37 seam P-R; proyeksi
    morph Robinson->Mercator linear terhadap e SUPERSEDED
    2026-12-28); settle diam 6 frame di awal zoom
    + 7 frame di akhir zoom sebelum blend ujung 7/8 frame.
  * Match-zoom Rel Timeline: durasi 3,2 detik, ease
    smoothstep t^2(3-2t), skala log, pusat tile -> pusat
    frame, tile hi-res ditempel di atas layer Rel (bukan
    crop-zoom tile), border tile fade skala 2,5->6.
    Hold Rel sebelum match-zoom 0,4 detik.
  * Wash reveal: durasi 1,5 detik ease cubic-in-out,
    hold non-wash 0,445 detik sebelum reveal (gate rentang
    checker 0,4-0,5), hold wash penuh 0,5 detik sesudah
    reveal sebelum gerak berikut (gate 0,4-0,6); label/
    pin/jalan tetap segar per frame selama reveal.
  * Chip tahun: merah pop tepat 0,6 detik saat tahun
    muncul/berganti lalu parchment; bukan merah menetap.
  * Marker kota tujuan di world/zoom awal [DIGANTIKAN vonis
    14 Skipper 2026-12-27 19:58 "Pakai yang di lock aja
    agar konsisten"]: titik code manual (r7 cream + pusat
    merah r3, label 30->40px, handoff span 125) TIDAK
    dipakai; sejak world marker = pin city-pin terkunci
    berhierarki daftar 87 + labelnya, konsisten antar pita
    zoom, tanpa handoff bentuk. Deklarasi
    marker_kota:"pin-city-pin-terkunci-sejak-world" +
    marker_titik_code:false, gate FAIL titik code.
  * Sungai masuk zoom: alpha sungai 0 pada e<=0,55 ->
    penuh e=1 (lebar garis 1->4px), bukan pop di stop frame.
  * Tabrakan label: pad 4px, kotak tabrakan rapat glyph
    0,94 lebar x 0,58 tinggi layer, yang kalah gugur frame
    itu (prioritas di atas); pin diberi ring lingkaran
    r=dia/2+3 outline 2px alpha 200 se-alpha pin-nya.
  * Font dinamis persis script: ukuran =
    base x (2000/frame_km)^0,18, clamp 0,72xbase s.d.
    1,02xmaks kelas; frame_km script model 30s = span_deg x 93
    = frame_km_panel geografis panel aset (integrasi paket 1
    2026-12-28: frame_km beat/panel[] plan = nominal zoom beat,
    panel[-1].frame_km == ke_km; meta/MANIFEST mencatat
    span_deg + frame_km_panel, dua besaran tidak dicampur).
  * Set region->tactical morph span 19->13,5 derajat:
    posisi/sudut label bersama + diameter pin lerp antar
    set, bukan ganti set mendadak.
  * Jalan: lengkung kuadratik antar kota bend +0,09 /
    -0,07 selang-seling (skematik §1G, bukan jalur persis);
    rute utama dash 17/gap 11/lebar 5 + glow 22px blur 8
    di bawah dash, sekunder dash 14/gap 11/lebar 4 tanpa
    glow.
  * Still: ken-burns 4% linear centre-crop selama beat
    penuh (bukan pan, bukan zoom besar).
  * SFX terikat momen visual: cue gerak/panel +0,05 detik
    sesudah momen mulai, cue marker +0,30 detik sesudah
    cue wash reveal, cue tick tepat saat chip merah pop
    selesai (0,6 detik); satu momen satu cue.
  Deklarasi field deep ini wajib persis di
  deklarasi_model_30s (kamera_ease/skala_zoom/anchor_zoom/
  proyeksi_morph/settle_*/match_zoom_*/tile_border_fade_
  skala/wash_reveal_durasi_detik/wash_reveal_ease/hold_*/
  chip_merah_pop_detik/marker_*/sungai_masuk_e/label_
  tabrakan_*/pin_ring/jalan_*/still_kenburns_*/sfx_*/
  font_dinamis/set_morph_span_deg), gate model_30s FAIL
  hilang/berbeda. Gate menegakkan deklarasi; piksel/frame
  aktual belum diukur gate temporal.
- Vonis pertanyaan 8-11 [Skipper 2026-12-27 19:53 WIB]:
  * 8 "Ikuti 30s": warp panel DEM langkah ala manual
    (base warp + blend cakupan antar panel render-sumber
    span 24->12, furniture/label digambar segar per frame)
    = grammar sah, bukan wajib render DEM per frame penuh.
    Ini beda dari warp keyframe yang menggeser label
    (tetap dilarang, `warp:false`): yang di-warp hanya base
    antar panel DEM, label/pin/jalan tetap segar.
    Deklarasi `warp_panel_dem:"langkah-blend-cakupan-
    furniture-segar"`.
    Bug mask warp DILARANG [vonis Skipper 2026-12-27
    19:59 WIB "Oh. Tanpa bingkai"]: coverage di luar
    panel hasil warp wajib tepat 0. Penyebab bug 30s:
    panel + mask putih di-warp ke kanvas RGB pucat
    (238,226,198) sehingga coverage luar ~0,89-0,93,
    blend menarik tepi ke warna kanvas = bingkai pucat
    persegi tengah zoom. Perbaikan wajib: kanvas warp
    transparan RGBA, coverage dari alpha panel itu
    sendiri (`creator/scripts/warp_cakupan.py`:
    warp_panel/coverage_dari_panel/blend_langkah
    (feathered, hanya jendela blend 7/8/batas panel di
    atas — bukan sepanjang frac zoom) + gate piksel
    cek_coverage_luar_nol toleransi nol untuk coverage
    mentah + cek_tepi_panel untuk gradien tepi blend).
    Menurunkan coverage dari kecerahan kanvas berwarna
    dilarang. Deklarasi `mask_coverage_luar_panel:0` +
    `bingkai_pucat:false` +
    `warp_kanvas:"transparan-coverage-nol"`, gate
    model_30s FAIL nilai lain/hilang. Klip 30s lama
    tetap artefak uji ber-bug; render berikutnya wajib
    tanpa bingkai.
  * 9 "Compass pakai generatif": kompas = aset generatif
    alpha §1A (sketch compass rose generatif terkunci
    2026-12-26, bukan rose code-drawn manual); fade/posisi mengikuti 30s (world saja, fade
    e 0->0,30). Deklarasi `kompas:"generatif-alpha"`.
    Label samudra + kredit data frame manual belum
    divonis terpisah.
  * 10 "Sesuaikan dengan 30s": graticule alpha 0,30 fade
    e 0->0,55 + grain kertas screen-space sigma 2,2 seed
    tetap + vignette tepi 9% 90px mengikuti frame persegi panjang
    (jarak ke tepi terdekat/sudut frame), TIDAK oval/elips
    di tengah [LOCKED Skipper 2026-12-29 05:56 WIB
    "Vignettenya jangan oval. Catat juga"]; ffmpeg
    `vignette` elips dilarang, pakai mask persegi panjang.
    = grammar model, bukan
    dressing yang dihapus. Deklarasi graticule/
    grain_kertas/vignette wajib persis gate.
  * 11 "Boleh" (UKURAN diganti vonis 2026-12-28 13:27, lihat "Highlighter kota besar dan ukuran subtitle"): plakat subtitle satu baris ala 30s
    (Alegreya 24, tinggi 48, radius 10, lebar teks+52,
    y981) BOLEH dipakai; plakat terkunci maks 2 baris
    tetap boleh. Deklarasi `plakat_subtitle` salah satu
    "satu-baris-30s"/"terkunci-dua-baris", gate FAIL
    nilai lain/hilang.
- Vonis pertanyaan 12-15 [Skipper 2026-12-27 19:58 WIB]:
  * 12 chip code [LOCKED Skipper 2026-12-27 20:03 WIB
    "C3c ini ga pernah aku kunci. Hapus aja itu. Ganti
    yang code merah blip putih tadi dari 30s itu"]: C3c
    DIHAPUS dari repo (aset result/c3c, katalog D-04/T-12,
    model panel_datasheet, varian gate shot-plan/QC) —
    tidak pernah dikunci Skipper, klaim terkunci lama
    gugur. Chip tahun satu-satunya model = code 30s:
    AlegreyaSans-Bold 38, x96 y84 h60 r6, outline
    (138,106,59) w2, shadow offset 4/5; blip merah
    fill (179,38,30) teks putih-krem (255,243,214)
    tepat 0,6 detik hanya saat angka tahun berganti;
    selain itu fill parchment (248,235,203,242) teks
    tinta (62,44,28). Deklarasi wajib
    chip_tahun_model:"code-30s-merah-blip-putih" +
    chip_tahun_geometri/font/warna_blip/warna_biasa
    persis gate + chip_c3c:false; C3c/ribbon/plakat
    chip lain FAIL gate model_30s.
  * 13 "Oh ini cuma buat uji. Nanti kita generate lagi
    ketika udah full": audio satu-pass manual (loudnorm
    I=-16 TP=-1 LRA=11, BGM tetap 0,08 tanpa ducking,
    SFX 0,45, VO 1,0) HANYA uji, BUKAN aturan produksi;
    angka itu tidak dikunci. Render full: audio di-
    generate ulang mengikuti aturan audio/assembly
    (06/07, bed 18-22 LU di bawah VO terukur, mekanisme
    bebas termasuk ducking), bukan menyalin mix uji.
    Deklarasi audio_satu_pass:"hanya-uji-regenerate-full".
  * 14 marker pin terkunci sejak world (di atas).
  * 15 "Gapapa deh seperti 30s. Asalkan tidak rusak dan
    rancu?" + pendapat Kowalski: BOLEH, NE+SR grade v4
    sah KHUSUS leg zoom kontinu world->menengah ala 30s,
    syarat anti-rusak/rancu: (a) palet v4 sama persis
    §1L, tidak ada lompatan warna laut/darat; (b) garis
    pantai/anchor kota selaras saat serah ke panel DEM
    menengah, blend cakupan pertanyaan 8, bug mask
    kanvas luar diperbaiki dulu (sudah: vonis 19:59
    "Tanpa bingkai", coverage luar=0 di atas); (c) TIDAK untuk flash (tetap DEM vonis 4) dan
    tidak untuk panel menengah/dekat (DEM); (d) deklarasi
    base_zoom_leg:"ne-sr-grade-v4-world-ke-menengah-
    syarat-1o" terpisah dari base_sumber:"dem" flash/
    panel, supaya agent tidak baca NE+SR = bebas semua
    base. Alasan pendapat: di leg world relief masih
    kasar, beda DEM vs SR nyaris tak terbaca mata; yang
    merusak justru lompatan warna/anchor dan bingkai
    mask, bukan sumber reliefnya.
- Bug mask tanpa bingkai [LOCKED Skipper 2026-12-27 19:59
  WIB "Oh. Tanpa bingkai", sesudah image bug vs seharusnya]:
  coverage mask/blend di luar panel render-sumber wajib
  **0 persis**, kanvas warp tidak boleh berwarna (kanvas
  manual (238,226,198) membuat coverage luar ±0,89, blend
  menarik tepi frame jadi bingkai pucat persegi tengah
  zoom P04). Blend cakupan pertanyaan 8 hanya mencampur
  panel dengan peta langkah sebelumnya, tidak pernah
  dengan warna kanvas kosong. Bingkai pucat/strip tepi
  persegi di frame mana pun = cacat render, bukan grammar
  30s. Deklarasi wajib `mask_coverage_luar_panel:0` +
  `bingkai_pucat:false`, gate model_30s FAIL selain itu.
  Gate menegakkan deklarasi; coverage piksel aktual wajib
  dibuktikan render ulang sesudah mask diperbaiki.
- Catatan vonis 1-15 + bug mask [Skipper 2026-12-27 19:59
  WIB "Catat ini sebagai catatan ke shot plan, renderer,
  qc dll ya"]: satu rumah kanonik = §1O ini (+ §1M wash
  vonis 1,2,7). Shot-plan 04, renderer/camera 05, audio
  06 (vonis 13), assembly 07 (encode/subtitle/audio
  generate ulang), QC 08 (gate model_30s/wash_warna)
  masing-masing memuat penunjuk + konsekuensi tahapnya
  saja, angka tidak disalin ke sana. Vonis 12 chip code selesai 20:03: C3c dihapus,
  chip code merah blip putih 30s satu-satunya model.
- Deklarasi beat model ini: `model_acuan:"prolog-30s-manual"`
  + `deklarasi_model_30s` (pin_aset/pin_hierarki/jalan_tampil/
  base_sumber/furniture_segar_per_frame/warp/border_frame/
  wash_reveal/chip_merah_hanya_tahun_berubah/
  sfx_terikat_reveal/encode_preset/blend_awal_zoom_frame/
  blend_akhir_zoom_frame/subtitle_timing/label_transisi/
  ramp per kelas/label_alpha_min/label_prioritas_tabrakan/
  kepadatan_label/jumlah_label),
  satu definisi gate
  `creator/scripts/model_30s.py`, ditegakkan gate 04
  (`shotplan_check.py`) dan gate 08 (`gate_aturan.py`)
  dari definisi bersama itu — **hanya beat zoom kontinu**
  yang kena gate model 30s; beat war/micro tanpa deklarasi
  model 30s lolos gate ini (road dilarang §1G dan base
  generatif di sana, deklarasi 30s hanya bisa palsu;
  aturan war/micro lain tetap berlaku; skema kanonik
  04-08 rumahnya `04-shot-plan` manifest-contract).
  Shot-rules 04 + camera-rules 05 menunjuk sini.

SELESAI — pertanyaan 1-15 di bawah sudah divonis Skipper
2026-12-27 (jam per butir); bukan pertanyaan terbuka lagi
dan tidak menunggu vonis baru:
1. [SELESAI Skipper 2026-12-27 19:41 "Opsi C"] Wash model =
   opsi C border+tint, dunia tint saja, rasa reveal 30s
   (reveal sesudah kamera settle); motif D tidak menang.
   Aturan + gate di §1M, bukan pertanyaan terbuka lagi.
2. [SELESAI Skipper 2026-12-27 19:43] Wash colour per
   pihak bebas, tidak ada daftar pigmen wajib; bersebelahan
   tidak boleh warna sama/mirip. Aturan + gate di §1M.
3. [SELESAI Skipper 2026-12-27 19:45 "Seperti 30s"]
   Kepadatan label kaya 23-24 zoom menengah/dekat ala 30s,
   dunia renggang. Aturan + gate di atas (§1O).
4. [SELESAI Skipper 2026-12-27 19:43 "DEM dong"] Base
   flash wajib DEM tiap lokasi; NE+SR grade v4 ditolak.
   Aturan + gate di atas, bukan pertanyaan terbuka lagi.
5. [SELESAI Skipper 2026-12-27 19:43 "Sesuai dengan yang
   30s"] Blend 7 frame awal + 8 frame akhir zoom = grammar
   model acuan, bukan cacat. Aturan + gate di atas (§1O).
6. [SELESAI Skipper 2026-12-27 19:45 "Ikuti 30s"] Timing
   subtitle = detik tetap ala 30s manual yang dinyatakan
   shot-plan, bukan bobot panjang teks full. Aturan + gate
   di atas (§1O).
7. [SELESAI Skipper 2026-12-27 19:45] Area wash flash =
   area yang disebutkan VO bergantian, hilang beberapa
   detik setelahnya. Aturan + gate di §1M.
8. [SELESAI Skipper 2026-12-27 19:53 "Ikuti 30s"] Warp panel DEM langkah = grammar sah ala 30s. Aturan + gate di atas (§1O).
9. [SELESAI Skipper 2026-12-27 19:53 "Compass pakai generatif"] Kompas aset generatif alpha. Aturan + gate di atas (§1O).
10. [SELESAI Skipper 2026-12-27 19:53 "Sesuaikan dengan 30s"] Graticule+grain+vignette grammar 30s. Aturan + gate di atas (§1O).
11. [SELESAI Skipper 2026-12-27 19:53 "Boleh"] Plakat subtitle satu baris ala 30s boleh. Aturan + gate di atas (§1O).
12. [SELESAI Skipper 2026-12-27 20:03 "C3c ini ga
    pernah aku kunci. Hapus aja itu. Ganti yang code
    merah blip putih tadi dari 30s itu"] C3c dihapus;
    chip tahun code 30s merah blip putih satu-satunya
    model. Aturan + gate di atas (§1O).
13. [SELESAI Skipper 2026-12-27 19:58] Audio satu-pass
    hanya uji, generate ulang saat full. Aturan di atas.
14. [SELESAI Skipper 2026-12-27 19:58] Marker pin
    city-pin terkunci sejak world, titik code dilarang.
15. [SELESAI Skipper 2026-12-27 19:58] NE+SR sah khusus
    leg world->menengah syarat anti-rusak/rancu di atas;
    flash/panel tetap DEM.

## Environment overlay <=5% [LOCKED Skipper 2026-12-27]

Overlay environment (inset/legend/kompas/terrain-dressing
di atas peta; base map/wash/label/pasukan/banner/shield/
subtitle/tahun bukan overlay environment) maks 5% frame
pada frame terburuk; deklarasi kanonik skema 04-08
`environment_overlay{frame_px:[W,H],
bbox_terburuk:[{jenis,bbox_px:[x0,y0,x1,y1]}]}`, checker
04+08 menghitung persennya dari satu definisi bersama
(`model_30s.persen_environment_overlay`; rumah tertulis
skema `04-shot-plan` manifest-contract). `environment_
persen` angka jadi = alias deprecated. Renderer tidak
mengarang angka lain. Angka 5% ini batas Skipper, bukan
usulan checker.

## §1K Sea/base wash acuan world terkunci [SUPERSEDED oleh §1L 2026-12-27]

[SUPERSEDED 2026-12-27 15:03 WIB oleh §1L palet v4 terkunci —
usulan ini tidak pernah dikunci; jangan dipakai, jangan dua
aktif. Teks di bawah riwayat usulan 14:24 WIB.] Usulan: sea/base wash di world
dan **semua pita zoom kontinu** disamakan ke acuan world
terkunci 2026-12-25 22:41 WIB (regional A parchment tan/sepia
bertekstur DEM, `result/world-map/20261225-baghdad-environment-world-map-base-3840.png`
sha256 `d8bb5878…cbe7b1f`, MANIFEST status LOCKED; sea cream
parchment `SEA_WORLD_MICRO` pigmen (248,219,170) opacity 0,75
target hasil (242,215,167), wash politik versi lama saat itu),
**bukan** sea opsi B §1E (pigmen biru (172,199,217) opacity
rata-rata 0,525) yang menyimpang di klip zoom kontinu. §1E
tetap terkunci untuk panel base-map region/tactical contohnya;
yang diusulkan berubah hanya sea pada jalur zoom kontinu
world→dekat supaya tidak ada lompatan warna laut antar pita.
Render dari sumber per pita (§1I), bukan crop-zoom PNG dan
bukan patch grading di atas frame jadi. Wash politik tetap
hanya area event (§1D/shot-rules prolog), area non-event
non-wash, tanpa api, environment ≤5% screen. Jalur uji:
`scripts/plain_tier.py --sea palet-v4` (default sejak §1L;
`opsi-b`/`acuan-terkunci` ditolak script). Asal aset sheet (§1J): base render
dari sumber DEM Terrarium + Cliopatria CC BY 4.0 + Natural
Earth public domain, acuan terkunci di atas; frame uji
berlabel UJI di sheet, bukan vonis final.

## §1E Base map opsi B rapat [SUPERSEDED oleh §1L 2026-12-27]

[SUPERSEDED 2026-12-27 15:03 WIB oleh §1L palet v4: kunci opsi B
di bawah dicabut, panel contohnya dihapus dari repo atas perintah
Skipper "map yang lama hapus"; angka di bawah riwayat, jangan
dipakai render. Dulu LOCKED Skipper 2026-12-26 22:01 WIB
"Opsi B kunci", atas sheet
`20261226-environment-base-bersih.png` (panel A/B/C region +
tactical B). Yang dikunci adalah perlakuan wash/tekstur **base
map** — bukan wash politik penanda wilayah, yang tidak diubah.
This section is the one canonical home for these numbers; script
`scripts/buat_sheet_base_bersih.py` (provenance sheet, opsi A/C
tidak dipilih) and constant `BASE_MAP_OPSI_B` in
`scripts/sea_region.py` carry the same values.

- Wash base map dirapatkan, rata-rata tetap: tint darat 0,595
  tetap; sea wash rata-rata (opacity) 0,525 tetap, variasi/
  pooling sea 0,07 → 0,02, floor/ceil 0,385/0,644 → 0,46/0,59;
  tekstur kertas (paper_texture/tex) 2,1× → 1,0×; relief sigma
  0,9 → 1,8 (shading lebih merata/halus, gain tetap 0,72).
  Basis render panel yang sama: kontur 250 alpha 0,52,
  mottling 0,26, pantai alpha 0,62 — dicatat sebagai basis
  sheet, bukan kunci baru terpisah. Nilai basis lama (tex 2,1×,
  sigma 0,9, variasi sea 0,07, floor/ceil 0,385/0,644) dan opsi
  A/C superseded/tidak dipilih, see `support/superseded.md`.
- Wash politik penanda wilayah TIDAK diubah oleh kunci ini:
  gradasi 9px, fill tengah 0,20, celah antarwilayah 6px,
  densitas puncak asli basis sheet (T5 dose rules stand).
  mott 0,26 hanya memodulasi alpha wash politik di kit, bukan
  tekstur base map; tekstur base adalah paper_texture/tex.
- Contoh jadi opsi B (panel region + tactical) DIHAPUS dari repo
  2026-12-27 (§1L); contoh base resmi kini sheet palet v4 §1L.

- Panel contoh di atas memuat overlay basis sheet yang sama —
  road putus-putus sepia region/tactical, pin kota terkunci
  city-pin ukuran sheet saat itu (region 53/25/18, tactical
  50/22/17 — SUPERSEDED, ukuran pin AKTIF satu-satunya hierarki model 30s `model_30s.SONNET_PIN_TINGGI` subjek 58 / penting 30 / lokal 28 / sekunder 22 (subjek_world 14); angka sheet 53/25/18 + 50/22/17 SUPERSEDED (P1/E1 review Sonnet raw1-5, vonis Skipper 2026-12-28 18:42 "Perbaiki")), label negara/kota/sungai "R."/laut/geografi/
  pegunungan-bukit, posisi kota data koordinat terkunci — tetapi
  kunci §1E hanya mengunci parameter base map di atas; overlay
  itu tidak dikunci ulang/melebihi statusnya di rumah masing-
  masing. Font panel Cormorant SC + Italianno dynamic size
  diterapkan atas persetujuan Skipper 21:52 — aturannya di
  §1H, bukan dikunci oleh §1E. Label danau tidak ada di panel
  B sheet ini dan tidak diklaim ada (kelasnya di §1H, contoh
  belum dirender).
- Jujur soal jalur render: panel B dirender dari workspace
  produksi di luar repo (DEM Terrarium cache produksi-1258,
  Cliopatria irisan 1258, Natural Earth rivers produksi-1204,
  road/pin/label dari script sheet font-pin-kecil di luar repo;
  celah wash politik 6px lewat salinan memori kit). Plain base
  tier resmi §1D tetap BELUM ADA; §1E mengunci parameter base
  map-nya, bukan mengklaim tier resmi sudah ada. Default lama
  `SEA_WASH_EP2` di sea_region.py belum diganti global (jalur
  render lain belum disesuaikan); pemanggil base map memakai
  `BASE_MAP_OPSI_B` eksplisit. World sea D (T6) dan war/micro
  generatif tidak diubah oleh kunci ini.

## §1F Map rapat bertekstur + wash politik basis [SUPERSEDED wash basis oleh §1M opsi C 2026-12-27]

[Divonis Skipper 2026-12-26 21:38 WIB "Nah iya ini. Bagus."]
map rapat bertekstur (sheet-nya DIHAPUS dari repo 2026-12-27
atas perintah Skipper "map yang lama hapus", §1L; script
`scripts/buat_sheet_map_rapat.py` tinggal provenance). Angka
base di section ini superseded oleh §1L palet v4; yang tetap
basis wash politik di bawah (gradasi 9px, fill
0,20, celah 6px) adalah RIWAYAT, digantikan §1M opsi C
[LOCKED 2026-12-27 18:24] untuk semua wash area aktif:
border tebal tinta warna area + tint 0,20, garis temu satu
border bersama tinta gelap netral. Jangan render basis lama.

- Relief gain 0,38 → 0,72; tint tanah 0,55 → 0,85 pada tahap
  ini, lalu wash base world opacity diturunkan 30% (tint
  0,85 → 0,595, sea 0,75 → 0,525), lalu §1E opsi B merapatkan
  di atasnya — urutan ini yang berlaku, jangan revert ke
  tint 0,85/sea 0,75. Kontur interval 500 → 250 alpha
  0,30 → 0,52; garis pantai alpha 0,35 → 0,62; mottling
  0,14 → 0,26; anak sungai scalerank ≤7 (region 10 → 16
  sungai tampil, tactical 7 → 9); label geografis
  letterspaced (§1H).
- Superseded oleh §1E lalu §1L, jangan dua-duanya aktif: relief sigma
  hillshade 1,4 → 0,9 pada tahap ini kini 1,8 (§1E); tekstur
  kertas 1,30 → 2,1× pada tahap ini kini 1,0× (§1E).
- [SUPERSEDED §1M opsi C] Wash politik basis sheet B:
  gradasi 9px, fill tengah 0,20, celah antarwilayah 6px,
  densitas puncak asli — riwayat, bukan model aktif.
  Status jujur: basis ini bagian dari
  paket map yang divonis bagus 21:38 + sheet base B yang
  dikunci 22:01; tidak ada ucapan kunci terpisah untuk wash
  politik, jadi tidak diklaim [LOCKED] terpisah. Wash
  rapat-opacity (celah 6px/fill 0,12) DITOLAK/revert Skipper
  21:43 "Washnya revert"; wash lebar 32px/0,34 juga bukan
  pilihan akhir — keduanya superseded, see
  `support/superseded.md`. T5 dose rules superseded §1M opsi C;
  §1D mask VO-only tetap berlaku.

## §1G Road zoom kontinu — canonical home

[Divonis Skipper 2026-12-26 21:11 WIB "Oke nice", koreksi
render-dari-sumber 21:12-21:13 §1I; nama diganti istilah
zoom kontinu 2026-12-28 18:17 vonis Skipper "Oke hapus
yang basi"] road hanya di pita zoom kontinu menengah/dekat
— tidak di world/war/micro. Layer alpha pisah per pita:
`result/road/20261226-baghdad-environment-road-zoom-luas-alpha.png`
dan `...-road-zoom-dekat-alpha.png`; implementasi di
`scripts/buat_sheet_font_pin_kecil.py` (road_layer) +
`scripts/buat_sheet_map_rapat.py`.

- Putus-putus sepia; rute utama glow kuning pucat di bawah
  dash, rute sekunder tanpa glow; node lingkaran kecil di
  kota yang disinggahi.
- Rute skematik antar kota dari koordinat terkunci
  (result/kota/, 87 entri) — bukan klaim jalur historis
  persis; jangan ditulis/dinarasikan sebagai jalur persis.

## §1H Font style map dynamic + label + pin tampil — canonical home

[Diterapkan atas persetujuan Skipper 2026-12-26 21:52 WIB
"Boleh terapkan"; label bukit/pegunungan + danau diperintah
21:53 WIB] font style map dynamic size. Bukan usulan lagi;
statusnya diterapkan/disetujui Skipper 21:52 (judul sheet
spesimen dibetulkan + di-generate ulang 2026-12-28 18:17
vonis Skipper "Oke hapus yang basi"). Script spesimen
`scripts/buat_sheet_font_style_map.py`, implementasi panel
`scripts/buat_sheet_font_pin_kecil.py`. Typeface home tetap
typography (Cormorant SC + Italianno OFL); angka label map
hidup di sini.

![Font style map — spesimen dynamic size](../result/font-style/20261226-umum-environment-font-style-map-sheet.png)

- Dynamic size px layar @1080p: clamp(min, max, base@2000km
  × (2000/frame_km)^0,18); tracking/halo ikut ^0,09; fade
  in/out pita 15% batas frame. Prioritas tabrakan: negara >
  kota besar > sungai/laut > kota cerita > tambahan.
- Negara: Cormorant SC SemiBold track 18% sepia (74,58,40)
  alpha 235, 34@world → 40@2000 → 44@1000km, fade <700km.
  Kota besar: Cormorant SC SemiBold ink (62,44,28) halo 3px,
  40 → 44 → 48 cap. Kota cerita: Italianno 52 → 56 → 60.
  Kota tambahan: Italianno (96,72,44) alpha 225, 46 → 50.
  Label kota panel terakhir: penting Cormorant SC 44, cerita
  Italianno 52/56, tambahan 46/50 (label sempat dikecilkan
  lalu Skipper minta dibesarkan lagi ke sebelumnya 21:43 —
  ukuran kecil itu superseded).
- Geografi: Cormorant SC Medium track 25% sepia (120,95,60)
  alpha 185, 26 → 30, searah bentang. Label bukit/pegunungan
  wajib tampil jelas kedua panel searah bentang (21:53):
  ZAGROS MTS., TAURUS MTS., HAMRIN HILLS, SINJAR MTS.
- Event di kota besar: nama merah (168,52,38) + tahun kecil
  satu label, tidak dobel.
- Sungai: Italianno label sungai/laut palet v4 (92,96,82)
  alpha 245 format "Nama R." mengikuti alur, anchor busur
  (biru lama 70,110,140 SUPERSEDED §1L); tanpa garis sungai
  = tanpa label. Laut: Cormorant SC Medium track 35%
  (92,96,82) 32 → 36 + dua garis
  ombak alpha ≤150, footprint wajib di air (v1 terkunci).
- Label danau (Skipper 21:53 "Danau juga"): kelas label
  danau sekelas geografi/laut — Cormorant SC Medium
  letterspaced (92,96,82) palet v4, di dalam air danau, footprint wajib
  di air seperti laut. Jujur: label danau BELUM tampil di
  sheet terakhir (panel B hanya memuat CASPIAN SEA/PERSIAN
  GULF sebagai laut); contohnya belum dirender, jangan klaim
  sudah tampil.
- Pin kota tampil: aset city-pin bulat generatif
  besar/sedang/kecil terkunci sebelumnya (home city-pin);
  ukuran pin AKTIF satu-satunya hierarki model 30s `model_30s.SONNET_PIN_TINGGI` subjek 58 / penting 30 / lokal 28 / sekunder 22 (subjek_world 14); angka sheet 53/25/18 + 50/22/17 SUPERSEDED (P1/E1 review Sonnet raw1-5, vonis Skipper 2026-12-28 18:42 "Perbaiki"). Angka sheet lama semua -30% atas perintah
  Skipper 21:52 (pita zoom menengah 53/25/18, dekat
  50/22/17) tinggal sejarah sheet itu, bukan ukuran tampil
  aktif dan tidak dipakai renderer/gate.

## §1I Render dari sumber — canonical home

[Koreksi Skipper 2026-12-26 21:12-21:13 WIB] panel map
dirender dari sumber (DEM + vector) pada skala panel —
boleh zoom, tapi bukan crop-zoom PNG world map saja (crop
region native hanya ~260×138px, pecah). Berlaku untuk sheet
§1F-§1H dan panel §1E.

- Jujur: plain base tier resmi repo §1D tetap BELUM ADA;
  sumber render malam ini dari workspace produksi di luar
  repo (DEM Terrarium cache produksi-1258, Cliopatria
  produksi-1258, Natural Earth rivers produksi-1204).
  Script sheet masuk creator/scripts/ sebagai provenance;
  jalur tier resmi tidak diklaim ada.
- Terrain tetap base map saja (§1C): relief/kontur §1F
  adalah base map itu sendiri, tidak ada glyph
  pohon/gunung yang kembali.

## §1J Bukti ke Skipper: daftar asal aset — canonical home

[LOCKED Skipper 2026-12-27, preventif sesudah plain-tier] This
section is the one canonical home for the asset-provenance rule
for frames/proofs shown to Skipper; shot-plan and neighbouring
folders point here and do not restate it. Checker:
`../review-qc/scripts/cek_asal_aset.py`, fixtures
`../review-qc/tests/run_fixtures_asal_aset.py`; called by
08-qc preflight (`--asal-aset-manifest`, gate `asal_aset`)
so the checker is a gate, not an orphan (review Opus
2026-12-27 P1-4).

- Every frame/proof shown to Skipper carries a written asset
  provenance list (manifest JSON) naming: the base, the wash
  (or the explicit declaration `tidak-ada` for a non-wash
  frame), every asset in frame, and each one's status —
  exactly `terkunci` or `uji`, nothing else (`[TEST]`,
  `uji pending Skipper`, `[UNSELECTED]`, `superseded`,
  `candidate` all FAIL; allowlist, not denylist). Where the
  asset name matches a `result/MANIFEST.json` entry (declared
  via the entry's `manifest` field, or found in
  `03-raw-asset/*/result/MANIFEST.json`), the declared status
  must equal that entry's `classify_status` (locked=terkunci,
  test/unselected=uji, superseded/unclassified FAIL); a
  declared `manifest` also binds `sha256`. Every `terkunci`
  claim needs checkable proof (review Opus 2026-12-27 ulang
  P0-1), never the maker's word alone: either (a) a locked
  MANIFEST entry matching name AND declared `sha256`, or
  (b) `acuan_terkunci` {berkas, kutipan} — the file exists,
  the quote is verbatim in it, the quote carries a
  LOCKED/terkunci marker, and every meaningful word (>=4
  letters) of the asset name appears in the quote, so an
  alias name ("world map polos") cannot borrow an unrelated
  lock. A plain tier claimed terkunci without locked
  MANIFEST proof (a) FAILs even with an acuan (plain tier
  §1D BELUM ADA). A frame without that list is not
  shown; provenance is never reconstructed from the filename
  or from memory after the fact.
- An asset berstatus uji (plain tier included) may not
  enter a frame shown to Skipper unless both hold: a visible
  uji label on the frame itself, and Skipper's recorded
  permission for that asset itself (`izin_skipper` on the
  entry — a top-level permission does not cover uji assets —
  affirmative, containing `ya`/`tercatat` with date, never
  `belum`/`tidak`). Label without permission, or permission
  without label, fails. This applies to base and wash as
  well as to listed assets — a uji base under locked assets
  is still a uji frame.
- Before showing, the frame is checked against the locked
  reference (§4 acuan manifest): base colour, wash, and font.
  The check result per item is recorded in the manifest
  (`cek_acuan_terkunci{warna_base, wash, font}`) as an
  affirmative result (`cocok`/`sesuai`, wash may be
  `tidak-ada`); `tidak cocok`/unchecked is a failed check,
  not a silent pass. The frame file must exist, and
  `frame_sha256`, when declared, must match it.
- Every difference from the locked reference is written in
  the caption that accompanies the frame — including the
  explicit "tidak ada" when there is none. A difference known
  to the maker but absent from the caption fails review,
  however small.
- Api (fire) never appears in a frame: api dihapus semua
  termasuk Baghdad [LOCKED Skipper 2026-12-27; canonical home
  of that rule is `04-shot-plan/story-and-shots`
  creator/shot-rules.md, pointed to here]. The provenance
  checker therefore fails any manifest with `api_dipakai`
  other than `false` or a pin-api/api-berdenyut/
  kota-terbakar/flame/fire asset entry (negations like
  `tanpa api` pass),
  whatever its recorded status — the superseded pin-api lock
  (2026-12-26) is not evidence of permission.
- Manifest shape (one shape only; the checker fails empty
  fields, unlabelled/unpermitted uji assets, and api use):

```json
{
  "frame": "<file frame/bukti, wajib ada>",
  "frame_sha256": "<sha256 frame, opsional; wajib cocok bila ada>",
  "caption": "<caption yang menyertai frame, memuat perbedaan>",
  "base": {"aset": "<nama/rujukan base>", "status": "terkunci|uji"},
  "wash": {"aset": "<nama/rujukan wash>", "status": "terkunci|uji"},
  "aset": [{"aset": "<nama/rujukan>", "status": "terkunci|uji",
            "manifest": "<path result/MANIFEST.json; terkunci wajib bukti ini+sha256 atau acuan_terkunci>",
            "sha256": "<wajib bila manifest dinyatakan/terkunci>",
            "acuan_terkunci": {"berkas": "<path aturan/acuan>", "kutipan": "<kutipan persis berpenanda LOCKED/terkunci>"},
            "label_uji_terlihat": true,
            "izin_skipper": "ya, tercatat Skipper <tanggal>, wajib per aset uji"}],
  "cek_acuan_terkunci": {"warna_base": "<hasil cek>",
                         "wash": "<hasil cek>",
                         "font": "<hasil cek>"},
  "perbedaan_dari_acuan": "<perbedaan, atau 'tidak ada'>",
  "api_dipakai": false
}
```

  `wash` may be the string `"tidak-ada"` for a non-wash frame;
  that is an explicit declaration, not an empty field.
  `label_uji_terlihat` may sit on the entry or once at
  manifest top level (the label is on the frame);
  `izin_skipper` is per uji asset only. A multi-frame sheet
  uses one manifest with `frames`: a list of per-frame
  {caption, base, wash, aset, cek_acuan_terkunci,
  perbedaan_dari_acuan} objects, each validated exactly as
  above, with frame/frame_sha256/api_dipakai at top level.
  "Izin tampil sebagai uji" (Skipper's recorded order to make
  and show the test frame for a verdict) is the per-asset
  `izin_skipper` above; it is not a final verdict/lock.

## §2 Bases and data (E1–E5, E9, E11)

- [LOCKED Skipper 2026-12-27 15:03 WIB] World base episode 2+ =
  resep palet v4 §1L (satu resep world + semua zoom kontinu);
  frame world v4 + sheet terkunci di result/base-map/, sole
  locked world entry in the acuan manifest (§4). Kunci world
  2026-12-25 22:41 (regional A 3840 framed/dasar) SUPERSEDED
  dan kedua PNG-nya dihapus dari repo 2026-12-27 atas perintah
  Skipper. **Regional view uses the same world map, different
  zoom only** — no separate regional base. Frame v4 reference
  look, not the §1D plain base; plain tiers BELUM ADA. Motion
  feel stays [TEST pending Skipper]; furniture §1A, numeric
  bands [TEST] (§1).
- [TEST pending Skipper] (Vox zoom decision: home `04-shot-plan`
  shot-rules [LOCKED 2026-12-25], pointed to here.) Zoom motion
  feel; relief fade-in on deep zoom is [TEST pending Skipper] and
  production relief must be a clean DEM hillshade layer aligned
  to the base, never extracted tactical frames (ghost labels).
- [LOCKED Skipper 2026-12-08] Episode-1 world base v4 (E1):
  3840×2160 Robinson, watercolour wash, paper sea, baked ocean
  labels, one compass; "do not change" for ep1.
- [LOCKED Skipper, date unknown] World render scripts (E2): v4 is
  reference implementation; v1–v3 history, do not overwrite.
- [LOCKED Skipper 2026-12-15] Terrarium DEM only (E3) for terrain
  bases: hillshade + hypsometric tint, label-free, tiles fetched per
  project, no stored cache assumed. Copernicus GLO-30 not used;
  FABDEM excluded (CC BY-NC-SA). Exact attribution text mandatory in
  credits: "Mapzen; Europe terrain data produced using Copernicus
  data and information funded by the European Union — EU-DEM
  layers; United States 3DEP and global GMTED2010 and SRTM terrain
  data courtesy of the U.S. Geological Survey; Global ETOPO1
  terrain data U.S. National Oceanic and Atmospheric
  Administration." (SRTM/GMTED2010/3DEP/ETOPO1 public domain;
  EU-DEM Copernicus free-and-open policy.) Per-level tile-zoom organisation
  re-derived by zoom band [TEST pending Skipper].
- [LOCKED Skipper, date unknown] Cliopatria (E4, CC BY 4.0 Seshat)
  is the main border source; snapshot filtered per episode year,
  rebuilt per year range, never inherited between episodes
  (2026-12-21); on-screen/description attribution required; modern
  coastline caveat mitigated by wash-edge borders.
- [LOCKED Skipper, date unknown] Natural Earth coastline/rivers
  (E5, public domain); rivers Chaikin-smoothed, path not moved;
  river/sea-label precision rules locked (type home for labels).
  SR_50M relief raster is absent from v1 tree: gap, not assumed.
- Regional builders/experiments (E9): test/history material; the
  locked look is defined by reference frames (E12), not experiment
  files. Not carried as rules; kept as provenance.
- [LOCKED Skipper, date unknown] War/micro terrain (E11):
  generative-representative Cannae-sepia landscape anchored to real
  place/moment, event-deciding terrain kept true, moving objects
  code-drawn (icons home), landscape always present on war map.
  Generated per shot; per-shot provenance/ledger applies.

## §3 Masks, patches, palette (E6–E8, E13–E14)

- [LOCKED Skipper, date unknown] Polity wash masks (E6/E7) are
  factual claims (direct rule/vassal/disputed): source + status
  before render; subject polity must have mask + colour + label.
  [LOCKED Skipper 2026-12-26 17:59 WIB] Mask/wash only for
  polities named in the VO of that beat (§1D mask gate); unnamed
  polities get no mask or wash, however factual. Label
  power/city/river boleh tampil saat zoom (§1M [LOCKED Skipper
  2026-12-27 15:55 WIB]: highlight di wash, label bukan
  highlight), pigmen wash jangan mendekati land/sea v4 (§1M).
  Successor masks dated after the beat year are not exact-year
  borders and must be declared as such. Prolog opening stays plain
  (no wash); prolog masks serve event beats.
- [Status TEST — keputusan terkunci LOCKED Skipper
  2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu"
  vonis 5, aset belum dikunci; entered on his order
  2026-12-26 22:04 WIB]
  Baghdad polity masks are now in the repo: `result/mask/` soft-alpha
  PNGs 3840×2160 mode L Robinson (14 for the 1258 slice, 10 for
  1264) for the 18 `tier_render.NEGARA_ALIAS` parties that have a
  Cliopatria polygon, plus source-polygon GeoJSON and metadata with
  the BELUM ADA list (byzantium/georgia/nizari/novgorod both slices;
  abbasid/dali/goryeo/rum in 1264 — no polygon, none invented).
  Builder `scripts/buat_mask_wilayah.py` (Cliopatria CC BY 4.0,
  nominal "(...)" entries dropped, mamluk 1258 Syria cut lat>31,6 &
  lon>33,5, delhi = "Mamluk Dynasty"). Entered is not locked:
  `status_kunci:"TEST"`, not locked as assets until
  Skipper's eye verdicts them (klaim terkunci FAIL,
  vonis 5); snapshot polygons
  are not exact-year borders. Attribution required wherever the
  masks are used: "Map data: Cliopatria (Seshat Global History
  Databank), CC BY 4.0 — borders approximate". A BELUM ADA polity
  gets no invented mask or wash (label power tidak mengarang
  batas, §1M); the gap is declared, not
  papered over. Contoh hasil (sheet bukti builder, grid mask
  irisan 1258) dilampirkan atas perintah Skipper 2026-12-26
  22:16–22:17 WIB ("Ini lampirkan juga" / "Iya push"):

![Mask wilayah — sheet bukti mask 1258 [TEST]](../result/contact-sheet/20261226-baghdad-environment-contact-sheet-mask-wilayah.png)

  Caption: sheet contoh mask wilayah di atas berstatus
  TEST (keputusan terkunci 2026-12-28 vonis 5, aset belum
  dikunci), sama dengan mask-nya —
  contoh hasil, bukan kunci dan bukan klaim batas tahun persis.
- [LOCKED Skipper, date unknown] Borders drawn only via border-line
  masks + formula, never baked into base (E8) — but only the index
  is present in v1; 134 mask rasters are missing and must be
  regenerated/located before use. Gap recorded, not papered over.
- [SUPERSEDED 2026-12-27 19:43 WIB oleh §1M] Event colours
  (E13) locked per polity palette: warna wash per pihak bebas,
  tidak ada daftar pigmen wajib per pihak; syaratnya hanya jauh
  land/sea + bukan biru laut + pihak bersebelahan tidak boleh
  warna sama/mirip (§1M, gate wash_warna.py). Palet per pihak
  lama hanya contoh/riwayat, bukan kunci. Geometry
  overrides/straits data are episode data, rebuilt per episode. Small-city list +
  coordinates (region/tactical, 87 entries, locked Skipper
  2026-12-21) live in result/kota/20261226-umum-environment-
  kota-koordinat-zoom-kontinu.json (entered 2026-12-26; nama diganti 2026-12-28 18:17, kunci data internal tidak diubah;
  coordinate source not recorded in v1, spot-checked). Readable faction colour rule
  (no near-black wash/dots) is icons/textures-adjacent; palette
  values live here.
- [LOCKED Skipper, date unknown] Manual border patches only for
  named cases (E14): M1 Byzantine partition [licence route pending Skipper: GFDL/CC
  BY-SA fails the footage-finder ledger gate, so M1 use needs his
  decision] (Wikimedia
  Byzantium1204-en.svg by Odejea/Akeosnhaoe, GFDL + CC BY-SA
  3.0/2.5/2.0/1.0, attribution on screen +
  footer, dashed = approximate, hidden by default), M2 Kerait+
  Naiman estimate (umber hatch, labelled approximate). Overlay
  rasters absent in v1: gap. Estimates always dashed/hatched +
  labelled; schematic never claimed exact.

## §4 References and proof (E12)

- [LOCKED Skipper 2026-12-23] One locked manifest (file + sha256 +
  traits) is the sole locked reference; every new map set is diffed
  against it, colour included. Region/tactical reference frames are superseded as categories by
  continuous zoom; war/micro references stay locked; other frames
  remain evidence until re-verdicted [TEST pending Skipper]. Episode-2 reference PNGs
  pointing outside the v1 tree must be secured before selection is
  treated as complete — recorded gap.
- Licence summary carried with every base: Cliopatria CC BY 4.0,
  Natural Earth public domain, Terrarium constituent attributions,
  M1 GFDL/CC BY-SA. Unclear licence blocks use (footage-finder
  manifest shape).

## §Surfaces moved from textures-frames (deleted Skipper 2026-12-26)

Canonical home for map surfaces since textures-frames was deleted
on Skipper's order 2026-12-26 13:51 WIB ("Hapus aja deh ini
texture frames"); locked rules below moved unchanged, IDs kept.

- [LOCKED Skipper 2026-12-23] Parchment surface (T1) for the
  pre-Vox world/region bases: cream paper sea (238,229,208),
  foxing, 8% sepia, burnt edge, antique graticule/water-lining
  in v4 world style. Episode-1 world v4 lock stands for ep1.
  Grading once on base layer, never patched on top. Ep2+ world
  surface is §2 (newer wins).
- [LOCKED Skipper, date unknown] Torn book-plate frame border
  (T3): border itself torn, outside pure white, soft gradient
  outline (8 px in + 5 px out, peak alpha 0.52, ink 116,84,50),
  no separate line/wash edge; one furniture language at all
  zooms; no timeline bar ep2+.
- [SUPERSEDED oleh §1M opsi C 2026-12-27 18:24; dulu LOCKED 2026-12-23] Watercolour wash dose +1, strong
  gradient, explicitly not HARD H3 (T5): pigment pooling at wash
  edge (border was wash edge, not solid line) — model lama,
  jangan render; model aktif §1M opsi C. Peak active
  0.80/background 0.55/vassal 0.65/grey 0.44, centre 0.24, 16 px
  gradient are the region/tactical-era locked numbers; under
  continuous zoom their zoom-band application is [TEST pending
  Skipper]. Since §1D (2026-12-26) the dose applies only to
  VO-named polities on the wash layer; there is no background
  wash for unnamed polities. Wash must not resemble/merge into parchment.
  Disputed = diagonal hatching only; vassals overlord colour
  lower opacity. Change by re-rendering base, never patch.
  Reference wash kuat era region/tactical DIHAPUS
  2026-12-28 18:17 vonis Skipper "Oke hapus yang basi"
  (bertentangan wash opsi C §1M tint 0,20); jangan
  dihidupkan, gate environment_check FAIL wash-kuat.
- [SUPERSEDED oleh §1L 2026-12-27] Sea wash (T6) lama: sea D
  cream world + sea biru region/tactical (172,199,217) + sea
  opsi B §1E semuanya digantikan sea hangat palet v4
  (204,195,169) satu resep semua zoom (§1L, canonical home);
  sea biru ditolak. One tone to frame edge, no Robinson oval
  border tetap. Flood wash irregular bluish
  following terrain/canals, gradient edge — geometric
  circle/oval flood prohibited.
- [LOCKED Skipper, date unknown] War/tactical card +
  banner-ribbon furniture (T10): date card top-right, parchment
  ribbons, double thin sepia frame at close zoom. When each
  surface appears per zoom: §1A. Compass form locked
  2026-12-26 (§1A); scale bar not used (Skipper 2026-12-26).

- Furniture alpha set in `result/furniture/`: kompas
  [LOCKED Skipper 2026-12-26] sketch compass rose generative
  alpha (§1A) saja. Border sobekan furniture [TEST] +
  generator `creator/scripts/furniture.py` DIHAPUS
  2026-12-28 18:17 vonis Skipper "Oke hapus yang basi"
  (bukan border sobekan plat buku A scene yang terkunci);
  gate environment_check FAIL border-sobekan. Scale bar
  deleted, not used. Locked bases untouched, no patching.

## Kapan dipakai (lane A + Opus review 2026-12-26)

- Peta dipakai bila kalimat VO menjawab "di mana/ke mana";
  pilihan peta/still/data-sheet mengikuti 04-shot-plan.
- Istilah region/tactical di §1E–§1H (riwayat) hanya menunjuk pita
  zoom panel (setara region/tactical), bukan kategori frame
  yang dihapus 2026-12-25 (§1). Angka batas pita zoom
  [TEST pending Skipper].
- Road: hanya pita zoom kontinu menengah/dekat, jaringan
  jalan/rute antar kota yang terbaca; bukan world/war/micro,
  tidak diklaim jalur historis persis. Rentang frame_km
  zoom kontinu [TEST pending Skipper].
- Kompas: world zoom saja, fade saat zoom mendekat;
  referensi Pinterest, lisensi NOT verified, jangan diklaim
  bebas lisensi. Border sobekan furniture dihapus 2026-12-28.
  Scale bar tidak dipakai.
- Inset/legend: kondisional sesudah cut war/micro lalu
  fade, atau inset sebagai jangkar lokasi §1B; tidak
  permanen. Durasi tampil [TEST pending Skipper].
- Mask/wash hanya negara disebut VO beat itu [mask status
  TEST, vonis 5 2026-12-28]; label power/city/river boleh tampil saat zoom,
  pigmen wash ΔE >= 35 dari land/sea v4 + deklarasi
  deklarasi_warna.wash wajib (§1M [LOCKED 2026-12-27 15:55]); 12 id/tahun tanpa poligon BELUM ADA, jangan
  karang mask. Plain tier BELUM ADA: frame world palet v4 §1L
  acuan tampilan, bukan base render zoom. Resep base resmi
  hanya palet-v4 (§1L); opsi-b/plain-tier/sea biru ditolak gate.
- Celah aset tercatat, belum ada: penanda ford, genangan
  banjir, panah/garis mars netral, raster border-line,
  overlay M1/M2. Jangan generate kecuali beat produksi
  membutuhkannya; bentuk final vonis mata Skipper.
- Sumber relief world map belum konsisten antara rules
  (DEM) dan MANIFEST (Natural Earth SR_50M): cocokkan
  dengan script render sebelum teks kredit final; gambar
  terkunci tidak diubah [TEST pending Skipper].

## Panel perantara tangga zoom (Skipper 2026-12-28 08:36)

Panel DEM perantara span antara world dan region (contoh Baghdad
span120/64/40, status UJI sampai vonis mata) dirender dari sumber DEM
tile cache palet v4, terdaftar MANIFEST + meta panel-dem/1; pusat panel
boleh digeser dari anchor asal bbox/anchor terdeklarasi dan catatan
cache jujur di meta (tile kurang = BELUM ADA, unduh hanya izin eksplisit).
Tangga panel zoom wajib lulus cek_rasio_upscale_zoom model_30s.

- [QC 2026-12-28] model_30s satu rumah pemetaan span
  log-utuh + ramp furniture 30s (RAMP_FURNITURE_30S) +
  cek_kontinuitas_zoom/cek_timing_furniture; grammar
  mengimpor, tidak menyalin angka ramp.


## Sonnet 1-9 (2026-12-28)

model_30s cek_sonnet_1_9 satu rumah: pasangan label-pin, sungai_ref panel, gelombang regional/lokal, label wilayah, wash opsi C border r6, pin hierarki, subtitle/chip, world furniture/atribusi; renderer sungai_rgba + label sekunder pudar. Konflik wash bertahan 30s vs vonis 4 dan tekstur Robinson vs DEM Mercator dicatat, kunci lama tidak dilanggar diam.

## Cacat visual prolog 2026-12-28 (review ulang bukti 3a49451c) — canonical home

Angka di `model_30s.py` (angka pemeriksa, bukan angka Skipper);
ditegakkan per frame oleh grammar renderer 05.

- Crop/warp lapisan ber-alpha (sungai) mempertahankan alpha
  sumber. Menimpanya dengan cakupan = layer penuh, frame
  abu-biru. Gate `cek_lapisan_sungai`.
- Panel dikomposit kasar->halus dengan taper hanya ke dalam
  rect (`coverage_taper_dalam`); panel world diulang horizontal.
  Tanpa pengisi buram dan tanpa feather yang meluber keluar.
- Jalan, graticule, pin, dan nama memakai kamera yang sama
  (`bbox_kamera`, span log). Gate `cek_jalan_sejajar`.
- Jalan region padam bersamaan jalan tactical + nama lokal
  masuk (`jalan.sebelumnya`): tidak ada simpul tanpa nama.
- Nama+pin satu keputusan tata (`tata_furniture`): jarak dari
  radius pin, sisi shot-plan lalu alternatif, tanpa menimpa pin/
  nama/chip/kartu; tanpa tempat = keduanya disembunyikan, FAIL
  di frame settle. Label wilayah/sungai digeser, bukan ditumpuk.
  Kota regional simpul jalan tactical ditandai `bertahan`.
- Hierarki pin 30s: Baghdad medali 58; regional penting merah
  30 nama gelap; lokal merah 28 nama gelap; regional sekunder
  (kota-tambahan) cokelat 22 nama pudar. Menggantikan "lokal
  cokelat 22" daftar Sonnet 7. Ini satu-satunya ukuran pin
  aktif; angka sheet 53/25/18 + 50/22/17 superseded (P1/E1).
- Mask wash dihaluskan sigma 3 px + anti-gerigi border 1 px.
  Tint 0,20, warna tinta border, dan vonis 4 TIDAK diubah.
- Konflik terbuka (vonis Skipper): wash 30s = motif D cat air
  (superseded opsi C) bertahan sampai zoom kedua; bukti tetap
  opsi C, hilang 5 dtk sejak penuh.

## Sisi frame tajam dan label wilayah tergambar (2026-12-28) — canonical home

Perintah Skipper 2026-12-28 13:26 "Minta sonnet perbaiki sekalian".
Angka = angka pemeriksa di `model_30s.py`, ditegakkan renderer 05.

- Tidak ada wilayah frame ter-upscale di atas
  `RASIO_UPSCALE_EFEKTIF_MAKS` (3,0) sepanjang zoom
  (`upscale_wilayah_maks`/`cek_upscale_wilayah`). Gate tangga panel
  saja tidak cukup: ia menganggap panel berikut menutup frame.
  Panel perantara dipusatkan pada frame kamera saat span panel itu
  (span120: 18, 30,45), dirender ulang dari sumber, bukan sambungan
  dilunakkan.
- Label `SONNET_LABEL_WILAYAH_WAJIB` wajib TERGAMBAR utuh di frame
  settle regional (span >= `SONNET_WILAYAH_SPAN_MIN`), bukan hanya
  dideklarasikan. Koordinatnya harus di dalam frame settle. Di dalam
  cap kepadatan 24 (tidak dinaikkan) label wajib mendahului label
  tambahan.

## Highlighter kota besar dan ukuran subtitle (2026-12-28) — canonical home

[Vonis Skipper 2026-12-28 13:27 WIB, persis: "Lalu aku merasa border kota besar lebih baik diberi highlighter seperti tahun itu. Lalu subtitle bagian bawah lebih besar sedikit"]

- Highlighter di belakang NAMA kota besar: `kota-penting` Baghdad +
  kota regional gelombang pertama berperan `penting`
  (`model_30s.kota_disorot`). Sekunder (`kota-tambahan`) dan kota
  lokal TIDAK.
- Bahasa visual chip tahun keadaan diam (tafsir "seperti tahun itu";
  blip merah 0,6 dtk tidak ditiru): `model_30s.SOROT_KOTA` = isi
  (248,235,203) alpha 242, garis (138,106,59) 2 px, radius 6,
  bayangan (62,44,28) alpha 80 geser 4/5, padding 8 px kiri-kanan
  dan 3 px atas-bawah. Ukuran huruf label tidak berubah.
- Kotak satu sprite dengan namanya: ikut tata tabrakan dan alpha.
  `cek_sorot_kota` diperiksa renderer per frame dan
  `gate_beat_gabungan.py` dari deklarasi render.
- Subtitle burn-in: Alegreya 28 px (ASS Fontsize 41), tinggi 56,
  radius 12, lebar teks+60, dua baris jarak 6, dasar y1029
  (`SONNET_SUBTITLE_KARTU`). Menggantikan 24 px / 35 / h48.

## Model prolog terkunci (2026-12-28 15:13 WIB) — canonical home

[Vonis Skipper persis: "Kunci ini. Perbaiki reponya juga jika ada"]
atas bukti prolog highlighter kota besar sha256 `18b48f32e45ddee4610bf5346fe9c1a34693f4cec610da8933f7f617c89ae7cd`
(checklist pra-tampil 28/28 PASS, gate 08 nol temuan).
Konstanta satu rumah: `model_30s.MODEL_PROLOG_TERKUNCI`.

- Terkunci: grammar/model prolog bukti itu — urutan Rel
  Thumbnail -> Rel Timeline -> match-zoom -> world non-wash ->
  zoom kontinu satu sumber DEM Mercator palet v4, dua gelombang
  kota, nama-pin satu kesatuan, sungai tergambar, label wilayah
  wajib tergambar, wash opsi C, highlighter Baghdad/Damascus/
  Basra/Isfahan/Angora/Iconium/Antioch/Mosul, subtitle 28 px
  satu kartu, chip 10 Feb 1258.
- Koordinat label wilayah bukti kini data produksi (sebelumnya
  hanya input bukti di luar repo): Anatolia (42.0, 37.8),
  Caspian Sea (51.2, 37.9), MONGOL EMPIRE (53.0, 34.6);
  sisi label Antioch/Kermanshah kiri. Gate:
  `cek_label_wilayah_koordinat` lewat `cek_sonnet_1_9`
  (gate 04, adapter/renderer 05, gate 08).
- Aleppo dan Jerusalem sekunder tanpa highlighter apa adanya,
  menunggu vonis terpisah — kunci ini tidak mengubahnya.
- Sisa tercatat: tepi lunak 8,83-8,96 dtk; unduh 608 tile z5
  TIDAK dilakukan tanpa vonis.
- Aset UJI/TEST di dalam bukti (panel DEM, mask, road,
  collage) TIDAK ikut terkunci; statusnya apa adanya.

### Prolog versi 2 (2026-12-29, UJI menunggu vonis)

[Izin Skipper 12:29 WIB "boleh betulkan, kamu review juga kalau ada
yang lain perlu dan bisa ditambahkan" dan 12:31 WIB "Tambahkan
ketiganya"] Konstanta: `model_30s.MODEL_PROLOG_VERSI_2`. Versi 1 di
atas tidak dihapus dan tetap acuan gaya.

- Tidak berubah: gaya, warna, huruf, transisi, match zoom 3,2 detik.
- Data peta: beat prolog memakai `data_blok.label_alam: true`, jadi
  tunduk penuh pada "Cek fakta peta dan label alam". Prolog tanpa
  tanda itu (versi 1) HELD di gate render.
- Suriah 1258 = AYYUBID SYRIA (an-Nasir Yusuf menguasai Aleppo sejak
  1236 dan Damascus 1250-1260), bukan Mamluk.
- Zoom menengah "the Islamic world": panel span 72 supaya Kairo,
  Damascus, Baghdad, dan Mekkah satu layar dan tidak tertutup
  subtitle. Kota yang harus terlihat sejak zoom itu ditandai
  `tampil_sejak_span` pada label dan pin.
- P04: denah kota dengan blok Mongol mengepung dulu (troop-rules
  "Blok mengepung"), hard cut ke peta wilayah yang diam, wash Abbasid
  menyala sebagai area event (`event_negara`), lalu memudar tepat di
  kata "surrendered" (`deklarasi_warna.wash[].kata_pemicu_hilang`).
  Batas tampil 2-5 detik tidak dilonggarkan.
- P03 tanpa wash: VO v2.10 tidak menyebut Abbasid, dan mewarnai Irak
  saja untuk "the Islamic world" salah arti.

## Preventif U/P/L — tidak terlalu spesifik (2026-12-28 15:17 WIB)

Vonis Skipper persis: "Oke terapkan", sesudah pendapat Sonnet
preventif + pendapat Kowalski. Yang dibawa ke blok berikutnya
adalah yang harus benar di layar, bukan angka/nama prolog:
**U** universal, **P** profil seri, **L** lokal blok
(registri cacat kolom Lingkup; kartu per blok
`08-qc/video-qa/creator/support/catatan-per-blok.md`,
default L; keterbacaan naik U sesudah 2 blok beda isi).
Nama/daftar/koordinat/chip/prioritas label tinggal di
`data_blok` beat (lingkup L), bukan engine/gate; tanpa
data_blok gate Sonnet 1-9 FAIL tertutup. Uji blok asing:
sebelum perbaikan 13 FAIL "gate meminta Baghdad", nol cacat
sungguhan; sesudahnya blok asing lulus datanya sendiri
(`test_blok_asing_overfit.py`). `profil/` belum dibangun.
Konflik wash/tekstur/bingkai subtitle tidak diputuskan
diam-diam oleh label U/P/L.

## Jalan + daftar kota per wilayah (2026-12-28 18:21 WIB)

Skipper bertanya persis: "Aturan jalan dan faftat kota ketika
area lain juga akan berubah juga kan?" lalu "Apakah aturan udah
tercatat". Ya: jalan dan daftar kota data per wilayah;
Baghdad punya datanya sendiri, wilayah lain (mis.
Konstantinopel) wajib data jalan + daftar kotanya sendiri,
tidak memakai data Baghdad. Aturan tampil tetap sama: jalan
tampil mengikuti zoom kontinu, hierarki kota
penting/cerita/tambahan sama. `data_blok` beat wajib
`wilayah` + `sumber_jalan` + `sumber_daftar_kota` (lingkup
L); gate `cek_data_wilayah` di `model_30s.cek_sonnet_1_9`
(gate 04, adapter/renderer 05, gate 08) FAIL field hilang
dan FAIL sumber jalan bukan slug wilayah beat / daftar kota
khas wilayah lain. Dataset kota umum semua wilayah
(`kota-koordinat-zoom-kontinu`) sah sebagai sumber daftar;
daftar kota regional/lokal beat tetap milik blok itu.

Wilayah yang belum punya data jalan sama sekali boleh dirender
tanpa jalan (Skipper 2026-12-29 10:51 WIB, "Setuju semua"): beat
menulis alasannya di `data_blok.jalan_tidak_ada` dan
`sumber_jalan` dikosongkan. Alasan tertulis tidak menggantikan
data yang ada: wilayah yang jalannya tersedia di road/result
tetap wajib memakainya, dan jalan wilayah lain tetap FAIL.

## Cek fakta peta dan label alam (Skipper 2026-12-29 12:04–12:10 WIB) — canonical home

Skipper, persis: "aku merasa petanya kurang lengkap, cities list
yang masuk frame? menuirutmu gimana? labelling juga. atau jalannya
kurang menyambung? sehingga map terasa kosong"; "labelling laut,
arabia, gurun, pengungunan ini ada catcat entah kurang jelas atau
tidak muncul pada level level zoom"; "buat aturan agar tidak diulangi
yang fatal contoh tidak crosscek fakta kota"; "catat di repo juga".
Berlaku untuk semua wilayah dan semua blok. Model prolog terkunci
tidak diubah.

1. **Fakta kota.** Tiap kota punya nama pada zamannya, rentang tahun
   ada sebagai kota, status (hidup / menurun / reruntuhan), dan
   sumber. Kota di luar rentang tahun beat atau berstatus reruntuhan
   ditolak. Kota tanpa sumber = belum-dicek: peringatan di uji, ditolak
   di final. Satu sumber per kota, dua bila meragukan; ingatan bukan
   sumber; yang tidak ketemu sumbernya tidak ditampilkan.
2. **Kota yang disebut narasi** wajib ada di peta, disorot, dan paling
   terbaca. Kota yang tidak disebut tidak boleh lebih mencolok darinya.
   Area yang benar-benar kosong diisi kota yang sudah dicek; jangan
   menambah kota hanya supaya ramai.
3. **Label sungai** berada di dekat garis sungai yang bernama sama.
   Sungai yang garisnya tidak ada di panel tidak diberi label.
4. **Jalan** tidak melintasi laut, dan tiap ruas berujung di kota yang
   tampil. Kota besar yang tampil tersambung ke tetangganya.
5. **Label alam.** Laut, gurun, pegunungan, dan wilayah yang luasnya
   cukup di frame selalu berlabel di setiap level zoom, dengan kontras
   yang diukur, digeser ke bagian yang terlihat, tanpa menabrak kota,
   jalan, atau subtitle.

6. **Yang disebut disorot.** Hanya kota subjek dan kota yang disebut
   narasi yang berplakat (di luar prolog terkunci). Jalur ke kota itu
   dan sungai yang disebut menyala sejak namanya diucapkan, tumbuh
   1,5 detik, lalu tetap; nama sungainya 1,2 kali lebih besar.
7. **Garis di belakang tulisan disibak.** Jalan dan sungai memudar di
   bawah nama apa pun, jadi tidak ada label yang ditembus garis. Nama
   alam memilih tempat dengan garis paling sedikit.
8. **Ambang luas.** Nama alam wajib bila bagiannya yang terlihat
   minimal 2% frame [TEST]; yang di bawahnya tercatat di
   `rencana_alam.di_bawah_ambang_luas` (contoh: Laut Merah 0,44% di
   peta luas Baghdad).
9. **Kotak tahun dan subtitle** boleh menutup jalan atau sungai, tidak
   boleh menutup kota, pin, atau nama.
10. **Penguasa kota menurut tanggal, bukan tahun.** Bila sebuah kota
    berganti penguasa di tahun beat itu, beat wajib menulis
    `tanggal_cerita`, dan wash mengikuti penguasa pada tanggal itu.
    Data: `kekuasaan` di berkas fakta peta, dengan sumber. Contoh:
    Baghdad Abbasid sampai 10 Februari 1258, sesudahnya Mongol, jadi
    wash Mongol bulan Maret memuat Irak (`mask_ref[].gabung`).
11. **Pihak yang jatuh di tengah kalimat** padam seluruhnya di kata itu:
    wash dan banner namanya (`kata_pemicu_hilang`).

Cara pakai: `data_blok.label_alam: true` di beat peta zoom kontinu;
`jalan.sorot: [{"dari": "<kota>", "ke": "<kota>"}]` bila jalurnya mau dinyalakan. Data:
`result/kota/20261229-umum-environment-fakta-peta.json` (89 kota,
sungai, bentuk alam, ruas jalan). Wilayah baru: tambah kotanya di data
itu dengan sumber, tambah ruas di `jalan.<wilayah>`, lalu gambar ulang
dengan `creator/scripts/fakta_peta.py jalan --wilayah … --pita luas
--bbox … --panel … --out …`. Penolak:
`shotplan_check.py` di 04 (salah fakta = FAIL, belum dicek = HELD di
render final). Baris 13:27 WIB tentang plakat semua kota besar tetap
berlaku untuk prolog saja.

Kesalahan yang melahirkan aturan ini ada di
`review-qc/support/recurring-defects.md`.
