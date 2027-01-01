# Output contract — bgm-sfx-creator

The exact shapes this skill hands to assembly. Rules live in
`../audio-rules.md`; this file is only format.

## 1. Decision document `bgm-sfx-<slug>.md`

```text
# BGM/SFX: <production title>
Case: <K1-K7 / documentary / stickman>  ·  Target duration: <s/min>
Script/beat source: <file name>

## Gate 0 decision
Bed: needed / not — <case reason>
SFX: needed / not — <case reason>
Silence: <designed HENING cues, or none>

## Cue list
| # | Anchor | Beat trigger | Kind | Sound description | Asset |
|---|---|---|---|---|---|
| C01 | PA05a | first lightning flash in frame | SFX | one distant thunder roll, no rain | sfx-thunder |
| C02 | JN1 | act-boundary summary ends | HENING | bed + SFX drop, VO stops 3 s | — |

## Bed map per act (in / rise / fall / out, anchored to line IDs)
| Act | Track | in | rise | fall | out | Source | Licence | Content ID |
|---|---|---|---|---|---|---|---|---|
| I | <track> | B1-01 | B2-03 | B3-10 | B4-01 | Incompetech | CC-BY-4.0 | unmarked |

## Gate results
G-AUDIO-A: PASS (CANDIDATE) / FAIL — <open items>
G-AUDIO-B: PASS (USABLE) / FAIL / not yet run — <open items>
Listening test (G-HUMAN): <date, result, Skipper's notes>
Status: CANDIDATE / USABLE / BLOCKED
```

Anchors are script line IDs + offset; seconds are computed by
assembly from measured VO onsets into `sfx_cues.json`, never written
in the cue list. Handover to assembly is decision document +
`cues.json` + manifest entries; assembly keeps each cue id
asal in `sfx_cues.json` field `cue_id`, row `id` is a unique
instance id per momen (`<cue_id>@<segment>:<frame>`, jenis
yang sama sah berulang antar momen/segmen — integrasi paket
1 2026-12-28). Scope (all cues vs key moments only)
is [TEST pending Skipper] — 07 assembly rules currently state key
moments; this contract does not settle it. Either way every
`sfx_cues.json` row must carry a cue id from `cues.json` and a
readable time, or `cue_check.py` FAILs it as NOT MEASURED.

## 2. `cues.json` (checked by `../scripts/cue_check.py`)

JSON list, one object per cue:

```json
[
  {"id": "C01", "anchor": "PA05a", "trigger": "first lightning flash",
   "kind": "SFX", "description": "one distant thunder roll, no rain",
   "asset_id": "sfx-thunder", "marker_word": "lightning",
   "family": "impact"},
  {"id": "C02", "anchor": "JN1", "trigger": "act-boundary summary ends",
   "kind": "HENING", "description": "bed and SFX drop, VO stops",
   "duration_s": 3},
  {"id": "C03", "anchor": "B2-03+0.4", "trigger": "map zoom starts",
   "kind": "SFX", "description": "soft whoosh, long movement",
   "empty_reason": "not yet searched"}
]
```

- `id`: unique cue id (C01…), stable across revisions.
- `anchor`: line ID (`PA05a`, `B1-01`, `JN1`) + optional offset
  (`+0.4`). A `seconds` field FAILs.
- `kind`: `SFX` | `BED` | `HENING`. `HENING` requires `duration_s > 0`.
- `asset_id`: the credit-manifest entry id chosen for this cue, or
  `empty_reason` saying why none is chosen yet (SFX/BED cues only;
  exactly the link assembly and the ledger audit follow).
  `cue_check.py --manifest credits-manifest.json` FAILs an
  `asset_id` with no `aset[].id` entry; without `--manifest` the
  link is READ, not checked.
- `marker_word`: optional; the VO word this SFX marks (see the
  ±0.15 s rule, status pending Skipper).
- `family`: optional SFX family (`impact`, `whoosh`, …); impact
  density is counted from this field, never from description text.
- `jenis_sfx`: optional bridge key (paket 1 Lane C 2026-12-28):
  the 05 renderer deklarasi `cue_sfx[] {detik lokal, jenis,
  momen}` jenis this cue answers (e.g. `zoom-peta`, `wash-sapu`,
  `marker-titik`). Assembly 07 `jembatan_cue_sfx.py` maps
  segment onset + detik lokal through this field to cue
  `id`/`asset_id`; a jenis with no cue here is refused, never
  invented. `gain_db` optional, band -18..-14 dB (default -16).

## 2b. `sfx_cues.json` (assembly output, checked by cue_check)

`{"fps": 24, "cues": [{"id", "cue_id", "frame", "detik", "jenis",
"momen", "asset_id", "gain_db", "kind": "SFX", "segment"}]}` —
fps wajib 24 ep2+ (vonis 1; fps30 refused), frame consistent
with detik at that fps, `id` instance unik per momen, `cue_id`
id asal cues.json, identical cue_id <3 frame @24 merged by
the bridge. Validated `cue_check.py --cues
cues.json --onsets sfx_cues.json`.

## 3. Bed map

Per act, one track, four anchored points: `in` (first block of the
act), `rise`, `fall`, `out` — each a line ID, in the decision
document table above. Assembly turns them into seconds and fades.

## 4. Credit-manifest entries

One `credits-manifest/1` entry per asset (schema home:
story-and-shots): `id`, `jenis` (`musik`/`sfx`/…), `nama`, `sumber`,
`lisensi`, `lisensi_url`, `atribusi` (exact text), `dipakai_di`,
`status: jelas`, and in `catatan` until the schema decision lands
[TEST pending Skipper]: `file=<relative/path under assets-dir>` and
`sha256=<64hex>`. The decision document references entries by `id`;
if they disagree, the manifest is fixed first, then the document.

## 5. Peta suara per blok (`peta-suara/1`) [TEST]

Satu JSON per blok, dibaca `07-assembly/.../campur_suara.py`. Ditulis
dari tabel narasi yang terkunci, sebelum mencari lagu.

```json
{"skema": "peta-suara/1", "blok": "B5",
 "adegan": [
  {"id": "A07", "baris": [14], "dari": "B5-06", "sampai": "B5-06@canal",
   "emosi": "berat", "kekuatan": 4}],
 "musik": [], "ambience": [], "sfx": [], "hening": []}
```

- Bentuk lengkap tiap isyarat ada di kepala `campur_suara.py`.
- Jangkar selalu baris atau kata, tidak pernah detik: `B5-06`,
  `B5-06@water`, `B5-06@water#2` (kemunculan kedua), `B5-02@spared.akhir`,
  `B5-06@akhir+0.2`, `BLOK`, `BLOK@akhir`. Kata yang muncul dua kali
  tanpa `#n` ditolak.
- Tiap baris tabel narasi masuk satu adegan. Adegan tanpa musik menulis
  sebabnya di `tanpa_musik`.
- `hening` di peta = musik berhenti sementara narator tetap bicara dan
  suara ruang, bila dipakai, tetap ada. Ini bukan cue `HENING` di bagian 1, yang juga
  menghentikan narator; aturan tempatnya (batas babak dan pukulan
  terberat) tidak berubah.
- Room tone / suara tempat tidak wajib [disetujui pemilik 2027-01-01];
  rekaman suara ruang asli, bila dipakai, wajib berlisensi. FINAL tanpa
  rekaman itu [Skipper 2026-12-30:
  suara ruang buatan mesin "Buang"; lalu "A" = musik menutup celah]:
  setiap jeda 0,5 detik atau lebih tanpa narator harus berisi musik.
  Di rentang `hening`, musik tidak dimatikan tetapi diturunkan lewat
  `lengkung` sampai paling sedikit 25 LU di bawah narator (tetap di
  atas -80 dBFS). Larangan hening digital tidak berubah.
- `lengkung`: [{"titik": <jangkar>, "lu": <angka>}], naik turun panjang
  terhadap `bawah_vo_lu`; beri jarak beberapa detik antar titik.
- `masuk_s` bawaan 2, `keluar_s` bawaan 3, `halus_s` bawaan 3 (naikkan
  bila `suara_check.py` menyebut volume bergerak terlalu cepat). `sfx` wajib punya `pemicu`.
- `selaras`: {"detik_lagu": 163.9, "titik": <jangkar>} menggantikan
  `dari_s`: detik itu di lagu jatuh tepat di jangkar. Dipakai supaya
  puncak atau akhir lagu tetap kena ceritanya walau durasi adegan
  berubah.
- `kekuatan` 0 (hening) sampai 5 (puncak). Beri paling banyak dua
  puncak 5 per blok, dan hening tepat sebelum atau pada kalimat terberat.
- `ambience` boleh kosong (bawaan). Bila diisi, berkasnya harus ada. `ruang_tone` buatan mesin hanya
  untuk UJI.
