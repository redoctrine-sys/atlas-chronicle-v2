# G-ASSEMBLY — review/QC checklist

Gate name [TEST 2026-12-25, pending Skipper]; items are pass/fail
per written rule in `../creator/assembly-rules.md` (pointed to, never
restated with new numbers). No score. NOT MEASURED is not PASS.
Skipper's eye/ear is the last item; the gate never fully passes
while it is open. Beegnyc [TEST] passes
(`support/beegnyc-test-review.md`) are recorded separately and
never hold this technical gate.

## Hold and inputs (pre-assembly)

- [ ] Render hold checked: ep2+ FINAL/episode-penuh only with
      written Skipper order file {tanggal,kutipan} (hash+quote in
      assembly report; order bypasses no gate); ANIMATIC/UJI
      clips labelled in filename + frame.
- [ ] Manifest single input: `segments[]` sha/deklarasi/onset/
      durasi gabungan validated, probe 1920x1080@24 yuv420p
      FINAL, segment clean claim vs deklarasi 05, TEST/UJI
      status blocks FINAL only [usulan tertunda].
- [ ] Upstream gates run by `manifest_check --final` itself from
      `gate_inputs` + `audio.cues`; every gate PASS in
      `<manifest>.gate-results.json` ("belum lengkap" is not a
      pass; a hand-written gates[] is not evidence).
- [ ] Jembatan cue_sfx 05 -> sfx_cues fps24 (cue_check
      --onsets PASS, unknown jenis refused, gain band, merge
      <3 frame); subtitle kartu detik tetap verbatim ASS+SRT;
      burn-in 07 sesudah concat preset medium; one gain +
      premaster stem + SFX retry <=3 recorded; AAC/crf existing
      values recorded as pending decisions.
- [ ] `manifest_check.py --manifest ... --script <locked script>
      --vo-manifest ... --description ... --credit-card ...` PASS
      (exit 0; exit 3 NOT MEASURED is not a pass), `--final` added
      for a FINAL render. [LOCKED] items FAIL; [TEST pending]
      items (integration-gate holding, data-sheet/still opening,
      G-AUDIO-B code-vs-checklist, sfx_cues scope) WARN/record only
      until Skipper rules — never silently decided.

- [ ] Shot plan sha256 matches locked script; plan fields current
      (no stale fullscreen/rail/thumbnail fields; continuous-zoom
      plans accepted).
- [ ] Combined per-unit manifest: text/order == locked script,
      directed pauses mapped at designed length, fallback tier
      present and 0 everywhere, no duplicate image content
      (sha256) in different contexts, multi-image units carry
      `potong_kata` or written reason, no waiting units,
      cross-package conflicts 0.
- [ ] VO manifest bound per line (berkas/sha256/teks_kanon/
      durasi_dtk): real WAV durations, `kata_ts[].ts_sumber`
      real-source for tagged words (estimated/empty/missing =
      FAIL FINAL, animatic only), 20-unit pace check recorded
      [TEST].
- [ ] Rel five inputs present per transition (Background, Rel,
      Script, original Still, Map); background one whole sheet, no
      patch; stills unique per block; block list == script headings
      in code (merged blocks FAIL); quote fase text == script
      [QUOTE] in code; fase inside block span; silence fase never
      over VO; no watermarked preview. Block opening on data
      sheet/still: WARN [TEST pending Skipper].
- [ ] Builder read the locked format file + Alegreya fonts from the
      episode font folder (evidence: file names in log/manifest);
      no silent font fallback.
- [ ] Stills/panels/maps passed their stage gates (05/08 verdicts
      pointed to; assembly does not re-judge visuals).
      Monetisation audit recorded per assembly-rules (missing
      audit refuses FINAL).

## Assembly integrity

- [ ] Final onsets used as-is; no extra shift parameters combined
      with final onsets; silence/quote cues read from Rel `fase`.
- [ ] JN spoken over rail movement; silence only at act boundaries /
      heaviest beats; quote hold and act title only there; music/room
      sound fills silence, no digital silence (room tone optional
      [Skipper 2027-01-01]).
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

- [ ] Lima vonis terkunci 2026-12-28 07:03: manifest
      `output.fps` 24 (ep2+), `jalur_renderer:
      "render_frame_peta.py"` (engine v1 riwayat/ep1 saja),
      `subtitle_dibakar_di: "07-assembly"`, segmen masuk 05
      `subtitle_terbakar: false` kecuali pratinjau
      `mode_uji: true`, `status_kunci{mask:"TEST",
      banner:"UJI"}` belum dikunci — `manifest_check.py` +
      `assembly_qc.py` item lima-vonis PASS.
- [ ] Burn-in present on all levels/stills; plaque form per locked
      format; badge not covered. Render log shows the mux input was
      the burned file (not the unburned join), plus one frame of
      plaque evidence per block (`--burnin-evidence` dir; without
      it burn-in is NOT MEASURED in `assembly_qc.py`, never
      INFO-pass). `burn_in:false` only on a line overlapping a
      verified quote fase.
- [ ] Cue limits, timing vs manifest onsets, text == manifest ==
      locked script, ASS text == burn-in lines: `assembly_qc.py
      --srt ... --ass ... --manifest ... --script <locked script>`
      PASS (exit 0, not 3).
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
- [ ] SFX cues: scope [TEST pending Skipper] (key moments as
      recorded vs all cues), merged duplicates, gain band warnings
      recorded; every placed cue linked `sfx_cues -> cues.json
      asset_id -> credits entry` and licence-checked; bed per act
      or written Gate 0 decision; a real room-tone
      recording, if used, is licensed (optional [Skipper 2027-01-01]);
      silent-intro tracks offset + fade-in proven by per-second
      levels.
- [ ] Loudness re-measured on the encoded file within the
      [LOCKED] target owned by assembly-rules (`assembly_qc.py`
      loudness-I + true-peak PASS — FAIL is FAIL, never WARN);
      before/after + exact commands in log; report saved
      (`--report assembly-qc-report.txt`) for the 07 pointer.
- [ ] FINAL only with complete verified licence ledger for every
      used BGM/SFX/room-tone asset (ledger and catalog shapes both
      judged by 06 `ledger_check.py`; exact verified status;
      `attribution_required` never trusted), zero placeholders,
      and G-AUDIO-B = PASS (USABLE) recorded in the decision
      document [TEST pending: code vs checklist; gate owned by
      06-audio, numbers not copied here]; otherwise ANIMATIC
      naming + reasons in manifest.
      Credit card generated from the same manifest; attribution on
      card AND in description checked in code (`--description` +
      `--credit-card`; FINAL without both = NOT MEASURED). Credits
      gate `--final` is not shipped in v2 yet: FINAL evidence is
      `manifest_check.py --final` + this ledger check.

## Master file and package

- [ ] `assembly_qc.py --file ... --detect --srt ... --ass ...
      --manifest ... --script <locked script> --segments ...
      --burnin-evidence ... --description ... --credit-card ...
      --report assembly-qc-report.txt` exit 0 (resolution/fps
      expectations from the manifest output; a CLI `--expect`
      disagreeing with the manifest FAILs). Exit 3 (NOT MEASURED
      items) is listed and blocks the gate; it is never reported
      as PASS, and "all items measured" is claimed only then.
- [ ] Duration vs shot plan; sha256 + bytes recorded; unreleased mp4
      not in a public repo.
- [ ] Chapters from final-file onsets, first 00:00, jump-verified in
      the final file; titles carry year range.
- [ ] Assembled file + saved `assembly-qc-report.txt` (sha256 +
      RESULT; loudness numbers [LOCKED] in assembly-rules, pointed to by 08,
      missing/non-PASS report = loudness unproven downstream,
      never WARN-pass) handed to `08-qc/video-qa` (G-VIDEO-QA) —
      not straight to SIAP TINJAU. Morning package complete after 08-qc (final +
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

