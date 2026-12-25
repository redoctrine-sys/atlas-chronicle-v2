# vo-manifest.json contract (schema 1.0)

Written by `creator/scripts/vo_manifest.py` from the locked script plus
the VO folder (plus the exact TTS texts when available). Deterministic,
stdlib only; durations and tail silence measured from WAV.

Header `batch`: `batch_id`, `tanggal`, `suara{penyedia,id,versi}`,
`speed`, `bahasa`, `retake_log[]` (`{id_baris, alasan, tanggal,
batch_id}` per single-line retake). [TEST 2026-12-25]

Per unit: `id_unit`, `id_baris` (script-forge line ID), `teks_kanon`,
`teks_tts` (after lexicon), `suara{penyedia,id,versi}`,
`param{speed,pitch,gaya}` (CLI speed scale), `batch_id`, `take`
(incremented on retaken lines), `berkas`,
`sha256`, `durasi_dtk`, `onset_dtk`/`offset_dtk` (first/last frame
above −50 dBFS), `rms_dbfs`/`peak_dbfs` (loudness-lane proxy, not
integrated LUFS), `kata_kanon`, `kata_tts`, `pace`,
`laju_naskah`, `jeda_sesudah_rancang` vs `jeda_sesudah_terukur`,
`kata_aksen[]` (beat-accent words from director note `aksen=...`),
`jeda_jenis`/`jeda_fungsi` (directed-gap kind/function from director
notes; `null` when unrecorded) [TEST 2026-12-25, beegnyc trial
proposal],
`kata_ts` (per word `{kata, i, mulai_s, selesai_s, ts_sumber}` relative
to unit start; `null` until made; a changed WAV voids its `kata_ts`).

Header aggregate: total words on both bases, total speech duration,
`pace_agregat`, `laju_naskah_agregat`, total designed gaps, minimum
film duration estimate (speech + designed gaps), film WPM upper bound.
`target_pace` records value, origin, band, and unit with basis.

Field names are data-format tokens from v1 and stay unchanged so
existing manifests and downstream readers keep working.

Example: one line can honestly carry pace 2.49 (12 spoken words) and
script rate 1.24 (6 canonical words) at once; number-dense lines always
spread like this. Mixing the two bases is a real budgeting error.

## Word timestamps, method A1 (estimated)

1. Measure speech spans inside the WAV (`silencedetect`); record the
   threshold parameters in the manifest and reuse them.
2. Split TTS text into phrases at punctuation; pair phrases to spans in
   order; merge nearest spans on mismatch and record the forced pairing.
3. Spread words inside a span by syllable weight. Numbers count by
   their spoken form ("1204" = "twelve oh four" = 3 syllables);
   dropping digits shifts every later word.

Estimated words that pass Skipper's click-track listening test become
`listened`; forced alignment (`asr`) replaces A1 only after calibration
(≥98% words matched, ≥29/30 clicks, median and p95 error recorded).
Subtitles may ship without word timestamps if 20 sampled cues land
within 0.3 s; more than 3 failures means timestamps get made.
