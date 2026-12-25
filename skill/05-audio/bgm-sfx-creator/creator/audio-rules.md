# BGM/SFX rules — Atlas Chronicle

Single canonical home for background-music and sound-effect rules.
On conflict the newer rule wins [LOCKED Skipper 2026-12-25];
superseded items live in `references/superseded.md`, one line each.
[TEST 2026-12-25, pending Skipper] Newer wins only between [LOCKED]
rules; [TEST] and [PROPOSAL] never override [LOCKED].

This skill chooses and proves sound. It does not mix, master, or
assemble; assembly owns placement, the final mix, and the master
loudness number (-16 LUFS ±0.5, TP <= -1.0 dBTP — pointed to, never
restated as this skill's own target). This skill measures and points:
bed-to-VO relations, cue density, licence completeness.

## Principles

- [LOCKED, date unknown] Library first, make later. Route order is
  law: **library (P) -> generate (G) -> synthesise (S)**; never
  reversed or skipped without a written reason. Routes G and S and
  the old mixing stage are locked off; activating them needs a new
  Skipper decision.
- [LOCKED, date unknown] The licence gate beats taste. A source
  outside the verified table (`references/library-sources.md`) is
  UNVERIFIED and is not used, however well it fits. "Royalty-free"
  is not "claim-free": every asset carries URL + licence + sha256,
  recorded on the download day because licences change.
- [LOCKED, date unknown] Music and SFX are separate lanes in one
  pipeline: music is decided per act mood, SFX per beat cue. They are
  never merged into one vague "audio stage".
- [LOCKED 2026-12-03] Silence is a valid result. Absence of sound
  (nothing provided / nothing fits) is not designed silence: a
  `HENING` cue is a planned, anchored event and must be placed, not
  leftover emptiness. A wrong SFX is never better than silence.
- [LOCKED, date unknown] Skipper's ear is the last gate (G-HUMAN).
  No track is declared usable before the listening test, and library
  tier 2 is not claimed validated before a real production passes it.
- [LOCKED, date unknown] Hierarchy of sound: **VO dominates, SFX
  mark, the bed is felt, not heard.** This constrains every choice
  here; it is not a mixing procedure.

## Gate 0 — is sound needed at all

- [LOCKED, date unknown] Case mapping: trailer/dialogue cases (K1/K4
  and equivalents) get no added music over dialogue — proven to fail.
  Static + VO and documentary/stickman narration may carry a bed
  under the narration. Single-speaker source audio is the content:
  added music only when the brief allows it. Brand/UGC uses footage
  music or a licensed bed; unsourced added music is forbidden.
- [LOCKED, date unknown] The need decision is recorded per lane
  (bed / SFX / silence) with its case reason before any searching.
  "No music and no SFX" is a valid, recorded result, not a failure.

## Cue list

- [LOCKED, date unknown] Cues come from beats, not feelings. Each cue
  is one line: anchor (script line ID + offset, e.g. `S07+0.4`),
  trigger in the beat, kind (bed / SFX / `HENING`), and a one-sentence
  concrete sound description usable directly as a search keyword.
  Cues are never written in seconds; assembly computes seconds from
  measured VO onsets into `sfx_cues.json`.
- [LOCKED, date unknown] One cue = one sound. A cue whose trigger
  cannot be pointed to in the beat is deleted before searching.
- [LOCKED 2026-12-03] A `HENING` cue drops bed + SFX and stops VO for
  its designed duration, anchored to one line ID; one cue = one
  silence. The bed floor inside it is about -60 dB, not digital zero.
- [TEST, date unknown] SFX density for long-form documentary replaces
  per-clip caps: at most 6 SFX/minute and at most 1 per 5 s, whoosh
  only for long movement, labels/legends get no SFX. Per-clip caps
  (whoosh max 2, pop/ding 1 at the end card, impact 1-2) apply to
  short clipper cases only, never to a long episode.
- [TEST 2026-12-22, beegnyc trial proposal] SFX grammar: whoosh =
  movement/pan, riser = rising tension with a release, impact only
  for a real event, click = small marker; SFX in the bed's key where
  pitched, panning follows screen geography, ambience does not break
  across scale changes, bed dips when a real sound leads, silence
  before contact/quote, VO stays primary. An impact transient within
  ±0.15 s of a punch word is allowed only when that SFX is the
  declared marker of that very word (cue declared with line ID +
  trigger word); otherwise it is shifted. Numbers from the source
  tutorials are not gates here.
- [TEST 2026-12-25, beegnyc trial proposal] Keep the SFX palette
  small (a few families reused) and one musical key/pad foundation
  per act; family buses are an assembly layout, and no dB figure
  from the tutorials becomes a rule here.
- [TEST 2026-12-25, beegnyc remainder] Spotting before searching:
  per act, write the spotting sheet (moment leader VO/bed/SFX,
  layer order bed -> ambience/foley -> creative SFX last) before
  any library search; creative SFX never patches a weak beat or a
  missing ambience. One segment is tested without music before
  lock; the bed must not patch structure. Impact count per minute
  is reported as a diagnostic: if every beat is an impact, none
  is.

## Library route

- [LOCKED, date unknown] Verified no-attribution sources: Pixabay
  Music/SFX and Mixkit Music/SFX, each under its own licence — the
  Mixkit SFX licence never transfers to music or the reverse.
  Attribution sources (Incompetech CC BY, Uppbeat free, Bensound
  free, Zapsplat free, Freesound CC0/CC-BY) are used only when the
  credit fits and can be fulfilled exactly.
- [LOCKED Skipper 2026-12-04] Attribution is fulfilled on the closing
  credit card **and** in the video description. The exact credit line
  enters the credit data before assembly; without it an attribution
  source fails the licence audit. CC BY tracks (e.g. Incompetech /
  Kevin MacLeod) are lawful only with that exact attribution.
- [LOCKED, date unknown] Download is manual, one asset at a time, by
  a human — never mass scraping or bots. The Pixabay API has no audio
  endpoint (verified 2026-12-04), so the working route is one ranked
  candidate list (max 3 per need; session cap 12 music + 15 SFX
  unless Skipper raises it) downloaded in one sitting, then
  provenance + sha256 recorded immediately.
- [LOCKED, date unknown] Copyrighted music is never searched or used
  for an Atlas episode — no film-score tracks, no trailer music. A
  Content ID claim on a copyrighted track is a failure, not an
  accepted risk.

## Bed choice

- [LOCKED, date unknown] One track per segment; for a documentary the
  segment is the act, not the whole video. Mood follows the beat;
  no vocals competing with VO (in doubt, the track is out); track
  duration covers its segment; loops are cut only at zero crossings
  (the cut itself is assembly work). Between two tracks, choose the
  simpler one.
- [LOCKED, date unknown] Content ID check before choosing: read the
  "Content ID Registered" marker on the track page; an unmarked track
  beats an equal marked one. A marked track that is still chosen
  keeps its licence certificate with the asset record as a claim
  shield. The same care applies to library SFX others may register.
- [LOCKED 2026-12-15] Music changes at the first block of the act
  (the act's opening interlude), never on a separate act card — there
  is no act card. Direction per act, not per family; a music plan
  anchored to an obsolete script is rebuilt against the locked
  script before mixing. At most one character/institution sound
  marker per episode (episode 1: the Innocent bell), set in the shot
  plan, still under the licence gate and the hierarchy.
- [LOCKED Skipper 2026-12-21] BGM and SFX carry dramatic effect that
  follows the story, at specific turning points — a naming, a throne
  changing hands, a city falling, a decision that bends the arc —
  planned in the shot plan as cues anchored to the turning-point
  line. Outside those points sound returns to ordinary story level
  so the turning point feels different. Dramatic effect never
  justifies a copyrighted track or an unverified source, and never
  covers the narration. How far the bed swells is [TEST], awaiting
  Skipper's ear, not locked here.
- [LOCKED Skipper 2026-12-23] Episode 2 reuses episode 1 BGM/SFX.
  Episode 1 audio specifics (five 4 s silences, Innocent bell, slap
  on the first panel of each block, 1.2 s move gap, 2.5 s [NAPAS])
  are episode 1 only. Episode 2+: 3 s breathing silence only at act
  boundaries and the heaviest punches, after the spoken JN summary
  over the rail movement; ordinary block transitions have no
  silence, and the bed/ambience runs under the JN summary.

## VO protection (measured here, mixed in assembly)

- [LOCKED 2026-12-15] Hard gate: while VO speaks, VO sits at least
  6 LU above the bed, measured per VO window from stems; below 6 LU
  is a render FAIL, not a warning. Working target: bed 18-22 LU
  under VO. The mechanism is free, including sidechain ducking —
  the measured result is what is mandatory (episode 2 test measured
  20.6 LU under VO with sidechain ducking, 2026-12-25).
- [TEST 2026-12-25, open-source synthesis: pyloudnorm concept, MIT]
  Gate evidence is a per-VO-window distribution (minimum, p10,
  median of VO-minus-bed), never one integrated average that can
  hide a failing window. One canonical meter only (ffmpeg ebur128
  unless assembly declares another); a second meter may cross-check
  with a written tolerance, never silently replace the number.
  Speech windows come from measured VO onsets; a VAD (e.g. Silero,
  MIT) is only a fallback when onsets are missing, its seconds stay
  in the measurement layer and are reported per line ID, model
  version pinned in the gate report.
- [TEST, date unknown] SFX at a VO word at least 12 LU under VO;
  any 3 s window containing VO keeps VO at least 15 LU above other
  sound. Warnings until they pass a listening test, not hard gates.
- [TEST, date unknown] SFX cue safe gain -18 to -14 dB is an assembly
  manifest warning range; per-cue variation (gain, small pitch
  shift) keeps repeated slap/tick assets from sounding identical.
  Identical cues closer than 3 frames are merged in assembly.
- [LOCKED, date unknown] Ambience per place plus room tone runs under
  the whole cut; digital silence is forbidden. Ambience must be
  plausible for period and place: no audible modern elements
  (traffic, engines, sirens, aircraft, caught modern speech, recorded
  music in the background); a candidate containing them is out, with
  the reason recorded.

## Licence audit and listening gate

- [LOCKED, date unknown] Every asset, music or SFX, is one entry in
  the episode credit manifest (single schema home: story-and-shots):
  id, kind, name, source, licence, exact required attribution text,
  where used, clarity status, plus licence-page URL, sha256, format,
  duration and read date in the entry note. An asset without source,
  licence or sha256 FAILS; production does not proceed to assembly
  with it. Assembly's asset gate makes a render FINAL only when every
  BGM/SFX asset has a verified ledger entry matching the file and is
  not a placeholder in any form; otherwise the render is ANIMATIC.
- [TEST 2026-12-25, open-source synthesis: REUSE/SPDX concept]
  Licence identifiers are canonical where one exists (`CC-BY-4.0`,
  `CC0-1.0`), not free text; the ledger check fails orphans both
  ways — an asset file with no entry, an entry with no file, and
  attribution text with no recorded placement (closing card +
  description). The manifest schema home stays story-and-shots;
  this is validation, not a second schema. Aggregator search
  (e.g. Openverse) stays UNVERIFIED until Skipper adds it to the
  verified source table; NC/SA licences never enter a monetised
  episode.
- [LOCKED, date unknown] Required attribution appears in the caption
  when it fits and always in the episode credit manifest; credit only
  inside the video is not enough for a licence that demands
  description credit.
- [LOCKED, date unknown] G-HUMAN: Skipper hears the bed under its
  segment material and each SFX in its cue context, under real
  narration for episode pop-ups — a pop-up covering narration is a
  FAIL, not a note. The result is recorded as heard; the agent never
  claims to have listened.

## Forbidden

- Reversing the route order, or running generate/synthesise while
  locked off.
- Using an UNVERIFIED source, or claiming "royalty-free" without
  licence evidence in the manifest.
- Mass downloading with bots/scrapers.
- Adding music over dialogue.
- Declaring library tier 2 validated, or any asset usable, before
  the licence audit is complete and the listening test is recorded.
- Importing loudness numbers or mixing parameters from donor skills
  as standards; master loudness has one owner (assembly).
- Redistributing raw asset files standalone, or registering tracks
  or SFX with Content ID / rights-management services.
- Copying donor wording without a licence; unlicensed donors inspire
  concepts in our own words only, mechanics are imported only from
  MIT sources and marked in place.
