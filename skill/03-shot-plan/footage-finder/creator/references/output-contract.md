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
    "id": "S06", "medium": "still", "panel": false,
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
Fewer than 3 candidates requires a non-empty `supply_note`.

## Credit-manifest entry (one per asset)

Schema `credits-manifest/1`, owned by story-and-shots; this skill
fills entries, it does not redefine the schema. Fields carried per
visual asset, legacy Indonesian keys retained as format tokens:

| Key | Content |
|---|---|
| `id`, `jenis` (`still`/`clip`) | asset id + file kind |
| `berkas` | systematic file name, relative to the episode asset folder |
| `sumber_kelas` | `publik_arsip` / `cc` / `stock_gratis` / `buatan_sendiri` / `ai` |
| `sumber_url`, `halaman_lisensi_url`, `tanggal_baca_lisensi` | from file-page verification |
| `lisensi` | exact allowlist string, e.g. `CC-BY-4.0`, `PD-US-Gov`, `buatan-sendiri` |
| `pembuat`, `atribusi_teks` | exact attribution text from the file page |
| `sha256` | at packaging |
| `tampil_di` | shot IDs where the asset appears (display budget) |
| `event_id` | Atlas panel only: the one event this image serves |
| `ai.*` | generated only: `ai_generated`, `tool`, `tanggal`, `prompt_ref`; Atlas stills carry `ai.label_layar: "AI generated"` from handover |
| `status` | `jelas` only after verification; `belum-jelas` holds final render |

Attribution appears in two places, closing credit card and video
description, exact text from the manifest (assembly enforces;
this skill supplies entries that make both possible).
