# Recurring defects — video-qa

Real caught classes; each already birthed its rule in
`../../creator/video-qa-rules.md`. Case record, not a second rule home.

1. **Tail decay.** AI clip holds for most of its length and morphs in
   the last 2 s. The tail is checked hardest, first-vs-last on the
   sheet.
2. **Black/ghost frames at joins.** Render-path regression producing
   black frames and crossfade ghosting between blocks. Boundary
   frames ±1 s plus `blackdetect` against the whitelist; assembly
   refuses the segment, no overlay patch.
3. **Cream/white box margin.** Fullscreen map not reaching the frame
   edge in the assembled file while source panels looked clean.
   Continuity owns the numbers (one home, [TEST] WARN); `video_qc.py`
   executes the measurement here on the final file.
4. **Fallback frames shipped in a draft.** 32 fallback frames across
   five blocks. Fallback tier 0 is judged pre-render in
   continuity-review; a fallback look found here returns there.
5. **Duplicate content in a different context.** One unit reusing
   another block's image. Hash-checked pre-render; found here it is a
   continuity finding, not a new video-qa check.
6. **Label spoken, not shown / label shown, not spoken.** Publish
   blocker 3 and deferred item 15: wording judged pre-render in
   continuity-review, visibility at final size judged here, muted
   pass here.
7. **Stale plan line passing a wrong shot.** Shot matches an old plan
   field (rail, fixed level, stale thumbnail) that conflicts with
   active rules. The plan line is the defect; active rules win.
8. **Sync rounded into a pass.** Panel/rail/narration offset measured,
   then reported as "in sync". Offsets are reported measured with
   tool timestamps.
9. **False FINAL.** Placeholder/unledgered asset or missing
   G-AUDIO-B PASS labelled FINAL. FINAL is a gate result, not a
   naming choice; otherwise ANIMATIC.
10. **Detector naivety / whitelist whitewash.** Freeze/silence/black
    findings on legitimate stills, designed silence and Rel holds
    training the team to ignore QC — and the opposite failure, a
    whitelist passing a full black file. Whitelist written before
    final render; without one, detectors only WARN; majority/full
    black and whole-file digital silence FAIL whatever the
    whitelist says [LOCKED]; a digital-silence interval over
    the agent-origin 0.5 s threshold WARNs [TEST pending
    Skipper], never FAIL on the number alone.
    Short black intervals are printed, never silently dropped.
11. **Sheet hiding duration.** A 6 s sampled sheet looking clean
    while a defect lasts between samples. Duration claims measured
    from the video or consecutive frames.
12. **Near-black troop dots / no visible contact / missing vassal
    block.** Caught by Skipper's eye after gates passed; verdict
    rules in continuity-review, rendered visibility here.
