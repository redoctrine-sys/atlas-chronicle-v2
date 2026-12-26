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

- `locked` — verdict recorded (locked/terkunci, not negated).
- `test` — test/candidate material.
- `unselected` — text carries UNSELECTED: selection is **pending
  Skipper**. Reported as pending/HELD; never treated as locked,
  never decided by a checker. (256 of 370 repo entries at
  2026-12-25.)
- `superseded` — withdrawn/superseded entry (leading verdict,
  bracketed or not: `[SUPERSEDED … by locked model]` is
  superseded, never locked).
- `unclassified` — no verdict class in the text (74 of 370 at
  2026-12-25). Inventory reports it; citing it in a shot plan
  fails NOT MEASURED until a human classifies it.

Usage rules: render requires `locked`; `test` warns at sheet stage
and fails at render; `unselected` is HELD at sheet stage (pending
Skipper) and fails at render; `superseded` fails at any stage.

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
`flag/creator/flag-rules.md`.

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
