# Typography rules

Selection made 2026-12-25 from `../CATALOG.md` under Skipper's
order "Langsung aja semua berurutan" (2026-12-25 16:25 WIB). Catalog
IDs are cited per rule so every classified item has a disposition.
One rule, one home: neighbouring folders are pointed at, not copied.

## §1 Fonts (T-01–T-07) — all SIL OFL 1.1

- [LOCKED Skipper 2026-12-22] Alegreya variable (T-01) is the ep2+
  furniture family: subtitle Regular 24 px (kini 28 px §2),
  inset tab Bold 15 px (1080p). Legend title/label Alegreya
  Bold 19/Medium 18 SUPERSEDED: permukaan legend model Opus
  memakai Cormorant SC + Italianno [LOCKED Skipper 2026-12-26
  17:06/17:10 WIB] dan aset legend pindah ke environment
  [vonis Skipper 2026-12-28 18:31 WIB persis: "Pindahkan legend ke environment"]; ukuran px font baru [TEST pending Skipper].
- [LOCKED Skipper 2026-12-21] Alegreya Italic variable (T-02): river
  "Name R.", sea names, ordinary-city names.
- [LOCKED Skipper, date unknown] Alegreya SC Bold (T-03): top act
  title 31 px at 1080p after 90% scale, data-sheet figure name in
  event red, territory labels.
- Alegreya static (T-04): episode-1 set and the file passed to the
  ep2+ subtitle plaque renderer in v1. [TEST pending Skipper]
  consolidate on variable T-01 vs keep static for plaque — a file
  choice, not a taste lock; do not silently swap rendering.
- Alegreya Sans Regular (T-05), Medium (T-06), Bold (T-07): episode-1 material,
  superseded for ep2+ legend/inset (2026-12-22 "not Alegreya Sans
  anymore"); font files deleted from result/ 2026-12-26 17:14 WIB
  ("Bersihkan dari typography"), in git history a0413af; see
  superseded. **Satu pengecualian ep2+:** AlegreyaSans-Bold
  khusus chip tahun code §1O (environment-rules, Skipper
  2026-12-27 20:03) — bukan untuk legend/inset/label lain.
  File font chip itu **sudah dikembalikan** 2026-12-28 atas
  perintah Skipper "Unduh font chip dari LFS, render ulang
  buktinya": objek LFS dari history (oid sha256 a3055a18…,
  266.856 byte, sha256 file = oid, TrueType "Alegreya Sans
  Bold") di `result/font/alegreya-sans/AlegreyaSans-Bold.ttf`
  beserta `LICENSE-Alegreya.txt` di folder yang sama; Regular
  dan Medium tetap tidak dikembalikan. Chip tetap gagal jelas
  bila font ini hilang; jangan fallback diam-diam ke font lain.
  Licence OFL 1.1
  for all seven; fonts may be used/modified/redistributed
  under OFL, never sold alone; licence file travels beside
  bundled fonts.

## §2 Furniture text (T-08, T-10–T-15, T-18)

- [LOCKED Skipper 2026-12-22; ukuran diganti Skipper 2026-12-28
  13:27 "subtitle bagian bawah lebih besar sedikit": 28 px, lihat
  environment "Highlighter kota besar dan ukuran subtitle"]
  Subtitle plaque text (T-08): Alegreya
  28 px/1080p, max 2 lines × 42 chars, bottom-centre, hidden only
  during quote cards. Plaque shape: T8 below.
- [LOCKED Skipper 2026-12-28 07:03 "Kunci kelimanya sesuai
  saranmu" vonis 3] Subtitle **dibakar di 07-assembly**
  (`subtitle_dibakar_di: "07-assembly"`); segmen 05 bersih
  subtitle (`subtitle_terbakar: false`, `true` hanya
  pratinjau `mode_uji: true`). Typography tetap rumah
  font/plakat subtitle di atas — vonis ini mengunci pemilik
  burn-in, bukan mengubah font/plakat.
- [LOCKED Skipper 2026-12-27] Subtitle fill light/subtle, bukan
  hitam: subtitle box fill is light (cream plaque family), never
  a black/dark fill box. Declared per beat as
  `deklarasi_warna.subtitle_fill` and colour-checked by 04
  shotplan_check (dark/black fill FAILs; threshold is checker
  operationalisation, shot-rules Prolog). Subtitles stay
  mandatory; only the black fill is removed.
- [LOCKED Skipper 2026-12-27] Tahun pop-up merah hanya saat
  tahun berganti: year marker pops up in red when the year
  changes (first appearance counts), never a black/INK fill,
  and not red while the year stays the same. Declared as
  `tahun_layar` + `deklarasi_warna{tahun_berubah, tahun_fill}`,
  checked against the previous beat's year by 04
  shotplan_check (non-red on change FAILs, red without change
  FAILs). Date card still replaces the year at war/micro.
- Legend (T-10): aset + aturan tampil kini canonical di
  environment §1A [vonis Skipper 2026-12-28 18:31 WIB persis: "Pindahkan legend ke environment"], pointed to here, tidak
  direstat di typography. Yang tetap dari kunci 2026-12-22:
  only symbols actually drawn, no Shield entry, world frame
  has no legend. Yang SUPERSEDED: width 272 px + Alegreya
  Bold 19/Medium 18 era code-drawn — font isi legend
  Cormorant SC + Italianno [LOCKED 2026-12-26], ukuran px
  [TEST pending Skipper]. When legend/inset appear per zoom:
  environment §1A [LOCKED Skipper 2026-12-26]. Inset tab
  (T-11): Alegreya Bold 15 px; inset parent chain per level is
  superseded; 272×154 size retained as starting value
  [TEST pending Skipper].
- Year chip: code-drawn red-blip 30s model only
  (environment §1O, Skipper 2026-12-27 20:03); C3c
  deleted, never locked.
- [LOCKED Skipper 2026-12-22] Top act title (T-13): centred
  `Act {act}. {Arc}: {Block} ({year})`, prologue/epilogue without
  Act/arc, acanthus above (T-18, generated once as an original,
  not a copy of the reference; tool/date unrecorded), plain rule
  below, AlegreyaSC-Bold
  31 px, title zone is a label keep-out, shown briefly then fades.
- [LOCKED Skipper 2026-12-23] Year stays top-left after title fade
  (T-14); 3.0 s display + 0.5 s fade are [TEST pending Skipper].
- [LOCKED Skipper, date unknown] "AI generated" label (T-15):
  apparent height ≥14 px at 1280 (22 px font), below fails; collective
  faint label on act curtains; never covered by subtitle band.

## §3 Map labels (T-09)

- [LOCKED Skipper 2026-12-21] Label hierarchy content: spaced sepia
  territory labels along territory axis; important city large serif
  + faction shield above country name (shield label = shield CoA
  terkunci dari `../shield/`, lane A rescan 2026-12-27 — bukan
  token polos, bukan status ganda; kredit ganda wajib); ordinary
  city italic; troop/
  route labels small in faction colour; sea/river label
  style, colour and course-following "Name R." are canonical
  in environment §1H (palet v4 (92,96,82), Italianno sungai /
  Cormorant SC laut; biru sungai lama SUPERSEDED §1L) —
  pointed to here, not restated; event label at event point
  with paper halo, registered hard keep-out.
  River/sea names from episode data, never invented by engine.
- Label counts per zoom and dynamic damped label scale:
  environment §1A [LOCKED Skipper 2026-12-26]. The old
  per-level multipliers (0.75×/1.0×/1.25×/1.30×/1.65×) stay
  [TEST pending Skipper] starting points, not locks; numeric
  zoom bands stay [TEST] until the 1,500 km still.
- Caption doctrine drop/rail/embed (T-17) is general-video doctrine,
  replaced inside map format by T-08/T-16; not carried here.
  Reserved 97 px subtitle band (T-16) is episode-1 only, superseded
  ep2+ by plaque.

## Rel Thumbnail font

- [LOCKED Skipper 2026-12-26] Rel Thumbnail title font is
  generative old-style lettering with a brown-to-gold gradient
  inside the letters, generated over the locked plain parchment
  background (rel-thumbnail T2a). Style reference, font only:
  `result/title/20261226-umum-typography-title-font-rel-thumbnail-terkunci.webp` (generated font-only on white; generator emits no alpha; never patch/remove background from a composite — regenerate).
  The lock covers the lettering style, not that frame's
  composition or placement. Exact title/year/kicker text must be
  verified letter by letter before use; no extra letters.

## Plaque surfaces moved from textures-frames (deleted Skipper 2026-12-26)

- [LOCKED Skipper 2026-12-22] Acanthus divider surface (T7):
  stored sepia ornament, generated once as an original (not a
  copy of the reference image); placement/title home T-13/T-18.
- [LOCKED Skipper 2026-12-22] Parchment plaques (T8): one
  plaque language subtitle/legend/inset — radius 8, outer sepia
  line (116,84,50) 2 px, inner line inset 4 px alpha 140, cream
  gradient (250,242,222)→(232,214,178), soft shadow. Sizes/type
  T-10/T-11; furniture-per-zoom behaviour environment §1A.
  Floral legend border cancelled 2026-12-22. Superseded for
  plaque/legend/inset surfaces by the Opus generative frame
  model [LOCKED Skipper 2026-12-26 17:06 WIB] below.
- [LOCKED Skipper, date unknown] Torn-paper UI plates (T9):
  jagged plates + shadow, no straight outline, paper pad
  (238,229,208), grey pads fail, active tag faction colour +
  pointer. Data-sheet panel variants: data-sheets folder.

## Opus generative frame model (plaque/legend/inset/label)

- [LOCKED Skipper 2026-12-26 17:06 WIB] Typography surfaces —
  title plaque, legend plaque, subtitle plaque, inset and small
  city labels — use the layered model cut from the original Opus
  generative frame (`result/contact-sheet/20261226-umum-typography-contact-sheet-opus-frame-asli.png`),
  not a newly redrawn image. Skipper: "Oke pakai itu. Masukkan ke
  aset typography".
- Layers are alpha PNGs at the original frame position,
  2048×1152, stacked at (0,0): empty plaque below, text above it.
  Locked layers in `result/`: `plaque/…-opus-plakat-judul-kosong-alpha.png`,
  `title/…-opus-teks-judul-alpha.png`,
  `label/…-opus-label-kota-alpha.png`,
  legend plakat kosong + isi di environment
  `../environment/result/furniture/20261226-umum-environment-furniture-legend-{plakat-kosong,isi}-alpha.png`
  [vonis Skipper 2026-12-28 18:31 WIB persis: "Pindahkan legend ke environment"],
  `plaque/…-opus-plakat-subtitle-kosong-alpha.png`,
  `inset/…-opus-inset-border-alpha.png` (border only, centre
  transparent — a separate layer),
  `inset/…-opus-inset-isi-alpha.png`; proof composite
  `contact-sheet/…-opus-gabungan.png`. Maker scripts:
  `creator/scripts/buat_layer_opus.py` (rerun reproduces the
  locked layers byte-for-byte) and `creator/scripts/buat_sheet_opus.py`.
- [LOCKED Skipper 2026-12-26 17:06 WIB; script font replaced
  17:10 WIB] Replacement fonts for the original generative
  lettering on this surface: Cormorant SC (title and small-caps
  labels) + Italianno (small city labels such as Mosul/Tikrit),
  both SIL OFL 1.1, bundled in `result/font/cormorant-sc/` and
  `result/font/italianno/` with their OFL texts. Skipper:
  "Pakai italiano dibanding pinyon" — Italianno replaces
  Pinyon Script, which is removed. Alegreya (§1) is not the
  font for this surface; §1 locks stand elsewhere.
- The inset geography inside the original frame is generator
  invention, not data: `inset-isi-alpha` is style/proof only and
  must never be presented as real geography; real inset content
  goes under the border-only layer.
- Superseded by this lock for these surfaces: the code-drawn T8
  parchment-plaque shape language above (kept as record, not
  deleted); newer [LOCKED] wins.
- [LOCKED Skipper 2026-12-26 17:17 WIB] Clean plaque/legend/
  inset form confirmed as-is: empty title plaque, empty legend
  plaque and inset filled with its map, with no added
  typography/text on the surfaces. Skipper: "Kunci ini".
  Proof sheet:
  `../environment/result/contact-sheet/20261226-umum-environment-contact-sheet-plakat-legend-inset-bersih.png`
  (pindah ke environment 2026-12-28 18:31 WIB).
  Text, when needed, is a separate layer above the empty
  plaque (Cormorant SC / Italianno above); the inset map fill
  stays under the border-only layer and remains style/proof,
  not geography data.

## Kapan dipakai — permukaan dan font (lane A + Opus 2026-12-26)

- Permukaan model Opus (plakat judul/legend/subtitle, inset,
  label kota kecil): font Cormorant SC + Italianno
  [LOCKED Skipper 2026-12-26 17:06/17:10 WIB]; Alegreya di
  §1–§2 superseded untuk permukaan itu, kunci §1 tetap di
  tempat lain. Apakah ukuran px §2 tetap berlaku dengan
  font baru [TEST pending Skipper].
- Label peta ep2+: kelas dan ukuran dinamis environment
  §1H disetujui diterapkan, kunci belum diucapkan terpisah
  [TEST pending Skipper], termasuk angka batas pita zoom.
  T-02/T-03 LOCKED lama untuk label peta: resmi gugur atau
  tidak [TEST pending Skipper].
- Subtitle selalu tampil, hilang hanya di quote card; fill
  light/subtle bukan hitam dan tahun merah hanya saat berganti
  (§2, deklarasi_warna dicek 04). `creator/scripts/label_hierarki.py`
  adalah legacy regional/tactical (kategori frame basi sejak
  zoom kontinu 2026-12-25): angka skala per level di sana bukan
  aturan produksi; Abbasid di registry-nya biru terkunci
  (45,105,185), bukan hitam.
  Plakat judul act di awal blok lalu fade; timing
  [TEST pending Skipper]. Label AI di tiap still AI.
- Legend hanya simbol tampil yang tidak berlabel sendiri;
  entry Shield tidak masuk legend. Aset legend di
  environment/result/furniture/ (vonis Skipper 2026-12-28 18:31 WIB persis: "Pindahkan legend ke environment"); typography
  hanya rumah font Cormorant SC + Italianno-nya. Year top-left di zoom
  kontinu, date card menggantikannya di war/micro; dobel
  dengan chip tahun code §1O.
- Teks lengkap OFL 1.1 Alegreya wajib ada di samping font
  sebelum font didistribusikan (kini baru short notice).

- [LOCKED Skipper 2026-12-27 19:53 vonis 11 + 19:45
  vonis 6, canonical environment §1O] Plakat subtitle
  satu baris ala 30s BOLEH (plakat terkunci dua baris
  tetap boleh); timing ganti kartu = detik tetap yang
  dinyatakan shot-plan, bukan bobot panjang teks.
  Chip tahun = code 30s merah blip putih (vonis 12
  20:03, C3c dihapus), geometri/warna canonical §1O.


## Sonnet 1-9 (2026-12-28)

chip tanggal 10 Feb 1258. Kartu 30s memakai Alegreya 24 px yang sama dengan kunci: catatan "konflik font" sebelumnya keliru dan dicabut (2026-12-28). libass `Fontsize` = tinggi sel, bukan em: 24 px em Alegreya = Fontsize 35 (`model_30s.ASS_FONTSIZE_ALEGREYA_24PX`). Geometri kartu satu rumah environment §1O vonis 11.

## Ukuran subtitle burn-in ep2+ (2026-12-28 13:27)

[Vonis Skipper 2026-12-28 13:27 WIB, persis: "Lalu aku merasa border kota besar lebih baik diberi highlighter seperti tahun itu. Lalu subtitle bagian bawah lebih besar sedikit"] — Alegreya 28 px (ASS Fontsize 41), menggantikan 24 px/35.
Subtitle tetap Alegreya Regular; anggota furniture lain tidak
ikut berubah. Angka satu rumah `model_30s`.

Model prolog terkunci 2026-12-28 15:13 WIB ("Kunci ini. Perbaiki reponya juga jika ada", sha 18b48f32): subtitle 28 px di atas terkunci. Canonical: environment-rules.

## Satu rumah: peta permukaan -> font (2026-12-28, rekomendasi Sonnet atas vonis "sisa asset")

Tabel penunjuk, tidak membuat kunci baru.

| Permukaan | Font berlaku | Rumah |
|---|---|---|
| Plakat judul, label peta model Opus, legend | Cormorant SC + Italianno | §3 di atas; aset legend di environment |
| Subtitle burn-in ep2+ | Alegreya Regular 28 px | §2; dibakar 07-assembly saja |
| Chip tahun code §1O | AlegreyaSans-Bold | environment §1O |
| Label peta T-02/T-03 | gugur atau tidak: [TEST pending Skipper] | §1 |

[SUPERSEDED] Alegreya untuk legend (T-10) dan permukaan model Opus; ukuran subtitle 24 px/40 px di `scripts/subtitle_plakat.py` (skrip bentuk plakat v1, bukan jalur burn-in ep2+). Alegreya sendiri TIDAK basi: masih dipakai subtitle dan chip.

> Catatan 2027-01-01: skrip sekali pakai yang disebut di berkas ini (`buat_sheet_opus.py`) sudah dihapus atas perintah Skipper; ambil dari riwayat git bila perlu.
