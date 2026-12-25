# Voice-over rules — Atlas Chronicle

Single canonical home for voice-over rules. On conflict the newer rule
wins [LOCKED Skipper 2026-12-25]; superseded items live in
`references/superseded.md`, one line each.

## Voice

- [LOCKED, date unknown] Helio is the canonical narration voice;
  the narrator is locked per series. This skill executes and measures;
  it never swaps the locked voice silently. If the voice cannot reach
  the pace target without artefacts, report it at gate G-VO.
- [LOCKED, date unknown] One batch, one voice, one `speed`. Units at
  another speed are never mixed in. A new script version records into a
  new folder; old VO and archives are never overwritten or deleted.
- [LOCKED, date unknown] Script text is never changed for pace or
  duration. Fallback needs proof of failure, a numbered deviation, and
  Skipper's verdict; the agent never claims to have listened.

## Pace

- [LOCKED Skipper 2026-12-03] One unit: words per second of measured
  speech, always quoted with its basis. `pace` = TTS words ÷ duration
  (physical speech rate, for speed calibration); `script_rate`
  (`laju_naskah`) = canonical words ÷ duration (word budgeting).
  Film WPM is a whole-film property, never a unit pace target; convert
  before use. Word counts use one tokenizer (hyphenated word = 1 token;
  grouped digits count per group) and both bases are recorded per unit.
- [LOCKED Skipper 2026-12-09] Episode 1 measured lock: Helio EN
  `speed` 92, target 2.20 words/s, band ±5%; full record measured
  aggregate pace 2.241. This lock is episode 1 history, not retroactive.
- [LOCKED Skipper 2026-12-11] Gate G-VO item 3 tests aggregate
  `script_rate` (canonical basis), not TTS-basis pace, because spelled
  years inflate the TTS word count by about 6%.
- [TEST 2026-12-25] Episode 2 candidate: `speed` 88 plus 0.50 s
  between units. Not locked; Skipper's ear verdict is pending. Measured
  basis: speed 92 on the episode 2 script read pace 2.315, opening
  block 2.527 — a locked speed does not guarantee pace across scripts.
- [TEST 2026-12-25] Every new script/episode re-measures before the
  full batch: 20 spread units, at least 2 per act including the
  opening block. A new locked speed is recorded per episode with its
  full re-measured aggregate; the fastest block is rechecked and
  outliers are reported, never silently retuned.
- [LOCKED, date unknown] `speed` uses the CLI scale 1–200, default
  100. Batch speed passes through the TTS command override; per-unit
  speed only via direct per-unit CLI calls, recorded per unit.

## Gaps and breathing

- [TEST 2026-12-25] Directed gaps, not uniform padding: script
  breathing/silence markers map to measured timeline gaps; a marker
  producing 0 s is a recorded FAIL finding, not silence. Uniform large
  padding is no substitute for directed gaps on fast units.
- [LOCKED Skipper 2026-12-23] 3 s of silence only at act boundaries
  and the heaviest punches. No extra JN pad: the Rel transition already
  gives about 4.2 s after a JN summary (see superseded).

## Pronunciation

- [LOCKED, date unknown] One pronunciation lexicon per series
  (`lexicon-<series>.tsv`: canonical → TTS text → note), growing across
  episodes. Applied to TTS text only; canonical script and subtitles
  keep canonical spelling.
- [LOCKED, date unknown] Target: zero mispronounced names/numbers,
  verified by word-level ASR on units containing lexicon entries;
  failure fixes the entry and re-records the unit.

## Manifest and timing

- [LOCKED, date unknown] `vo-manifest.json` (schema 1.0) is the single
  timing ruler: no downstream stage recomputes timing. Contract in
  `references/manifest-contract.md`.
- [TEST 2026-12-25] The manifest is rewritten from the real WAV files
  before assembly; a pre-record manifest (null durations) is never the
  ruler. Word counts follow the tokenizer basis; basis differences are
  recorded, not left silent.
- [LOCKED Skipper 2026-12-10] Word timestamps are mandatory before
  final render for every word a tag/rail line follows, sourced `asr` or
  `listened`; `estimated` (method A1) is a warning, valid only for
  animatic/test. Line onset/offset anchors panels and cards.
- [LOCKED, date unknown] Director notes map to TTS controls: gap notes
  become designed gaps measured at assembly; per-line tempo is per-unit
  speed; unmapped notes are reported at G-VO, never invented.

## Technical hygiene

- [LOCKED, date unknown] Strip ID3 headers before use; uniform sample
  rate/channels; per-unit normalisation; probe every file before
  downstream timing.
- Loudness numbers are not set here; assembly owns −16 LUFS ±0.5,
  true peak ≤ −1.0 (internal lock, not a YouTube rule).
- [PROPOSAL, date unknown] Batch consistency: pace drift beyond ±5%
  or pitch/energy jumps flag a mixed batch; units beyond 15% pace
  deviation are inspection points.
