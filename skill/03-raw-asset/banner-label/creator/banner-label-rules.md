# banner-label rules

One rule, one home: neighbouring asset folders are pointed
at, not copied. This folder owns banner-label only; flag/coa assets
live in `../flag/` and `../coa/`, shield tokens in
`../shield/`, bases in `../environment/`, labels in
`../typography/`.

- Banner scope [LOCKED Skipper 2026-12-26 11:06 WIB]:
  "banner ini hanya menunjukan unit pasukan di peta world
  map, regional dan tactical, kalau di micro dan war udah
  ada unit troop dengan leader bershield COA itu". Banner
  only marks a troop unit on the world map, regional and
  tactical; micro and war use the troop unit whose leader
  carries the CoA shield, with no banner. Continuous-zoom
  equivalent (region/tactical stopped being frame
  categories 2026-12-25): banner at far/mid zoom of the
  world map, troop + leader CoA shield at close war/micro
  zoom. This replaces the banner-by-zoom-band [TEST].
  Furniture-per-zoom behaviour incl. dynamic damped banner
  scale: environment §1A [LOCKED Skipper 2026-12-26],
  pointed to here, not restated.
- Banner form [SUPERSEDED 2026-12-26 by gonfalon below]:
  variant 3 — upright pole, top crossbar, gold finial,
  swallowtail cloth (`banner_troop.draw_banner`). Assets
  kept, not deleted; new banners use the gonfalon form.
- Gonfalon form, first pin [SUPERSEDED 2026-12-26 by vintage
  heraldic gonfalon below; LOCKED Skipper 2026-12-26 11:21 WIB]:
  pin https://id.pinterest.com/pin/1147925392571646656/
  "buat seperti itu aja". Tall narrow vertical hanging
  banner: straight square top, straight sides, bottom
  tapering to a sharp pointed V tip, hanging from a short
  horizontal brass/gold bar with diamond finials at both
  ends, cloth looped through three wide sleeve tabs in
  the cloth colour with gold trim, painted satin cloth
  with soft vertical folds, small gold bead + cloth-colour
  tassel at the pointed tip, thin gold line border, small
  gold diamond accents, emblem symmetrical in the centre.
  Only the base is generative (plain one-colour cloth, no
  emblem/text; base in `result/20261226-umum-banner-label-
  banner-base-pinterest-generatif.webp`, media.image_gen,
  prompt/model/log-usage in MANIFEST); the real CoA from
  the locked `../coa/` set (shield token, Mamluk/Teutonic
  EU4 flag) is stacked in the centre of the cloth, never
  drawn by the generator. A set of 10 cloth-colour bases
  (merah, biru, hijau, hitam, krem, emas, ungu, cokelat,
  abu, turkuois) lives in `result/` as alpha PNGs, cloth
  recoloured by code keeping the satin shading: pick the
  base whose cloth does not collide with the CoA under
  the anti-collision rule below, then stack the CoA.
  White background lifted by flood-fill from the edge,
  banner not patched. Render script lama
  `banner_pinterest.py` sudah dihapus (superseded,
  riwayat git saja; review Sonnet 2026-12-28 B6) —
  bentuk ini bukan model aktif, jangan render ulang
  dari rujukan ini.
- Vintage heraldic gonfalon form [SUPERSEDED 2026-12-26 by
  Gemini shape set below; LOCKED Skipper 2026-12-26
  11:29 WIB]: pin
  https://id.pinterest.com/pin/610519293262255902/
  "pakai ini aja" (pin 614319205478651557 before it was
  cancelled with "stop"). Vintage hand-drawn heraldic
  illustration style, like an old manuscript plate /
  antique heraldry catalogue: tall narrow vertical hanging
  fantasy-medieval gonfalon banner, rounded top, straight
  sides tapering to a long sharp pointed bottom tip,
  hanging from a horizontal crossbar with ornate finials
  at both ends, a thin vertical pole continuing from the
  pointed tip straight down below the banner, narrow gold
  trim along the cloth edges, small side ribbons and
  tassels, muted aged colours, thin ink outlines, lightly
  textured flat colouring. Only the base is generative
  (plain one-colour muted cloth, no emblem/text/figure;
  base in `result/20261226-umum-banner-label-banner-base-
  pinterest2-generatif.webp`, media.image_gen,
  prompt/model/log-usage in MANIFEST); the real CoA from
  the locked `../coa/` set (shield token, Mamluk/Teutonic
  EU4 flag) is stacked in the centre of the cloth, never
  drawn by the generator. A set of 10 cloth-colour bases
  (merah, biru, hijau, hitam, krem, emas, ungu, cokelat,
  abu, turkuois) lives in `result/` as alpha PNGs, cloth
  and side ribbons recoloured by code keeping the light
  texture: pick the base whose cloth does not collide
  with the CoA under the anti-collision rule below, then
  stack the CoA. White background lifted by flood-fill
  from the edge, banner not patched. This replaces the
  first-pin gonfalon form above as the banner model;
  older assets are kept, not deleted. Render script lama
  `banner_pinterest2.py` sudah dihapus (superseded,
  riwayat git saja; B6) — bukan model aktif.
- Gemini banner shape set [SUPERSEDED 2026-12-26 by detailed
  Gemini set with bearer below; LOCKED Skipper 2026-12-26
  11:33 WIB]: "lah? minta gemini aja yang generate via
  antigravity", "buat berapa variasi bentuk dan bendera",
  "sesuai dengan referensi, nanti tiap bentuk tambahkan
  variasi warna dan texture benderanya". Bases are
  generated by Gemini via the Antigravity CLI (agy,
  gemini-helium-high, its image-generator subagent), NOT
  media.image_gen; the media.image_gen bases above are
  replaced as the model, older assets kept, not deleted.
  Four shape variations after the reference pin
  610519293262255902 (vintage hand-drawn heraldic style,
  muted aged colours, thin ink outlines, gold trim, side
  ribbons/tassels, plain one-colour cloth, no
  emblem/text/figure): swallowtail split pointed bottom,
  shield-shaped tapering to a point, rounded top with
  long pointed bottom, rectangular top with V-pointed
  bottom. Original Gemini bases in `result/20261226-umum-
  banner-label-banner-base-gemini-<shape>.webp`
  (prompt/model/log-usage in MANIFEST). Each shape has a
  set of 10 cloth-colour bases (merah, biru, hijau, hitam,
  krem, emas, ungu, cokelat, abu, turkuois; code recolours
  the cloth keeping the watercolour texture) plus cloth
  texture variations: cat-air (Gemini original), tua
  (grain + sepia ageing), satin (vertical sheen), tenun
  (crosshatch weave) — the last three are code over the
  cloth mask, recorded as such. Real CoA from the locked
  `../coa/` set is stacked in the centre of the cloth
  (8 party examples, 2 per shape), never drawn by the
  generator; cloth colour passes the anti-collision rule
  below. White background lifted by flood-fill from the
  edge, banner not patched. Render:
  `creator/scripts/banner_gemini.py --alpha-dir result` (SUPERSEDED, jangan dijalankan; set aktif: banner_layers.py).
- Detailed Gemini banner set with bearer [LOCKED Skipper
  2026-12-26 11:43 WIB]: "kurang detail cek ulang" with
  reference image attached, then "nanti beri gambar
  pasukan atau orangnya sekalian". Audit of the 11:33 set
  against the reference found it lacking: no crest above
  the crossbar (scrollwork / crowned bust / tree / gold
  figures), thin plain trim instead of beaded/diamond
  gold trim, thin ribbons, no tip pattern, no bearer
  figure. Regenerated by Gemini via Antigravity (agy,
  gemini-helium-high, reference image shown for ornament
  detail and bearer style; emblems/labels not copied):
  four shapes, each WITH its bearer soldier below holding
  the pole, pale grey ink-sketch figure (knight with round
  shield / armoured bearer / hooded robed bearer /
  armoured soldier), generated together with the banner
  in one image, not stacked separately. Ornament per
  shape: swallowtail gold scrollwork crest, double trim
  with diamond accents, long side ribbons, gold tip
  triangle; shield crowned bust crest, beaded gold trim,
  tassel strips; rounded red tree crest, long red side
  ribbons, white interlace tip band; V-point gold crest
  figures, spear finials, corner ornaments, dark tassels.
  Cloth centre stays plain, real CoA stacked (8 examples),
  10 cloth colours + textures per shape as before. Bases
  in `result/20261226-umum-banner-label-banner-base-
  gemini-detail-<shape>.webp`; render
  `creator/scripts/banner_gemini_detail.py --alpha-dir
  result` (SUPERSEDED, jangan dijalankan; set aktif: banner_layers.py). Older Gemini set kept, not deleted.
- Clean bearer alpha + five forms + twist [LOCKED Skipper
  2026-12-26 12:02, 12:03 and 12:04 WIB]: "fill
  colournya belum bersih di pasukan, ada warna putihnya,
  padahal seharusnya alpha, kecuali bagian bendera";
  "seharusnya ada 5 macam flag kan di referensi"; "twist
  sedikit agar tidak mirip 100 persen dengan referensi".
  The white fill inside the bearer figure (enclosed by ink
  lines, so the edge flood-fill cannot lift it) is clean
  alpha: in the bearer zone near-white pixels are alpha 0,
  sketch shading is alpha proportional to darkness, ink
  lines stay opaque, saturated coloured details stay
  opaque, and the banner part above the bearer zone is
  untouched (`clean_bearer_alpha` in
  `banner_gemini_detail.py`; opaque-white pixels in the
  bearer zone = 0 in the render check). The set has five
  forms after the reference (Esperian, Lormance, Atheluen,
  Gregonian, Hravenian): the fifth, Hravenian style, has a
  long crossbar with spear finials, wide cloth top, dark
  shield device in the upper centre, diamond, two-tone
  pointed lower cloth, long red side ribbons and a heavily
  armoured bearer, generated by Gemini via Antigravity
  with the same 10 colours + textures + real CoA examples
  and clean bearer alpha. Twist: every form is twisted
  slightly from the reference (crest, ornament, proportions,
  trim/ribbon details changed, vintage heraldic style
  kept). Shield and Hravenian were regenerated by Gemini
  with different crest/ornament (crowned lion crest, rope
  trim, bell fringe; leaf-blade finials, central
  fleur-de-lis, roundel/lozenge, two-tone chevron).
  Swallowtail, rounded and V-point regeneration hit the
  Gemini image quota (RESOURCE_EXHAUSTED 429) in that
  session, so those three are twisted by code in the
  render (width proportion changed, red side ribbons to
  gold); their crests are not yet regenerated and must not
  be claimed as such.
- Plain cloth [LOCKED Skipper 2026-12-26 11:12 WIB, code banner; gonfalon satin folds above are the generative model]: "kok
  efek tekukan bannernya jadi jelek? atau benderanya polos
  aja coloringnya langsung ada COA diatasnya". The cloth
  is one flat colour — the anti-collision colour below —
  with no fold/bend lines and no shading; the CoA sits
  directly on that plain colouring. Variant-3 shape
  (swallowtail, pole + crossbar, gold finial) unchanged.
  The old vertical fold stripes in `draw_banner` are
  removed, not patched over.
- Banner logo/shield [LOCKED Skipper 2026-12-26 11:04 and
  11:07 WIB]: "banner ini nanti logo dan shieldnya pakai
  yang bersumber dari COA" and "banner ini tidak usah di
  fill 2 kali dengan shield lalu COA, langsung COA aja".
  The CoA itself sits directly on the cloth; no empty
  code shield is filled first and no invented emblem is
  drawn. Source is the locked CoA set in `../coa/`
  (Mamluk/Teutonic shield tokens come from the locked EU4
  flag set, as mapped in `../shield/`). Credit follows
  the locked credit rule in `../flag/creator/flag-rules.md`:
  attach the fan web source and the Paradox mention.
  Render: `creator/scripts/banner_coa.py --alpha-dir result` (SUPERSEDED, jangan dijalankan; set aktif: banner_layers.py)
  (example alpha PNGs for 8 parties in `result/`).
- Generative base, variant-3 shape [SUPERSEDED 2026-12-26 by gonfalon above; LOCKED Skipper 2026-12-26 11:17 and
  11:18 WIB]: "buat dengan generatif aja", "base
  bannernya, lalu ditumpuk dengan COA", "buat beberapa
  banner dengan colour berbeda, sehingga mudah
  menumpuknya nanti". Only the banner base is generative
  (variant-3 plain cloth, pole + crossbar, gold finial,
  no emblem; base in `result/20261226-umum-banner-label-
  banner-base-generatif.webp`, media.image_gen, prompt in
  MANIFEST); the real CoA from the locked `../coa/` set
  (shield token, Mamluk/Teutonic EU4 flag) is stacked on
  top, never drawn by the generator, so no invented
  emblem. A set of 10 cloth-colour bases (merah, biru,
  hijau, hitam, krem, emas, ungu, cokelat, abu, turkuois)
  lives in `result/` as alpha PNGs: pick the base whose
  cloth does not collide with the CoA under the
  anti-collision rule below, then stack the CoA. Cloth
  colour of a stacked example still follows
  `banner_coa.cloth_colour`. Generator emits no alpha;
  the white background is lifted by flood-fill from the
  edge in `creator/scripts/banner_generatif.py`, the
  banner itself is not patched. Render: SUPERSEDED set,
  deleted 2026-12-26 — `banner_generatif.py` is guarded and
  refuses to revive it (helpers lift_white/BASE_COLOURS only).
- Banner cloth colour [LOCKED Skipper 2026-12-26 11:08 WIB]:
  "buat aturan banner agar warna bendera di modifikasi agar
  tidak bertabrakan dengan COA nya, mungkin dominan
  colournya dirubah". The cloth is modified so it never
  collides with its CoA; the dominant colour is the one
  changed. Machine check in `banner_coa.py`
  (`coa_palette`/`collides`/`cloth_colour`): CoA palette from
  opaque interior pixels of the token (crop 20-80% width,
  15-85% height, channels quantised //32*32+16); significant
  colours are clusters >= 15% of interior pixels, the
  dominant is the largest cluster. Cloth collides with a
  significant colour when RGB distance < 55, or both are
  saturated (HLS saturation >= 0.25) with hue difference
  <= 30 degrees and lightness difference < 0.12, or both are
  near-neutral (saturation < 0.25) with lightness difference
  < 0.25. Cloth ladder, first candidate passing against
  every significant colour wins: party colour unchanged;
  dominant colour darkened (party hue/saturation kept,
  lightness set to 0.11); dominant colour lightened
  (lightness 0.82); neutral companion dark (58,46,34), then
  light (240,232,210). No passing candidate is an error,
  never a silently colliding cloth. Example outcome
  2026-12-26: Mongol, Byzantium, England, Castile and
  Teutonic cloth darkened (red-on-red and white-on-white
  collisions); Abbasid, Mamluk and Rum party cloth unchanged.
  Per-party dominant/significant/cloth values are recorded in
  `result/MANIFEST.json`. Jalur aktif dua layer menegakkannya
  di `banner_layers.check_layers` (warna kain dominan layer1
  di cloth_bbox vs warna signifikan CoA layer2 terpasang;
  review Sonnet raw1-5 B2, vonis Skipper 2026-12-28 18:42
  "Perbaiki") — contoh UJI yang kainnya bertabrakan FAIL
  gate sampai kain diganti, bukan lolos karena set lama
  pernah memeriksa cloth_colour. Cek yang sama
  (`cek_tabrakan_kain`/`cek_tabrakan_file`) wajib jalan di
  gate 04, adapter `plan_ke_beat.pasukan`, dan renderer
  `grammar_temporal_30s._validasi_banner_sekuens` bersama
  validasi PARTIES `coa_id`/`sumber_coa` banner kain
  (review ulang Sonnet 2026-12-28 B2/R5): England
  bertabrakan FAIL render, Mamluk berlabel `coa` FAIL
  (bahan sumbernya flag EU4); file layer tak terukur di
  gate 04/adapter dinyatakan NOT MEASURED, renderer
  fail-closed.
- Legend shows drawn symbols/parties only, cross-checked
  with typography. Labels never cover the location they
  name. Code: `creator/scripts/banner_troop.py`,
  `banner_coa.py`, `label_kota_negara.py`, `wash_label.py`
  (wash_label default hanya event eksplisit sejak 2026-12-27:
  `build_washes(..., event_polities=[...])`; wash-semua-polity
  legacy wajib `legacy_all=True` eksplisit, bukan default —
  wash hanya area event/negara VO).


## Cleanup 2026-12-26 — one banner model

- [LOCKED Skipper 2026-12-26 17:18 WIB] All superseded banner
  models above (variant-3 code, Pinterest gonfalon, Pinterest-2
  vintage, Gemini 4-form, generative base) are deleted from
  `result/` (git history 49aa713); the sections above are the
  lock history, not active assets. The gemini-detail set itself
  was deleted 2026-12-27 on Skipper's order 19:50 WIB ("Hapus
  aja", 80 files, git history only); the only banner cloth set
  in result/ is the 20261227 troop generative-fill two-layer
  set (layer1 base alpha + layer2 CoA, UJI).
- Banner-nama (name plaque) candidates in `result/` were
  [UNSELECTED — awaiting Skipper verdict] until the locked
  model below superseded them 2026-12-26.

## Banner-nama [LOCKED Skipper 2026-12-26 20:48 WIB]

"Kunci. Pisah COA, banner, alpha dan fontnya. Lampirkan
gambar jadi sebagai contoh peletakannya. Setelah itu push"
— on the generative Kowalski model after his CoA sizing
sequence that evening (+30%, +30% lagi, -10%, -10% lagi).

![Contoh peletakan banner-nama](../result/20261226-umum-banner-label-banner-nama-contoh-peletakan-abbasid.png)

The image above is the finished placement example (Abbasid
specimen, plaque width 1500, canvas 1771x539); the judged
contact sheet is
`result/20261226-umum-banner-label-banner-nama-contact-sheet.png`.

Three separate alpha layers on one aligned canvas, stacked
banner -> CoA -> font; never one flattened image as the
asset, and no layer carries another layer's content:

1. **Banner layer** — generative torn-parchment plaque,
   swallowtail V-notch at the right end, double sepia
   ink-rule following the shape, small diamonds in the inner
   corners, matte tan/sepia-gold parchment, soft shadow.
   The empty base alone is
   `result/20261226-umum-banner-label-banner-nama-base-generatif-alpha.png`
   (1999x410 RGBA, corner alpha 0, generated on magenta and
   keyed/despilled, no text and no emblem from the
   generator). Specimen layer:
   `result/20261226-umum-banner-label-banner-nama-layer-banner-alpha.png`.
2. **CoA layer** — the real locked shield token from
   `../shield/` (source/credit per the flag credit rule),
   never generator-drawn, overlapping the left edge of the
   plaque and vertically centred on it, soft shadow.
   Locked size: shield height = plaque height x 1.16 x
   1.30 x 1.30 x 0.90 x 0.90 (x1.5879 plaque height, so it
   protrudes above and below the plaque), width capped at
   plaque height x 0.95 x 1.3689; canvas padding follows
   the CoA so it is never clipped. Specimen layer:
   `result/20261226-umum-banner-label-banner-nama-layer-coa-abbasid-alpha.png`.
   Another party = swap this layer only.
3. **Font layer** — label in Cormorant SC SemiBold
   (`../typography/` set, ink 62,45,28), centred in the
   text zone right of the CoA and left of the swallowtail
   notch (the notch eats ~13% of the right side; long
   labels shrink to fit, never run under the CoA or into
   the notch), optional faction-colour line with a centre
   sepia diamond under the label. [LOCKED Skipper 2026-12-29
   05:57 WIB "Line underscore sepanjang teks"] The line's
   length equals the rendered text width exactly (line x0/x1 =
   text bbox x0/x1, measured in QC); never shorter or longer
   than the label text (B5-03 Mongol v1 line started under the
   O and ran past the E; v2 line = text width 1016px). Specimen layer:
   `result/20261226-umum-banner-label-banner-nama-layer-font-abbasid-alpha.png`.
   Generator letters in the plaque fail review.

Build/check: `creator/scripts/banner_name.py` renders the
three layers + composite for any label/party/width;
`--check` verifies corner alpha 0 on every layer, one
aligned canvas, and that stacking the locked layers
reproduces the placement example above (max difference
1/255, alpha-compositing rounding). The three earlier
banner-nama candidate sheets are superseded by this model,
kept in `result/` as history, not to be used.

## Plakat netral tanpa lambang [vonis Skipper 2026-12-30 "A"]

Negara yang lambangnya tidak ada di `PARTIES` (shield_flag_coa) memakai
plakat banner-nama yang sama TANPA CoA. Data label:

    "banner_nama": {"tanpa_lambang": true, "lebar_px": 270}

Pihak yang punya lambang (England, Castile, Venice, Genoa, dan lain-lain)
tetap WAJIB memakainya; gate dan renderer menolak `tanpa_lambang` untuk
mereka. Lambang tidak pernah dikarang.

## Kapan dipakai (lane A + Opus review 2026-12-26)

Enam benda, enam tugas — jangan tertukar: banner kain =
pasukan siapa yang beraksi dilihat jauh; banner-nama = siapa
nama pihak ini; troop block (`../troop/`) = apa yang dilakukan
pasukan dari dekat; leader shield (`../shield/`) = formasi ini
milik siapa; shield token = komponen, bukan penanda sendiri;
flag/coa (`../flag/`, `../coa/`) = bahan sumber token.

- Banner kain + bearer: hanya unit pasukan yang **beraksi**
  di zoom kontinu world-to-theatre (mars, kepung, kirim
  pasukan, serang dari jauh; trigger VO contoh "marched / rode
  / advanced / besieged / sent an army"). Bearer diam adalah
  bagian gambar dan sah; yang wajib beraksi pihak-nya.
  Garnisun diam/menunggu tidak memakai banner (mask + satu
  nama, atau pop-up/kartu bila orangnya disebut). Tidak di
  war/micro, tidak bersama troop block, tidak morph: banner
  bertahan sampai frame terakhir sebelum cut bersih ke war,
  troop + leader shield sudah ada di frame pertama war.
  Satu banner per unit yang disebut terpisah di VO
  [TEST pending Skipper].
- Banner-nama: plakat nama pihak, bukan penanda pasukan.
  Memperkenalkan pihak atau mengangkar ulang sesudah absen
  panjang/ganti babak [TEST pending Skipper — waktu pakai
  belum divonis]. Tidak di samping banner kain pihak yang
  sama (CoA dobel) dan menggantikan label wilayah: satu nama
  per tempat per frame [TEST pending Skipper]. Label kecil di samping banner kain =
  label teks warna faksi (`../typography/`), bukan banner-nama.
- Banner-nama sebagai **country label world map zoom**
  [vonis Skipper 2026-12-28 16:52 "Kenapa ini ga dipakai
  pada world map zoom? Untuk country label?", 16:53 "Iya
  boleh", 16:59 "Oke. Buat 50% lebih kecil", 17:06
  "Besarkan 20%. Ini nanti kamu mengganti font sebelumnya
  kan? Jadi tinggal kamu link raw asset banner ini ke
  positioning nama negara sebelumnya kan?" — status contoh
  TERKUNCI 17:15 "Oke kunci dan push" atas contoh +20%
  klip sha 95874f5ae76af3ef9668ab309fddb925540454478304ee740ee8fa9bd744699f]: ya, raw
  asset banner-nama di-link ke positioning label negara
  yang sudah ada di shot-plan (lonlat label kelas
  `negara`), mengganti font teks polos country label;
  label wilayah/laut/geografi tetap teks polos. Skema
  per label: `banner_nama{party, coa_id, checklist_coa:
  true, line, lebar_px, aset_ref, coa_ref}`; tanpa CoA
  terchecklist ditolak (aturan banner-CoA 16:44).
  `coa_id`+`sumber_coa` banner-nama wajib cocok
  `PARTIES` di `../shield/creator/scripts/shield_flag_coa.py`
  (`validasi_coa_party`: coa_id = file sumber/token shield/
  `shield-<party>`, sumber = `coa` CK3 atau `flag` EU4 —
  Mamluk/Teutonic wajib `flag`); party tak terpetakan FAIL,
  bukan dikarang (B4/C1 review Sonnet raw1-5, vonis Skipper
  2026-12-28 18:42 "Perbaiki"). Gate 04 + adapter
  plan_ke_beat + renderer grammar menegakkannya.
  Lebar plakat prolog: contoh awal 560/450/560px ->
  50% -> +20% = 336/270/336px pada frame_km acuan
  2000, disimpan di data shot-plan per label (lingkup
  L), engine tidak menghafal nama negara. Renderer:
  `grammar_temporal_30s._sprite_banner_nama` via
  `banner_name.compose`; adapter `plan_ke_beat`
  meneruskan + mencatat asal aset; gate 04
  `shotplan_check` FAIL banner_nama di kelas non-negara,
  CoA checklist hilang, dan label negara zoom kontinu
  zoom-in tanpa banner_nama.
- Bentuk + warna kain tetap per pihak sepanjang episode
  [TEST pending Skipper untuk pilihan Mongol/Teutonic yang
  kini punya dua contoh]; banner pihak yang belum ada
  ditumpuk kode dari base 5 bentuk × warna + CoA shield
  token, tidak digenerate dari nol.
- Vassal disebut VO dan beraksi di zoom jauh: banner sendiri
  beda warna dari induk + label asal [TEST pending Skipper].
  Pihak tanpa CoA/flag: laporkan kosong, jangan karang
  emblem; kain polos + label nama [TEST pending Skipper].
- Penempatan CoA di bendera [LOCKED Skipper 2026-12-27
  19:23 WIB]: CoA selalu **centered** (pusat bbox CoA =
  pusat bbox kain, toleransi 1px) dan **tidak beririsan
  dengan border bendera** — jarak border CoA ke border
  bendera minimal **8px** di semua sisi pada resolusi aset
  akhir. CoA yang melanggar diperkecil, tidak digeser dari
  tengah. Gate: `creator/scripts/coa_placement.py`
  (`place_coa`/`check_coa_placement`), dipakai
  `banner_coa.py` dan `banner_gemini_detail.py`; pelanggaran
  = error, bukan lolos diam-diam.
- Struktur banner dua layer [LOCKED Skipper 2026-12-27
  19:24 WIB]: "Buat ini layer 1 lalu COA adalah layer dua
  berasal dari asset COA. Lalu buat pemegang bendera ini
  alpha". **Layer 1** = base pasukan pemegang bendera +
  bendera (troop generatif fill, warna bendera hanya aksen
  kecil di sabuk/trim/tameng, kain kosong tanpa emblem),
  pemegang bendera di atas **alpha transparan bersih**
  (sudut alpha 0, tanpa sisa putih opak, sisa alpha tipis
  <=24 dibersihkan). **Layer 2** = CoA saja di kanvas yang
  sama persis, berasal dari aset CoA terkunci (shield token
  `../shield/`, sumber `../coa/`/flag EU4), tidak pernah
  digambar generator, centered + margin >=8px di atas.
  Composite = `alpha_composite(layer1, layer2)`; aset
  banner tidak pernah satu gambar flattened ber-CoA baked;
  ganti pihak = ganti layer 2 saja. Build/gate:
  `creator/scripts/banner_layers.py`
  (`build_layers`/`check_layers`), test
  `review-qc/tests/test_banner_layers.py`. Bbox kain
  (`cloth_bbox`) dari siluet alpha zona bendera, bukan
  saturasi: kain abu/hitam/krem polos wajib terbaca
  (review Sonnet 2026-12-28 B3, dites sintetis + aset
  nyata hravenian abu/hitam/krem = bbox merah). Baris
  sempit tiang/finial terdepan (lebar <=1% baris
  terlebar zona bendera) dikeluarkan dari bbox supaya
  ujung finial tidak menggeser pusat kain (review ulang
  R2): 4 composite asli 20261227-baghdad-* lulus
  centering, England hanya FAIL tabrakan warna; dites
  `check_layers` atas keempatnya di test_banner_layers.

- Status kunci set banner dua layer [LOCKED Skipper
  2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu"
  vonis 5]: keputusannya terkunci bahwa set file banner
  dua layer 20261227 berstatus `status_kunci: "UJI"` —
  **belum dikunci** asetnya (sama seperti mask wilayah
  `status_kunci: "TEST"`). Struktur dua layer + CoA
  centered margin >=8px di atas tetap wajib; yang belum
  dikunci set filenya. Klaim banner/mask "terkunci"/"locked"
  FAIL (gate 08 `lima_vonis`, cek bersama
  `model_30s.cek_lima_vonis`; fixture manifest folder ini
  menolak entri `-uji-` berstatus locked). Jangan tulis
  set UJI ini sebagai aset terkunci di plan/manifest/
  laporan sebelum vonis kunci Skipper berikutnya.
## Banner kain + jejak dotted [TERKUNCI Skipper 2026-12-28 16:42 WIB "Nice kunci"]

"Nah banner kain itu digunakan pada world map zoom. Sebagai penanda unit pasukan atau leader yang akan melakukan suatu tindakan terhadap wilayah lain. Aku ingkn ada animasi jejak pergerakannya dari unit ini berupa garis bulat bulat. Asal garisnya dari a. Kota utama ke kota utama b. Dari dan ke wilayah spesifik yang disebutkan di naskah"

- Fungsi: banner kain di world map zoom (zoom kontinu jauh/menengah,
  bukan war/micro) menandai unit pasukan/leader yang **akan bertindak**
  terhadap wilayah lain. Banner bukan penanda garnisun diam dan bukan
  dekorasi wilayah.
- Jejak pergerakan: garis **bulat-bulat (dotted)** teranimasi dari
  titik asal ke titik tujuan, digambar bertahap mengikuti kata pemicu
  VO (draw-on), bukan muncul utuh sekaligus. Banner unit bergerak
  mengikuti ujung jejak; jejak yang sudah dilewati tetap terbaca
  sampai beat selesai lalu hilang bersama banner (tidak permanen).
- Asal/tujuan garis hanya dua jenis, dinyatakan di shot-plan
  `pasukan[].jejak{dari,ke}`, tidak dikarang renderer:
  a. `kota-utama` -> `kota-utama` (kota penting/utama kedua pihak);
  b. `wilayah-naskah` -> `wilayah-naskah` (wilayah spesifik yang
     disebutkan naskah/VO beat itu; nama wajib cocok kata VO).
  Campuran a/b sah bila naskah menyebutnya (mis. kota utama ke wilayah
  spesifik). Titik tanpa nama+lonlat FAIL gate.
- Warna jejak = warna pihak (aksen banner), kontras terhadap
  land/sea/wash; bukan biru laut. Titik bulat, bukan garis solid,
  bukan panah gradasi war (itu panah-gerak war/micro).
- Status model: TERKUNCI. Vonis kunci Skipper 2026-12-28 16:42 WIB persis: "Nice kunci" atas klip contoh banner kain jejak dotted dua jenis UJI sha256 608daf7138f9d0347a8589a13f6a1d075c15cbaac65444b345a7b34476bded66 (6,0 dtk 1920x1080@24; (a) Hamadan->Baghdad kota utama, (b) Hamadan->Khuzistan wilayah naskah).
  Rekomendasi yang tampil di contoh ikut terkunci: titik sedang
  jarak rapat tidak menyatu, busur landai, banner ikut ujung
  jejak, jejak bertahan selama beat lalu hilang bersama banner.
- Angka model terkunci dari contoh itu (asal: asal-aset contoh
  2026-12-28, sebelumnya angka checker [TEST]): radius titik 9px,
  jarak pusat titik 31px, lengkung busur 0,12. Rumah angka:
  `motion/creator/scripts/jejak_banner.py`
  (RADIUS_TITIK/JARAK_TITIK/LENGKUNG); mengubahnya = vonis baru.
- Sambungan renderer [lane B 2026-12-28, review Sonnet B1]:
  model terkunci ini digambar jalur sah zoom kontinu —
  adapter `05-video-creator/motion/creator/scripts/plan_ke_beat.py`
  meneruskan `pasukan[].banner+jejak` shot-plan menjadi
  `sekuens.banner[]` (xy_panel per panel, mulai_detik dari
  kata_ts kata_pemicu, warna_rgb wajib), renderer
  `grammar_temporal_30s.render_sekuens` memanggil
  `jejak_banner.gambar_jejak` per frame + composite banner
  dua layer di layer troop-banner §1N (di atas pin, di
  bawah label), banner mengikuti ujung jejak, jangkar
  tengah-bawah sprite, tinggi px layar tetap deklarasi.
  Sebelum sambungan ini `gambar_jejak` hanya dipanggil
  test dan adapter menyatakan banner sekuens NOT
  MEASURED — klaim registri "Otomatis" waktu itu
  mendahului sambungannya, dikoreksi registri pp.
  Bukti frame/klip contoh beat UJI menunggu vonis mata
  Skipper; tes `motion/tests/test_banner_jejak_sekuens.py`
  + `test_plan_ke_beat.py`.
- Status set file banner kain 87 file (65 base variasi + 10 contoh
  pihak + 12 layer/composite empat pihak): tetap
  `status_kunci: "UJI"`, BELUM terkunci asetnya. Vonis "Nice kunci"
  mengunci model pemakaian banner kain + jejak dotted, bukan
  mengunci set 87 file itu; jangan klaim set terkunci dan jangan
  tampilkan sebagai terkunci sebelum vonis kunci set tersendiri.
  Banner Mongol composite di contoh pun aset UJI.

- Dua isian opsional `jejak` [UJI 2026-12-29, blok 4 baris 14]:
  `henti` 0,3 sampai 1 = bagian rute yang ditempuh; dipakai saat
  narasi bilang pasukan mendekat, belum sampai, dan supaya beberapa
  banner tidak menumpuk di satu kota. `busur_balik: true` = busur ke
  sisi lain, misalnya supaya rute tetap di tepi barat sungai.

## Kapan banner kain dipakai [vonis Skipper 2026-12-29 17:13 WIB]

Vonis persis, menjawab usul memakai banner di blok 4 baris 14: "ini
gak lebih baik menggunakannya pada map world zoomed?"

**Blok 4 baris 14 [TERKUNCI Skipper 2026-12-29 17:52 WIB "Kunci
banner"]:** pembawa banner Mongol versi b (v0.2.0-b, dipilih 17:38
"Versi b"). Perbaikan helm, sudut kain, dan pita boleh masuk sebagai
v0.3.0-b tanpa mengubah rupa lainnya.

Penjabaran di bawah ini usulan penerap untuk semua blok dan episode;
yang terkunci baru contoh blok 4 di atas.

- **Pakai** bila narasi menyebut pasukan atau pemimpin bergerak jauh
  (berangkat, berbaris, mendekat, mengirim pasukan) dan asalnya kota
  lain. Urutannya: (1) banner kain + jejak titik di zoom peta dunia,
  (2) potongan bersih, (3) blok pasukan di peta perang. Jumlah blok
  pihak itu di (3) sama dengan jumlah banner di (1), atau blok
  tambahannya punya sumber dan alasan tertulis.
- **Jangan pakai** untuk gerakan di dalam satu medan perang, pasukan
  yang diam, atau kapal (kapal memakai simbol kapal).
- **Alasan wajib tertulis.** Beat yang narasinya menyebut gerakan
  pasukan tetapi tidak memakai banner mengisi `alasan_tanpa_banner`.
  Gate 04 memberi WARN bila kosong.
- **Asal dan tujuan** kota bernama dengan lonlat dan sumber. Tidak
  ada kota asal di sumber = jangan digambar.
- **Jumlah** mengikuti narasi: satu banner per arah atau unit yang
  disebut. Dua unit senegara wajib beda logo, dan logonya wajib lolos
  anti-tabrakan warna kain. Tidak cukup logo yang jujur = kurangi
  jumlah banner, jangan pinjam logo pihak lain.
- **Gerak** pelan dan terus-menerus (`laju: rata`): berangkat di nama
  pasukannya, sampai dekat kota saat kalimat selesai. Batas puncak
  sama dengan blok pasukan, 260 px/detik; yang lebih cepat ditolak.
  Blok 4 baris 14: sekitar 410 px dalam 4 detik, puncak 120.
- **Peta bersih**: jalan dagang tidak digambar bersama jejak titik.
  Jejak yang menimpa sungai digeser dengan `lengkung` (sampai 0,35).
- **Wilayah asal** tetap terlihat tipis: wash dari beat sebelumnya
  diteruskan dengan `lanjutan`, tidak menyapu ulang dan tidak hilang
  mendadak di potongan. Batas tampil 2-5 detik tetap berlaku.
- Tidak ada plakat nama negara yang sama di frame itu.

## Banner type + CoA + konsistensi unit [TERKUNCI Skipper 2026-12-28 16:44 WIB]

Vonis persis: "Aturannya juga. Penggunaan banner type harus udah checklist dengan COA nya dan pastikan unit dengan bannernya konsisten sepanjang episode. Dan harus berbeda antara unit 1 dan lainnya. Jkka ada 2 unit dari negara atau vassal yang sama pastikan colour benderanya sama namun logonya beda"

- Pemakaian banner type wajib **checklist dengan CoA-nya**:
  deklarasi `pasukan[].banner{..., coa_id, checklist_coa: true}`
  (logo = `coa_id`, boleh sama dengan `layer2_ref`); banner tampil
  tanpa `coa_id` atau tanpa `checklist_coa: true` FAIL gate 04.
- Identitas unit dinyatakan `pasukan[].unit_id` (fallback `unit`,
  lalu `pemimpin`+`pihak`) dan negara/vassalnya
  `pasukan[].negara` (fallback `induk`, lalu `pihak`); banner tampil
  tanpa identitas unit/negara FAIL — konsistensi tidak bisa dicek
  tanpa identitas, tidak dikarang gate.
- **Unit yang sama bannernya konsisten sepanjang episode**: tanda
  tangan banner (bentuk, warna_kain, tekstur, layer1_ref,
  coa_id/layer2_ref) tidak berubah antar-beat; ganti tengah episode
  FAIL.
- **Banner berbeda antara unit satu dan lainnya**: dua unit berbeda
  dengan tanda tangan banner identik FAIL.
- **Dua unit dari negara/vassal yang sama: warna bendera sama,
  logo beda** — `warna_kain` berbeda FAIL, `coa_id` sama FAIL.
- `sumber_coa` banner kain wajib cocok kategori `PARTIES`
  negara party itu (`validasi_coa_party(...,
  coa_id_wajib_cocok=False)`: Mamluk/Teutonic `flag`, CK3
  `coa`); `coa_id` banner kain adalah logo unit sehingga
  tidak wajib sama file kanonik party (negara sama logo
  wajib beda di atas). Party/vassal di luar PARTIES cukup
  kategori coa|flag dinyatakan (B4/C1, vonis 2026-12-28
  18:42). Gate 04 + `jejak_banner.validasi_banner_unit`.
- Set 87 file banner kain tetap UJI; aturan ini mengunci pemakaian
  dan konsistensinya, bukan mengunci set asetnya.

## Superseded (banner-label) — aturan troop 19:02-19:03 direvert

Vonis Skipper 2026-12-28 19:12 WIB persis: "Revert kedua
aturan troop ini". Tinggi banner kain 195px dan titik awal
jejak.dari pasti/terduga+dasar SUPERSEDED; banner kain
kembali 260px/1920, jejak.dari bentuk sebelumnya.
