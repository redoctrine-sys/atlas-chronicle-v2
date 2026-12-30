# G-CONT — continuity review checklist

Gate name G-CONT [TEST 2026-12-25, pending Skipper]; items are
pass/fail per written rule in `../creator/continuity-rules.md`
(pointed to, never restated with new numbers). No score. NOT MEASURED
is not PASS. [TEST] items are WARN and do not hold the gate pending
Skipper's verdict — including "integration gate" items; FAIL
only under [LOCKED] / evidence integrity. Render hold [LOCKED
2026-12-25, owned by 07-assembly]: no full-episode render without a
new Skipper order; a green G-CONT never lifts it. Skipper's eye is
the last item; the gate never fully passes while it is open.

Runner: `scripts/manifest_audit.py --manifest frame-manifest.json
--script <locked script>` for the mechanical items (exit 1 FAIL,
exit 3 NOT MEASURED); the rest MANUAL at full size.

## A. Pack is valid (mechanical)

- [ ] Manifest schema `frame-manifest/1`, units non-empty, ids unique,
      text == locked script via the official 02 parser **both ways**
      (no script line missing from the manifest),
      `script_sha256` matches.
- [ ] Every image file opened, real sha256 == declared, dimensions
      parsed and integrity checked (header-only/stub/truncated/tiny
      refused; exact manifest types: `complete` boolean,
      `display`/`kind` schema values, `fallback_tier` integer 0; unreadable dimensions FAIL + NOT MEASURED, never
      skipped); state fingerprint present per unit; fallback
      tier 0 everywhere; no placeholder/waiting image; duplicate
      real-hash content across units 0 (declared prolog echo naming
      an earlier unit with that exact hash only); cross-package
      conflicts 0.
- [ ] Multi-image units carry `potong_kata` per later image, trigger
      word present in the unit text (word-boundary match);
      `single_image_reason` only on one-image units.
- [ ] [TEST] Every unit carries one claim sentence and fact
      references ([BELUM VERIFIED] declared, never hidden). WARN.
- [ ] [TEST] Pop-up only on a map shot; pop-up collision recorded
      as a reviewer finding here, not a manifest field. WARN.

## B. Sheet gate

- [ ] Each sheet file opened+hashed, dimensions/integrity checked,
      declared complete (incomplete cannot pass); no
      empty/placeholder panel; panels/filled == `panels_detail`
      count; every panel matched to a manifest unit with its
      displayed label naming that unit; every unit on a sheet.
      (Mechanics [TEST, pending Skipper]; completeness/coverage
      FAIL under the combined sheet gate [LOCKED 2026-12-24].)
- [ ] MANUAL, mandatory: the panels and labels inside the sheet
      image itself checked against `panels_detail` — the script
      cannot prove them and WARNs this on every sheet; a
      plain/blank sheet is not evidence. Label-vs-content per
      panel against the current manifest (reviewer finding
      recorded here; no `labels_match` boolean in the creator
      manifest).
- [ ] Maximum 4 columns; measured panel width reported, under
      480 px WARN [TEST threshold], or phone-readable version;
      full-size still check also done.
- [ ] Wash only VO-named/event area [LOCKED 2026-12-27]:
      non-wash panel/frame is correct, never a finding; wash
      for an unnamed polity or declared-but-unreadable wash
      FAILs. (Region/tactical deleted [LOCKED 2026-12-25],
      zoom continuous `frame_km`.)
- [ ] Rel transition sheet: 2 panels per transition, no empty slot.
- [ ] Sheet gate result recorded per sheet (file, panels, width,
      failed items); failed sheet not shown as pass evidence.

## C. Still content (full size, whole batch)

- [ ] Period/anachronism check per still against period profile +
      visual reference sheet; style anachronism also FAIL.
- [ ] Interacting figures face each other on one line of action.
- [ ] Named figure shows no frontal/three-quarter face (side profile
      allowed, consistent across images); no glyph anywhere; readable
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
      Wash = highlight wilayah, pigmen jauh dari land/sea v4
      (ΔE>=35, deklarasi_warna.wash wajib lengkap reveal/
      giliran/hilang + dunia tint saja; environment §1M);
      label power/city/river boleh tampil saat zoom, label
      bukan highlight.
- [ ] Panel does not cover the event location; marker stays after
      the panel fades.
- [ ] Troops only when acting; still-and-no-contact garrison not
      drawn; named vassal own labelled block; contact shot shows
      contact; legend lists only who appears.
- [ ] [TEST] Zoom on the place word, one slow camera move, same map
      not two beats running, empty map over 3 s warned / over 6 s
      written reason. No per-level gate on continuous-zoom frames.

- [ ] Furniture per zoom [LOCKED 2026-12-26, home environment §1A]:
      scale bar tidak ada; kompas world saja lalu fade; banner
      world-theatre/kontinu saja, tidak bersama troop, bukan
      war/micro; inset/legend kondisional war/micro saja
      sesudah cut lalu fade (bukan permanen/kontinu); date card
      war/micro. Jangkar zoom `jangkar_lokasi` (§1B) terbaca di
      frame berhenti.
- [ ] Aturan 2026-12-27 [LOCKED, gate video-qa gate_aturan]:
      palet v4 sea hangat (204,195,169), sea biru/opsi B FAIL;
      api/crossfade FAIL; inventaris_aset per beat lengkap;
      tile prolog world map (bukan still); environment <=5%;
      subtitle light; tahun merah saat berganti.

## E. Mechanical tells

- [ ] Audit findings addressed `panel:beat`, evidence + thesis
      question; [TEST] tells WARN for the eye (incl.
      `popup-menutup-legend`,
      `vignette-berulang`, `label-tempelan` (`region-tanpa-wash` superseded 2026-12-27: non-wash is correct)
      — no [LOCKED] tag, so no FAIL; `wash-lingkaran` is [LOCKED]
      FAIL, home effects vfx-rules), [LOCKED] tells and
      evidence-integrity items FAIL (`support/tells-anti-ppt.md`).
- [ ] A defect the eye caught that the audit passed has birthed a new
      tell/check entry plus an upstream lock.

## F. Deferred item 15 (pre-render half) [TEST]

- [ ] On-screen label list per unit in the frame manifest; label
      wording matches `teks_kanon` by word-boundary phrase
      (declared exception = WARN). WARN [TEST].
- [ ] `important_names` declared per unit (absent field and
      declared empty both reported WARN); important name spoken
      but not on screen reported WARN [TEST pending Skipper:
      holds G-CONT or report-only undecided — nothing here holds
      the gate until he decides].
      Cross-pointer: muted pass on the assembled file is video-qa;
      vo-production item 15 is DEFERRED to 08-qc, not part of G-VO.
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
- [ ] [TEST] Effect specimens verdicted before an effect enters a
      large block; rejections recorded with reasons. WARN.

## HUMAN

- [ ] Skipper's eye verdict on the sheets/specimens recorded. Until
      then: ready for review, not QC-passed.
