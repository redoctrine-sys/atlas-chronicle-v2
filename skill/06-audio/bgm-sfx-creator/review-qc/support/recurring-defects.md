# Recurring defects — BGM/SFX

Failure patterns already paid for; check these first at G-AUDIO.

- **Green gate, uncounted damage.** A cue or asset the checker cannot
  parse is silently skipped and the gate stays green. Unrecognised
  cue kinds, missing anchors and ledger entries without sha256 FAIL
  loudly instead.
- **Royalty-free read as claim-free.** A Pixabay track registered in
  Content ID is chosen without reading the marker; the claim arrives
  after publication. Marker first, certificate kept when marked.
- **Attribution promised, not placed.** A CC BY track is used while
  its exact credit line never reaches the closing card and
  description. The ledger entry carries the exact text before
  assembly, or the asset is out.
- **Bed covering narration.** Mood fits, vocals or level bury the VO.
  VO protection is measured per VO window from stems, and pop-ups are
  heard under real narration, never as raw sounds.
- **SFX confetti.** A sound on every panel/card until density drowns
  the story. One cue = one sound, density cap, slap only on the
  first panel of a block (episode 1 only; ep2+ pattern pending
  Skipper).
- **Designed silence filled by accident.** Music bed, SFX or VO runs
  through a `HENING` cue. Ambience and room tone, when used, continue; the
  -60 dB floor applies to the music bed only. Ordinary transitions
  growing silences the script never designed is the same defect.
  Silence is anchored and counted.
- **Modern ambience in a period scene.** Traffic, engines or caught
  modern speech inside a medieval soundscape. Plausibility is a
  selection gate, with the rejection reason recorded.
- **Obsolete anchors.** A music plan still anchored to a dead script
  version is mixed as-is. Rebuild against the locked script first.
- **Donor numbers imported as gates.** -14 LUFS platform figures,
  tutorial dB levels and words-per-second caps arrive as standards.
  Master loudness belongs to assembly; tutorial numbers stay [TEST]
  diagnostics at most.
