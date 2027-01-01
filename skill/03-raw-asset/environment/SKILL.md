---
name: environment
description: "Select and prove Atlas map bases, geographic data, and map furniture (world base, continuous zoom, DEM terrain, Cliopatria borders, Natural Earth, polity masks, war/micro terrain, compass, legend plaque/content, locked references, palette/overrides) with licence attribution. Legend assets live here since Skipper 2026-12-28 18:31 WIB; its Cormorant SC + Italianno font files stay in typography. It does not draw type, textures, or stills."
---

# environment

Two lanes (Skipper, 2026-12-25):

- **Creator** — making/selecting the material: `creator/environment-rules.md`
  (the single canonical home for these rules; every rule dated and
  statused), `creator/support/superseded.md` (replaced material,
  recorded so it is not revived).
- **Review/QC** — proving it: `review-qc/review-checklist.md`
  (gate G-ENVIRONMENT), `review-qc/support/recurring-defects.md`, and
  `review-qc/scripts/environment_check.py` with `review-qc/tests/run_fixtures.py`.
- `creator/support/open-source-synthesis.md` holds cross-lane
  synthesis notes [TEST]. `CATALOG.md` is the v1 classification this
  selection was made from; it is evidence, not an active rule.

This file holds only procedure and gates; rules are not copied here.
Status words: [LOCKED Skipper <date>] is Skipper's verdict carried
from v1; [TEST pending Skipper] is a trial/proposal awaiting his
eye/ear verdict and never overrides a [LOCKED] rule; superseded
material lives only in `creator/support/superseded.md`. Newer
[LOCKED] beats older [LOCKED] (2026-12-25). No score without a
rubric locked by Skipper.

## Procedure

1. Declare episode year range; rebuild border snapshot per episode
   (never inherited). Record data sources + attribution text.
2. Build/choose bases by `creator/environment-rules.md`: plain base
   tiers (§1D, wash/label/compass as layers) + continuous zoom;
   DEM terrain; masks only for VO-named polities, source + status.
   Polity masks live in this skill (no separate mask skill/folder):
   builder `creator/scripts/buat_mask_wilayah.py`, rules §3 (+ §1D
   mask gate), masks + source polygons + metadata in
   `result/mask/`, proof sheet in `result/contact-sheet/`
   (embedded in §3). Source Cliopatria CC BY 4.0 with attribution;
   status `status_kunci:"TEST"` — keputusan terkunci [LOCKED
   Skipper 2026-12-28 07:03 vonis 5], aset belum dikunci until
   his eye verdicts them; klaim terkunci FAIL. Polities with no source polygon
   are BELUM ADA (listed in §3/metadata); never invent a mask.
3. Diff every new map set against the single locked manifest /
   reference frames; missing described assets are gaps, not assumed.
4. Gate G-ENVIRONMENT: attribution present, masks sourced, machine
   check passes, no region/tactical category presented as current (war/micro stay locked).

## Commands

```text
python3 review-qc/scripts/environment_check.py manifest.json slots.json --assets-dir <dir>
python3 review-qc/tests/run_fixtures.py
CLIOPATRIA_GEOJSON=<path cliopatria.geojson> python3 creator/scripts/buat_mask_wilayah.py [--out-dir <dir>] [--sheet <path>]
```

Banyak wilayah sekaligus [TEST]: panel dan mask dari satu data episode
(contoh `creator/support/peta/episode-02-peta-wilayah.json`), tidak
menimpa tanpa `--timpa`, tidak mendaftar ke MANIFEST; `--rencana` dulu.

```text
python3 creator/scripts/peta_wilayah.py --data <data.json> --out-dir <folder> \
    [--wilayah alamut] --tiles-dir <tile> --rivers-zip <zip> --cliopatria <geojson>
python3 review-qc/tests/test_peta_wilayah.py
```

Gate G-ENVIRONMENT does not pass on missing, empty, or unrecognised-shape
input, and does not pass on BELUM/undecided items presented as done.
Taste verdicts are Skipper's; this skill marks them
[TEST pending Skipper] instead of deciding them.
