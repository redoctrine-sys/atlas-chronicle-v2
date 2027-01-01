# Camera rules — Atlas Chronicle

Single canonical home for map-camera rules.
[LOCKED Skipper 2026-12-25] Newer wins only between [LOCKED] rules.
[TEST]/[PROPOSAL] never override [LOCKED]. An undated [LOCKED] rule
counts as older than any dated one; two undated rules in conflict go
to Skipper. Superseded/rejected items live in
`support/camera-superseded.md`, one line each.

## Zoom model — newer wins

- [LOCKED Skipper 2026-12-25 10:28-10:29] Vox continuous zoom,
  region/tactical deleted as frame categories, war/micro remain:
  home `04-shot-plan` shot-rules, pointed to here, never
  restated. Camera consequence only: moves are declared as
  numeric zoom km (`zoom.dari_km`/`ke_km`) + move kind on the one
  world base [LOCKED, disetujui Skipper 2027-01-01]; no region/tactical
  category may appear in new shot data.
- [TEST 2026-12-25] Zoom grammar, awaiting Skipper's eye on a
  sounded clip: rough zoom depth per beat (readability proposal,
  not Skipper's numbers, not the declared unit — about 1x whole world, 2–3x region,
  5–8x local only when the base is large enough); continuous
  zoom-in lands on the place word; zoom-out for flashes of other
  areas; pan traces a route/region; hold still on the punch;
  the move differs per
  beat and is never a uniform zoom-pan, and never the same map
  framing two beats running.
- [TEST 2026-12-25] Base resolution vs zoom depth: a 1920×1080
  base at 2.45x on 720p output is already an upscale (map
  texture softens, code labels stay sharp); local 5–8x wants a
  base at least 3840 px wide. These figures are agent proposals:
  G-CAMERA WARNs and the upscale is declared, never hidden; it
  does not hold the gate until Skipper locks a number.
- [TEST 2026-12-25, superseded in part] The world base is now palet
  v4 DEM with rivers (environment §1L); relief fade-in
  on deep zoom is a test route owned with `../../scene`, from
  a clean DEM layer, never extracted from an old frame.

## Move discipline

- [TEST 2026-12-24, prologue rules] Zoom runs on the place word,
  the still enters on the event word; one slow camera move per
  transition. "Slow / not dizzying" carries no number until a
  sounded clip is verdicted.
- Empty-map principle + figures: home `04-shot-plan` shot-rules
  ([LOCKED] principle, [TEST] figures), pointed to here, never
  restated. Camera consequence only: a held framing that the
  plan's written reason does not cover is reported, not filled
  with invented motion.
- [TEST 2026-12-24] Content alternates (wash reveal / still /
  zoom in / zoom out; fire/api dihapus semua [LOCKED Skipper
  2026-12-27], never a content beat); the same map two beats
  running is rejected at plan check. A place-marking fullscreen still is preceded by a zoom
  to its location; the still itself is clean (inset home:
  `../../scene`).
- [LOCKED, date unknown] Zoom in/out is smooth (eased, full frame
  rate); a stepping zoom is a defect. Easing token values live
  in `../../motion`.
- [TEST 2026-12-25, beegnyc trial proposal] Returning to the same
  region reuses the same base and camera framing; moving to a
  different region zooms out first instead of cutting close-up
  to close-up. One camera move per sentence.
- [TEST, date unknown] Base drift (very slow zoom/pan during a
  long map beat) and momentum handoff (exit direction = next
  entry direction) are test moves; drift that reads as movement
  is too fast. Punch-in on a keyword conflicts with the one-slow-
  move rule and is small-test only, Skipper verdict before any
  block use. Parallax of furniture/labels is test only; a label
  that drifts off its location FAILs.

## Transitions between framings

- [LOCKED, date unknown] War -> micro is a clean cut. Contact
  shots show contact (home: `../../motion`); the camera does
  not zoom through a battle to fake it. Tanda contact
  [2026-12-28 20:07] hanya sesudah cut ke war/micro lewat
  `kontak_tanda[]` render_frame_peta.py (still; animasi belum
  ada); sekuens kontinu/rel ber-kontak ditolak.
- [TEST 2026-12-24] Default join between beats is a hard cut,
  except Rel Fullscreen block transitions (home:
  `../../effects`) and the declared continuous zoom.
  Crossfade as a default join is superseded. Zoom-through /
  inverse zoom-through (cut-the-curve donor) are test vocabulary
  only, never the default grammar.
- [LOCKED Skipper 2026-12-27 13:49 WIB] Prologue world ->
  mid-zoom join is a continuous zoom, not a dissolve:
  "Dissolve diganti zoom kontinu, wash dan sea oke". Each zoom
  frame is rendered from source (vector coast + relief) with the
  one Mercator projection the whole leg (world DEM Mercator
  [LOCKED Skipper 2026-12-28 09:32 "Gapapa" + 10:37 seam P-R];
  the old Robinson (world) -> Mercator (mid) projection morph
  is SUPERSEDED 2026-12-28), log-linear scale, city anchor;
  crop-zoom of a
  1920 export and dissolve between different scales (continent
  ghost) are defects. Wash fade-in stays; sea/base colour at
  every zoom band is the locked palet v4 recipe (canonical
  home 03-raw-asset/environment §1L, LOCKED Skipper
  2026-12-27 15:03 WIB) — one recipe world->deep zoom, so the
  zoom never crosses a sea-colour jump; old blue sea
  (172,199,217, opsi B) is superseded and its maps deleted. City/name/road layers
  (environment §1G/§1H) ride the zoom: they fade in by zoom band,
  they are not absent until the stop frame (Skipper
  2026-12-27 14:01 WIB).
- [LOCKED Skipper 2026-12-27 16:24 WIB] Rel Timeline ->
  world join is the prologue-tile match-zoom (home:
  03-raw-asset/rel-timeline): two layers, one camera,
  log-linear ease in-out, tile centre to frame centre;
  dissolve/crop-zoom of the tile PNG are defects.
- [LOCKED Skipper 2026-12-27 19:43 "Sesuai dengan yang 30s"]
  End-of-zoom blend is grammar (model acuan 30s manual,
  environment §1O): 7 frames at zoom start + 8 frames at zoom
  end (24fps), declared blend_awal_zoom_frame/blend_akhir_
  zoom_frame, gate 08 model_30s. The following panel must
  never appear as an inset box through the zoom (Skipper
  defect 2026-12-28, prologue proof frame 4s: span24 inset
  top-right from coverage blending along frac with a hard
  edge): coverage blending of the following panel only in
  the 7/8-frame end windows (full-frame to the whole
  neighbour panel) and/or an equivalent 8-frame window
  before an internal panel-step boundary (>2 panels),
  feathered coverage (alpha blur, edge colour extended);
  outside the windows base = warp of the current panel
  only, end settle = final panel whole. Renderer info/
  declaration carries tepi_panel{maks_gradien_coverage,
  status} per frame (warp_cakupan qc_tepi_panel, constants
  in model_30s); FAIL = hard box edge, gate 08 rejects.
  [TEST 2026-12-27, review
  Opus prologue clip] End blends only
  while the camera is held still at the end framing, same scale/
  anchor; land-mask IoU is measured at BOTH ends (world coast
  dataset vs zoom coast dataset, zoom end vs DEM mid frame).
  Furniture sizes copied from a supersampled renderer are divided
  by its SS factor. Contact sheet must include mid-blend frames
  at both ends and a mid-step frame of the following zoom.
- [TEST 2026-12-25] Push-through level transition exists as data
  + validation in v1 but is not connected to the render path;
  shot plans mark it [NOT IN ENGINE] until connected and
  verdicted.

- [TEST 2026-12-25] Continuous zoom interpolates centre + viewport
  width as one curved path (Van Wijk & Nuij zoom interpolation,
  d3.interpolateZoom concept, ISC), not centre-pan and zoom as two
  separate tweens. Curvature (rho) and start/end viewports are
  declared in shot data; the path-derived duration is scaled to the
  VO sentence and still lands on the place word (sync measures).
  One slow move per transition is unchanged: the curved path is that
  one move, never a second move stacked on it.
- [TEST 2026-12-25] Camera speed is reported, not gated: peak zoom
  rate (octaves/second) and peak pan rate (viewport widths/second)
  per move, printed beside the beat. No threshold is claimed until
  Skipper verdicts a sounded clip; "slow / not dizzying" stays his
  eye, these numbers only make two candidate clips comparable.
- [LOCKED model 30s, analisa deep Skipper 2026-12-27
  19:48, canonical environment §1O] Camera grammar:
  cubic-in-out ease, log-linear scale, city-anchor lerp,
  one Mercator projection whole leg (Robinson->Mercator morph
  SUPERSEDED 2026-12-28, world Mercator locked Skipper
  2026-12-28), settle
  6 frames at zoom start + 7 at zoom end, match-zoom 3.2s
  smoothstep; declaration gate 08 model_30s. §1O Q8/Q15
  decided Skipper 2026-12-27 19:53/19:58: DEM step-panel
  warp grammar sah, NE+SR only world->mid zoom leg.
- [SUPERSEDED 2026-12-27 19:46 by model 30s, environment
  §1O] Pins/labels enter after the camera settles — replaced:
  label/pin/road alpha ramps linearly with frame span degrees
  during the zoom, per-class thresholds in §1O, redrawn fresh
  per frame. Do not hold labels until settle on model-30s beats.

## Forbidden

- Orbit/tilt 3D camera on the classic flat map.
- Uniform zoom-pan on every beat; camera moving with no VO
  trigger word; zoom landing after the place word has passed
  (measurement home: `../../sync`).
- Oversized cursor as eye-carrier (another channel's house
  style; rejected for Atlas).
- Declaring region/tactical as frame categories in new shot
  data; old data is migrated to numeric zoom km or marked legacy
  episode-1/2 data, never silently reinterpreted.

- [LOCKED Skipper 2026-12-26] Every stopped zoom frame carries a
  readable geographic anchor (`jangkar_lokasi`, named in the shot
  plan); canonical home 03-raw-asset environment §1B, enforced at
  plan stage by 04 shotplan_check. Execution/QC verify the named
  anchor is actually readable in the rendered frame — a zoom that
  lands on unanchored parchment FAILs, however smooth.

- [Skipper 2026-12-27 19:38] Renderer mengikuti model acuan
  prolog 30s manual (canonical home environment §1O), bukan
  prolog full jalur renderer: furniture segar per frame dari
  sumber, tanpa warp label/strip tepi/border frame, pin
  city-pin berhierarki, jalan tampil zoom menengah/dekat,
  wash reveal sesudah kamera settle. Warp keyframe full =
  UJI terlabel saja sampai render-from-source per frame ada.
- [QC, temuan Skipper 2026-12-28 06:36 WIB "pin kota,
  kota baghdad dan jalur jalan kegeser ya ini?"]
  Georeferensi furniture wajib satu sistem: panel
  membawa bbox [lon0,lat0,lon1,lat1]; pin/label kota
  dari lonlat daftar kota terkunci diproyeksi Mercator
  (lat linear menggeser pin Baghdad 10-17px ke utara;
  baghdad_px panel membuktikan Mercator cocok <1px),
  label boleh offset_xy terdeklarasi dari anchor kota
  (label kota-penting maks 240px, angka checker).
  Aset jalan wajib bbox georeferensinya sendiri dan
  di-warp per frame mengikuti bbox frame — ditempel
  statis full-frame membuat node jalan bergeser +80px
  timur di settle akhir dan +116/-170px di settle awal
  terhadap kota yang seharusnya dilewati. Gate:
  `cek_georeferensi_beat` grammar_temporal_30s, jalan
  tanpa bbox / pin-label kegeser >12/24px FAIL render.
  Label transitions follow the 30s ramp [Skipper 2026-12-27
  19:46 "Transisi label muncul dll juga 30s itu ciamik", §1O;
  kurva visual dikoreksi 2026-12-28 11:08]: alpha linear in
  span degrees per class, no pop, no fixed-time fade, pin
  and its label share alpha. Only kota-penting (Baghdad)
  alpha 1 since world, small ring pin + label right of pin
  growing gradually; other cities/road/country/river enter
  together late zoom span 32->25 (kota-tambahan 30->24).
  City label default beside pin, baseline level with pin
  centre, explicit offset honoured.
  Base flash wajib DEM [Skipper 2026-12-27 19:43 "DEM
  dong", §1O]: renderer menolak/fallback tidak ke NE+SR
  grade v4; tile DEM lokasi flash belum ada = render
  berhenti BELUM ADA, bukan base pengganti.

- [LOCKED Skipper 2026-12-28 07:03 WIB "Kunci kelimanya
  sesuai saranmu", canonical environment §1O/§1M] Lima
  vonis: (1) FPS ep2+ 24 (`FPS_KANONIK` model_30s, satu
  rumah; fps lain ditolak renderer), (2) jalur renderer
  sah ep2+ `render_frame_peta.py`, engine v1 riwayat/ep1
  saja, (3) burn-in subtitle pemilik assembly 07, segmen
  05 bersih kecuali pratinjau `mode_uji` eksplisit,
  (4) wash hilang dihitung sejak wash penuh
  (`hilang_mulai_detik >= penuh_detik + 2`), (5) mask
  status TEST + banner status UJI belum dikunci, klaim
  terkunci FAIL. Cek bersama `model_30s.cek_lima_vonis`
  untuk gate 04+08; deklarasi render mencatat
  fps/jalur_renderer/subtitle_terbakar/status.
- [LOCKED Skipper 2026-12-27 19:59, canonical environment
  §1O/§1M] Renderer catatan vonis 1-15 + bug mask: renderer
  mengeksekusi deklarasi shot-plan apa adanya (wash opsi C
  reveal sesudah settle, label kaya+ramp, blend 7/8, warp
  panel DEM langkah furniture segar, kompas generatif,
  graticule/grain/vignette, subtitle detik tetap, marker
  pin terkunci, NE+SR hanya leg world->menengah, flash DEM)
  dan mask coverage di luar panel wajib 0 — kanvas warp
  tidak berwarna, tanpa bingkai pucat persegi. Angka di
  §1O, gate 04+08 model_30s/wash_warna; vonis 12 chip
  code selesai Skipper 2026-12-27 20:03, lihat §1O
  (chip code merah blip putih, C3c dihapus).

## Proyeksi panel + jalur kamera anchor (cacat Madagaskar, Skipper 2026-12-28)

- Setiap panel sekuens zoom kontinu WAJIB mendeklarasikan `proyeksi`
  panelnya sendiri: panel world = `mercator` (world DEM Mercator
  murni palet v4, satu proyeksi sepanjang leg zoom) [LOCKED
  Skipper 2026-12-28 09:32 "Gapapa" + 10:37 seam P-R Mercator],
  panel DEM = `mercator` (dari bbox panel). **SUPERSEDED
  2026-12-28:** aturan lama "panel world palet v4 =
  `robinson1920`" (tabel RX/RY base_map_palet_v4) — Robinson
  tidak lagi proyeksi panel world. Anchor/label/pin/banner
  dihitung dengan proyeksi panel itu; mencampur proyeksi
  anchor dan gambar panel adalah cacat Madagaskar: anchor
  Baghdad (44.36,33.31) di panel world Robinson lama =
  (1173.89,348.32); dihitung Mercator bbox [-180,-58,180,84] =
  (1196.59,599.84), yang di gambar Robinson jatuh di
  Madagaskar — zoom berlabuh ke sana lalu berganti lompat ke
  Baghdad (cacat yang Skipper tangkap 2026-12-28 08:20).
- **SUPERSEDED 2026-12-28:** "panel span >60 derajat yang bukan
  robinson1920 DITOLAK" — span besar tidak lagi mewajibkan
  Robinson; panel world span besar = Mercator terkunci di
  atas. Panel bergeoref tanpa
  anchor_lonlat ditolak; anchor_xy menyimpang >12px dari proyeksi
  anchor_lonlat ditolak (12px = angka pemeriksa, bukan Skipper).
- Jalur kamera: posisi layar anchor disampel sepanjang zoom dan wajib
  monoton mendekati posisi anchor akhir (jarak tidak boleh membesar
  >0,5px antar sampel; angka pemeriksa). Menjauh = FAIL
  `cek_jalur_kamera` di grammar_temporal_30s, render_sekuens menolak
  render, gate 08 `jalur_kamera` FAIL. Info per frame memuat
  `anchor_layar` untuk audit tabel pusat sebelum/sesudah.
- Seluruh frame wajib tertutup panel di sepanjang jalur (zoom-in,
  zoom-out, pan): bagian di luar semua panel tampil hitam dan
  ditolak `cek_jalur_kamera` (perbaikan R-17, 2026-12-29). Pan butuh
  panel yang saling tumpang; pan serong butuh panel lebih lebar di
  bawahnya. `anchor_lonlat` tiap panel boleh beda pada pan.

## Ketajaman tengah zoom — tangga panel (Skipper 2026-12-28 08:36)

Zoom kontinu dilarang menyeberang span jauh dalam satu langkah panel:
rasio langkah antar panel berurutan maks 3,2 dan upscale efektif panel
(span panel/span panel berikut × 1920/lebar native) maks 3,0 (angka
checker, `model_30s.cek_rasio_upscale_zoom`, ditegakkan renderer +
adapter + gate 04 + gate 08). Zoom world ke region wajib panel
perantara DEM dari sumber (contoh tangga 360→120→64→40→24), panel
dipakai resolusi native, bukan sharpen filter/patch dan bukan inset
detail panel berikut sepanjang zoom (prototipe detail-awal terbukti
patch/ghost). Panel world span≥180 = Mercator (world DEM
Mercator terkunci Skipper 2026-12-28; "wajib robinson1920"
SUPERSEDED); panel perantara Mercator span<180 sah asal
anchor_xy cocok proyeksi bbox-nya. Panel
perantara boleh berpusat geser dari anchor: target anchor layar lerp
panel awal→akhir dan label/pin relatif anchor per panel, anchor wajib
monoton mendekati tujuan.

- [QC, cacat Skipper 2026-12-28 08:59 WIB "zoomnya kenapa
  tidak smooth ya? Apa gara-gara berganti peta?" + "line
  kota muncul dulu padahal zoom belum selesai"] Zoom
  kontinu multi-panel wajib pemetaan span `log-utuh`:
  span log-linear span awal->akhir dalam SATU easing
  cubic beat (model 30s), panel hanya sumber detail di
  bawah kamera yang sama, posisi panel diturunkan dari
  span frame. Pemetaan lama jatah e sama besar per
  langkah panel dilarang: kecepatan zoom jatuh 40% satu
  frame di batas span120 dan road/label ramp span penuh
  jauh sebelum settle. Furniture tetap ramp alpha span
  30s selama zoom (bukan ditahan sesudah settle), font
  dinamis frame_km=span x 93, skala pin penting
  (span_akhir/span)^0,35 lantai 0,28 (kecil di world),
  sekunder ^0,18 lantai 0,5. Gate
  cek_kontinuitas_zoom + cek_timing_furniture model_30s
  di renderer/adapter/gate04/gate08; ambang lompatan
  kecepatan 15% + alpha e=0,75 angka checker.

## Seam P-R Mercator (Skipper 2026-12-28 10:37)

Match-zoom tile prolog mendarat di world DEM Mercator yang sama dengan panel awal zoom kontinu; adapter plan_ke_beat + renderer rel menolak `world_proyeksi` bukan mercator / tile beda world / panel world berikut beda aset. Yang berubah mengikuti zoom hanya labeling kurva 30s.


## Sonnet 1-9 (2026-12-28)

adapter mewiring sungai_ref/world_furniture/gelombang/sisi/nama pin; grammar pin hanya bersama label alpha sama, nama samping pin, sungai warp kamera, world furniture, pengisi panel berikut feather 28px anti artefak.

## Cacat visual prolog 2026-12-28

Komposit panel, kamera jalan/pin, dan tata nama-pin renderer:
aturan di environment-rules "Cacat visual prolog 2026-12-28";
tes `tests/test_cacat_visual_20261228.py`. Pratinjau frame
terpilih: `render_sekuens(..., hanya_frame={...})`.

Model prolog terkunci 2026-12-28 15:13 WIB ("Kunci ini. Perbaiki reponya juga jika ada", sha 18b48f32): renderer/adapter menegakkan koordinat label wilayah terkunci + highlighter kota besar; tepi lunak 8,83-8,96 dtk tercatat, 608 tile z5 tidak diunduh tanpa vonis. Canonical: environment-rules.

## Preventif U/P/L (2026-12-28 15:17 WIB)

Vonis Skipper persis: "Oke terapkan". Renderer/adapter
membaca subjek kota, label wilayah wajib, dan prioritas
label dari `data_blok` beat; tidak ada nama kota blok di
logika renderer. Adapter meneruskan data_blok ke sekuens.
Canonical: environment-rules + registri cacat U/P/L.
