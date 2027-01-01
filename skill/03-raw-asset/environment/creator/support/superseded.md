# Superseded — environment

- Legend di typography (terpisah dari kompas + aturan tampil
  §1A) → pindah ke environment [vonis Skipper 2026-12-28 18:31 WIB persis: "Pindahkan legend ke environment"];
  gate environment_check FAIL nama legend lama typography /
  legend di luar furniture|contact-sheet, typography_check
  FAIL aset legend di typography.

- [DIHAPUS Skipper 2026-12-28 18:17 WIB "Oke hapus yang basi",
  kategori 5 environment] Reference wash kuat era
  region/tactical (2 file result/wash/, bertentangan wash
  opsi C §1M tint 0,20 terkunci 2026-12-27) dan border
  sobekan furniture [TEST] + generator furniture.py
  dihapus dari result/MANIFEST; bukan border sobekan plat
  buku A scene terkunci. Istilah region/tactical di nama
  file road + data kota diganti zoom kontinu
  (road-zoom-luas, road-zoom-dekat,
  kota-koordinat-zoom-kontinu; kunci data internal kota
  tidak diubah). Judul font sheet usulan/belum dikunci
  dibetulkan + sheet di-generate ulang. Gate
  environment_check FAIL wash-kuat/border-sobekan/nama
  road-region|tactical/koordinat-region-tactical.
  Aset terkunci sah tetap: world palet v4, war, micro,
  kompas; mask TEST tetap.

- Region 2000 km and tactical 1000 km frame categories
  (2026-12-22/23) → Vox continuous zoom from one flat world base
  → 2026-12-25. War 350/micro 20 km and troop blocks explicitly
  NOT deleted; they stay locked.
- Region→tactical locked 0.8 s zoom → superseded with its categories
  → 2026-12-25. War→micro clean cut stays [LOCKED].
- Per-level bases/insets/furniture organisation (E3/E9/E10/E12
  level structure) → zoom-band organisation [TEST] → 2026-12-25.
- Copernicus GLO-30 / FABDEM as terrain sources → Terrarium only
  (FABDEM CC BY-NC-SA excluded) → 2026-12-15.
- Borders baked into base → border-line masks + formula only (E8).
- Base-map wash/texture basis sheet lama (tekstur kertas 2,1×,
  relief sigma 0,9, variasi/pooling sea 0,07, floor/ceil sea
  0,385/0,644) dan opsi uji A (opacity turun −30%) / C (base
  polos) → base map opsi B rapat [LOCKED Skipper 2026-12-26
  22:01 WIB "Opsi B kunci"], environment-rules §1E → 2026-12-26.
  Wash politik penanda wilayah tidak ikut berubah.
- Wash politik rapat-opacity (celah 6px/fill 0,12) DITOLAK
  Skipper 21:43 "Washnya revert" dan wash lebar 32px/0,34
  bukan pilihan akhir → basis gradasi 9px/fill 0,20/celah 6px (§1F) →
  SUPERSEDED §1M opsi C border tebal+tint 0,20+garis temu
  bersama [LOCKED Skipper 2026-12-27 18:24]. Tint tanah 0,85/sea
  0,75 tahap map rapat → opacity base world −30% (0,595/
  0,525) lalu opsi B §1E; jangan revert.
- Ukuran tampil pin lama (region 76/35/25, tactical
  72/32/24) → semua −30% lagi 53/25/18 + 50/22/17 (§1H),
  Skipper 21:52 → 2026-12-26 → SUPERSEDED hierarki aktif
  model_30s.SONNET_PIN_TINGGI 58/30/28/22 (subjek_world 14),
  P1/E1 vonis Skipper 2026-12-28 18:42. Label kota ukuran kecil
  sesaat → dibesarkan lagi ke sebelumnya (§1H), Skipper
  21:43 → 2026-12-26.
- Terrain glyphs (tree/mountain/rock/hachure code) and the
  same-day "better generatif" direction → base map only, no
  added trees/mountains (§1C) → 2026-12-26. Terrain folder
  deleted whole 2026-12-26 13:53 WIB; glyph code is git
  history (a8933f5), not production.

# Bagian utuh yang dipindah dari environment-rules.md (2026-12-29)

Teksnya tidak diubah. Letak lama dan gantinya:

| Dulu di environment-rules | Diganti oleh | Yang masih berlaku, tetap di environment-rules |
|---|---|---|
| §1K usulan laut | §1L | tidak ada |
| §1E base map opsi B | §1L | tidak ada |
| §1F map rapat + wash basis | §1L, §1M | tidak ada |
| §3 butir warna per pihak (E13) | §1M | data per episode dibuat ulang |
| §Surfaces butir wash (T5) | §1M, §1D | arsir sengketa, warna vassal, larangan menambal |
| §Surfaces butir laut (T6) | §1L | satu warna sampai tepi, bentuk banjir |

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

## §3 butir warna per pihak (E13)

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

## §Surfaces butir wash (T5)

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

## §Surfaces butir laut (T6)

- [SUPERSEDED oleh §1L 2026-12-27] Sea wash (T6) lama: sea D
  cream world + sea biru region/tactical (172,199,217) + sea
  opsi B §1E semuanya digantikan sea hangat palet v4
  (204,195,169) satu resep semua zoom (§1L, canonical home);
  sea biru ditolak. One tone to frame edge, no Robinson oval
  border tetap. Flood wash irregular bluish
  following terrain/canals, gradient edge — geometric
  circle/oval flood prohibited.
- Label kaya 23-24 di zoom menengah/dekat → 12-24 → 2026-12-31.

> Catatan 2027-01-01: skrip sekali pakai yang disebut di berkas ini (`buat_sheet_base_bersih.py`, `buat_sheet_map_rapat.py`) sudah dihapus atas perintah Skipper; ambil dari riwayat git bila perlu.
