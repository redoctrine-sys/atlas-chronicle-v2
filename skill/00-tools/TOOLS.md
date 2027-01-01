# Tools to install, per stage and skill

Canonical install list for Atlas Chronicle v2, compiled 2026-12-25
from each skill's open-source synthesis file and the scripts that
actually ship in this repository. One rule, one home: skill files
keep the *why* (synthesis, rules); this file is the only *what to
install* list. If a skill adopts or drops a tool, update this file
and log it in the repository root `CHANGELOG.md` in the same commit.

How to read the tables:

- **Required** — a shipped script or a locked procedure fails
  without it. **Optional [TEST]** — trial proposal from a synthesis
  file; install only when that trial runs, and pin the exact
  version then. **Concept only** — vocabulary/pattern borrowed,
  code not adopted; do not install for Atlas.
- **Version** — the version measured on the production VM on
  2026-12-25, or "pin at adoption" where nothing is installed yet.
  No version here is a claim about the latest upstream release.
- **VM** — installed status on the production VM, measured
  2026-12-25 (`python3` 3.12.3, `/usr/bin/python3`). Re-measure
  before trusting it on another machine.
- GPL/LGPL tools (FFmpeg build, ExifTool, pandoc) run as external
  subprocesses only; their code is never vendored into this repo.

## Base (every stage)

| Tool | Version | Licence | Install | Need | VM |
|---|---|---|---|---|---|
| Python 3 | 3.12.3 | PSF-2.0 | system package (`python3`) | Required — every checker/fixture script is stdlib Python unless a stage below adds more | Installed |
| Git | 2.43.0 | GPL-2.0 (external) | system package (`git`) | Required | Installed |
| Git LFS | 3.6.1 | MIT | system package (`git-lfs`), then `git lfs install` | Required — raw-asset binaries are LFS objects | Installed |
| Node.js + npm | v24.22.1 | MIT | system package (`nodejs npm`) | Optional — only if a JS concept below is ever adopted as a runtime; no JS ships today | Installed |

## reference/skill/reference-deconstructor

Measure-first deconstruction in three modes [TEST]. The checker
itself is stdlib Python; the measuring tools are per mode.

| Tool | Mode | Version | Licence | Install | Need | VM |
|---|---|---|---|---|---|---|
| PySceneDetect | video | pin at adoption | BSD-3-Clause | `pip install scenedetect` | Optional [TEST] — shot/cut list; pair with FFmpeg `scdet` | Not installed |
| FFmpeg + ffprobe | video | 9.1 (GPL build, external) | LGPL/GPL by build | system package (`ffmpeg`) | Required for mode video (the mode itself is [TEST]) — probe, keyframes, `scdet` comparator | Installed |
| faster-whisper | video | pin at adoption | MIT | `pip install faster-whisper` | Optional [TEST] — transcript with word timing | Not installed |
| librosa | video | pin at adoption | ISC | `pip install librosa` | Optional [TEST] — tempo/beat/energy curve | Not installed |
| OpenCV | video/image | 5.1.0.95 (`opencv-python-headless`, cv2 5.1.0) | Apache-2.0 | `pip install opencv-python-headless` in `~/workspace/tools/atlas-visual-venv` | Optional [TEST] — optical flow camera motion, Canny edge density, Laplacian texture in measure scripts | Installed (venv) |
| colorgram.py | image | 1.2.0 | MIT | `pip install colorgram.py` in visual venv | Optional [TEST] — precise palette + shares + HSL in measure_image | Installed (venv) |
| ExifTool | image | pin at adoption | Artistic/GPL (external) | system package (`libimage-exiftool-perl`) | Optional [TEST] — EXIF/IPTC/XMP provenance | Not installed |
| Tesseract | image | 5.3.4 | Apache-2.0 | system package (`tesseract-ocr`) | Optional [TEST] — OCR label/subtitle text + word count in measure_image | Installed |
| ImageHash | image | 5.0.3 | BSD-2-Clause | `pip install ImageHash` in visual venv | Optional [TEST] — phash/dhash/ahash, frame-pair similarity in measure scripts | Installed (venv) |
| Pillow | image | 10.2.0 system (13.0.0 in visual venv) | MIT-CMU | `pip install Pillow` | Required for mode image (the mode itself is [TEST]) — `measure_image.py` imports it at top level; histogram/luminance proof | Installed |
| scikit-image | image | pin at adoption | BSD-3-Clause | `pip install scikit-image` | Optional [TEST] — edge/saliency measurement | Not installed |
| trafilatura | text | pin at adoption | Apache-2.0 | `pip install trafilatura` | Optional [TEST] — main-text extraction; pair with Readability | Not installed |
| Mozilla Readability | text | pin at adoption | Apache-2.0 | `npm install @mozilla/readability` | Optional [TEST] — article isolation comparator | Not installed |
| pandoc | text | pin at adoption | GPL-2.0-or-later (external) | system package (`pandoc`) | Optional [TEST] — document conversion, never vendored | Not installed |
| Reverse-any-video | video | — | MIT | do not install | Concept only — probe→cuts→keyframes→style-spec pattern | — |

## skill/01-script/script-forge

Stdlib Python only (`script_stage.py`, `script_check.py`,
`lint_rules.py`). Nothing extra to install.

## skill/02-voice-over/vo-production

Manifest and gate scripts are stdlib Python. The ASR gate is
[TEST] and runs outside the repo.

| Tool | Version | Licence | Install | Need | VM |
|---|---|---|---|---|---|
| WhisperX | pin at adoption | BSD-2-Clause | `pip install whisperx` (pulls torch — large, install only for the ASR trial) | Optional [TEST] — word timestamps, transcript diff vs locked script | Not installed |
| Silero VAD | pin at adoption | MIT | `pip install silero-vad` (pulls torch) | Optional [TEST] — speech spans, truncated-line check | Not installed |

## skill/03-raw-asset

Checker scripts are stdlib Python except `kepung_check.py` and
`panah_contact_check.py` (Pillow, in `creator/scripts/`); the
asset production code under `*/creator/scripts/*` is what needs
the imaging stack. Versions below are the system python3;
the visual venv carries newer Pillow/NumPy/SciPy (13.0.0 /
2.5.5 / 1.18.1, measured 2026-12-26) — results can differ
between interpreters, so record which one ran.

| Skill | Tool | Version | Licence | Install | Need | VM |
|---|---|---|---|---|---|---|
| still, environment, typography, troop/shield/flag/coa, data-sheets, rel-thumbnail, rel-timeline, banner-label, panah-gerak, panah-contact, kepung | Pillow | 10.2.0 | MIT-CMU | `pip install Pillow` | Required — crop/resize/contact-sheet/alpha proof, deterministic hash+dimensions | Installed |
| environment, troop/shield, banner-label, data-sheets, panah-gerak, typography | NumPy | 1.26.4 | BSD-3-Clause | `pip install numpy` | Required — DEM/mask/wash array work in asset code | Installed |
| environment, data-sheets (`info.py`), banner-label (`wash_label.py`) | SciPy | 1.11.4 | BSD-3-Clause | `pip install scipy` | Optional for environment and effects since 2026-12-29: `ndimage_np.py` replaces `scipy.ndimage` when it is absent. Still imported by the old `info.py` and `wash_label.py` | Installed |
| environment, data-sheets (`info.py`), banner-label (`wash_label.py`), scene, motion | Shapely | pin at adoption | BSD-3-Clause | `pip install shapely` | Required for the engine-inventory code that imports it (geometry, incl. scene/motion) and for the environment sheet scripts `buat_sheet_base_bersih.py`/`buat_sheet_map_rapat.py` (option-B reference sheets, SUPERSEDED by palet v4 §1L 2026-12-27 — provenance only, do not render new base maps from them); not needed by the v2 checkers; also absent from the visual venv, so venv python alone cannot run that code | **Not installed** |
| shield, scene, motion (direct `cv2` imports) | OpenCV (`cv2`) | 5.1.0.95 headless | Apache-2.0 | visual venv (see reference section) | Required for the engine-inventory code that imports it; run that code with the visual venv python (which still lacks Shapely) | Installed (venv) |
| environment | FFmpeg | 9.1 (GPL build, external) | LGPL/GPL by build | system package (`ffmpeg`) | Required — war-frame sequence encode in asset code | Installed |
| typography | fontTools | 4.46.0 | MIT | `pip install fonttools` | Optional [TEST] — verify bundled font name/weight/licence metadata in gate | Installed |
| typography | Alegreya fonts | bundled in `typography/result/font/alegreya/` | SIL OFL 1.1 | none — licence file travels with the fonts | Required asset, not a tool | In repo (LFS) |
| typography | Cormorant SC fonts | bundled in `typography/result/font/cormorant-sc/` | SIL OFL 1.1 | none — `OFL.txt` travels with the fonts | Required asset (primary map/data-sheet font), not a tool | In repo (LFS) |
| typography | Italianno fonts | bundled in `typography/result/font/italianno/` | SIL OFL 1.1 | none — `OFL.txt` travels with the fonts | Required asset (primary font), not a tool | In repo (LFS) |
| banner-label | Antigravity CLI (`agy`) | 1.6.4 (`~/.local/bin/agy`, measured 2026-12-26) | proprietary service CLI | vendor install; account/quota managed outside this repo | Required route for the locked Gemini banner base (made via `agy`); quota can return 429 — record usage, never credentials | Installed on VM |
| footage-finder | Wikimedia Commons API, Openverse API | — | per-file / per-item CC | none — HTTP APIs, candidate discovery only, never licence proof | Required route, no install | — |
| environment | MapLibre GL JS | — | BSD-3-Clause | do not install | Concept only — continuous-zoom mental model; Atlas renders offline frames | — |
| banner-label | Lucide | — | ISC | do not install | Concept only — drawing-grid discipline; glyphs do not enter Atlas | — |

Datasets (Cliopatria CC BY 4.0, Natural Earth public domain, AWS
Terrain Tiles) are data with their own attribution rules in the
environment skill, not installable tools.

## skill/04-shot-plan/story-and-shots

Stdlib Python only (`shotplan_check.py`). Nothing extra to install;
it consumes the 02 VO manifest and 03 asset manifests.

## skill/05-video-creator (scene, motion, effects, sync)

All four function skills ship stdlib-Python checkers only; the
engine-inventory code copied into their `creator/scripts/`
(scene/motion/effects) additionally imports Pillow, NumPy and
SciPy, scene/motion also Shapely and OpenCV (see 03 rows);
the renderer in use and what is left of engine v1: ENGINE-MAP. Every open-source name in their
synthesis files is concept/vocabulary, not an adopted runtime
— installing them today would be bloat.
Adopting any one needs its own decision and a row change here.

| Skill | Tool | Licence | Status |
|---|---|---|---|
| scene | Yoga, Taffy | MIT | Concept only — layout as declared rects |
| scene | Kiwi / kiwisolver | BSD-3-Clause | Concept only — required vs preferred constraints |
| scene | OpenColorIO | BSD-3-Clause | Concept only — one declared colour config; full ACES not adopted |
| scene | culori (JS), colour-science (Python) | MIT, BSD-3-Clause | Optional [TEST] — numeric colour difference if a checker is built; neither installed |
| scene | three.js, PixiJS filters | MIT | Concept only — light/filter vocabulary; standing three.js limits kept |
| motion | MapLibre GL JS, deck.gl | BSD-3-Clause, MIT | Concept only — centre+zoom camera declaration |
| motion | anime.js | MIT | Concept only — tween/stagger/spring vocabulary; open alternative if a JS engine is adopted |
| motion | GSAP | proprietary no-charge, NOT open source | Concept only — code/licence not adopted |
| motion | lottie-web, Rive runtimes | MIT | Concept only — deterministic seek / rig-state vocabulary; editor dependency rejected |
| motion | XState | MIT | Concept only — explicit states/guards; runtime not adopted |
| effects | PixiJS, pixijs/filters, three.js | MIT | Concept only — mask/filter/shader vocabulary; renderer not adopted |
| effects | XState | MIT | Concept only — beat/Rel state declaration |
| sync | wavesurfer.js | BSD-3-Clause | Concept only — waveform+regions audit surface; player not adopted |
| sync | WhisperX | BSD-2-Clause | Optional [TEST] — forced-alignment word timestamps; same install as 02, not installed |

## skill/06-audio/bgm-sfx-creator

Ledger/cue checker scripts are stdlib Python; the copied
`build_audio_v4.py` engine code imports NumPy. Measurement synthesis is
[TEST]; the canonical loudness meter is FFmpeg `ebur128` (07 owns
the master).

| Tool | Version | Licence | Install | Need | VM |
|---|---|---|---|---|---|
| FFmpeg (`ebur128`) | 9.1 (GPL build, external) | LGPL/GPL by build | system package (`ffmpeg`) | Required — canonical loudness measurement | Installed |
| pyloudnorm | pin at adoption | MIT | `pip install pyloudnorm` | Optional [TEST] — per-VO-window loudness distribution | Not installed |
| Silero VAD | pin at adoption | MIT | `pip install silero-vad` | Optional [TEST] — speech windows only when VO onsets missing; same install as 02 | Not installed |
| librosa | pin at adoption | ISC | `pip install librosa` | Optional [TEST] — pre-listening flags only, never replaces the ear | Not installed |
| REUSE / SPDX | — | multi | do not install | Concept only — canonical licence identifiers, orphan check | — |

## skill/07-assembly/assembly-and-delivery

| Tool | Version | Licence | Install | Need | VM |
|---|---|---|---|---|---|
| Pillow + NumPy | 10.2.0 / 1.26.4 | MIT-CMU / BSD-3-Clause | `pip install Pillow numpy` | Required for copied engine code (`credits.py`, `rel_fullscreen_engine.py`, `efek_assembly.py`); assembly checkers are stdlib | Installed |
| FFmpeg + ffprobe (with libass) | 9.1 (GPL build, external; `ass`/`subtitles`, `loudnorm`, `ebur128` filters verified present 2026-12-25) | LGPL/GPL by build | system package (`ffmpeg`) | Required — concat, filtergraph assembly, subtitle burn-in, loudnorm two-pass, probing; binary never committed | Installed |
| pysubs2 | pin at adoption | MIT | `pip install pysubs2` | Optional [TEST] — subtitle pattern; shipped `build_subtitles.py` is stdlib today | Not installed |
| faster-whisper / WhisperX | pin at adoption | MIT / BSD-2-Clause | see 02 | Optional [TEST] — QC ear on the finished file; NOT MEASURED until shipped | Not installed |
| HyperFrames | pin exact 0.x at adoption | Apache-2.0 | `npm install hyperframes` | Optional [TEST] — Rel/data-sheet candidate only; pure-FFmpeg path stays fallback | Not installed |
| MediaInfo, PyAV | — | BSD-2-Clause, BSD-3-Clause | do not install yet | Concept only — second metadata reader / frame-level QC if ffprobe proves insufficient | — |

Rejected as dependencies (recorded in the assembly synthesis, do
not re-propose without new evidence): Remotion (source-available
licence), MoviePy, ffmpeg-python, Editly, ffmpeg.wasm, Manim,
Shotcut/Kdenlive/QCTools as core, ffmpeg-normalize until its
licence file is verified.

## skill/08-qc (continuity-review, video-qa)

| Skill | Tool | Version | Licence | Install | Need | VM |
|---|---|---|---|---|---|---|
| continuity-review | — | — | — | — | Stdlib Python only (`manifest_audit.py`) | — |
| video-qa | Pillow + NumPy | 10.2.0 / 1.26.4 | MIT-CMU / BSD-3-Clause | `pip install Pillow numpy` | Required for copied QC code (`pixel_qc.py`) | Installed |
| video-qa | FFmpeg + ffprobe | 9.1 (GPL build, external) | LGPL/GPL by build | system package (`ffmpeg`) | Required — `blackdetect`/`freezedetect`/`silencedetect`/`scdet`/`ebur128` in `video_qc.py`, contact sheets | Installed |
| video-qa | PySceneDetect | pin at adoption | BSD-3-Clause | `pip install scenedetect` | Optional [TEST] — cut-detection comparator vs `scdet`, never cut truth | Not installed |
| video-qa | OpenCV | 5.1.0.95 headless | Apache-2.0 | visual venv (see reference section) | Optional [TEST] — frame diff, colour histogram, label sharpness; available now | Installed (venv) |
| video-qa | Whisper | pin at adoption | MIT (code + weights) | see 02 (faster-whisper/WhisperX) | Optional [TEST] — back-transcription ear; re-listen list, never auto-FAIL | Not installed |

Rejected (recorded in the video-qa synthesis): QCTools and
MediaInfo as new dependencies, VMAF/PSNR/SSIM as quality gates,
single QC score without a locked rubric.

## Summary: what is missing on the VM today

Required but not installed (only for v1 engine-inventory code
across raw-asset, scene and motion — not for any v2 checker,
and absent from the visual venv too): **Shapely**. OpenCV installed
2026-12-25 in `~/workspace/tools/atlas-visual-venv` with
colorgram.py + ImageHash; tesseract-ocr 5.3.4 system package.
Measure scripts run with that venv's python for the visual
measurements and degrade to NOT MEASURED under plain python3.

Everything else missing is Optional [TEST] and installs only when
its trial runs — the heavy ones (WhisperX/Silero pull torch) are
deliberately not pre-installed.

> Catatan 2027-01-01: skrip sekali pakai yang disebut di berkas ini (`buat_sheet_base_bersih.py`, `buat_sheet_map_rapat.py`, `build_audio_v4.py`) sudah dihapus atas perintah Skipper; ambil dari riwayat git bila perlu.
