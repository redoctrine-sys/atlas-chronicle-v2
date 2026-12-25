# G-ASSEMBLY — review/QC checklist

Gate name [TEST 2026-12-25, pending Skipper]; items are pass/fail
per written rule in `../creator/assembly-rules.md` (pointed to, never
restated with new numbers). No score. NOT MEASURED is not PASS.
Skipper's eye/ear is the last item; the gate never fully passes
while it is open. Beegnyc [TEST] passes
(`references/beegnyc-test-review.md`) are recorded separately and
never hold this technical gate.

## Hold and inputs (pre-assembly)

- [ ] Render hold checked: full-episode render only on a new
      Skipper order; otherwise stop at manifest/contact sheet.
- [ ] `manifest_check.py --manifest ... --script <locked script>`
      PASS (exit 0; exit 3 NOT MEASURED is not a pass), `--final`
      added for a FINAL render.

- [ ] Shot plan sha256 matches locked script; plan fields current
      (no stale fullscreen/rail/thumbnail fields; continuous-zoom
      plans accepted).
- [ ] Combined per-unit manifest: text == locked script, fallback
      tier 0 everywhere, no duplicate image in different contexts,
      multi-image units carry `potong_kata` or written reason, no
      waiting units, cross-package conflicts 0.
- [ ] VO manifest: real WAV durations, per-line files present,
      `kata_ts` real-source for tagged words (estimated = WARN,
      animatic only), 20-unit pace check recorded [TEST].
- [ ] Rel five inputs present per transition (Background, Rel,
      Script, original Still, Map); background one whole sheet, no
      patch; stills unique per block; block list == script headings;
      quote == [QUOTE LAYAR]; no watermarked preview.
- [ ] Builder read the locked format file + Alegreya fonts from the
      episode font folder (evidence: file names in log/manifest);
      no silent font fallback.
- [ ] Stills/panels/maps passed their stage gates (07 verdicts
      pointed to; assembly does not re-judge visuals).
      Monetisation audit recorded per assembly-rules (missing
      audit refuses FINAL).

## Assembly integrity

- [ ] Final onsets used as-is; no extra shift parameters combined
      with final onsets; silence/quote cues read from Rel `fase`.
- [ ] JN spoken over rail movement; silence only at act boundaries /
      heaviest beats; quote hold and act title only there; room tone
      fills silence, no digital silence.
- [ ] Every image held full segment duration (no 1-frame segments);
      per-segment A/V duration difference within limit.
- [ ] Concat via uniform `.ts` + demuxer (command in log); segment
      fingerprints matched before joining; joined duration == sum of
      segments == manifest.
- [ ] Cream/white edge margin: numbers in continuity-review rules
      (one home, [TEST] WARN), executed by video-qa `video_qc.py`;
      assembly restates no numbers. Black frames at joins: none
      unplanned (`assembly_qc.py --detect`).

## Subtitles

- [ ] Burn-in present on all levels/stills; plaque form per locked
      format; badge not covered. Render log shows the mux input was
      the burned file (not the unburned join), plus one frame of
      plaque evidence per block.
- [ ] Cue limits, timing vs manifest onsets, text == manifest ==
      locked script: `assembly_qc.py --srt ... --manifest ...
      --script <locked script>` PASS (exit 0, not 3).
- [ ] [TEST] ASR ear: transcribe the finished file and diff against
      the manifest (pattern: 02 `asr_diff.py`); findings recorded,
      never auto-corrections. Not implemented in this skill yet —
      until it ships this item is NOT MEASURED, not PASS.
- [ ] Sync: cues on final onsets; quote-card exception hides burn-in
      only, SRT complete; no cue on VO-less curtains.
- [ ] Sidecar SRT/VTT present beside the master.

## Mix, loudness, asset gate

- [ ] One episode gain; limiter retry order/count in log; premaster
      stem saved; stereo preserved.
- [ ] Bed under VO measured in range; VO-window separation floor met;
      mechanism (incl. ducking) not judged, result measured.
- [ ] SFX cues: key moments only, merged duplicates, gain band
      warnings recorded; room tone across the cut; silent-intro
      tracks offset + fade-in proven by per-second levels.
- [ ] Loudness re-measured on the encoded file within target
      (`assembly_qc.py` loudness-I + true-peak PASS); before/after +
      exact commands in log.
- [ ] FINAL only with complete verified licence ledger, zero
      placeholders, and G-AUDIO-B = PASS (USABLE) recorded in the
      decision document [TEST pointer; gate owned by 05-audio,
      numbers not copied here]; otherwise ANIMATIC naming +
      reasons in manifest.
      Credit card generated from the same manifest; CC BY attribution
      on card and in description. Credits gate `--final` is not
      shipped in v2 yet: FINAL evidence is `manifest_check.py
      --final` + this ledger check.

## Master file and package

- [ ] `assembly_qc.py --file ... --expect 1920x1080 --detect --srt
      ... --manifest ... --script <locked script> --segments ...`
      exit 0. Exit 3 (NOT MEASURED items) is listed and blocks the
      gate; it is never reported as PASS.
- [ ] Duration vs shot plan; sha256 + bytes recorded; unreleased mp4
      not in a public repo.
- [ ] Chapters from final-file onsets, first 00:00, jump-verified in
      the final file; titles carry year range.
- [ ] Assembled file + `assembly_qc.py` report (sha256 + RESULT)
      handed to `07-qc/video-qa` (G-VIDEO-QA) — not straight to
      SIAP TINJAU. Morning package complete after 07 (final +
      SRT/VTT + chapters + description draft + review sheet + log)
      at SIAP TINJAU; title and locked thumbnail present and
      verified from the image.
- [ ] Description: hook, world-state summary, chapters, full
      attribution, schematic-map note, AI disclosure, CK3/EU4
      inspiration note; channel About carries the same CK3/EU4
      note; violence trigger words absent from the description's
      first 500 characters (list owned by 01-script script-rules).

## HUMAN (before any upload)

- [ ] Skipper watched the whole file with sound and approved
      explicitly. Until then: SIAP TINJAU, not finished, no upload.

## Upload (only on Skipper's order, after HUMAN)

- [ ] Uploaded Unlisted first; Altered/synthetic label ticked; AI
      badge present; locked thumbnail + subtitle sidecar attached;
      category/language/tags as decided.
- [ ] Unlisted upload watched whole with sound: joins, subtitles,
      loudness, credits, chapter jumps. Defects fixed before public
      (engine/data + skill + checklist together).
- [ ] Public only on Skipper's explicit order; date/URL/hash
      recorded; package + manifest + QA archived.

