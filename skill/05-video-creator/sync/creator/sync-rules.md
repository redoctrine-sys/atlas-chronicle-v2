# Audio-visual sync rules — Atlas Chronicle

Single canonical home for picture-to-voice binding rules.
[LOCKED Skipper 2026-12-25] Newer wins only between [LOCKED] rules.
[TEST]/[PROPOSAL] never override [LOCKED]. An undated [LOCKED] rule
counts as older than any dated one; two undated rules in conflict go
to Skipper. Superseded/rejected items live in
`support/audio-visual-sync-superseded.md`, one line each.

Subtitle split, one home each: **style** in
03-raw-asset/typography, **sync** here,
**burn-in/sidecar gate** in 07-assembly. This file never restates
plaque geometry or assembly numbers. Burn-in subtitle
pemiliknya assembly 07 [LOCKED Skipper 2026-12-28 07:03
"Kunci kelimanya sesuai saranmu" vonis 3]:
`subtitle_dibakar_di: "07-assembly"`, segmen 05 bersih
subtitle (`subtitle_terbakar: false` kecuali pratinjau
`mode_uji: true`) — sync menilai cue/timing, bukan membakar.
Frame timing ep2+ pada fps 24 terkunci (vonis 1,
`model_30s.FPS_KANONIK`); delta ms di bawah tidak berubah.

## Trigger-word binding

- [TEST 2026-12-23] Visual beat onset lands on its VO trigger
  word: target 0–300 ms after word onset, at most 1 s. Zoom
  lands on the place word, still/panel content on the event
  word, troop phase on its verb, contact on the collision verb,
  rout on the break word (homes: camera, keyframe-curve,
  rigging; measurement here). A pin/label that arrives after its
  word has passed is a sync defect, recorded as such.
  Exception: wash reveal waits for the camera to settle
  (environment §1O/§1M — hold non-wash, then reveal), so a
  wash onset later than 1 s after its VO word is correct
  grammar when the settle + hold accounts for the gap, not
  a sync defect; the SFX cue binds to the reveal moment,
  not to the word onset.
- [TEST 2026-12-25, beegnyc trial proposal] Temporal contiguity
  audit: sample lines and check the visual change fires within
  one word after the key word; label sits near its object
  (spatial contiguity, layout). Audit result is reported, not
  converted into a new lock.
- [LOCKED, date unknown] Word timing honesty: measured word
  timestamps are measurement; proportional-by-letter/word-count
  timing is an estimate and is declared `estimated: true`
  wherever it is used. An effect timed by estimate may miss its
  trigger word and the record says so; it is never claimed
  frame-exact.
- [TEST 2026-12-23] Panel/still minimum holds (trial numbers in
  shot-plan declaration) and troop leg verb->place at most 1.5 s
  ease-out are trial sync values until a sounded clip is
  verdicted; they warn, they do not hold G-SYNC.

## Subtitle cue timing

- [LOCKED, date unknown] Subtitle text is the locked VO text
  exactly, canonical spelling; cues are born from locked script
  + VO timing, never from ASR transcription. ASR may audit, it
  may not author.
- [LOCKED 2026-12-22] Burned-in subtitle on every line; hidden
  only while a quote card shows (state-machine), sidecar stays
  complete. Style: typography. Burn-in proof + pemilik
  burn-in: 07-assembly [vonis 3 2026-12-28 di atas].
- Cue grouping/length/gap numbers are owned by 07-assembly's
  locked subtitle rules and pointed to, not restated or
  replaced here. Sync requires: every VO line carries a cue
  inside its own time range (quote-card lines excepted, above),
  every cue anchored to a real VO line and inside that line's
  range, spans valid, zero overlap; a missing cue, a cue outside
  its line's range, a dead anchor, or an overlap FAILs.
- [TEST 2026-12-23] Accent-word hold: the visual state carrying
  an accent word holds 0.8–1.2 s around it (cut/scene trial);
  reported by G-SYNC sampling, not a lock. Accent words are
  marked in the VO manifest (02-voice-over).

## Sound-led picture

- [TEST, date unknown] Punch-in zoom on a sound/action and
  click-ignites-beat cursor grammar are donor vocabulary, not
  Atlas sync law; punch-in is small-test only (camera), cursor
  is rejected. SFX marking a word is declared in 06-audio cues;
  sync here only measures that the picture and the marker land
  on the same word.
- [LOCKED, date unknown] Designed silence placement (act
  boundary/heaviest punch, after spoken summary) is owned by
  state-machine/06-audio; sync verifies picture does not change
  inside the silence except the declared rail/quote state.

- [TEST 2026-12-25] Forced-alignment upgrades record the alignment
  model and its weight licence beside the timing. Default MMS
  weights behind ctc-forced-aligner / torchaudio MMS_FA are
  CC-BY-NC 4.0 and are not used for monetised production; a
  permissively licensed per-language aligner (WhisperX English
  wav2vec2 path, Montreal Forced Aligner models CC BY/CC0 per
  source) is declared instead, or timing stays estimated:true.
  ASR still audits timing only and never authors subtitle text
  (locked above).
- [TEST 2026-12-25] Numbers and proper names in the VO line are
  normalised on a copy for alignment (digits spelled out) because
  CTC aligners drop digits/symbols; the locked subtitle text is
  never the normalised copy. A trigger word that is a number is
  timed from the normalised copy and marked as such.
- [TEST 2026-12-25] Sync quality is reported as a distribution, not
  a score: per-episode median and worst-decile visual-minus-word
  delta, plus the count of bindings timed by estimate. No pass
  number is claimed; the 0-300 ms target above stays [TEST].

## Forbidden

- Visual change with no trigger word; trigger word not present
  in its VO line; subtitle cue authored from ASR; estimated
  timing presented as measured.
- Restating subtitle style or assembly gate numbers here to
  "help" — one rule, one home.
