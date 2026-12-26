# Shot-manifest contract

One JSON per block is the source of truth; tables are generated.
Field names keep their v1 Indonesian spellings so existing beat data
stays readable.

## Header (per block file)

| Field | Meaning |
|---|---|
| `blok` | block code |
| `naskah_sha256` | sha256 of the locked script this plan was built from; a mismatch voids locked Rel descriptions |
| `vo_manifest` | path/id of the G-VO-passed `vo-manifest.json` (timing ruler); stage-02 shape `unit[].id_baris` + `teks_kanon` |
| `aset_manifest` | path/id of the stage-03 asset manifest; plain list per `03-raw-asset/asset-manifest-contract.md` (inventory `name`/`status` or selection `id`/`status`), the only source of asset status class |
| `baris_wajib[]` | every VO line code this block must cover (orphan check) |
| `jn_hening[]` | JN codes allowed 3 s silence (act boundary / heaviest) |
| `rel_checklist` | five inputs background/rel/script/still/map, each `pass|fail|pending`; item 5 conflict recorded HELD + `pending_skipper: true` (see rules) |
| `grammar_sambungan` | optional [TEST 2026-12-25]: non-Rel join kind → device → duration, one device per join kind per episode; Rel joins exempt (locked) |

## Beat (mandatory)

| Field | Meaning |
|---|---|
| `kode` | unique beat code |
| `baris[]` | VO line codes covered (explicit merges) |
| `vo` | exact locked-script text of the beat |
| `peran` | `peta\|still\|data\|rel` |
| `aset_ref` | raw-asset manifest reference(s) this beat depends on; `null` only with `celah_aset` naming the gap |
| `efek[]` | `{jenis, kata_pemicu, durasi_detik, data, mulai, target, redup[], keadaan_akhir}`; `kata_pemicu` exact substring of `vo`; uninstalled effect `jenis` carries `[BELUM ADA DI ENGINE]`. Internal-beat fields [TEST 2026-12-26 Opus A1/A5, WARN item 22]: `mulai` seconds from beat start in [0, `durasi_detik`), entries ordered by `mulai`; `target` what it acts on; `redup[]` names dimmed (`[]` = none, explicit); `keadaan_akhir` state left behind. Motion mode is derived from `jenis` by the checker (stepped: route-draw/arrow-grow/leader-grow/highlight/dim/container-fill/label-stagger/pin-drop/contact-pop/hatch-grow/counter; kontinu: wash-reveal/border-morph/merge/trail-fade), never typed — a typed `mode_gerak` disagreeing with the derived mode WARNs, an unlisted `jenis` is NOT MEASURED |
| `teks_layar[]` | English viewer text only; no codes/status |
| `catatan` | production notes, codes, verification status |

Map beats (`peran: peta`) additionally: `zoom{jenis: kontinu|war|micro, dari, ke,
gerak: zoom-in|zoom-out|pan|tahan, kata_pemicu}` (`kata_pemicu`
mandatory except `gerak: tahan` — camera holds, no landing word
[2026-12-26 Opus A2], and requires `dari == ke` (a hold does not
move); a declared trigger must be a word/phrase in
the beat VO), `pusat`, `alasan_zoom`,
`kanvas{id, frame_km}` + `frame_km` (must be equal) when a canvas is
named, `alasan_zoom`, `durasi_detik`, and `alasan_peta_lama` when the
longest empty gap (below) runs over 6 s. `zoom.jenis: region|tactical` is invalid —
superseded categories. War = 350 km, micro = 20 km frame.

Map beats also carry, checked by G-SHOT item 23:

- `jangkar_lokasi{nama, jenis, cara_baca}` [LOCKED environment §1B
  2026-12-26 13:48; missing/empty/invalid FAILs]: `jenis` in
  `laut|sungai|pegunungan|danau|garis-pantai|kota-berlabel|wilayah-berlabel|inset`,
  `cara_baca` in `berlabel|bentuk` (`kota-berlabel`,
  `wilayah-berlabel`, `inset` require `berlabel` — the label/inset
  is the anchor). `nama` must be a real geographic name (no
  `-`/placeholder); a labelled city/territory anchor needs its
  label declared (`label-kota`/`label-wilayah` in `furniture[]`,
  or `label_baca`/`teks_layar` naming it); an inset anchor needs a
  declared temporary inset in `furniture[]`.
- `furniture[]` [behaviour LOCKED environment §1A 2026-12-26 13:46;
  gate tightened 2026-12-26 Opus pre-render review, Skipper
  approved]: entries are names from
  `banner|banner-nama|pasukan|shield|inset|legend|kompas|label-wilayah|label-kota|tahun|kartu-tanggal|subtitle|border|contact|city-pin|pin-api`,
  or `{jenis, sifat: sementara|permanen}` (inset/legend must use
  this form). Undeclared on a map beat HELDs at render (WARN at
  sheet); non-list/bad entry and unknown names FAIL; `scale-bar`
  FAILs (removed, Skipper 2026-12-26 "scale ga perlu"). FAILs:
  banner on war/micro or non-map, banner together with troop block
  (`furniture` pasukan or beat `pasukan[]`), pasukan/shield
  furniture outside war/micro, inset outside war/micro (a declared
  temporary inset as the §1B anchor passes also on kontinu),
  inset/legend without `sifat`, permanent inset/legend (legend
  permanent on kontinu included), kompas on war/micro or non-map
  (world zoom only, then fade; sketch compass locked 2026-12-26),
  contact outside war/micro, `kartu-tanggal` outside war/micro,
  `tahun` on war/micro. Numeric zoom bands stay [TEST] in §1A.
  `furniture[]` may be declared on non-map beats, checked the same.
- `negara_vo[]` + `mask[]` [LOCKED environment §1D mask gate]:
  polities named in this beat's VO, and polities whose
  wash/border/label is drawn. Mask outside `negara_vo` FAILs
  (`tier_render.check_mask_gate`, alias table of the 18 locked
  Baghdad parties there); mask drawn without `negara_vo` FAILs;
  both undeclared HELDs at render (WARN sheet); a `negara_vo` entry
  the alias table cannot evidence in the VO WARNs. Unknown polity
  in `mask[]` FAILs (unverifiable wash).
- `jenis_base: komposit|polos` [LOCKED environment §1D]: on
  continuous-zoom beats, from the beat or the asset-manifest entry
  (manifest wins; known locked world PNGs are komposit, declaring
  them polos FAILs). Composite HELDs a zoom sheet and FAILs
  render; undeclared HELDs at render. Plain base tiers are BELUM
  ADA — the gate refuses honestly, it never reads the [LOCKED]
  composite PNG as a render base.

Longest empty gap (jeda kosong terpanjang) [TEST 2026-12-26 Opus
A6, item 22]: generated by the checker from timed known internal
beats on map beats (head 0→first, interior, tail
last→`durasi_detik`), reported in seconds per beat/block, never
typed. >3 s WARNs, >6 s without `alasan_peta_lama` WARNs. Unknown
`efek.jenis`, untimed acting troops and untimed pop-up do not fill
the gap; a troop party/pop-up with numeric `mulai` counts.

Every non-rel beat: `fungsi_kalimat` [TEST 2026-12-26 Opus A4,
item 24] in `di-mana-ke-mana|siapa|hubungan-keluarga|angka-diperselisihkan|sebab-akibat|dampak-manusia|peristiwa`,
checked against the visual-choice table in shot-rules (deviation
records `alasan_visual`); data beats also `keluarga_data` in
`tokoh|peristiwa|klaim-banding|relasi|rantai` (five families, 03
data-sheets). Missing/mismatch WARNs, never holds the gate.

Sync fields (one tolerance table per kind in shot-rules, item 17):
`lag_cut_detik` cut vs VO onset [TEST +0.3…+0.8 s, WARN];
effect/panel `lag_detik` entry vs trigger word [TEST −0.5…+0.6 s,
WARN], effect `konten_lag_detik` ≤1 s [TEST, WARN]; still/data
beat `lag_detik` is judged by the ST-37 row only (≤1 s passes,
>1 s FAILs [LOCKED still ST-37], missing/non-numeric HELDs at
render — never an INFO pass, and never also WARNed by the
efek/panel row).
Filler: `creator/scripts/isi_field_shotplan.py` derives derivable
fields from data already in the manifest (fungsi/keluarga,
negara_vo alias scan, jangkar from pusat+label, jenis_base from
asset manifest) and reports the rest BELUM TERISI; timing fields
are never invented.

Still beats: `still{file, asal_popup}`. Asset status class is read
from the stage-03 asset manifest list for the beat's `aset_ref`,
never from a status typed into the beat: render requires `locked`;
`withdrawn`/`superseded` fail at any stage, `candidate`/`TEST` fail
at render, `UNSELECTED` is HELD at sheet stage (selection pending
Skipper) and fails at render, unclassified fails NOT MEASURED. `vonis_fullscreen` when a pop-up-origin asset is used
fullscreen [TEST: missing verdict WARNs, does not hold the gate].
Pop-ups live on map beats only [TEST: WARN]: `popup{aset_ref, kata_pemicu}`.
Every beat: `durasi_detik` > 0, `fallback` integer 0, optional
`jeda[]{jenis, detik, sumber}` (VO gaps owned by stage 02, referenced
not re-owned), `lag_detik`, `tag` (VO line tag). Rel beats:
`hening_detik` only for codes in header `jn_hening[]`.
Images: `gambar[]{aset_ref, sha256, potong_kata}`; duplicate sha256
across beats fails without `echo_of` (declared prologue echo).
Multi-image units carry `potong_kata` (a word in the beat VO)
[TEST: missing or non-VO `potong_kata` WARNs, does not hold the
gate until Skipper locks it].
Field mapping to 07/08: `kode`→`id`, `vo`→`teks_kanon`,
`fallback`→`fallback_tier` (0 = no fallback).

Troop beats: `pasukan[]{pihak, gerak|kontak}` — a listed party with
neither motion nor contact that beat must not be drawn or legended;
the gate fails it so the plan removes it.

Rel beats: `peta_jenis` records the honest destination frame kind
(`peta|still|data`).

Fallback: `fallback` integer 0 mandatory per beat. A recorded asset
gap `celah_aset{aset, alasan, keputusan_fallback}` makes the plan
DRAFT/HELD, not sheet/render ready.

Optional [TEST] fields from the motion-thesis integration:
`transisi_masuk{jenis, hubungan, alasan}`, per effect `kelas_tujuan`,
`kaitan_tesis`, `alasan_dekorasi` (decoration class only), per block
`tesis_gerak`, `konsep_blok`, `anggaran_gerak{kelas, alasan}`.
Missing on old data = reported finding, not retro-faked.

Optional [TEST 2026-12-25] fields (G-SHOT 15–18 WARN only):
`transisi_masuk.alasan` closed vocabulary
`info-baru|ikut-gerak|orientasi|napas` (non-Rel beats; missing or
free-text WARNs), `jangkar_mata{dari,ke}` screen regions,
`pertanyaan_peta` on the first beat of a consecutive map segment,
`label_baca{teks, rumus: beegnyc|agent-video-editor, lantai_detik,
tahan_detik?, baru?, mulai_detik?}` and `zoom.selesai_detik?`
(both seconds from beat start; overlap is measured only when both
are recorded, otherwise NOT MEASURED) (`teks` = place name as spoken; `baru: true`
marks a newly appearing label whose reading hold must not overlap a
zoom move), beat/effect `lag_detik` (signed seconds vs trigger word:
negative = enters early) and effect `konten_lag_detik` (seconds from
entering to carrying content). Pacing distribution figures are
generated by the checker from `durasi_detik`/roles/effects/labels/
actors, never typed into the manifest.

## Legacy schema-2

The pilot `shot_plan.json` schema-2 contract (`format:
"map-timeline"`, per-shot `event`/`mt` fields) is archive for episode
1 and is not extended; new blocks use this contract. v1 lint scripts
(`rencana_cek.py`, `validasi_rencana_episode.py`,
`bangun_rencana_segmen.py`) are not copied; `review-qc/scripts/
shotplan_check.py` is the v2 gate for this contract.
