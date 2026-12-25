# Recurring voice-over defects

- Quoting a rate without its basis (pace vs script rate vs film WPM) —
  budgeting error, caught twice in v1 reviews.
- Trusting a locked speed across scripts: episode 2 at speed 92 read
  2.315 with the opening block at 2.527.
- Uniform padding instead of directed gaps; breathing markers that
  produce 0 s and pass silently.
- Double-counting breath: JN pad on top of the Rel transition.
- Pre-record manifest (null durations) used as the timing ruler.
- Word-count basis drift between manifest and script (39-word case,
  episode 2 v2.9).
- Digit-dropping in estimated word timestamps shifting later words.
- Mixed batch (voice/engine changed mid-batch) assembled unchecked.
- Single-line retake at different settings, unlogged, heard only in
  isolation — the join is where the narrator change is audible.
- Per-unit loudness jumps passed through by assembly's single gain;
  the lane check (±0.5 dB of batch median) exists to catch them here.
- Trusting ASR timestamps on a wrong transcript; diff first,
  timestamps second.
- Claiming an agent listening judgement; only Skipper's ear decides.
