# vo-manifest.json contract (schema 1.0)

Written by `creator/scripts/vo_manifest.py` from the locked script plus
the VO folder (plus the exact TTS texts when available). Deterministic,
stdlib only; durations and tail silence measured from the
WAV or MP3 (MP3 decoded with ffmpeg).

Header `batch`: `batch_id`, `tanggal`, `suara{penyedia,id,versi}`,
`speed`, `bahasa`, `retake_log[]` (`{id_baris, alasan, tanggal,
batch_id}` per single-line retake). [TEST 2026-12-25]
Header also records `napas_dtk{nilai,asal}` (plain `[NAPAS]`
duration and where it came from; NO default — 2.5 s was episode
1 only, `--napas-dtk` required when plain `[NAPAS]` appears;
episode 2 = 1.8 [LOCKED, disetujui Skipper 2027-01-01]), `jeda_antarunit{nilai,asal}` (inter-unit
gap candidate in the ruler [TEST pending Skipper]; `null` nilai
= no inter-unit gap recorded, assembly inserts none),
`naskah_sha256` + `naskah_status` (full batch refuses a script
not `LOCKED BY SKIPPER`), and `hanya_id` (line-id list for a
partial pace-test manifest, else `null`; a partial manifest
never overwrites a full one, and FAILs G-VO without
`--uji-pace`).

Header `catatan_kerja` (wajib untuk manifest sejak 2026-12-29): siapa
merekam, tanggal, diminta, alat dan suara, cara (setelan lengkap: bahasa,
speed, take, format; teks = `teks_tts` unit), versi_repo, licence,
diperiksa. Field dan aturan "tidak diketahui":
`skill/03-raw-asset/asset-manifest-contract.md` "Catatan kerja".
Field `speed` wajib bilangan bulat (`--speed`): isi speed yang dipakai
perekam, bukan angka bawaan. Manifest blok05 v1.1.0 dan v1.2.0 menulis
100, padahal menurut perekamnya 88.

Per unit: `id_unit`, `id_baris` (script-forge line ID, JN and suffixed
codes included), `babak` (act label from the `## BABAK`/`## PROLOG`
heading, `null` before any heading), `teks_kanon`,
`teks_tts` (after lexicon), `suara{penyedia,id,versi}`,
`param{speed,pitch,gaya}` (CLI speed scale), `batch_id`, `take`
(incremented on retaken lines), `berkas`,
`sha256`, `durasi_dtk`, `onset_dtk`/`offset_dtk` (first/last frame
above −50 dBFS), `rms_dbfs`/`peak_dbfs` (loudness-lane proxy, not
integrated LUFS), `kata_kanon`, `kata_tts`, `pace`,
`laju_naskah`, `jeda_sesudah_rancang`, `jeda_antarunit_dtk` (designed
inter-unit gap after this unit, 0 on the last unit) vs
`jeda_sesudah_terukur`,
`penanda_jeda` (script gap marker that produced the designed gap,
e.g. `[NAPAS — hening 3 s]`; `null` when the gap came from a `jeda=`
note or there is none — a marker with designed gap 0 FAILs G-VO),
`penanda_jeda_rinci[]` (`{jenis, durasi_dtk, label}` per marker, in
script order; sequential markers — the 01 template's act-boundary
`[NAPAS — hening 3 s]` then `[QUOTE 7 s — ...]` — sum into
`jeda_sesudah_rancang` (10 s) but stay separate entries here, so
assembly judges a 3 s silence fase and a 7 s quote fase, never one
10 s silence; `jeda_jenis` is `null` for a mixed-kind sequence),
`kata_aksen[]` (beat-accent words from director note `aksen=...`),
`jeda_jenis` (`breath | silence | curtain | quote`) / `jeda_fungsi`
(`rest | punch | transition | act_boundary`) from director notes,
normalised from case/Indonesian synonyms, other values reported at
G-VO; `null` when unrecorded [TEST 2026-12-25, beegnyc trial
proposal],
`kata_ts` (per word `{kata, i, mulai_s, selesai_s, ts_sumber}` relative
to unit start; filled on every write from the recording's own pauses,
method A1 below, `ts_sumber: estimated` [TEST 2026-12-29]: a word can
be off by about 0.3 s inside one phrase; `listened` or `asr` replaces it
before FINAL;
fill an existing manifest with `vo_manifest.py --isi-kata-ts <manifest>
--vo-dir <rekaman>`; a changed WAV voids its `kata_ts`;
rewriting the manifest carries `kata_ts` and `retake_log` forward for
units whose sha256 is unchanged, and a changed WAV without a declared
`--retake` fails the rewrite).

Director-note syntax (filled in before the script locks):

```text
- **B1-01** [TAHUN: 1251; jeda=2.0; jeda_jenis=breath; jeda_fungsi=rest; aksen=Baghdad] — <VO text>
- **[NAPAS]**                  plain breath -> --napas-dtk (required, no default [TEST])
- **[NAPAS — hening 3 s]**     -> 3.0 s silence after the unit above
```

One bracket group between code and dash, with every note together with
`TAHUN:` (`script_stage.py check` rejects a second group there);
semicolon-separated tokens, comma only inside `aksen=` or before the
next key. A trailing bracket with `key=` tokens parses as a note;
trailing whitelisted flags (`[CHECK-PRONUNCIATION]`,
`[UNVERIFIED]`) are stripped, never spoken; gap words as flags
(`[JEDA NAPAS]`, `[HENING]`) and marker lines with trailing text
fail hard. Unknown/duplicate keys and unreadable VO lines fail
the write. Script text changed over an unchanged WAV fails the
rewrite (stale voice); `kata_ts` carries only when sha256 AND
both texts are unchanged.
The old production schema (`baris[]`, empty sha256, no batch identity)
FAILs G-VO; it is never silently trusted.

Header aggregate: total words on both bases, total speech duration,
`pace_agregat`, `laju_naskah_agregat`, total designed gaps,
`total_jeda_antarunit_dtk`, minimum film duration estimate
(speech + designed gaps + inter-unit gaps), film WPM upper bound.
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
