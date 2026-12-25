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
| `efek[]` | `{jenis, kata_pemicu, durasi_detik, data}`; `kata_pemicu` exact substring of `vo`; uninstalled effect `jenis` carries `[BELUM ADA DI ENGINE]` |
| `teks_layar[]` | English viewer text only; no codes/status |
| `catatan` | production notes, codes, verification status |

Map beats (`peran: peta`) additionally: `zoom{jenis: kontinu|war|micro, dari, ke,
gerak: zoom-in|zoom-out|pan|tahan, kata_pemicu}` (all mandatory,
trigger a word/phrase in the beat VO), `pusat`, `alasan_zoom`,
`kanvas{id, frame_km}` + `frame_km` (must be equal) when a canvas is
named, `alasan_zoom`, `durasi_detik`, and `alasan_peta_lama` when a
map panel runs over 6 s. `zoom.jenis: region|tactical` is invalid —
superseded categories. War = 350 km, micro = 20 km frame.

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
