# Declarative assembly manifest + FFmpeg procedure

Template and procedure only; every rule and number lives in
`../assembly-rules.md`. Pattern adopted 2026-12-25 from Editly/MLT
(declarative spec) and HyperFrames (deterministic, seekable render):
the manifest is the single render input, validation refuses to run,
and re-rendering the same manifest + locked assets gives the same
result. FFmpeg/ffprobe are external binaries; nothing here is
downloaded, installed, linked or bundled.

## Manifest template (`assembly-manifest.json`)

```json
{
  "schema": "assembly-manifest/1",
  "episode": "baghdad-1251-1264",
  "script_sha256": "<sha256 of locked script>",
  "format_file": "format/v<locked>.json",
  "font_dir": "peta/fonts/",
  "output": {"width": 1920, "height": 1080, "fps": 30,
             "kind": "FINAL|ANIMATIC"},
  "acts": [
    {"id": "act-1", "title": "<act title>", "chapter_title": "<poetic> (<years>)",
     "blocks": [
       {"id": "B01", "heading": "<script heading>",
        "onset_s": 0.0,
        "rel_in": {"background": "rel/bg.png", "still": "stills/B01.png",
                   "description": "<full script description>",
                   "fase": ["zoom-out", "rail-move", "still-fullscreen", "into-map"],
                   "jn": true, "silence_s": 0, "quote": null},
        "lines": [
          {"id": "B01-01", "text": "<locked VO text exactly>",
           "vo_file": "vo/B01-01.wav", "onset_s": 12.40,
           "duration_s": 4.10, "pause_after_s": 0.5,
           "images": [{"file": "img/B01-01a.png", "kind": "map",
                       "display": "fullscreen", "owner": "04",
                       "potong_kata": null, "fallback_tier": 0}]}
        ]}
     ]}
  ],
  "audio": {"vo_ref_lufs": -23.0, "bed": "audio/bed-act1.wav",
            "sfx_cues": "sfx_cues.json", "room_tone": "audio/room.wav",
            "credits_manifest": "credits-manifest.json"},
  "subtitles": {"ass": "subs.ass", "srt": "subs.srt", "burn_in": true}
}
```

Validation before any render (refuse, do not patch): schema and
script sha256 match; every line text equals the locked script; every
`fallback_tier` is 0; multi-image lines carry `potong_kata` or a
written reason; Rel five inputs present per transition; VO files
exist with real durations; credits manifest complete for FINAL.
`onset_s` values are final onsets — consumers never add shift
parameters on top (assembly-rules, VO placement).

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
  -show_entries format=duration -of json segment.ts
```

## Concat (uniform `.ts` + demuxer)

```bash
# per segment: uniform intermediate (same codec/size/fps/pix_fmt)
ffmpeg -i segment.mp4 -c copy -bsf:v h264_mp4toannexb segment.ts
printf "file '%s'\n" seg-*.ts > concat.txt
ffmpeg -f concat -safe 0 -i concat.txt -c copy joined.mp4
```

Never the concat filter for episode montage (drops/trims the first
segment — recurring defect). Verify joined duration against the sum
of segment durations and the manifest.

## Loudness two-pass (ffmpeg-normalize pattern)

Pattern from slhck/ffmpeg-normalize (measure -> apply with measured
values -> print summary -> non-zero exit on failure), implemented
with the external ffmpeg binary; the tool itself is not a dependency
(its licence metadata needs verification before any adoption).
Target figures are assembly's own lock — see assembly-rules.

```bash
# pass 1: measure
ffmpeg -i premaster.wav -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -f null -
# pass 2: apply with measured_I/TP/LRA/thresh/offset from pass 1 (linear=true when possible)
ffmpeg -i premaster.wav -af loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=<..>:measured_TP=<..>:measured_LRA=<..>:measured_thresh=<..>:offset=<..>:linear=true -ar 48000 master.wav
# mux without -shortest; pad audio to video duration
ffmpeg -i joined.mp4 -i master.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k final.mp4
# re-measure the encoded file; this figure is the gate evidence
ffmpeg -i final.mp4 -af ebur128=peak=true -f null -
```

Record before/after integrated loudness and true peak plus the exact
commands in the render log (the ENCODER_SETTINGS idea). Where the
episode-gain recipe in assembly-rules applies (frozen gain + limiter
retries), it wins over a plain loudnorm pass; loudnorm here is the
measurement/verification pattern, not a per-piece normaliser.

## Subtitle burn-in

```bash
ffmpeg -i joined.mp4 -vf "ass=subs.ass:fontsdir=peta/fonts" -c:a copy burned.mp4
```

The ASS style (plaque) is generated from the locked format; see
`subtitles.md`. Fonts come from the episode font folder explicitly,
never a silent system fallback.
