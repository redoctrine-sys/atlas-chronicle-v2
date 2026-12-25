---
name: layout
description: "Frame layout for Atlas Chronicle: torn-book border, inset/legend furniture geometry, title and year corner, label hierarchy and placement, shield tokens, data-sheet panel placement. Font/plaque style lives in 03-raw-asset/typography; which visual a beat uses lives in 04-shot-plan."
---

# layout

Two lanes (Skipper, 2026-12-25):

- **Creator** — placing the frame: `creator/layout-rules.md`
  (the single canonical home for layout geometry),
  `creator/references/superseded.md`.
- **Review/QC** — proving placement: `review-qc/review-checklist.md`
  (gate G-LAYOUT) and `review-qc/scripts/layout_check.py`.

`references/open-source-synthesis.md` holds cross-lane synthesis
(open source + beegnyc), all [TEST]. `CLASSIFICATION.md` is the
selection record. This file holds only procedure and gates.

## Inputs and outputs

- In: shot data with declared labels/furniture/panels
  (04-shot-plan), typography assets (03-raw-asset/typography), camera framing (`../camera`).
- Out: placed rects per frame (labels, inset, legend, title,
  panels) consumed by the executor; overlap proof from
  `layout_check.py`.
- Not here: font files and plaque style (typography), subtitle
  style (typography) / sync (audio-visual-sync) / burn-in gate
  (07-assembly), still content (03-raw-asset/still).

## Procedure

1. Place furniture and labels per `creator/layout-rules.md`;
   labels are data, never baked into the base.
2. Export rects and run `layout_check.py`; zero label overlap is
   a gate, not a preference.
3. Contact sheet diff against the locked reference manifest
   (constraint) before Skipper sees it.
4. Gate G-LAYOUT before assembly.

## Commands

```text
L=skill/05-video-creator/layout
python3 -I $L/review-qc/scripts/layout_check.py --rects rects.json
python3 -I $L/tests/run_fixtures.py
```
