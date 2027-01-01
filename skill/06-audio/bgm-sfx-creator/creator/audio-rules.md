# BGM/SFX rules — Atlas Chronicle

Single canonical home for background-music and sound-effect rules.
[LOCKED Skipper 2026-12-25] Newer wins only between [LOCKED] rules.
[TEST]/[PROPOSAL] never override [LOCKED]. An undated [LOCKED] rule
counts as older than any dated one; two undated rules in conflict go
to Skipper. Superseded items live in `support/superseded.md`, one
line each.

This skill chooses and proves sound. It does not mix, master, or
assemble; assembly owns placement, the final mix, and the master
loudness number (pointed to in `07-assembly`, never restated here).
This skill measures and points:
bed-to-VO relations, cue density, licence completeness.

## Principles

- [LOCKED, date unknown] Library first, make later. Route order is
  law: **library (P) -> generate (G) -> synthesise (S)**; never
  reversed or skipped without a written reason. Routes G and S and
  the old mixing stage are locked off; activating them needs a new
  Skipper decision.
- [LOCKED, date unknown] The licence gate beats taste. A source
  outside the verified table (`support/library-sources.md`) is
  UNVERIFIED and is not used, however well it fits. "Royalty-free"
  is not "claim-free": every asset carries URL + licence + sha256,
  recorded on the download day because licences change.
- [LOCKED, date unknown] Music and SFX are separate lanes in one
  pipeline: music is decided per act mood [per adegan sejak
  2026-12-29, "Boleh ganti"], SFX per beat cue. They are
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
  silence. The bed floor inside it is about -60 dB, not digital zero;
  room tone and ambience, when used, continue through it — the -60 dB floor
  applies to the music bed only.
- [TEST 2026-12-25, review clarification, pending Skipper] A HENING cue
  records a silence the script / Rel `fase` already designs; it never
  creates, moves or resizes a VO pause. (Not part of the 2026-12-03
  lock above; status awaits Skipper.)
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
  before contact/quote, VO stays primary. Numbers from the source
  tutorials are not gates here.
- [TEST, pending Skipper] An impact transient within ±0.15 s of a
  punch word is allowed only when that SFX is the declared marker of
  that very word (cue declared with line ID + trigger word);
  otherwise it is shifted. (Origin: visual rule 1204 §15.1, not the
  beegnyc proposal; LOCKED vs [TEST] status awaits Skipper.)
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

- [LOCKED] BGM/SFX are chosen following the picture and the VO
  rhythm (gambar/ritme VO), after VO exists — never as raw assets
  picked before the shot/VO timing they must follow.

- [LOCKED Skipper 2026-12-29 16:25 WIB, "Boleh ganti"] Musik
  mengikuti emosi adegan, bukan satu lagu per babak. Tiap blok punya
  peta emosi lebih dulu (`support/output-contract.md` bagian 5); lagu
  boleh berganti di dalam satu blok, dan satu lagu boleh kembali
  sebagai tema. Pergantiannya harus halus dan efek suaranya menyatu
  dengan adegan: versi A blok 5 (9 potongan dari 5 lagu dalam 2 menit,
  bunyi angin dan kertas) dinilai Skipper "sfx dan bgmnya kurang halus
  transisinya. sfxnya juga aneh" (2026-12-29 16:57 WIB); batas
  angkanya menunggu versi berikutnya. Aturan lama ada di `support/superseded.md`. Tetap
  berlaku: mood follows the beat; no vocals competing with VO (in doubt, the track is out); track
  duration covers its segment; loops are cut only at zero crossings
  (the cut itself is assembly work). Between two tracks, choose the
  simpler one.
- [LOCKED, date unknown] Content ID check before choosing: read the
  "Content ID Registered" marker on the track page; an unmarked track
  beats an equal marked one. A marked track that is still chosen
  keeps its licence certificate with the asset record as a claim
  shield. The same care applies to library SFX others may register.
- [LOCKED 2026-12-15; the "only at the act" part replaced 2026-12-29,
  see above] Music at an act change starts at the first block of the act
  (the act's opening interlude), never on a separate act card — there
  is no act card. Direction per scene [was: per act], not per family; a music plan
  anchored to an obsolete script is rebuilt against the locked
  script before mixing. At most one character/institution sound
  marker per episode (episode 1: the Innocent bell), set in the shot
  plan, still under the licence gate and the hierarchy.
- [LOCKED Skipper 2026-12-21] BGM and SFX carry dramatic effect that
  follows the story, at specific turning points (Skipper's example:
  Temujin becoming Genghis Khan), planned in the shot plan as cues
  anchored to the turning-point line. Kowalski's elaboration of
  turning-point kinds — a naming, a throne changing hands, a city
  falling, a decision that bends the arc — is not itself Skipper's
  wording. Outside those points sound returns to ordinary story level
  so the turning point feels different. Dramatic effect never
  justifies a copyrighted track or an unverified source, and never
  covers the narration. How far the bed swells is [TEST], awaiting
  Skipper's ear, not locked here.
- [LOCKED Skipper 2026-12-29 16:25 WIB, "Boleh ganti"] Lagu dan efek
  suara baru boleh dipakai; audio episode 1 tidak lagi wajib dipakai
  ulang. Pilihan akhir lagu baru milik Skipper, dari daftar calon yang
  memuat halaman resmi, lisensi, atribusi, dan catatan Content ID.
- [LOCKED Skipper 2026-12-29 16:26 WIB: "yang penting creditnya tidak
  melanggar youtube"]. Penerapannya [TEST, rincian dari Claude]: hanya
  lisensi yang membolehkan video
  bermonetisasi. NC, ND, SA, dan lisensi tidak jelas ditolak. Kredit
  CC BY ditulis persis di kartu penutup dan di deskripsi, dengan
  catatan bahwa lagunya dipotong dan disesuaikan kerasnya. Teksnya
  dibuat `scripts/kredit_suara.py` dari berkas yang benar-benar
  terpakai. Jangan menjanjikan "bebas klaim": sistem otomatis YouTube
  tetap bisa mengklaim, dan bukti lisensi disimpan untuk menyanggah.
- [LOCKED Skipper 2026-12-23]
  Episode 1 audio specifics (five 4 s silences, Innocent bell, slap
  on the first panel of each block, 1.2 s move gap, 2.5 s [NAPAS])
  are episode 1 only. The slap pattern for episode 2+ is not yet
  written [pending Skipper]. Episode 2+: 3 s breathing silence only at act
  boundaries and the heaviest punches, after the spoken JN summary
  over the rail movement; ordinary block transitions have no
  silence, and the bed runs under the JN summary.

## Musik mengalir [Skipper 2026-12-29 17:13 WIB, "ini udah oke"]

Yang diterima: klip blok 5 versi A2 sebagai acuan gaya, lalu klip uji
blok 4 dengan gaya yang sama (Skipper 2026-12-29 17:34 WIB, "video uji
mu keduanya oke"). Angka di bawah adalah angka kedua klip itu.

Asalnya: Skipper 2026-12-29 16:57 WIB menolak versi A blok 5, "sfx dan
bgmnya kurang halus transisinya. sfxnya juga aneh". Versi itu memakai 9
potongan dari 5 lagu dalam 2 menit, silang 0,2-0,3 detik, volume naik
turun dalam 0,3-0,45 detik, gema buatan, dan 3 efek panel.

- Satu tema utama per blok, paling banyak dua lagu. Emosi dibentuk oleh
  bagian lagu yang dipakai dan naik turun panjang (`lengkung`), bukan
  oleh ganti lagu tiap adegan. Paling banyak satu potongan per menit.
- Ukur lagunya dulu (`scripts/ukur_lagu.py`): batas frasa, puncak, nada,
  tempo. Geser `dari_s` sampai puncak lagu jatuh di puncak cerita dan
  napas lagu jatuh di hening. Potongan mulai dan selesai di batas frasa.
- Dua lagu disilang 3 detik atau lebih, di jeda atau akhir frasa, dan
  hanya bila `ukur_lagu.py` menyebutnya cocok.
- Hening datang dari akor yang meluruh, bukan dari potongan. Paling
  banyak satu hening penuh per blok, di kalimat terberat. Gema buatan
  dilarang.
- Volume bergerak paling cepat 4 dB per detik.
- Durasi adegan masih bisa berubah sampai rakitan akhir. Pakai jangkar
  kata dan `selaras`, lalu jalankan ulang campuran dan pemeriksanya;
  jangan menulis detik mati.
- Kutipan atau layar tanpa narator diisi nada rendah yang menyambung ke
  kalimat berikutnya, tidak sunyi (Skipper 2026-12-29 17:07 WIB:
  "terlalu banyak hening di openingnya").
- Acuan diterima tanpa suara tempat dan tanpa efek. Blok berikutnya
  mulai dari situ (aturan suara tempat ada di "VO protection").
- Efek hanya bila sumbernya terlihat di gambar atau disebut cerita, dan
  menyatu dengan suara tempat. Bunyi antarmuka (whoosh, sapuan, kertas
  panel) tidak dipakai di adegan sejarah. Bila ragu, tanpa efek.
- Semua butir berangka diperiksa `suara_check.py`.

## VO protection (measured here, mixed in assembly)

- [LOCKED 2026-12-15; angka diubah, disetujui pemilik 2027-01-01]
  Hard gate: while VO speaks, VO sits at least 10 LU above the
  music/bed, measured per VO window from stems; below 10 LU is a render
  FAIL, not a warning. The mechanism is free, including sidechain
  ducking — the measured result is what is mandatory.
- [LOCKED Skipper 2026-12-29 17:31 WIB, "boleh", atas pertanyaan "Dua
  aturan lamamu bertentangan dengan gaya ini: suara tempat wajib ada,
  dan musik harus jauh lebih pelan. Kalau musiknya cocok, boleh dua
  aturan itu kuganti dengan gaya A2?"] Jarak musik ke narator memakai
  angka klip A2: sekitar 13 LU di bawah VO, 10 LU di jeda 1,5 detik ke
  atas, dan tidak pernah lebih dekat dari 10 LU selama narator bicara.
  Terukur di A2: 10,1 LU terdekat, 14,4 LU di tengah. Menggantikan
  target 18-22 LU (`support/superseded.md`). Angkanya ada di
  `campur_suara.py`; `manifest_check.py` menolak FINAL yang petanya
  meminta kurang dari 10 LU, `suara_check.py` mengukur hasilnya.
- [TEST 2026-12-25, pending Skipper/assembly] One VO window = VO
  onset to VO end per line ID; the VO stem and the post-ducking bed
  stem are measured with the same meter over that window; report
  line ID, LU VO, LU bed, and the difference. How very short lines
  are measured is assembly's to fix. Measurement method (distribution,
  canonical meter, VAD fallback) lives in
  `../review-qc/support/measurement.md`; only the thresholds above
  are rules of this file.
- [TEST, date unknown] SFX at a VO word at least 12 LU under VO;
  any 3 s window containing VO keeps VO at least 15 LU above other
  sound. Warnings until they pass a listening test, not hard gates.
- SFX cue gain ranges, per-cue variation, and merging identical cues
  closer than 3 frames are assembly parameters — see `07-assembly`,
  not restated here.
- [LOCKED Skipper 2026-12-29 17:31 WIB, "boleh"; diperluas ke room
  tone, disetujui pemilik 2027-01-01] Room tone / suara tempat tidak
  wajib. Bawaannya tanpa suara tempat, seperti klip A2; dipakai hanya
  bila adegannya membutuhkan, berkasnya berlisensi, dan Skipper sudah
  mendengarnya. Rekaman suara ruang asli yang dipakai tetap wajib
  berlisensi. Menggantikan "Ambience per place" (`support/superseded.md`).
- [LOCKED, date unknown; kewajiban room tone dicabut, disetujui pemilik
  2027-01-01] Digital silence is forbidden. When ambience is used, it must be
  plausible for period and place: no audible modern elements
  (traffic, engines, sirens, aircraft, caught modern speech, recorded
  music in the background); a candidate containing them is out, with
  the reason recorded.

## Licence audit and listening gate

- [LOCKED, date unknown] Every asset, music or SFX, is one entry in
  the episode credit manifest (single schema home: story-and-shots,
  `credits-manifest/1`): `id`, `jenis`, `nama`, `sumber`, `lisensi`,
  `lisensi_url`, exact required attribution text in `atribusi`,
  `dipakai_di`, and `status` — only `status: jelas` passes; anything
  else (`belum-jelas`, missing) FAILs. One entry per asset: audio
  bundled into a single `aset lain` entry FAILs. Until Skipper rules
  on adding jenis `sfx` plus `file`/`sha256` fields to the schema
  [TEST pending Skipper], `sha256=<64hex>` and `file=<relative/path>` are
  recorded in `catatan` and read from there by the ledger check; an
  asset without source, licence, sha256 or file FAILS, and production
  does not proceed to assembly with it. Sources outside the verified
  allowlist (Pixabay, Mixkit, Incompetech, Uppbeat, Bensound,
  Zapsplat, Freesound) FAIL as UNVERIFIED. The FINAL/ANIMATIC gate
  itself is assembly's rule and lives in `07-assembly`, not copied
  here; this skill supplies the ledger verdict (this bullet) and the
  G-AUDIO-B record. [TEST pending Skipper] Whether FINAL additionally
  requires G-AUDIO-B = PASS (USABLE) recorded in the decision
  document is Skipper's decision, not settled here.
- [TEST 2026-12-25, open-source synthesis: REUSE/SPDX concept]
  Licence identifiers are canonical where one exists (`CC-BY-4.0`,
  `CC0-1.0`); the ledger check normalises `CC BY 4.0` to `CC-BY-4.0`
  with a READ line, FAILs CC BY with no version, and FAILs `NC`,
  `ND` and `SA` components explicitly, however spelled. It fails
  orphans both ways — an asset file with no entry and an entry with
  no file — recursively under `--assets-dir` (required). Attribution
  placement (closing card + description, the one attribution rule
  above) is checked at G-AUDIO-B via `--description` AND
  `--credit-card` together — one alone FAILs; before that it is
  READ, not claimed checked. `ledger_check.py` in this skill is the
  single licence judge; assembly delegates to it and never runs a
  looser catalog check of its own. Licence forms are fail-closed per
  source and matched in full, with no wildcard tail: a licence
  written out long ("Creative Commons Attribution-NonCommercial
  4.0", "BY-NC 4.0", bare "Attribution 4.0") FAILs exactly like its
  abbreviation, and so does an accepted name with a forbidden tail
  ("Pixabay Content License GPL-3.0", "Uppbeat NC", "Bensound
  NoDerivs", "Zapsplat editorial use only"). The catalog's own
  licence texts are accepted verbatim ("Creative Commons: By
  Attribution 4.0" normalises to `CC-BY-4.0`; "Mixkit Sound Effects
  Free License (tanpa atribusi)"). The allowlist matches the
  source's real domain or a subdomain of it (mixkit.co, uppbeat.io,
  pixabay.com, incompetech.com, bensound.com, zapsplat.com,
  freesound.org) or the bare name, never a substring and never a
  look-alike domain (mixkit.com, uppbeat.com). `lisensi_url` must
  match the licence claimed: CC BY/CC0 point at the matching
  creativecommons.org page at the same version, other accepted
  licences at a page on the source's own domain; a CC0 claim with a
  `/licenses/by/` URL, an NC/ND/SA `lisensi_url`, or a non-URL
  placeholder FAILs. The manifest schema home stays
  story-and-shots; this is validation, not a second schema.
  Licence-checked is not verified: wyzowl/sfx-kit, sfxfree, Free
  Music Archive, OpenGameArt, YouTube Audio Library and aggregator
  search (e.g. Openverse) stay UNVERIFIED [TEST pending Skipper]
  until Skipper adds a source to the verified table, however clean
  a per-track licence reads; NC/ND/SA/GPL licences never enter a
  monetised episode.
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

## Glossary

- Tier 1: synthetic/in-app beds (source doctrine, not this skill).
  Tier 2: verified library sources in `support/library-sources.md`.
- K1/K4: clipper production cases (trailer/dialogue) in the case
  mapping; equivalents in other productions follow the same rule.
- L25: map-timeline lock 25 (episode 1 music direction per act,
  slap/motif decisions); episode 1 scope unless a rule says otherwise.

- [LOCKED Skipper 2026-12-27 19:58/19:59, canonical
  environment §1O vonis 13] Audio satu-pass klip uji 30s
  hanya uji, angkanya tidak dikunci; render full audio
  di-generate ulang mengikuti aturan audio/assembly
  06/07, bukan menyalin mix uji. SFX wash/marker terikat
  momen reveal §1O.
