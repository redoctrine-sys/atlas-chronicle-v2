# Voice-over rules — Atlas Chronicle

Single canonical home for voice-over rules. On conflict the newer rule
wins [LOCKED Skipper 2026-12-25]; superseded items live in
`support/superseded.md`, one line each.
[TEST 2026-12-25, pending Skipper] Newer wins only between [LOCKED]
rules; [TEST] and [PROPOSAL] never override [LOCKED].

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
- [TEST 2026-12-25; suara disetujui user 2026-12-29] Episode 2:
  `speed` 88 plus 0.50 s between units. Nada suara blok 5 disetujui
  untuk seluruh episode; speed 88 menurut perekamnya.
  The 0.50 enters the timing ruler only via `--jeda-antarunit`
  (recorded per unit as `jeda_antarunit_dtk`, in the aggregate
  and minimum-film estimate); unset means no inter-unit gap in
  the ruler — assembly must not insert an unrecorded 0.50.
  Coverage [TEST]: ordinary units only — no pad after a JN
  summary (Rel transition) or a unit already carrying a
  directed gap, so directed durations (3 s silence, 7 s quote)
  stay exact. OPEN downstream (recorded 2026-12-26): 05
  adapter and 07 manifest check do not yet read
  `jeda_antarunit_dtk` (07 reads the plain `[NAPAS]` length from
  this manifest's `napas_dtk` since 2026-12-29) — a
  manifest carrying `--jeda-antarunit` must not feed shot
  plan/assembly until those readers land. Measured
  basis: speed 92 on the episode 2 script read pace 2.315, opening
  block 2.527 — a locked speed does not guarantee pace across scripts.
- [TEST 2026-12-25] Every new script/episode re-measures before the
  full batch: 20 spread units, at least 2 per act including the
  opening block. A new locked speed is recorded per episode with its
  full re-measured aggregate; the fastest block is rechecked and
  outliers are reported, never silently retuned.
- [LOCKED, date unknown] `speed` uses the CLI scale 1–200. Batch speed
  passes through the TTS command override; per-unit speed is not a standing exception (see Manifest
  and timing); any exception needs Skipper's verdict + field. The manifest writer has
  no `--speed`/`--bahasa` default: both are passed explicitly, so an
  English episode can never silently inherit Indonesian speed-100
  metadata.

## Gaps and breathing

- [TEST 2026-12-25] Directed gaps, not uniform padding: script
  breathing/silence markers map to measured timeline gaps; a marker
  producing 0 s is a FAIL at G-VO, not silence. Uniform large
  padding is no substitute for directed gaps on fast units.
- [TEST 2026-12-25] Marker mapping (marker attaches to the unit it
  follows; the marker text is stored per unit as `penanda_jeda`):
  `[NAPAS — hening <n> s]` → `<n>` s silence; `[QUOTE <n> s — ...]` →
  `<n>` s quote hold; plain `[NAPAS]` → the `--napas-dtk`
  argument, **required, no default** (2.5 s was episode 1 only
  [LOCKED 2026-12-23 in 06-audio]; episode 2: every plain
  `[NAPAS]` is 1.8 s, pass `--napas-dtk 1.8` [LOCKED, disetujui Skipper 2027-01-01]). A plain `[NAPAS]` without `--napas-dtk`
  fails the manifest write. Marker lines with trailing text
  and gap words used as editorial flags (`[JEDA NAPAS]`,
  `[HENING]`) fail hard — nothing is skipped silently; stripped
  flags are whitelisted (`CHECK-PRONUNCIATION`, `UNVERIFIED`).
  `[Layar gelap]` is the end marker and carries no gap. A marker whose
  duration conflicts with an explicit `jeda=` note fails the manifest
  write; write one or the other. Sequential markers (act boundary:
  `[NAPAS — hening 3 s]` then `[QUOTE 7 s — ...]`, 01 template) sum
  into the designed gap but are recorded one by one in
  `penanda_jeda_rinci[]` with kind and duration each; the sequence is
  never collapsed into a single kind (`jeda_jenis` stays `null` when
  kinds mix), so 07 can require the 3 s silence fase and the 7 s quote
  fase separately, in that order.
- [TEST 2026-12-25, beegnyc trial proposal] Every directed gap
  records its kind and function in the manifest (`jeda_jenis`,
  `jeda_fungsi`, from director notes `jeda_jenis=...`,
  `jeda_fungsi=...`). Vocabulary is fixed — kind:
  `breath | silence | curtain | quote`; function:
  `rest | punch | transition | act_boundary`. Case and Indonesian
  synonyms normalise (`napas`/`Breathing` → `breath`, `hening` →
  `silence`, `transisi` → `transition`, `batas babak` →
  `act_boundary`); any other value is reported at G-VO, never silently
  treated as a different kind. An unrecorded directed gap is a
  recorded finding at G-VO, not a silent default.
- [LOCKED Skipper 2026-12-23] 3 s of silence only at act boundaries
  and the heaviest punches; ordinary transitions carry no
  silence. The JN summary is spoken over the Rel rail move.
  No extra JN pad (see superseded). Any measured Rel duration
  is a measurement to re-take after the batch, not part of
  this lock.

## Batch identity and retakes

- [TEST 2026-12-25] Every batch records its identity in the manifest
  header and per unit: `batch_id`, date, voice, `speed`, language.
  A manifest without batch identity is an old manifest, recorded as
  such at G-VO, never silently trusted. Units from more than one
  batch in one manifest fail G-VO (mixed batch).
- [TEST 2026-12-25] A single-line retake never re-records the batch:
  same voice, model, and settings as the batch, same normalisation
  lane, logged in the header `retake_log` (line id, reason, date,
  batch) with the unit `take` incremented, and heard in sequence
  with its neighbours before assembly. A retake that cannot match
  the batch settings is a mixed batch and is reported, not hidden.
  The manifest writer enforces this against the previous manifest at
  the same path: a WAV whose sha256 changed without a declared
  `--retake <ID>:<reason>` (reason required) fails the rewrite,
  as does rewriting with a different speed/language/voice or a
  different `batch_id` (old WAVs are never relabelled), and a
  partial `--hanya-id` manifest never overwrites a full one.
  Script text changed while the WAV is unchanged also fails —
  new text over a stale voice is a mixed batch. A deliberate
  new batch writes its manifest in the new folder, never over
  the old one.

## Pronunciation

- [LOCKED, date unknown] One pronunciation lexicon per series
  (`lexicon-<series>.tsv`: canonical → TTS text → note), growing across
  episodes. Applied to TTS text only; canonical script and subtitles
  keep canonical spelling.
- [LOCKED, date unknown] Target: zero mispronounced names/numbers,
  verified by word-level ASR on units containing lexicon entries;
  failure fixes the entry and re-records the unit.
- [TEST 2026-12-25] The ASR gate is WhisperX + Silero VAD run outside
  this repo (`review-qc/support/asr-gate.md`): transcript diff
  against the locked script builds the re-listen list, word
  timestamps feed subtitles/trigger words, heard pace and
  in-unit gaps are audited. ASR is evidence, never the verdict;
  Skipper's ear decides pronunciation. Per-unit ASR cannot
  verify the 0.50 s inter-unit candidate; that is verified on
  the assembled timeline.

## Manifest and timing

- [LOCKED, date unknown] `vo-manifest.json` (schema 1.0) is the single
  timing ruler: no downstream stage recomputes timing. Contract in
  `support/manifest-contract.md`. One recording per script line, `.wav`
  or `.mp3` as delivered (never re-encoded; `sha256` is of that source
  file, MP3 is decoded only to measure; unit = one VO line), so a line can be retaken, re-gapped, and
  trigger-word-timed alone. The header records
  `naskah_sha256` + `naskah_status`; a full batch refuses a
  script not `LOCKED BY SKIPPER` (pace tests use `--hanya-id`).
- [TEST 2026-12-25] The manifest is rewritten from the real recordings
  before assembly; a pre-record manifest (null durations) is never the
  ruler. Word counts follow the tokenizer basis; basis differences are
  recorded, not left silent.
- [LOCKED Skipper 2026-12-10] Word timestamps are mandatory before
  final render for every word a tag/rail line follows, sourced `asr` or
  `listened`; `estimated` (method A1) is a warning, valid only for
  animatic/test. Line onset/offset anchors panels and cards.
- [LOCKED, date unknown] Director notes map to TTS controls: gap notes
  become designed gaps measured at assembly; unmapped notes are
  reported at G-VO, never invented. One batch, one `speed`
  (above): per-line tempo is NOT a standing exception — a
  per-unit speed needs Skipper's verdict and a real per-unit
  field before it may be used.
- [TEST 2026-12-25] Director-note syntax, filled in before the script
  is locked so the lock covers them. One or more bracket groups sit
  between the line code and the dash; tokens are semicolon-separated,
  a comma separates `aksen=` words or precedes the next key:

  ```text
  - **B1-01** [TAHUN: 1251; jeda=2.0; jeda_jenis=breath; jeda_fungsi=rest; aksen=Baghdad] — <VO text>
  ```

  Keys: `jeda=<seconds>`, `jeda_jenis=`, `jeda_fungsi=`,
  `aksen=<word>[,<word>...]`, plus the `TAHUN:` year marker. Keep all
  notes in one bracket together with `TAHUN:`: `script_stage.py check`
  rejects a second bracket group before the dash. A trailing bracket carrying
  `key=` tokens is parsed as a note, while trailing ALL-CAPS editorial
  flags (e.g. `[CHECK-PRONUNCIATION]`) are stripped and never enter
  canonical or TTS text. Unknown keys, duplicate keys, and free-text
  notes fail the manifest write — a director note is never silently
  dropped, and an unreadable VO line (JN codes and suffixed codes like
  `B1-02a`/`PA05a` included) fails hard instead of vanishing.
- [TEST 2026-12-25, beegnyc trial proposal] Accent words are marked
  in the manifest per unit (`kata_aksen`): the word(s) carrying the
  beat accent, recorded from the director note (`aksen=...`), so
  assembly and subtitle timing can point at them. Marking never
  changes canonical text; G-VO warns when an accent word is not in
  `teks_kanon` and reports how many units carry accents.
- [TEST 2026-12-25] Rewriting the manifest carries `kata_ts` and the
  header `retake_log` forward from the previous manifest for units
  whose sha256 is unchanged; a changed WAV voids its `kata_ts` and
  must be a declared retake (above). Each unit also records `babak`
  from the `## BABAK`/`## PROLOG` heading it sits under, for the
  per-act pulse report at G-VO.

## Technical hygiene

- [LOCKED, date unknown] Strip ID3 headers before use; uniform sample
  rate/channels; per-unit normalisation; probe every file before
  downstream timing.
- [TEST 2026-12-25] Per-unit normalisation target: one loudness lane
  for the whole batch — every unit within ±0.5 dB of the batch median
  per-unit RMS (`rms_dbfs` in the manifest, a lane proxy, not
  integrated LUFS). Units outside the lane are reported at G-VO as
  warnings (mixed-batch/retake suspects), never silently re-gained
  per unit. Whole-file RMS includes tail silence, so long directed
  gaps skew a unit low; read lane warnings with the gap statistics. Onset/offset per unit are recorded in the manifest;
  gap statistics (count, median, max, tails ≥1.5 s, speech ratio)
  are reported at G-VO, verifying directed gaps with numbers.
- Loudness numbers are not set here; master loudness is owned
  by `07-assembly` assembly-rules, pointed to here, never
  restated (internal lock, not a YouTube rule). The two-pass
  loudnorm master stays in assembly; this stage measures and points.
- [PROPOSAL, date unknown] Batch consistency: pace drift beyond ±5%
  or pitch/energy jumps flag a mixed batch; units beyond 15% pace
  deviation are inspection points.
