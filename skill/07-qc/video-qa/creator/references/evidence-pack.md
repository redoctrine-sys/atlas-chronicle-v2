# Evidence pack — format

Creator-side evidence for G-VIDEO-QA (rules: `../video-qa-rules.md`).
Built by `../scripts/contact_sheet.py` (external ffmpeg only; no
install, no Pillow dependency) plus the claim list, whitelist and
the 06-assembly technical QC report, which are documents, not
generated images. Every panel carries a burned label band (id,
role, timestamp) drawn with an explicit `--font` file from the
episode font folder — no silent system-font fallback; without
`--font` the tool refuses (exit 2).

## Contact sheets (three modes)

- `--mode shot --shots shots.json` (`[{id, start_s, end_s}]`):
  first frame, tail (end minus 2 s) and last frame of every shot,
  one sheet per shot, so tail decay is visible on the sheet.
- `--mode join --joins joins.json` (`[{id, at_s}]`): for every
  join, frames at at-1 s, last frame of A, first frame of B and
  at+1 s, one sheet per join, so the five join continuities
  [TEST] are checked from frames, not memory. Declared times
  (join/shot/episode `--times`) outside the probed duration are
  refused (exit 2), never silently clamped to the last frame.
- `--mode episode`: 1 frame / 6 s across the whole episode (or
  explicit `--times`), 960x540 cells, two columns
  [LOCKED 2026-12-18], **paginated** (`--rows-per-sheet`) into
  labelled files stating the verdict asked for — never one giant
  PNG for a long episode. A sampled sheet never proves a duration
  defect absent.
- Every extracted frame is listed in the `frames.json` sidecar
  (schema `contact-sheet/2`) with exact timestamp, label, role,
  group and sheet file; conclusions cite the frame that proves
  them. Failed frames are included, never curated out.
- Beat frames at each timed beat (rail shift, panel fully open, panel
  shrink/fade end, middle of the event-naming narration line) where
  rendered sync is judged; measured offsets are reported as measured.

## Claim list

- The one-claim-sentence-per-shot file from continuity-review,
  unchanged: video-qa checks the same claim against the rendered
  frame and the rendered VO, it does not write a second claim list.
- The continuity verdict list (PASS/FIX/FAIL per shot/still/sheet,
  Skipper-accepted defects as his decision) is attached; its absence
  is NOT MEASURED, not a pass.

## Detector whitelist [TEST]

Written before final render, derived from the shot plan:

```json
{"schema": "qc-whitelist/1",
 "ranges": [
   {"start_s": 12.0, "end_s": 15.0, "kind": "silence",
    "reason": "designed silence, act boundary"},
   {"start_s": 40.0, "end_s": 47.0, "kind": "freeze",
    "reason": "verified quote hold, Rel transition"}]}
```

`kind` is `black|freeze|silence|all`; every range needs a written
`reason` and must lie inside the file duration. A detector finding
fully inside a matching range drops to INFO (digital-silence
intervals stay WARN [TEST pending Skipper]); partially covered
findings keep the uncovered part; every interval is printed with
its length, short black intervals included. **Whitelist limits
[LOCKED]: no range, `all` included, can whitewash a
majority/full black picture or whole-file digital silence** —
those FAIL whatever the whitelist says. Without a whitelist
file the technical script reports detector findings as WARN
only and the gate is NOT MEASURED.

## 06-assembly technical QC report [TEST pending Skipper ownership]

The pack carries the `assembly_qc.py` report for the exact file
(`INFO sha256 ... bytes N` line, item lines, RESULT last).
`video_qc.py --assembly-report` verifies sha256 + bytes match
this file, exactly one RESULT, and item lines consistent with
it; RESULT FAIL or a defective/contradictory report (handwritten
two-line PASS, PASS-then-FAIL, another file's sha256) FAILs.
RESULT INCOMPLETE or a missing report leaves the items only
06 holds NOT MEASURED (exit 3), never PASS — ownership stays
[TEST pending Skipper], undecided, but unmeasured is not
measured. A measured [LOCKED] violation FAILs in 07 whoever
owns technical QC, even beside a PASS report.
