# Asset-manifest contract (03 ↔ 04, one shape)

Canonical home for the stage-03 asset manifest shape. Readers:
the `*/review-qc/scripts/*_check.py` gates in this stage and
stage 04 `shotplan_check.py`. Shared code: `asset_manifest.py`
(this folder) — classification and file verification live there
only, never copied per checker.

## The one shape

A plain JSON **list** of entries — the shape of the real
`*/result/MANIFEST.json` files. The legacy `{"items": [...]}`
wrapper is rejected by name; it is not a second accepted shape.

Two entry kinds share the list:

| Kind | Fields | Cited by |
|---|---|---|
| inventory (repo asset library) | `name`, `size`, `sha256`, `licence`, `status` (+ optional `source`, `old_name`) | `name` (path under the result dir) |
| selection (episode slot proof) | `id` (+ optional `slot_id`), `path`, `sha256`, `status`, `licence_status`, + the owning skill's domain fields | `id` / `slot_id` |

An entry is a selection entry iff it carries `id` or
`licence_status`. Domain fields (card_type, kind, token, route/QC,
surface, layer, element/font) are required and judged only on
selection entries; an inventory entry makes no domain claim, so the
domain check is NOT MEASURED for it, never passed by silence.

## Status classes

`status` is free text on inventory entries (it carries the verdict
record) and an enum on selection entries. `classify_status()` in
`asset_manifest.py` derives the one machine class:

- `locked` — verdict recorded (locked/terkunci, not negated:
  "not locked"/"belum kunci"/"belum terkunci"/"belum dikunci"/
  "tidak terkunci"/"not yet locked" are NOT locked — review
  Sonnet raw1-5 X2, vonis Skipper 2026-12-28 18:42 "Perbaiki";
  without a test/uji marker such text is `unclassified`).
- `test` — test/candidate material.
- `unselected` — text carries UNSELECTED: selection is **pending
  Skipper**. Reported as pending/HELD; never treated as locked,
  never decided by a checker. (256 of 370 repo entries at
  2026-12-25.)
- `episode-material` — materi per episode (still/data-sheets/rel
  hasil generate/cari per episode; text carries `episode-material`
  or `materi episode`/`materi/bukti episode`, lane A rescan P0-2
  2026-12-27). The model/rules are what gets locked; the material
  is not awaiting a selection verdict, so it is **not** HELD as
  pending selection and not counted `unselected`. It is not
  `locked` either: citing it at sheet stage warns (QC per asset
  still required), render requires locked/QC-pass recorded in the
  entry status. A leading test/locked verdict still wins over the
  material note ("test/locked — ...; UNSELECTED — materi/bukti
  episode" classifies test/locked, never unselected/HELD; the
  178 still entries so written were the audit 2026-12-27
  misclassification). Selection entries keep the LOCKED/TEST enum;
  episode-material is an inventory class.
- `superseded` — withdrawn/superseded entry (leading verdict,
  bracketed or not: `[SUPERSEDED … by locked model]` is
  superseded, never locked).
- `unclassified` — no verdict class in the text (74 of 370 at
  2026-12-25). Inventory reports it; citing it in a shot plan
  fails NOT MEASURED until a human classifies it.

Usage rules: render requires `locked`; `test` warns at sheet stage
and fails at render; `unselected` is HELD at sheet stage (pending
Skipper) and fails at render; `episode-material` warns at sheet
(not HELD) and fails at render without locked/QC-pass recorded;
`superseded` fails at any stage.

## Skema inventaris per beat (03 ↔ 04)

Canonical home for the per-beat raw-asset inventory field schema
(lane A rescan P0-1, 2026-12-27). The beat field itself is
`inventaris_aset` in the shot manifest (04 manifest-contract);
this section owns what each category entry must carry so the
inventory is machine-readable, not prose. Enforced by 04
`shotplan_check.py` (missing fields FAIL render, WARN sheet).

Every category folder under `03-raw-asset` (read from disk at
check time) gets exactly one entry per beat:

| Field | `dipakai` | `tidak-dipakai` |
|---|---|---|
| `status` | `dipakai` | `tidak-dipakai` |
| `ref` / `alasan` | `ref`: specific asset/ref (string or list) | `alasan`: non-empty reason |
| `trigger` | wajib: kata/beat pemicu pemakaian kategori ini | — |
| `ukuran` | wajib: `[w,h]` px at 1080p, or text (`fullscreen`, `50x61`, …) | — |
| `wash_state` | wajib: `wash` \| `non-wash` \| `tidak-relevan` | — |
| `palet` | wajib: palette/recipe the asset is rendered in (`palet-v4` for environment/map material; Rel categories declare `rel-terkunci-dikecualikan-palet-v4`, Rel is exempt from palet v4 — see rel-thumbnail/rel-timeline rules) | — |
| `zoom_frame_km` | wajib numerik km on map beats, equal to beat `frame_km`; absent/null off map beats | — |

Cross-checks: `environment` dipakai on a map beat must declare
`palet: palet-v4` (environment §1L) and `wash_state` matching the
beat `mask[]` (`wash` iff mask non-empty — wash only event/VO
area, never wash-all); beat content (peran/pasukan/furniture/
simbol) may not contradict `tidak-dipakai`; `pin-api` dipakai
FAILs (api dihapus semua, Skipper 2026-12-27). Sublayer
kota/label/jalan on kontinu beats: 04 manifest-contract.

## Georeferensi (panel, jalan, mask)

Entri gambar yang ditempel di panel peta mencatat koordinatnya:
`bbox [lon0,lat0,lon1,lat1]`, dan untuk mask wilayah juga
`proyeksi: mercator`. Gate 04, adapter 05, dan renderer menolak mask
tanpa keduanya, dan menolak bbox plan (panel/jalan) yang beda dari
bbox entri. 24 mask world 20261226 bertanda `proyeksi: robinson`:
arsip, tidak bisa dipakai di panel Mercator. Buat versi Mercator
dengan `environment/creator/scripts/buat_mask_panel.py`; field
`entri_manifest` di meta-nya siap disalin ke MANIFEST. (R-14,
2026-12-29)

## Licence

Selection entries: `licence_status` against the allowlist in
`asset_manifest.py`. Inventory entries: free-text `licence` mapped
onto the same allowlist by phrase; unresolved text (e.g. "verify
before reuse") is licence-pending — reported in inventory, fails
when the entry is selected/cited. Unlisted licences (BELUM,
unclear, NC-SA, all-rights-reserved…) fail. A recorded
"licence NOT verified" (scroll border clipart, compass, kartu
tokoh and family-tree references) is always licence-pending,
even when another part of the entry is OFL or own work; it never
passes by silence. Own/project generative work recorded as such
is `own-generated`; a provenance gap written in the entry
("prompt/model not recorded") stays on record but is not a
third-party licence question. Paradox game art passes only with
both recorded credits (fan source ck3db.com/eu4db.com + Paradox
Interactive credit), per the locked credit rule in
`flag/creator/flag-rules.md`. Free-text phrases match as whole
words/phrases, never as substrings inside other words (X1):
"limited editorial use" contains "mit" but is not MIT, "disc"
is not ISC, "absurd" is not BSD; such text stays pending/fail,
never `ok` by substring. One exception (R3, review Sonnet
ulang 2026-12-28): the GPL family matches by pattern
`(?<![a-z0-9])[al]?gpl` with no trailing word boundary, so
versioned variants ("GPLv3", "AGPLv3", "LGPLv2.1",
"GPLv2 only") FAIL, including mixed with an ok phrase
("own code, GPLv3" is fail, never ok). Fixture negatif in
banner-label and flag `review-qc/tests/run_fixtures.py`.

## File proof

`sha256` (+ `size` when declared) is verified against the file
under `--assets-dir`. A Git LFS pointer file is verified against
its `oid`/`size` — the pointer is the repo's stored form for large
assets and its oid is the object's sha256. Pointer/manifest
disagreement fails exactly like a bad hash.

## Checker modes

Default: `checker manifest.json slots.json --assets-dir DIR` —
slot coverage (a slot citing an `unselected` entry is HELD exit 2,
pending Skipper) plus file proof. Missing slots/assets-dir is
NOT MEASURED exit 2, never PASS.
`--inventory`: `checker manifest.json --assets-dir DIR --inventory`
— integrity of a whole library manifest, with pending counts
(unselected / unclassified / licence-pending) printed. Exit 0 means
integrity measured and clean; it does **not** select anything.
