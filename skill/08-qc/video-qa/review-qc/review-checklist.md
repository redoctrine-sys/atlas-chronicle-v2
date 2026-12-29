# G-VIDEO-QA — video QA checklist

Gate name G-VIDEO-QA [TEST 2026-12-25, pending Skipper]; items are
pass/fail per written rule in `../creator/video-qa-rules.md` (pointed
to, never restated with new numbers). No score. NOT MEASURED is not
PASS. [TEST] items are WARN and do not hold the gate pending
Skipper's verdict, except explicit integration-gate items. Render
hold [LOCKED 2026-12-25, owned by 07-assembly]: no full-episode
render without a new Skipper order. Skipper's eye/ear is the last
item; the gate never fully passes while it is open. Verdict
vocabulary shared with continuity-review: ship = PASS, fix = FIX
one variable, cut = FAIL-and-remove, WARN only for [TEST] items.

Cheap gates first: probe, sheet, boundary frames, full watch. A
failure at an early gate never reaches the full watch.

## Gate 1 — container (mechanical)

- [ ] 07-assembly `assembly_qc.py` report attached, RESULT PASS,
      sha256 + bytes == this file, item lines consistent with
      the RESULT, RESULT last [07 owns technical
      QC, 08 reads the report, Skipper 2026-12-29]. No report or RESULT
      INCOMPLETE = the 07-report-only items are NOT MEASURED
      (exit 3), never PASS; a defective/contradictory report
      (handwritten two-line PASS, PASS-then-FAIL, another
      file's sha256) or RESULT FAIL FAILs. A measured [LOCKED]
      violation FAILs in 08 whoever owns technical QC, PASS
      report or not.
- [ ] `scripts/video_qc.py --file ... --expect <episode lock>
      --expect-fps ... --expect-codec ... --expect-duration-s ...
      --subtitle ... --assembly-report ... --whitelist ...` exit 0
      (exit 3 NOT MEASURED listed and blocking, never PASS;
      declared-lock/brief mismatches FAIL here [LOCKED];
      [TEST] findings WARN only).
- [ ] Resolution/fps/codec/duration printed vs episode lock;
      subtitle stream (non-empty) or sidecar with well-formed cues
      inside the file (a declared sidecar is validated even beside
      a stream); audio/video duration difference printed; sha256 +
      bytes recorded; unreleased mp4 not in a public repo.
- [ ] Detector intervals all printed incl. short black; whitelist
      never whitewashes majority/full black (cumulative >= 50%,
      operational fraction) or whole-file digital silence
      [LOCKED]; a digital-silence interval >= 0.5 s at/below
      -80 dB WARNs [TEST pending Skipper: agent-origin number,
      never FAIL on the number alone]; full decode clean (a
      truncated file FAILs despite its header); cream/white
      edge margin measured
      per edge/pair by `video_qc.py` (numbers: continuity-review
      rules [TEST], WARN).

## Gate 2 — contact sheet per shot

- [ ] Shot-mode sheets: first vs last frame per shot, tail 2 s
      holds, panels labelled; no morph/warp/sliding, no gibberish
      text or watermark.
- [ ] Episode sheet 1 frame / 6 s delivered as labelled paginated
      files (never one giant PNG);
      duration claims measured from video/consecutive frames.
- [ ] Continuity verdict list + claim file attached; credit/AI label
      visible at final size in rendered frames (correctness judged in
      continuity-review).

## Gate 3 — joins

- [ ] Join-mode boundary frames ±1 s checked: identity, geography,
      light, screen direction, sound — five continuities [TEST]
      from frames, not memory. No black frames at joins [LOCKED].
- [ ] Map joins: facing = movement, heading to narration destination,
      marker stays after panel fade, marker colour = legend, legend
      honest. No api, no crossfade/dissolve [LOCKED 2026-12-27]:
      continuous-zoom `frame_km` / clean cut only, never
      region->tactical.
- [ ] Gate aturan 2026-12-27 PASS (preflight/pixel_qc/
      gate_aturan): palet v4 sea hangat (204,195,169) rejecting
      blue sea/opsi B; wash only VO-named/event (non-wash
      correct), pigmen wash ΔE>=35 dari land/sea v4 +
      deklarasi_warna.wash wajib lengkap reveal/giliran/
      hilang + dunia tint saja (environment §1M, gate
      wash_warna), label power/city/river boleh tampil;
      inventaris per beat; tile prolog world map;
      environment <=5%; subtitle light; red year on change;
      landmark anchor; compass world-only; inset/legend
      conditional war/micro. Skema kanonik 04-08 (satu
      definisi model_30s.py gate 04+08): model 30s hanya
      zoom kontinu (war/micro tanpa deklarasi lolos),
      environment_overlay dihitung checker, banner
      pasukan[].banner layer1_ref/layer2_ref (set
      status_kunci UJI belum dikunci), subtitle_kartu satu
      pada satu waktu.
- [ ] Lima vonis terkunci 2026-12-28 07:03 PASS gate
      `lima_vonis` (cek bersama model_30s.cek_lima_vonis):
      fps ep2+ 24, jalur_renderer render_frame_peta.py
      (v1 riwayat/ep1 saja), subtitle_dibakar_di
      07-assembly + segmen 05 subtitle_terbakar:false
      kecuali mode_uji:true, wash hilang sejak penuh
      (hilang_mulai_detik >= penuh_detik + tampil minimum),
      mask status_kunci TEST + banner UJI belum dikunci
      (klaim terkunci FAIL).
- [ ] Urutan rel prolog PASS gate `rel_prolog`: persis
      rel-thumbnail -> rel-timeline -> match-zoom-tile-prolog
      -> world-non-wash, tile_prolog world-map (bukan still,
      wajib dinyatakan); beat/deklarasi prolog atau rel tanpa
      urutan_prolog / urutan salah FAIL, bukti segmen prolog
      tanpa fase rel-thumbnail+rel-timeline+match-zoom FAIL
      (frame bukti tanpa rel FAIL). Field beat/deklarasi
      render toleran bentuk (rules: gate rel prolog).
- [ ] Tepi panel PASS gate `tepi_panel`: beat zoom kontinu
      wajib deklarasi tepi_panel{maks_gradien_coverage,
      status} lane blend — tanpa deklarasi FAIL NOT MEASURED
      (bukan lolos diam-diam), status bukan pass FAIL,
      maks_gradien_coverage fraksi 0-1 di atas ambang checker
      0,08 FAIL (ambang bersama model_30s, angka checker, bukan Skipper; tepi panel
      terlihat = FAIL perintah Skipper).
- [ ] Every block transition is Rel Fullscreen per its five inputs;
      no black/ghost frames at joins outside the whitelist.

## Gate 4 — full watch with sound

- [ ] Whole file watched with sound, uninterrupted, for pacing;
      slowed clip for motion claims; ear for audio claims.
- [ ] Per-shot verdict logged [TEST ship/fix/cut]: ship / fix (one
      variable, defect named from the taxonomy) / cut. Two mapped
      fixes failed = replan. G4/G5 discipline: continuity-review
      rules (one home).
- [ ] Claim sentence proven by rendered frame + rendered VO per shot;
      unchecked recorded Unverified.
- [ ] Rendered sync offsets reported measured, never rounded.
- [ ] Loudness/true peak measured vs the 07-assembly master
      lock [LOCKED] — a measured violation FAILs in 08 whoever
      owns technical QC; burned subtitles present on all
      surfaces, plaque not covering the AI badge.

## Publish blockers (one present = not public)

- [ ] No wrong fact; VO does not contradict on-screen text/visual.
- [ ] No visible/audible damage.
- [ ] Every important name spoken is shown on screen.
- [ ] No copyright violation; AI label present; licence ledger
      complete (owned by 06/07, pointed to here).
- [ ] Monetisation audit recorded (owned by 07-assembly).

## FINAL labelling [TEST pointer]

- [ ] G-AUDIO-B = PASS (USABLE) recorded in the decision document
      before the word FINAL is used; otherwise ANIMATIC everywhere.
      Gate owned by `06-audio/bgm-sfx-creator`, applied by
      `07-assembly`; video-qa checks the record, copies no numbers.

## Deferred item 15 (assembled-file half) [TEST]

- [ ] Muted pass over the assembled file recorded: who does what and
      what changes reads silent. Content findings returned to
      continuity-review (label wording = `teks_kanon` judged there).
- [ ] Labels visible at final size in rendered frames. Subtitles
      mandatory [LOCKED], never optional. Cross-pointer:
      vo-production item 15 DEFERRED to 08-qc, not part of G-VO.

## Beegnyc passes [TEST, recorded separately]

- [ ] Mute / audio-only / SFX-only / small-screen / what-breaks /
      pace-curve / hold findings recorded with timestamps
      (`support/beegnyc-test-review.md`); never hold this gate.

## Pra-tampil (sebelum bukti ditunjukkan ke Skipper)

- [ ] Checklist pra-tampil lulus atas file asal-aset bukti:
      `scripts/checklist_pra_tampil.py <asal-aset.md> --klip <klip.mp4>` exit 0,
      sembilan butir (claim-test-frame, asal-aset-frame,
      status-uji-terkunci, urutan-terkunci, anchor-proyeksi,
      rasio-upscale, georeferensi-pin-road, cakupan-tint,
      layer-label-wash) tertulis ber-hasil PASS/angka di
      asal-aset. Exit 1 / butir hilang / tanpa hasil / FAIL =
      bukti belum boleh diklaim selesai atau ditunjukkan
      (preventif cacat, Skipper 2026-12-28 08:39 WIB; registri
      `../creator/support/registri-cacat.md`).

## HUMAN

- [ ] Skipper watched the whole file with sound and approved
      explicitly. Until then: SIAP TINJAU, not finished, no upload.
      Upload Unlisted first, public only on Skipper's order
      (07-assembly delivery).
