# Review checklist — environment (gate G-ENVIRONMENT)

| # | Check | Pass |
|---|---|---|
| 1 | Zoom model | continuous zoom; no region/tactical category claimed current |
| 2 | Snapshot | borders rebuilt for episode years, not inherited; successor masks declared |
| 3 | Attribution | Cliopatria CC BY 4.0, Terrarium text, M1 GFDL/CC BY-SA where used |
| 4 | Masks | every subject polity mask+colour+label, source+status recorded |
| 5 | Gaps honest | garis-v4 rasters, SR_50M, M1/M2 overlays, ep2 refs outside tree = recorded gaps, not assumed present |
| 6 | Terrain truth | event-deciding terrain true; landscape present on war map; movers code-drawn |
| 7 | Estimates labelled | dashed/hatch + approximate label; schematic never exact |
| 8 | Reference diff | new set diffed vs single locked manifest incl. colour; only ordered dimension changed |
| 9 | Machine | `environment_check.py` PASS |
| 10 | Furniture per zoom | §1A locked 2026-12-26: no permanent inset/legend under continuous zoom (conditional, brief after war/micro cut, then fade); territory labels sparse world, max 2–3 close, city labels close; legend only unlabelled symbols; year top-left, date card replaces it war/micro; subtitle always; banner world–theatre only, troop+leader shield war/micro only, never together, no morph; banner/shield/label scale dynamic damped, furniture fixed screen px, threshold fades no pop; compass world only then fade, form locked 2026-12-26 sketch rose; scale bar NOT used (Skipper 2026-12-26) |
| 11 | [TEST] | numeric zoom bands (Gemini/Opus proposals) pending Skipper until 1,500 km still; war 350/micro 20 km + clean cut stay LOCKED |
| 12 | Zoom location anchor | §1B locked 2026-12-26: every zoom stop carries ≥1 readable geographic anchor (sea/river/mountains/lake/coastline/labelled city/labelled territory), labelled where shape alone does not name the place; zoom never stops on an empty field with no marker; no natural anchor in frame ⇒ city/territory label or conditional inset mandatory; anchor named in shot plan |
| 13 | Terrain base only | §1C locked 2026-12-26: base map only, no added trees/mountains — no code glyph, no generative terrain layer on top of the base; pine-tree logo prohibited; compass per §1A locked form 2026-12-26; scale bar not used |
| 14 | Plain base, separate layers | §1D locked 2026-12-26 17:59: base = parchment+DEM+coastline/rivers only; wash/label/compass/border/credit are layers, never baked (ep1 v4 excepted); locked composite PNGs not passed off as plain base; plain tiers BELUM ADA until rendered |
| 15 | Tier render | §1D: zoom tiers rendered fresh from DEM+vector at full frame, never one raster scaled through; tier-proof 1,500 km DIHAPUS 2026-12-27 (§1L, angka ukur 156×87/12,3× tetap catatan §1D); tier spans/motion [TEST]; missing tier inputs = BELUM ADA, render refuses |
| 16 | Mask VO-only | §1D mask gate: wash-mask/border only for polities named in the VO of that beat; unnamed neighbours plain parchment, no background wash; label power/city/river boleh tampil saat zoom (§1M, highlight di wash bukan label); VO-named subject/vassal still mask+colour+label |
| 17 | Base map palet v4 | §1L LOCKED Skipper 2026-12-27 15:03: satu resep world+semua zoom, sea hangat (204,195,169), inti sungai (194,184,157), ramp darat 6 stop Opus; §1E opsi B + §1K TEST superseded, panel opsi-b/rapat/plain-tier/tier-proof/world-3840 dihapus; sea biru (172,199,217) ditolak; sheet+frame world result/base-map/ palet-v4, script base_map_palet_v4.py; plain tier §1D tetap BELUM ADA |
| 18 | Wash politik basis | §1F basis wash politik tetap: gradasi 9px, fill 0,20, celah 6px, wash 0,12 + 32px/0,34 superseded; angka base map-rapat/opsi-B superseded §1L, sheet rapat dihapus 2026-12-27 |
| 19 | Road | §1G: region/tactical saja, putus-putus sepia, utama glow kuning pucat, sekunder tanpa glow, node kecil, rute skematik bukan klaim historis persis; layer alpha result/road/ |
| 20 | Font dynamic + label + pin | §1H diterapkan 21:52: dynamic ^0,18 tracking/halo ^0,09 fade 15%, prioritas tabrakan negara>kota besar>sungai/laut>cerita>tambahan; kelas negara/kota/geografi/event/sungai "R."/laut ombak sesuai angka §1H; bukit/pegunungan searah bentang; label danau kelas ada contoh BELUM dirender; pin tampil region 53/25/18 tactical 50/22/17 |
| 21 | Render dari sumber | §1I: render DEM+vector skala panel, bukan crop-zoom PNG world; plain tier §1D BELUM ADA, sumber luar repo dinyatakan; terrain base saja §1C, glyph tidak kembali |
| 22 | Wash highlight vs land/sea | §1M LOCKED Skipper 2026-12-27 15:55: wash = highlight wilayah, pigmen jangan mendekati land/sea palet v4 — ΔE CIE76 >= 35 terhadap tiap stop ramp darat/sea/inti sungai v4 (ambang operasionalisasi checker, pigmen deklarasi bukan blend fill 0,20; Abbasid 45,105,185 ΔE min 70,5 PASS); beat ber-wash/mask wajib deklarasi_warna.wash=[{negara,rgb}] per negara, kosong/bukan rgb/ΔE<35 FAIL di gate 04 shotplan_check + 08 gate_aturan dari satu modul wash_warna.py |
| 23 | Urutan layer peta | §1N LOCKED Skipper 2026-12-27 17:23: base-map -> base-wash -> wash-area-aktif motif D -> sungai-jalan -> pin-kota -> troop-banner -> label -> furniture -> chip-tahun -> subtitle; beat peta wajib deklarasi_layer 10 layer persis urutan itu (boleh kosong isi), hilang/duplikat/asing/tertukar FAIL gate 04+08 satu modul layer_peta.py |
