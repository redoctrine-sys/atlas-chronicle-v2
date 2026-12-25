# Gate G-SHOT — shot-plan review checklist

Automatic items run by `scripts/shotplan_check.py --manifest
<block.json> [--stage sheet|render] [--script f] [--vo-manifest f]
[--asset-manifest f]` (exit 1 FAIL, 2 HELD for recorded asset gap /
pending Rel item 5, 0 PASS; cross-checks without their input file
are NOT MEASURED, never silent PASS; report counts beats/assets/
transitions examined). G-SHOT never passes in full while manual
items are open, even when every automatic item passes. Run before
contact sheets and again before render, together with the stale-asset
check over all assets and the Rel checklist over all transitions.
[TEST] items do not hold G-SHOT: potong_kata, pop-up placement,
vonis_fullscreen, and items 15–21 WARN/manual only until Skipper
locks them. What holds the gate
is locked rules and data integrity (coverage, fallback = 0,
asset status from the stage-03 manifest, zoom trigger words in
VO). Effect trigger words, `teks_layar` codes, and `frame_km`
mismatch WARN only [TEST] — see items 3, 4, 8.
No numeric score: no rubric is locked.

| # | Item | Runner | Pass condition |
|---|---|---|---|
| 1 | Header + coverage | script | `naskah_sha256` present, beats > 0, every `baris_wajib` line covered (explicit merges), no duplicate `kode` |
| 2 | Raw-asset dependency | script | every beat has `aset_ref` or named `celah_aset`; fallback = 0; multi-image unit without `potong_kata` WARNs [TEST] |
| 3 | Role + trigger | script | `peran` in peta/still/data/rel; every `kata_pemicu` exact substring of beat VO (effect trigger mismatch WARNs [TEST]; zoom trigger mismatch FAILs); no `[BELUM ADA DI ENGINE]` effect in a render-bound plan |
| 4 | Zoom | script | no region/tactical category; kontinu/war(350)/micro(20); `frame_km` vs `kanvas.frame_km` mismatch WARNs [TEST] |
| 5 | Empty map [TEST figures] | script | map >6 s with <2 triggered actions and no `alasan_peta_lama`, >3 s without action, same frame two beats running: WARN (principle locked, figures test) |
| 6 | Still status | script | status read from stage-03 asset manifest `items[]`, never the beat's declaration; render requires `locked`, withdrawn/candidate FAIL; pop-up fullscreen without `vonis_fullscreen` WARNs [TEST] |
| 7 | Troops | script | every listed party moves or makes contact that beat; idle+no-contact parties removed from drawing and legend |
| 8 | On-screen text | script | English viewer text; panel codes/status in `teks_layar` WARN [TEST] |
| 9 | Rel checklist | script + MANUAL | five inputs recorded; item 5 conflict = HELD + `pending_skipper` (neutral pending, not decided; note stage 07 records WARN — alignment pending Skipper), destination `peta_jenis` honest — **pending Skipper's verdict, never decided by the gate**; JN silence only on the episode-head list |
| 10 | Asset freshness | MANUAL/script (03) | stale-asset check over all referenced assets against the one locked-asset manifest; folder name is not proof of lock |
| 11 | Contact sheet verdict [TEST frame claim] | HUMAN | sheets judged one by one by Skipper; unjudged = not locked; frame claim test per frame (named parties visibly present, contact visible) |
| 12 | Motion thesis / effects [TEST] | MANUAL | per-block thesis, effect purpose classes (decoration needs written reason), same concept two blocks running warned, act motion budget; beegnyc items trial only. Does not hold G-SHOT pending Skipper's verdict |
| 13 | Hybrid ratios / cut-scene [TEST] | MANUAL | still/keymap ratios and Blok-4 cut rules reported as test targets, not fail gates |
| 14 | Script-version sync | MANUAL | on script change: Rel block list, descriptions, plant/payoff, JN list, trigger words, panels remapped; sha256 mismatch voids locked descriptions |
| 15 | Join reasons [TEST] | script | every non-Rel `transisi_masuk.alasan` in {info-baru, ikut-gerak, orientasi, napas}; missing/free-text WARNs with beat codes; eye-anchor jump across frame without orientasi WARNs |
| 16 | Labels [TEST] | script + MANUAL | additional place label spoken this/next beat or hidden (locked region/city/river/sea hierarchy never hidden); label hold vs recorded reading-floor formula (`label_baca.rumus`: beegnyc `words/3+1` or agent-video-editor `max(1.5; words×0.33+0.5)`, never averaged) reported; zoom overlapping a new label's hold WARNs |
| 17 | Graphic lag [TEST] | script | panel/effect entry vs trigger word: >0.5 s early, content >1 s late, element >0.6 s after its word WARN with measured lag |
| 18 | Pacing distribution [TEST] | script | per block INFO: median beat, longest hold, beat count, longest no-new-information run (>45 s flagged with codes), 3 same-role near-equal (±10%) beats WARN; film ASL ≈4–5 s [Cutting 2011, study] printed as labelled reference; no score, no target |
| 19 | Mute / freeze / small-screen [TEST] | MANUAL | sheet read muted (cause→effect legible from frames alone), one frozen frame per map segment (hierarchy + label legible), labels checked at small size; findings listed per frame, verdict remains Skipper's |
| 20 | Data-motion congruence [TEST] | MANUAL | frozen mid-transition frame reads as true data or is labelled schematic/moving; rescale separated from value change; no mark reused for another party silently |
| 21 | Transition grammar [TEST] | MANUAL | non-Rel joins follow the episode `grammar_sambungan` table; deletion test sampled on joins flagged decorative; Rel joins exempt (locked) |

The agent does not judge taste: numbers and coverage are agent
evidence; whether a sheet works is Skipper's eye.
