# Contact sheet + fact pack — format

Creator-side formats for the QC pack (rules: `../continuity-rules.md`).
The sheet is evidence for Skipper's eye verdict; it must arrive as a
labelled file stating the verdict asked for, never as a claim that QC
passed.

## Contact sheet

- [LOCKED 2026-12-18] Contact sheet before render. Episode frame QC
  sampling (1 frame / 6 s, 960x540 cells, two columns) belongs to
  video-qa on the assembled file; the pre-render sheet here is per
  block, key frames at final frame numbers.
- [TEST 2026-12-24, pending Skipper] Per block, about 12 beats per
  page [PROPOSAL for the page size], maximum 4 columns, panel width
  measured from the sheet image (480 px on a 1920 px sheet is an
  operational [TEST] threshold, WARN only), or a phone-readable
  version. Every panel is matched to a manifest unit in
  `panels_detail` (see `frame-manifest.md`); every unit appears on
  a sheet. Full-size check per still stays mandatory;
  the sheet never replaces it, and a sampled sheet never proves a
  duration defect absent.
- Labels outside the image, per panel: beat code, VO trigger word,
  estimated second (before ASR), map role, zoom state, asset status
  (LOCKED / TEST / CANDIDATE / WITHDRAWN), claim sentence reference.
  Two panels where state changes (before/after). Inset shown at real
  size plus a phone-size version. The panels/labels inside the
  sheet image are checked MANUALly against `panels_detail`
  (mandatory, checklist B): the audit only matches the manifest
  to itself and WARNs the manual check on every sheet, so a
  plain/blank sheet never passes silently.
- [TEST 2026-12-25, pending Skipper] Rel transition sheet: 2 panels
  per transition (rail phase + still-fullscreen phase), no empty
  slot; the zoomed-base wash sheet item ([TEST pending Skipper],
  WARN/report; region/tactical categories deleted [LOCKED
  2026-12-25], home `04-shot-plan`) does not apply to Rel
  transition panels.
- [TEST 2026-12-25, pending Skipper] Effect specimen sheet: one row per candidate, panels at fractions
  0 / 0.5 / 1 side by side, labelled kind + purpose class + trigger
  word, pinned note, blank verdict column for Skipper. Key seconds
  come from the beat's trigger word. A specimen is not a video render
  and never replaces a sounded clip.
- Declared state: complete or incomplete, in the sheet entry of the
  frame manifest (`frame-manifest.md`). Placeholder panels only on a
  sheet declared incomplete, which cannot pass G-CONT.
- Flow [TEST 2026-12-24]: sheet -> short sounded clip -> whole block,
  three eye verdicts. Beat table -> asset check -> make what is
  missing + continuity QC -> production-engine key frames at 1080p
  final frame numbers -> preflight + pixel QC -> sheet per block ->
  verdict 1 -> clip + one Rel join -> verdict 2 -> block render ->
  verdict 3. Reuse of an asset is by ID + hash with status
  LOCKED/TEST/CANDIDATE/WITHDRAWN; final uses LOCKED, or TEST that has
  passed a sheet verdict. The gate runs fresh before a sheet/block is
  shown, never from cache.

## Fact pack [TEST 2026-12-25, pending Skipper]

- One entry per shot: the relevant slice of the fact sheet (atomic
  facts with source codes), period profile and visual reference
  sheet; named figures; source status with [BELUM VERIFIED] visible;
  the shot's one claim sentence. The reviewer judges against this,
  not against a guess.
- The fact pack excerpts; it never rewrites the fact sheet (owned by
  `01-script/script-forge`). A fact with a single source is marked
  single-source; a conflict-table item keeps its treatment note.
- Promise pairs [TEST]: where the shot plan opens a promise (a place,
  a figure, a threat), the pack lists both shots of the pair so
  review can check both exist and the state changed.
