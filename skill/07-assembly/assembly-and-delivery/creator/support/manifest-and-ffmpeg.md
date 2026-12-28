# Declarative assembly manifest + FFmpeg procedure

Template and procedure only; every rule and number lives in
`../assembly-rules.md`. Pattern adopted 2026-12-25 from Editly/MLT
(declarative spec) and HyperFrames (deterministic, seekable render):
the manifest is the single render input, the pre-assembly validator
(`review-qc/scripts/manifest_check.py`) refuses to run on a bad
manifest, and re-rendering the same manifest + locked assets gives
the same result. FFmpeg/ffprobe are external binaries; nothing here
is downloaded, installed, linked or bundled.

The combined per-unit manifest (05) and the VO manifest (02) are
inputs used to build this assembly manifest; this file is the
single render input built from them, not a second source of truth.

## Field mapping from the VO manifest (02)

| 02 vo-manifest | assembly manifest | note |
|---|---|---|
| `id_baris` | `lines[].id` | JN codes included, ordinary lines |
| `teks_kanon` | `lines[].text` | canonical spelling, never `teks_tts` |
| `berkas` | `lines[].vo_file` | |
| `durasi_dtk` | `lines[].duration_s` | real WAV duration |
| `jeda_sesudah_rancang` | `lines[].pause_after_s` | designed pause; required, equals script jeda where written |
| `kata_ts` | `lines[].kata_ts` | per-word `{kata,i,mulai_s,selesai_s,ts_sumber}`, relative to line start; `ts_sumber` is per word, never a line field |
| `berkas` + `sha256` | `lines[].vo_file` (bound) | basename + WAV sha256 must match the VO manifest unit; FINAL without `--vo-manifest` is NOT MEASURED |
| `onset_dtk` | — | first frame above −50 dBFS **inside** the WAV; never a timeline position |

`onset_s` is the line's timeline position from the final onsets
file, computed by the integrator/assembly placement step (block
onset + designed pauses + Rel phase durations). It is not
`onset_dtk`. Consumers never add shift parameters on top of final
onsets (assembly-rules, VO placement).

## Manifest template (`assembly-manifest.json`)

```json
{
  "schema": "assembly-manifest/1",
  "episode": "baghdad-1251-1264",
  "script_sha256": "<sha256 of locked script>",
  "vo_manifest": "vo-manifest.json",
  "format_file": "format/v<locked>.json",
  "font_dir": "peta/fonts/",
  "subtitle_names": ["Badr al-Din Lu'lu'"],
  "jalur_renderer": "render_frame_peta.py",
  "subtitle_dibakar_di": "07-assembly",
  "subtitle_terbakar": false,
  "status_kunci": {"mask": "TEST", "banner": "UJI"},
  "output": {"width": 1920, "height": 1080, "fps": 24,
             "kind": "FINAL|ANIMATIC"},
  "acts": [
    {"id": "act-1", "title": "<act title>", "chapter_title": "<poetic> (<years>)",
     "blocks": [
       {"id": "B01", "heading": "Blok 1 — <family> · <visit> (<years>)",
        "onset_s": 0.0,
        "rel_in": {"background": "rel/bg.png", "rel": "rel/rail.png",
                   "script": "<full script description>",
                   "still": "stills/B01.png", "map": "maps/B01.png",
                   "peta_jenis": "world",
                   "fase": [
                     {"nama": "rail-move", "mulai_s": 0.0,
                      "selesai_s": 2.5, "jenis": "gerak"}]},
        "lines": [
          {"id": "B1-01", "text": "<locked VO text exactly>",
           "vo_file": "vo/B1-01.wav", "onset_s": 2.5,
           "duration_s": 4.10, "pause_after_s": 0.0,
           "kata_ts": [{"kata": "<word>", "i": 0, "mulai_s": 0.0,
                        "selesai_s": 0.3, "ts_sumber": "listened"}],
           "burn_in": true,
           "images": [{"file": "img/B1-01a.png", "kind": "map",
                       "display": "fullscreen", "owner": "05",
                       "potong_kata": null, "fallback_tier": 0}]},
          {"id": "JN1", "text": "<locked JN summary of Blok 1>",
           "vo_file": "vo/JN1.wav", "onset_s": 7.0,
           "duration_s": 3.0, "pause_after_s": 10.0,
           "images": []}
        ]},
       {"id": "B02", "heading": "Blok 2 — <family> · <visit> (<years>)",
        "onset_s": 7.0,
        "rel_in": {"background": "rel/bg.png", "rel": "rel/rail.png",
                   "script": "<full script description>",
                   "still": "stills/B02.png", "map": "maps/B02.png",
                   "peta_jenis": "world", "jn_line_id": "JN1",
                   "fase": [
                     {"nama": "rail-jn", "mulai_s": 7.0,
                      "selesai_s": 10.0, "jenis": "jn"},
                     {"nama": "hening", "mulai_s": 10.0,
                      "selesai_s": 13.0, "jenis": "silence"},
                     {"nama": "quote", "mulai_s": 13.0,
                      "selesai_s": 20.0, "jenis": "quote",
                      "quote": "<verified quote text>"}]},
        "lines": [
          {"id": "B2-01", "text": "<locked VO text exactly>",
           "vo_file": "vo/B2-01.wav", "onset_s": 20.0,
           "duration_s": 4.0, "pause_after_s": 0.0,
           "images": [{"file": "img/B2-01a.png", "kind": "still",
                       "display": "fullscreen", "owner": "05",
                       "potong_kata": null, "fallback_tier": 0}]}
        ]}
     ]}
  ],
  "audio": {"vo_ref_lufs": -23.0,
            "beds": [{"act": "act-1", "file": "audio/bed-act1.wav"}],
            "sfx_cues": "sfx_cues.json", "cues": "cues.json",
            "room_tone": "audio/room.wav",
            "assets_dir": "audio",
            "credits_manifest": "credits-manifest.json",
            "description": "description.txt",
            "credit_card": "credit-card.txt"},
  "subtitles": {"ass": "subs.ass", "srt": "subs.srt", "burn_in": true}
}
```

- JN lines are ordinary entries in `lines` with text, `vo_file`,
  `onset_s`, `duration_s` — spoken over rail movement and subtitled
  like any line. The JN summary is the last line of the finished
  block (script membership); the destination block's
  `rel_in.jn_line_id` points back at it, the destination `onset_s`
  is the transition start, and its `jn` fase covers the JN
  interval. At an act boundary the JN `pause_after_s` totals the
  sequential markers (hening 3 s + quote 7 s = 10 s) while the
  silence and quote fase cover their sub-gaps in that order.
- `rel_in` carries all five Rel inputs (Background, Rel, Script,
  Still, Map) plus `peta_jenis`. `fase` is the single home for
  phase timing: silence/quote cues are read from its timed entries
  (`jenis: silence|quote`), never from separate `silence_s`/`quote`
  fields and never recomputed.
- `"burn_in": false` on a line (quote card) hides only the burned
  subtitle; the SRT stays complete. It is valid only while the line
  interval overlaps a quote `fase`, and that fase's
  quote text must equal a script [QUOTE ...] entry.
- Block `heading` + line membership equal the script headings
  (`## PROLOG` / `### Blok n` segments); merging blocks to skip a
  Rel transition FAILs. Every `fase` lies inside its block span
  (`onset_s` to next block onset / last line end); silence fase
  never overlaps VO.
- `audio` keys are a closed set; unknown keys FAIL. `room_tone` is
  required; `bed` (single) or `beds[]` (one `{act, file}` per act)
  is required unless `gate0_decision` records a written no-bed
  decision. `sfx_cues.json` cue ids link through `cues.json`
  `asset_id` to the credits entry id (05 output contract).

Credits: `credits_manifest` is the real 06 ledger
(`credits-manifest/1`, `aset[]` with `file=`/`sha256=` in
`catatan`, resolved under `audio.assets_dir`) or the 06 asset
catalog (`assets[]`, kind BGM/SFX). Both are judged by 05's
`ledger_check.py` — catalog entries actually used are converted to
ledger shape and run through the same judge (exact
`verified-provenance` status only; `attribution_required` never
trusted). Every used bed/room-tone/SFX asset needs an entry, and
attribution placement is checked against `description` +
`credit_card`. Invented credit shapes never pass FINAL.

Validation before any render (refuse, do not patch) is
`review-qc/scripts/manifest_check.py --manifest
assembly-manifest.json --script <locked script> --vo-manifest
vo-manifest.json --description description.txt --credit-card
credit-card.txt` (add `--final` for a FINAL render): schema and
script sha256, line text/order/directed pauses equal to the locked
script, blocks equal to script headings, `fallback_tier` present
and 0, duplicate image content by sha256, multi-image lines
carrying `potong_kata` or a written reason, Rel five inputs per
transition, VO binding, credits complete for FINAL. Exit 1 =
refuse and return to the owning stage; exit 3 = NOT MEASURED
(e.g. no `--script`, no VO manifest for FINAL, no placement
files), gate not passed.

## Command discipline

- Build each filtergraph/argument list as data in code, print it,
  inspect it, then execute; append the exact command line, tool
  version and exit code to the render log. A result without its
  logged command is not reproducible and not evidence.
- Probe before joining: segment fingerprints must match
  (codec/size/fps/pix_fmt/audio layout).

```bash
ffprobe -v error -select_streams v:0 \
  -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt,color_primaries \
  -show_entries format=duration -of json seg-001.ts
```

## Concat (uniform `.ts` + demuxer)

Segments are named zero-padded in manifest order (`seg-001.ts`,
`seg-002.ts`, …) and `concat.txt` is written from that same ordered
list — never a lexical glob (`seg-10` before `seg-2`).

```bash
# per segment: uniform intermediate (same codec/size/fps/pix_fmt)
ffmpeg -i segment.mp4 -c copy -bsf:v h264_mp4toannexb seg-001.ts
# concat.txt from the manifest segment order, one line per segment:
#   file 'seg-001.ts'
#   file 'seg-002.ts'
ffmpeg -f concat -safe 0 -i concat.txt -c copy joined.mp4
```

Never the concat filter for episode montage (drops/trims the first
segment — recurring defect). Verify joined duration against the sum
of segment durations and the manifest.

## Final sequence: burn-in, then loudness, then mux

Order is mandatory: the mux input is the burned file. A `final.mp4`
muxed from unburned `joined.mp4` has no subtitles and fails the
gate however green the other checks are.

```bash
# 1. subtitle burn-in (ASS style from the locked format; fonts explicit)
ffmpeg -i joined.mp4 -vf "ass=subs.ass:fontsdir=peta/fonts" -c:a copy burned.mp4
# 2. loudness: one episode gain + limiter (assembly-rules owns the recipe)
ffmpeg -i burned.mp4 -i master.wav -map 0:v -map 1:a \
  -af "apad" -t <video duration s, from ffprobe> \
  -c:v copy -c:a aac -b:a 320k final.mp4
# 3. re-measure the encoded file; this figure is the gate evidence
ffmpeg -i final.mp4 -af ebur128=peak=true -f null -
```

`apad` pads audio to the video duration and `-t` ends at the probed
video length — never mux with bare `-shortest` on unpadded audio. The render log must show `burned.mp4` as the mux input;
checklist frame evidence (one frame per block) proves the plaque.

## Loudness: one path (measure, one gain, limiter, re-measure)

The recipe is locked in assembly-rules (one episode gain, frozen
ceiling, limiter retries). There is no loudnorm apply pass;
loudnorm/ebur128 here are measurement only (ffmpeg-normalize
measure→apply→summary pattern, implemented with the external
ffmpeg binary; that tool is not a dependency and its licence
metadata is unverified).

`vo_ref_lufs` is the integrated loudness of the VO stem alone —
all lines placed at final onsets, before bed/SFX — measured with
ebur128. `gain = -16 - vo_ref_lufs`, identical for every segment
and act.

```bash
# measure the VO stem -> vo_ref_lufs (Summary I:), record in manifest+log
ffmpeg -i vo_stem.wav -af ebur128=peak=true -f null -
# measure the premaster (VO+bed+SFX+room tone) before mastering
ffmpeg -i premaster.wav -af ebur128=peak=true -f null -
# apply the one frozen gain; alimiter ceiling = -1.5 dBTP pre-encode
# target (linear 0.84). On peak excess: limit the SFX stem first,
# then retry the premaster, max 3 retries (assembly-rules).
ffmpeg -i premaster.wav -af "volume=<gain>dB,alimiter=limit=0.84:level=false" -ar 48000 master.wav
```

Record before/after integrated loudness and true peak plus the
exact commands in the render log. A loudnorm `output_i` figure is
never reported as the result; the encoded file's ebur128 summary
is.
