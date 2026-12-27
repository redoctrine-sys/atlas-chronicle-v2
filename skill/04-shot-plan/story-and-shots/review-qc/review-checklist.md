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
vonis_fullscreen, items 15–21, and the [TEST] parts of 17/22/24
WARN/manual only until Skipper locks them. What holds the gate
is locked rules and data integrity (coverage, fallback = 0,
asset status from the stage-03 manifest, zoom trigger words in
VO, `jangkar_lokasi` §1B, `furniture[]` §1A item 23, mask gate +
composite base §1D item 25, still/data lag ≤1 s ST-37 item 17, inventaris raw asset keseluruhan per beat item 26). Effect trigger words,
`teks_layar` codes, and `frame_km`
mismatch WARN only [TEST] — see items 3, 4, 8.
No numeric score: no rubric is locked.

| # | Item | Runner | Pass condition |
|---|---|---|---|
| 1 | Header + coverage | script | `naskah_sha256` present, beats > 0, every `baris_wajib` line covered (explicit merges), no duplicate `kode` |
| 2 | Raw-asset dependency | script | every beat has `aset_ref` or named `celah_aset`; fallback = 0; multi-image unit without `potong_kata` WARNs [TEST] |
| 3 | Role + trigger | script | `peran` in peta/still/data/rel; every `kata_pemicu` exact substring of beat VO (effect trigger mismatch WARNs [TEST]; zoom trigger mismatch FAILs); no `[BELUM ADA DI ENGINE]` effect in a render-bound plan |
| 4 | Zoom | script | no region/tactical category; kontinu/war(350)/micro(20); `zoom.kata_pemicu` in VO, except `gerak: tahan` may omit it (declared trigger still checked) and requires `dari == ke`; `frame_km` vs `kanvas.frame_km` mismatch WARNs [TEST] |
| 5 | Empty map [TEST figures] | script | longest empty gap from `efek[].mulai` (head/interior/tail) >6 s without `alasan_peta_lama`, >3 s: WARN (principle locked, figures test; unknown efek / untimed troops/pop-up do not fill it); same frame two beats running WARNs. Detail item 22 |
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
| 16 | Labels [LOCKED §1M + TEST] | script + MANUAL | label power/city/river boleh tampil saat zoom per hierarki §1A/§1H (highlight di wash, label bukan highlight; environment §1M LOCKED Skipper 2026-12-27 15:55); additional place label di luar tiga kelas itu spoken this/next beat or hidden [TEST] (locked region/city/river/sea hierarchy never hidden); label hold vs recorded reading-floor formula (`label_baca.rumus`: beegnyc `words/3+1` or agent-video-editor `max(1.5; words×0.33+0.5)`, never averaged) reported; zoom overlapping a new label's hold WARNs |
| 17 | Sync tolerance per kind | script | one table (shot-rules): cut `lag_cut_detik` +0.3…+0.8 s after VO onset WARN outside [TEST]; efek/panel entry −0.5…+0.6 s of trigger word, content ≤1 s after entering WARN [TEST]; still/data beat lag judged by ST-37 row only: −0.5…+1 s passes, >1 s or <−0.5 s FAIL, missing/non-numeric HELD at render [LOCKED still ST-37]; 05 visual-onset 0–300 ms/max 1 s is a different quantity, owned by 05 sync-rules, not re-measured here |
| 18 | Pacing distribution [TEST] | script | per block INFO: median beat, longest hold, beat count, longest no-new-information run (>45 s flagged with codes), 3 same-role near-equal (±10%) beats WARN; film ASL ≈4–5 s [Cutting 2011, study] printed as labelled reference; no score, no target |
| 19 | Mute / freeze / small-screen [TEST] | MANUAL | sheet read muted (cause→effect legible from frames alone), one frozen frame per map segment (hierarchy + label legible), labels checked at small size; findings listed per frame, verdict remains Skipper's |
| 20 | Data-motion congruence [TEST] | MANUAL | frozen mid-transition frame reads as true data or is labelled schematic/moving; rescale separated from value change; no mark reused for another party silently |
| 21 | Transition grammar [TEST] | MANUAL | non-Rel joins follow the episode `grammar_sambungan` table; deletion test sampled on joins flagged decorative; Rel joins exempt (locked) |
| 22 | Internal visual beats [TEST 2026-12-26 Opus A1/A5/A6] | script | every `efek[]` records `mulai` in [0, durasi), `target`, `redup[]` (`[]` = none), `keadaan_akhir`, ordered by `mulai`; mode derived from `jenis` (typed `mode_gerak` disagreeing WARNs, unlisted jenis NOT MEASURED); longest empty gap per map beat/block reported in seconds, >3 s / >6 s without `alasan_peta_lama` WARN (item 5); internal spacing 1.5–3 s reported, not gated. Missing fields WARN, gate not held |
| 23 | Jangkar + furniture [LOCKED §1B/§1A] | script | every map beat names `jangkar_lokasi{nama, jenis, cara_baca}` in §1B vocabulary, real geographic `nama`, labelled anchor with its label declared (kota/wilayah/sungai/laut/danau/pegunungan label furniture, lane D2), inset anchor with declared temporary inset (missing/placeholder/unlabelled FAIL); `furniture[]` undeclared HELDs render (WARN sheet), unknown name / non-list / `scale-bar` (removed 2026-12-26) FAIL, furniture matched to beat content: banner cloth kontinu needs `pasukan[]` (cloth+troop-block FAIL, cloth+pasukan[] pass), banner-nama needs a name text, leader shield war/micro needs `pasukan[]` (required only for leader-variant party), pasukan[] kontinu without banner cloth / war-micro without pasukan furniture FAIL, kontak war/micro without `contact` mark (or mark without kontak) FAIL, contact on kontinu WARN [TEST pending Skipper], furniture `[]` FAIL (subtitle; border missing WARN), singleton duplicate / conflicting sifat FAIL; banner war/micro, pasukan/shield outside war/micro, inset outside war/micro (temporary §1B anchor inset passes), inset/legend without `sifat`, permanent inset/legend, kompas war/micro, date card outside war/micro, year on war/micro FAIL; numeric zoom bands [TEST] |
| 25 | Mask + base [LOCKED §1D] | script | map beat declares `negara_vo[]`/`mask[]`: mask outside VO-named polities FAIL (alias table, `tier_render.check_mask_gate`), `negara_vo` without alias evidence in the beat VO FAIL (lane D2, was WARN), unknown polity FAIL, duplicate entries FAIL, mask without `negara_vo` FAIL, either field missing HELD render (WARN sheet); `jenis_base` komposit/polos on kontinu: composite HELD sheet / FAIL render, undeclared HELD render, known composite PNG declared polos FAIL, polos without asset-manifest evidence FAIL; plain tiers BELUM ADA, never passed silently; `resep_base` bila ada wajib `palet-v4` (environment §1L LOCKED 2026-12-27), resep lama opsi-b/plain-tier/sea biru 172,199,217 FAIL; beat ber-wash/mask wajib deklarasi_warna.wash=[{negara,rgb}] per negara mask, kosong/bukan rgb/ΔE CIE76 pigmen <35 terhadap ramp darat/sea/inti sungai v4 FAIL (environment §1M LOCKED 2026-12-27 15:55, satu modul wash_warna.py gate 04+08; Abbasid 45,105,185 PASS). Render-stage PASS writes hash-bound bukti (`--tulis-bukti`); block_engine full render ep2+ and preflight `--final` verify it (`--cek-bukti`) |
| 24 | Fungsi kalimat [TEST 2026-12-26 Opus A4] | script | non-rel beat `fungsi_kalimat` in closed vocabulary, visual matches the shot-rules table (di-mana→peta, siapa→kartu tokoh/pop-up, keluarga→data/relasi, angka→data/klaim-banding, sebab-akibat→data/rantai, dampak→still, peristiwa→data/peristiwa) or deviation records `alasan_visual`; data beat `keluarga_data` in the five families. Missing/mismatch WARNs, gate not held |
| 26 | Inventaris raw asset [LOCKED Skipper 2026-12-27 14:19] | script | every beat `inventaris_aset` covers every category folder really in `03-raw-asset` (checker reads `SKILL.md` dirs at check time, 18 at 2026-12-27; new folder auto-required, unknown/stale FAIL): dipakai+ref spesifik or tidak-dipakai+alasan (singkat boleh, hilang tidak); missing/empty/category missing/no-ref/no-reason FAIL sheet+render; content contradiction FAIL (peran/pasukan/furniture/simbol vs tidak-dipakai, rel beat needs rel-timeline/thumbnail); kontinu map beat environment sublayer{kota,label,jalan} each dipakai+ref/tidak-dipakai+alasan (missing FAIL), furniture road/label/city-pin forces sublayer jalan/label/kota dipakai (§1G/§1H); pin-api dipakai FAIL (api dihapus); bukti binds category list, folder change stales proof |

The agent does not judge taste: numbers and coverage are agent
evidence; whether a sheet works is Skipper's eye.
