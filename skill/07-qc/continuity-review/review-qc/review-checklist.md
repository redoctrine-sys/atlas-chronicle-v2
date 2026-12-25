# G-CONT — continuity review checklist

Gate name G-CONT [TEST 2026-12-25, pending Skipper]; items are
pass/fail per written rule in `../creator/continuity-rules.md`
(pointed to, never restated with new numbers). No score. NOT MEASURED
is not PASS. [TEST] items are reported and do not hold the gate
pending Skipper's verdict, except items marked integration gate in
the rules, which refuse exactly as written. Skipper's eye is the last
item; the gate never fully passes while it is open.

Runner: `scripts/manifest_audit.py --manifest frame-manifest.json
--script <locked script>` for the mechanical items (exit 1 FAIL,
exit 3 NOT MEASURED); the rest MANUAL at full size.

## A. Pack is valid (mechanical)

- [ ] Manifest schema `frame-manifest/1`, units non-empty, ids unique,
      text == locked script via the official 02 parser,
      `script_sha256` matches.
- [ ] Fallback tier 0 everywhere; no placeholder/waiting image;
      duplicate image content across units 0 (declared prolog echo
      only); cross-package conflicts 0.
- [ ] Multi-image units carry `potong_kata` per later image, trigger
      word present in the unit text.
- [ ] Every unit carries one claim sentence and fact references
      ([BELUM VERIFIED] declared, never hidden).
- [ ] Pop-up only on a map shot; pop-up collision list empty.

## B. Sheet gate

- [ ] Each sheet declared complete/incomplete; complete sheet has no
      empty/placeholder panel, filled count == manifest count.
- [ ] Label matches content per panel against the current manifest.
- [ ] Maximum 4 columns, panel at least 480 px [TEST threshold], or
      phone-readable version; full-size still check also done.
- [ ] Region base carries a readable territory wash.
- [ ] Rel transition sheet: 2 panels per transition, no empty slot.
- [ ] Sheet gate result recorded per sheet (file, panels, width,
      failed items); failed sheet not shown as pass evidence.

## C. Still content (full size, whole batch)

- [ ] Period/anachronism check per still against period profile +
      visual reference sheet; style anachronism also FAIL.
- [ ] Named figure's face not visible; no glyph anywhere; readable
      in-still text FAIL.
- [ ] Anonymous group not dominantly backs-to-camera without a
      narration reason.
- [ ] Credit line correct: painter + year for a real painting,
      "AI generated" for a generated still.
- [ ] Still content matches its event words; claim sentence proven
      by the frame.
- [ ] [TEST] Clean still, inset only on data sheets, place still
      preceded by a zoom to its location. WARN for Skipper's eye.

## D. Planned map content (rules pointed to owner stage)

- [ ] Wash/label/border correct per fact sheet and VO date; estimated
      border dashed + labelled; future state not coloured in.
- [ ] Panel does not cover the event location; marker stays after
      the panel fades.
- [ ] Troops only when acting; still-and-no-contact garrison not
      drawn; named vassal own labelled block; contact shot shows
      contact; legend lists only who appears.
- [ ] [TEST] Zoom on the place word, one slow camera move, same map
      not two beats running, empty map over 3 s warned / over 6 s
      written reason. No per-level gate on continuous-zoom frames.

## E. Mechanical tells

- [ ] Audit findings addressed `panel:beat`, evidence + thesis
      question; ERROR fails, WARN recorded for the eye
      (`references/tells-anti-ppt.md`).
- [ ] A defect the eye caught that the audit passed has birthed a new
      tell/check entry plus an upstream lock.

## F. Deferred item 15 (pre-render half) [TEST]

- [ ] On-screen label list per unit in the frame manifest; label
      wording matches `teks_kanon` (declared exception = WARN).
- [ ] Important name spoken in the VO appears on screen.
      Cross-pointer: muted pass on the assembled file is video-qa;
      vo-production item 15 is DEFERRED to 07-qc, not part of G-VO.
      Subtitles mandatory [LOCKED], never optional.

## G. Handover

- [ ] Verdict list per shot/still/sheet complete (PASS/FIX one
      variable/FAIL), handed to video-qa before final render with the
      claim-sentence file.
- [ ] Defects Skipper accepted recorded as his decision, not a pass.
- [ ] G-AUDIO-B status recorded from the decision document
      (PASS/FAIL/not yet run + open items) [TEST pointer]: FINAL
      requires G-AUDIO-B PASS, otherwise the pack is ANIMATIC;
      continuity does not measure audio or verdict FINAL.
- [ ] Effect specimens verdicted before an effect enters a large
      block; rejections recorded with reasons.

## HUMAN

- [ ] Skipper's eye verdict on the sheets/specimens recorded. Until
      then: ready for review, not QC-passed.
