# Output contract — footage-finder

## Decision document `footage-<slug>.md`

Header: project, allowlist reference, format spec, shot-list source
+ locked status. Then three tables and the gate block:

```text
## Per-shot decision
| Shot | Search spec | klaim_narasi | bukti_terlihat | Medium | Candidates | Selected | Backup | File | Licence |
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
  "format": {"frame_width": 1920, "panel_min_width": 1280},
  "shots": [{
    "id": "S06", "medium": "still", "panel": false, "asset_type": "person-photo",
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

`status` is `selected`, `backup`, or `rejected` with a `code`.
Fewer than 3 candidates requires a non-empty `supply_note`. A gap shot
carries `"gap": true, "ladder_rung": n, "gap_reason": "..."` instead
of candidates. `--shot-list` with the frozen shot IDs makes a missing
shot FAIL instead of hiding. `asset_type` is one of person-photo,
place-architecture, historical-map, manuscript-document,
museum-artefact, satellite-terrain, painting, illustration, generative.

## Credit-manifest entry (one per asset)

Real shared schema `credits-manifest/1` (home: story-and-shots;
same shape 05 audio and 06 assembly read — no second schema):
top-level `{"aset": [...]}`, per entry `id`, `jenis`
(`still`/`clip`; `clip` is [TEST pending Skipper] in the shared
schema), `nama`, `sumber` (file-page URL), `lisensi`,
`lisensi_url`, `atribusi` (exact text), `dipakai_di` (shot IDs),
`status: jelas`, `tanggal_baca_lisensi` (ISO date), and in
`catatan` until the schema decision lands [TEST pending Skipper]:
`file=<relative/path under assets-dir>` and `sha256=<64hex>`.
Panel entries add `panel: true` and `event_id`. AI entries add
`sumber_kelas: "ai"` and `ai: {ai_generated, tool, tanggal,
prompt_ref, label_layar: "AI generated"}`.

Attribution appears in two places, closing credit card and video
description, exact text from the manifest (assembly enforces;
this skill supplies entries that make both possible).
