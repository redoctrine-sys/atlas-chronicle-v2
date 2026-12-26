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
| 15 | Tier render | §1D: zoom tiers rendered fresh from DEM+vector at full frame, never one raster scaled through; 1,500 km proof still on file (156×87 native px, 12.3× upscale) [TEST pending Skipper eye]; tier spans/motion [TEST]; missing tier inputs = BELUM ADA, render refuses |
| 16 | Mask VO-only | §1D mask gate: wash-mask/border/label only for polities named in the VO of that beat; unnamed neighbours plain parchment, no background wash; VO-named subject/vassal still mask+colour+label |
| 17 | Base map opsi B | §1E locked 2026-12-26 22:01 "Opsi B kunci": tint 0,595 & sea opacity rata-rata 0,525 tetap, variasi/pooling sea 0,02, floor/ceil 0,46/0,59, tekstur kertas 1,0×, relief sigma 1,8 gain 0,72; wash politik tidak diubah (gradasi 9px, fill 0,20, celah 6px); panel contoh result/base-map/ opsi-b region+tactical; font dynamic belum dikunci terpisah; plain tier §1D tetap BELUM ADA |
| 18 | Map rapat + wash basis | §1F divonis bagus 21:38: gain 0,72, kontur 250 alpha 0,52, pantai 0,62, mott 0,26, sungai scalerank ≤7; sigma/tex ikut §1E (1,8/1,0×), bukan 0,9/2,1×; urutan tint 0,85→0,595 sea 0,75→0,525 lalu B, jangan revert; wash politik basis 9px/0,20/6px, wash 0,12 + 32px/0,34 superseded |
| 19 | Road | §1G: region/tactical saja, putus-putus sepia, utama glow kuning pucat, sekunder tanpa glow, node kecil, rute skematik bukan klaim historis persis; layer alpha result/road/ |
| 20 | Font dynamic + label + pin | §1H diterapkan 21:52: dynamic ^0,18 tracking/halo ^0,09 fade 15%, prioritas tabrakan negara>kota besar>sungai/laut>cerita>tambahan; kelas negara/kota/geografi/event/sungai "R."/laut ombak sesuai angka §1H; bukit/pegunungan searah bentang; label danau kelas ada contoh BELUM dirender; pin tampil region 53/25/18 tactical 50/22/17 |
| 21 | Render dari sumber | §1I: render DEM+vector skala panel, bukan crop-zoom PNG world; plain tier §1D BELUM ADA, sumber luar repo dinyatakan; terrain base saja §1C, glyph tidak kembali |
