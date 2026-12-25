# Open-source synthesis — assembly [2026-12-25]

From `riset-assembly-opensource-20261225.md` (read-only research;
nothing downloaded or installed). Stars are order-of-magnitude
signals from 2026-12-25, not quality scores; no score without a
rubric. Adopting any dependency needs its own decision; patterns
adopted into our own code are marked as such.

## Top 3 adopted

1. **FFmpeg + ffprobe as external CLI, ffmpeg-normalize two-pass
   pattern** [adopted as procedure]. One combination covers concat,
   filtergraph assembly, libass subtitle burn-in, loudnorm two-pass
   measurement and ebur128 re-measurement, black/freeze/silence
   detection and JSON probing. External subprocess keeps the
   LGPL/GPL-build licence out of this repo; the binary is never
   committed or redistributed. Filtergraphs are built as data from
   the manifest and logged verbatim (the ffmpeg-python idea, without
   the unmaintained dependency). ffmpeg-normalize itself is not
   adopted as a dependency until its licence file is verified
   (GitHub metadata showed NOASSERTION; secondary sources say MIT).
2. **Declarative manifest (Editly/MLT pattern) + deterministic
   render (HyperFrames pattern)** [manifest adopted; HyperFrames
   TEST]. One manifest is the only render input;
   `review-qc/scripts/manifest_check.py` refuses to run on missing
   assets/Rel/VO, fallback, or text/sha mismatch. HyperFrames (Apache-2.0, HTML/CSS
   seekable -> MP4) is a [TEST] candidate for Rel Fullscreen / data
   sheets only: pin the exact version (0.x moves fast), prove
   determinism at 1080p over full duration, keep the pure-FFmpeg
   path as fallback. It does not replace the locked map engine
   without Skipper's verdict.
3. **pysubs2 + libass pattern for subtitles; faster-whisper /
   WhisperX as QC ear** [pattern adopted; tools not dependencies].
   Subtitles are written from locked text (ASS plaque + SRT sidecar)
   so place/person names cannot be misheard. ASR as a review-qc ear
   (transcribe the finished file, diff against the manifest,
   findings never auto-corrections) is planned, not implemented:
   a [TEST] checklist item points at the 02 `asr_diff.py` pattern;
   until it ships it is NOT MEASURED.

Supporting adoptions: QCTools' filter list (blackdetect,
freezedetect, silencedetect, signalstats, cropdetect) as the
review-qc detection menu, not the GUI (GPL-3.0, GUI parts BSD-3 per
research; technique borrowed, no code copied); MediaInfo as a second
metadata reader when ffprobe is ambiguous; PyAV noted if ffprobe CLI
ever proves insufficient for frame-level QC.

## Rejected (recorded, do not re-propose without new evidence)

- Remotion as a core dependency — source-available, non-OSI licence
  with a company-size threshold; frame-as-function idea adopted,
  code not.
- Shotcut / Kdenlive / QCTools as core — GPL-3.0 GUI editors/archive
  tools, wrong shape for a deterministic agent pipeline; MLT XML and
  the QC filter list adopted as ideas.
- MoviePy for final render — numpy-per-frame architecture, slower
  than FFmpeg by its own README; wrong cost at 1080p feature length.
- ffmpeg-python and Editly as dependencies — good patterns,
  maintenance stopped/slow (2024-08 / 2025-05); patterns adopted in
  our own code instead.
- ASR as subtitle author — Atlas already holds locked text + timing;
  ASR only adds name errors. QC position only.
- ffmpeg.wasm — GPL core, browser render irrelevant to local 1080p.
- Manim as assembly engine — mathematics-animation domain; a second
  home without need.
