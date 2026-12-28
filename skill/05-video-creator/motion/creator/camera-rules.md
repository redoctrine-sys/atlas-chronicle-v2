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
  restated. Camera consequence only: moves are declared as zoom
  factor + move kind on the one world base; no region/tactical
  category may appear in new shot data.
- [TEST 2026-12-25] Zoom grammar, awaiting Skipper's eye on a
  sounded clip: zoom factor named per beat (readability proposal,
  not Skipper's numbers — about 1x whole world, 2–3x region,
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
- [TEST 2026-12-25] The Vox world base is flat (no contour/relief,
  no rivers) unlike the deleted tactical frame; relief fade-in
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
  not zoom through a battle to fake it.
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
  projection morphing Robinson (world renderer) -> Mercator
  (mid framing), log-linear scale, city anchor; crop-zoom of a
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
  zoom_frame, gate 08 model_30s. [TEST 2026-12-27, review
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
  Robinson->Mercator projection morph linear in e, settle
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
  data; old data is migrated to a zoom factor or marked legacy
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
  19:46 "Transisi label muncul dll juga 30s itu ciamik", §1O]:
  alpha linear in span degrees per class, no pop, no fixed-time
  fade, pin and its label share alpha.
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
