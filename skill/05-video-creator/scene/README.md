# scene

Frame scene for Atlas Chronicle: layout geometry, lighting direction, colour pipeline. Layout+lighting run parallel per shot after shot plan; colour is the final sequential pass over the combined frame.

Merged 2026-12-25 from: layout, lighting, color-pipeline.

| Folder | Contents |
|---|---|
| `creator/` | Rule files, one per former discipline; `creator/references/` superseded + classification records |
| `review-qc/` | Checklists per former discipline + gate scripts |
| `references/` | Open-source/beegnyc synthesis [TEST] |
| `tests/` | Fixture suites; `run_fixtures.py` runs all |
| `result/` | Work results, named per root README rule |

Workflow position: see `../README.md`.
