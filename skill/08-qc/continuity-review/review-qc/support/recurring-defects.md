# Recurring defects — continuity-review

Real caught cases; each one already birthed its rule in
`../../creator/continuity-rules.md`. This file is the case record so
the same defect is recognised, not re-argued.

1. **Sheet claimed complete with empty slots.** 74 panels at 320 px,
   4 empty; a block sheet with a stale placeholder and a region
   without wash (zoomed-base wash now [TEST pending Skipper],
   WARN/report; region/tactical categories deleted [LOCKED
   2026-12-25]). Birth of the combined sheet gate [LOCKED
   2026-12-24]: per-asset QC is not enough; the matching
   mechanics are [TEST] except sheet completeness/coverage,
   which FAIL under the locked sheet gate.
2. **Stale sheet.** Caption "not yet available" while the asset
   exists; label swapped between panels; map panel labelled still.
   Label-vs-content is FAIL, checked against the current manifest.
3. **Anonymous group backs to camera.** 4 stills in one segment
   failed and were regenerated: from-behind is only for named
   figures [LOCKED 2026-12-11].
4. **Glyph / nose-glyph recurrence.** Prompt lock tightened, defect
   returned anyway. Sticky-defect rule: redesign the shot to remove
   the failure surface, no re-roll, no blind patch.
5. **Style anachronism passing as content.** 19th-century Orientalist
   dress from a painting anchor with correct brushwork. Style is not
   content; period check judges both.
6. **Still content not matching its event words.** A harbour image
   under a line about a king at war, rejected. Who acts in the VO
   must read as acting in the image; fire label = spoken name.
7. **Fallback images in a draft.** 32 fallback frames across five
   blocks reached a draft render. Fallback tier must be 0 before
   render; the manifest audit refuses it.
8. **Second image never shown.** 15 multi-image units whose second
   image had no `potong_kata` and never appeared. Trigger word in the
   unit text, checked mechanically.
9. **Duplicate content, different context.** One unit reusing another
   block's sheet image, caught by hash, not path. Only a declared
   prolog echo is legitimate.
10. **Pop-ups over stills / covering legend.** 13 pop-ups over
    fullscreen stills removed; 6 pop-ups covering labels/legend, one
    covering its own micro legend. Pop-up only on map shots;
    collision (`popup-menutup-legend`) is WARN [TEST pending
    Skipper], fixed by position/size from the clean base and
    recorded as a reviewer finding.
11. **Cream/white margin on assembled frames.** Source panels looked
    fine; the assembled frame carried a box margin. Checked on the
    assembled frame: continuity owns the numbers (one home,
    [TEST] WARN), video-qa `video_qc.py` executes the measurement.
12. **Black troop dots, no contact, missing vassals.** Caught by
    Skipper's eye after gates passed. Troops only when acting,
    contact shot shows contact, named vassal gets its own block
    [LOCKED 2026-12-24].
13. **Manifest text drifting from the script.** Unit text edited in
    the manifest, codes shifted after a revision, downstream maps
    stale. Text equals the locked script word for word; a revision
    re-maps panel two, Rel, pace sample, manifest, music onsets and
    subtitles before assembly.
