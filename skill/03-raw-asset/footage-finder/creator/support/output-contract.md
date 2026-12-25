# Output contract — footage-finder

## Decision document `footage-<slug>.md`

Header: project, allowlist reference, format spec, shot-list source
+ locked status. Then three tables and the gate block:

```text
## Per-shot decision
| Shot | Asset type | Search spec | klaim_narasi | bukti_terlihat | Medium | Candidates | Selected | Backup | File | Licence |
## Rejections
| Candidate | Source | Code | Reason |
## Gap report
| Shot | Ladder rung | Strategy | Reason |
## Gate status
G-FOOTAGE: PASS / PASS WITH GAPS (n) / NOT YET — note
Relevance per shot checked and signed: <name/role> — <date>
Assets appearing >=3 (display budget): <asset -> shots + exception / none>
```

`klaim_narasi` and `bukti_terlihat` are mandatory per shot; an empty
column keeps the shot in the gap report as a relevance gap. For
create-route shots `bukti_terlihat` is filled after the finished
file exists and has been seen.

## Candidate set JSON (input to candidate_check.py)

```json
{
  "format": {"frame_width": 1920, "frame_height": 1080, "panel_min_width": 1280},
  "shots": [{
    "id": "S06", "medium": "still", "panel": false, "asset_type": "person-photo",
    "search_spec": "person-photo · subject · 1258 · variant · still · claim",
    "searched_types": ["person-photo", "painting"],
    "supply_note": "",
    "candidates": [{
      "id": "c1", "source": "wikimedia-commons",
      "page_url": "https://commons.wikimedia.org/wiki/File:...",
      "licence": "CC BY 4.0", "width": 2400, "height": 1600,
      "status": "selected"
    }]
  }]
}
```

Panel shots add `"slot_width"`/`"slot_height"` (required); clip
shots add `"duration_s"` and each selected/backup candidate its own
`duration_s`. Generative shots add `original_search_evidence`,
`generative_brief`, and `ai_label: "AI generated"` on the selected
candidate. Format values may raise the fixed floors (frame
1920x1080, panel width 1280), never lower them.

`status` is `selected`, `backup`, or `rejected` with a `code`;
backup is held to the same licence-string and floor bar as selected.
Fewer than 3 candidates requires a non-empty `supply_note`. A gap shot
carries `"gap": true, "ladder_rung": 1-6, "gap_reason": "..."` instead
of candidates. `--shot-list` is required: a JSON list of frozen shot
IDs or `{"shots": [{"id": ...}]}`; empty or any other shape FAILs
instead of skipping, and a missing frozen shot FAILs. `asset_type`
is one of person-photo, place-architecture, historical-map,
manuscript-document, museum-artefact, satellite-terrain, painting,
illustration, generative, named in `search_spec` and present in
`searched_types` (generative: an original type searched first).

## Credit-manifest entry (one per asset)

Shared schema `credits-manifest/1` (the shape the 06-audio and
07-assembly judges in this repo read — no second schema; the
story-and-shots home is not migrated yet and v1 must not be cited
for it): top-level `{"aset": [...]}`, per entry `id`, `jenis`
(`still`/`clip`; `clip` is [TEST pending Skipper]; unknown `jenis`
FAILs), `nama`, `sumber` (file-page URL, or own-work marker),
`lisensi`, `lisensi_url` (evidence matching the licence class),
`atribusi` (exact text), `dipakai_di` (list of shot IDs),
`status: jelas`, `tanggal_baca_lisensi` (ISO date, not future),
and in `catatan` until the schema decision lands [TEST pending
Skipper]: `file=<relative/path under assets-dir>` and
`sha256=<64hex>`. Panel entries add `panel: true` and `event_id`;
a backup adds `peran: "cadangan"` with `dipakai_di: []` (panel
backup shares the selected `event_id`). Own-work entries declare
`sumber_kelas: "sendiri"` (creator `atribusi`) or `"ai"` with
`ai: {ai_generated, tool, tanggal, prompt_ref, label_layar:
"AI generated"}`. Each file carries a `<file>.lisensi.json`
sidecar `{source, licence, origin_url, licence_page, attribution}`
matching the entry. `--allowlist` is required: a non-empty JSON
list of licence strings (the project allowlist).

Attribution appears in two places, closing credit card and video
description, exact text from the manifest (assembly enforces;
this skill supplies entries that make both possible).
