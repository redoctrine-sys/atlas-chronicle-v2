# Still rules

Selection made 2026-12-25 from `../CATALOG.md` under Skipper's
order "Langsung aja semua berurutan" (2026-12-25 16:25 WIB). Catalog
IDs are cited per rule so every classified item has a disposition.
One rule, one home: neighbouring folders are pointed at, not copied.

- [LOCKED Skipper 2026-12-26 12:49 WIB] Stills are generated
  per episode ("still, ini gausah kan nanti generate per eps
  beda. yang penting aturan dan qcnya udah ada?"): the still
  asset set is NOT locked as a reusable set — each episode
  generates its own stills under these rules and the G-STILL
  QC gate (`../review-qc/review-checklist.md`). Stored episode
  stills in `result/` are that episode's material/evidence,
  not a locked library for the next episode.

## §1 Source and style (ST-01–ST-12)

- [LOCKED Skipper 2026-12-08] One style per episode (ST-03): original
  Delacroix only for an event it actually depicts, flat scan not a
  museum-wall photo (ST-01); otherwise AI still in the manner of
  Delacroix, warm ochre/gold, labelled "AI generated" (ST-02). No
  alternating original styles, no medieval miniature/engraving panel,
  no modern photo panel.
- [LOCKED Skipper, date unknown] Route ladder (ST-06/ST-07):
  (1) original in locked style → (2) present-day location/artefact
  photo only if it does not break style → (3) generate → (4) fallback
  map + text card recorded as a gap. Original-source-first; footage
  is not required, a still suffices.
- [LOCKED Skipper, date unknown] Style anchor + mandatory prompt
  style block (ST-04), mandatory sentence verbatim: "The Delacroix
  reference governs brushwork, light and palette ONLY. Do NOT copy
  its costumes, armour, architecture or composition. Do NOT add
  19th-century Orientalist dress or ornament. Depict [region] in
  [year] exactly as specified below. Do NOT include any object,
  vehicle, clothing, material, or technology from after [year] —
  no electricity, engines, modern glass, plastic, or printed text." Style ≠ content: Orientalist
  dress imported from the anchor is an anachronism and fails (ST-05).
- [LOCKED Skipper 2026-12-09] Artefact panel (ST-08): original
  manuscript/coin/signature only as artefact panel (parchment
  passe-partout, true colours, no parallax, credit required), only
  when narration names it as evidence. AI never fakes the artefact
  itself (ST-09); a scene painting of the event is allowed with the
  artefact closed/rolled/far, no readable glyph/seal/coin design,
  dramatisation recorded `dramatisasi:` in the ledger.
- [LOCKED Skipper, date unknown] Anachronistic original only with its
  true date labelled on screen (ST-10); this exception never rescues
  a generated still. A style-breaking photo is rejected `GAYA`;
  style-transferring a photo makes it an AI still needing the AI
  label (ST-11).
- [LOCKED Skipper 2026-12-21] Handover: style-reference example
  stills may travel; a full episode's stills are not attached between
  episodes (ST-12).

## §2 People and content (ST-13–ST-24)

- [LOCKED Skipper 2026-12-30 "B", replaces 2026-12-09] Named figure
  from behind / far / silhouette / side profile; frontal and
  three-quarter face never (ST-13). A profile figure keeps the same
  face and dress across images. Interacting figures face each other.
  Anonymous figurants may face camera only if not main subject/
  portrait close-up, not modelled on a real photo, not mistakable
  for a named figure (ST-14). "Seen from behind" is written only for
  named figures; a dominant anonymous group backing the camera
  without narrative reason fails (ST-15, eye verdict 2026-12-11).
- [LOCKED Skipper, date unknown] Name card + one object recognises a
  key figure (3 s card on first appearance, no face portrait, object
  is code schema/prop not artefact replica) (ST-16; episode figure
  lists are episode data, not skill rules).
- [LOCKED Skipper 2026-12-17] Non-graphic (ST-17): no blood,
  explicit corpses, severed heads; show consequence, not wound.
- [LOCKED Skipper 2026-12-08] Period check (ST-18): brief/prompt
  states year + region, bans later objects/clothing/materials/tech,
  each party in its own material culture from a sourced period
  profile; anachronistic generated still = FAIL, regenerated.
- [LOCKED Skipper, date unknown] No glyphs (ST-19): every prompt
  carries "no text, no numerals, no writing, no signature, no
  letters, no inscriptions"; readable/pseudo text = FAIL;
  books/scrolls/letters closed, rolled, or too far.
- [LOCKED user 2026-12-31] Permintaan gambar still disusun dengan
  `creator/scripts/still_prompt.py` (`susun`), tidak diketik bebas;
  `cek` menolak prompt tanpa kalimat wajib ST-04, daerah dan tahun,
  daftar ST-19, atau yang memaksa semua orang dari belakang.
- [LOCKED Skipper, date unknown] Per-still visual reference sheet
  before generation, each item sourced, unsourced items stay out of
  the prompt; one scene, one place, one time per still (ST-20).
- [TEST pending Skipper] V2 "image fits only this moment" (ST-21),
  V1 two-second who/what test for stills only, never a map/data-sheet
  gate (ST-22), S1 Rel still carries the block problem readable
  without title + S2 promise-book plant/payoff (ST-23) — all test
  rules 2026-12-24, WARN level, awaiting Skipper's verdict.
- [LOCKED Skipper, date unknown] Variation (ST-24): do not repeat
  the same city consecutively; ledger records distance/interior-
  exterior/time; consecutive stills in one place must not repeat the
  same triple or main-figure arrangement.

- [LOCKED Skipper 2026-12-30 "Aku ga suka itu"] One still enters
  once per block: it never comes back after another picture, and is
  not re-entered by a second cut, zoom crop, or data card. Consecutive
  lines on the same subject hold it in one beat with a slow camera
  move; other lines get another picture (a map, or a new still).
  Gate: `shotplan_check.still_berulang` = FAIL.

## §3 Presentation modes (ST-25–ST-43)

- [LOCKED Skipper, date unknown] CK pop-up event panel (ST-25):
  image + title + date + fact card ≤120 chars/≤4 lines (≤70 chars if
  <8 s; no 6+ word run copied from the spoken line); different image
  per event, a crop of the same painting is not sufficient.
  Companion card elaborates the same event, different image, no new
  rail entry/step, inherits parent tag/marker (ST-26, 2026-12-09).
- [LOCKED Skipper 2026-12-21] Panel position avoids hard subjects
  (pin, contact point, arrows incl. tips, shield/troops); STILL-HARD
  gate; shrink below the floor only when every full slot covers a
  hard subject (ST-27). Absolute pixel floors/sizes from ep1
  (560×315, 440/320) are episode scale, not carried as v2 numbers;
  ep2+ enlarged panel 960×540 or 1152×648 is [TEST pending Skipper]
  (ST-28).
- [LOCKED Skipper 2026-12-21] Fullscreen still is a brief interlude,
  not a phase: 3–4 s, block transitions and static shots ≥12 s, some
  war story-action ≤3 s after contact; never covering ongoing
  contact/troops/arrows (ST-29).
- [LOCKED Skipper 2026-12-23] Breathing interlude (ST-30): verified
  quote + act title, block/act summary in script and spoken over Rel
  motion, 3 s silence only at act boundaries/heaviest beats, quote
  held 7 s at act boundaries only. Rel stills (ST-31): tata
  letak mengikuti `../../rel-timeline/creator/rel-timeline-rules.md`
  collage v7 [LOCKED Skipper 2026-12-26] — lebar still seragam,
  tinggi ikut rasio, leader line ke node; "small varied upright
  stills" (2026-12-23) SUPERSEDED. Folder ini hanya mengatur
  isi dan QC gambar still.
  Conflict recorded, not silently decided: v1 sequence shows rail
  over the fullscreen still, v1 also lists rail-over-still,
  map-entry style and non-verdicted phase durations as awaiting
  Skipper's verdict — those three are [TEST pending Skipper].
- [LOCKED Skipper 2026-12-23] Important-figure pop-up (ST-32):
  active-sentence VO line on a map shot gets a pop-up still, not
  fullscreen, bound to the name/verb word, QC at generation. The
  2026-12-25 "never over a clean fullscreen still" propagation is
  [TEST pending Skipper].
- [TEST pending Skipper] Hybrid principle (ST-33, approved to try
  2026-12-21, not locked): map while
  the map is working, still while the story is about people. The
  per-level screen-share targets are superseded as categories by
  continuous zoom (2026-12-25, see environment rules); re-measured
  shares by zoom band are [TEST pending Skipper], diagnosis never a
  FAIL quota.
- [TEST pending Skipper] Still-dominant (≥80% + small keymap, whole
  shot ≤12 s) vs keymap-less fullscreen interlude, title/legend
  visibility split (ST-34); clean fullscreen still, no inset/pin/
  small map over it, place-marking still preceded by map zoom to its
  location (ST-35) — test rules 2026-12-24.
- [LOCKED Skipper 2026-12-17] War still only for story action that
  makes the story depictable, recorded `aksi_cerita` enum; routine
  movement gets no still; never covers troops/arrows/contact (ST-36).
- [LOCKED Skipper, date unknown] Panel bound to VO keyword, lag ≤1 s
  ep2+ ERROR beyond (ST-37); ≤300 ms is a proposal, [TEST pending
  Skipper]. Panel dosage numbers (ST-38) are Kowalski proposals,
  [TEST pending Skipper] diagnosis; "more panels than ep1" is
  Skipper's verdict 2026-12-21. Empty-map principle is Skipper's
  (2026-12-21, ST-39); 3 s/6 s thresholds are diagnosis/warning
  [TEST pending Skipper], final verdict on contact sheet.
- [LOCKED Skipper 2026-12-08, delegated] Panel motion (ST-40): slow
  Ken Burns 0.3–0.6 %/s, total scale 1.04–1.10, pan ≤6% slot width,
  sine in-out, consecutive panels differ; >24 s gets 1.4–1.6× detail
  reframe; ±12–15 anchor panels two-layer parallax; original
  artefacts never parallaxed.
- [LOCKED Skipper, date unknown] Paper-tear quote card (ST-42): max
  2/episode, sourced quote + on-screen attribution only, subtitle
  hidden while shown, black quote card banned. Delacroix vignette
  one third of a data sheet (ST-43) is [TEST pending Skipper]; its
  home is data-sheets, pointed at not copied.
- Legacy panel minimum-interval gate (ST-41): superseded, see
  `support/superseded.md`.

## §4 Generation specification (ST-44–ST-48)

- [LOCKED Skipper, date unknown, pilot-scoped] Generation without
  paid API (ST-44); inter-still inconsistency relaxation is pilot-scoped and
  must not be generalised. Format (ST-45): ratio follows panel slot,
  generate 5:4/4:3 then crop, min 2K / width ≥1,280 px, subject off
  edges with ±15% safe margin.
- [LOCKED Skipper, date unknown] Brief per slot (ST-46) lists named
  figures, glyph negative, year + region, anachronism ban, fact-sheet
  content; the generator does not decide which stills exist.
- [LOCKED Skipper, date unknown] AI badge (ST-47): small subtle
  "AI generated" on every AI still, missing = FAIL; original carries
  painter + year; synthetic disclosure at upload. Confirmed
  2026-12-29 11:44 WIB ("Biarkan tulisan Ai generated", "Itu
  wajib"): the text is inside the picture, readable on screen, and
  repeated in credits. Record its place in MANIFEST as
  `label_ai{teks, kotak[x0,y0,x1,y1]}` (source pixels);
  `scripts/still_pakai.py` is the one check for gate 04, adapter and
  renderer: cropped or under 14 px at 1280 = refused. An AI picture
  without the text gets the plate stamped by the renderer
  (`still_pakai.cap_label`), neighbour cards included. In the
  timeline card, which is a crop of the still, the renderer moves
  the picture's own label plate to the card corner.
- [2026-12-29 13:56 WIB] Berlaku untuk semua gambar AI, bukan hanya
  still: denah micro, peta war, dan kartu tokoh juga. Tulisannya
  terlihat di setiap frame selama gambar itu tampil. Gambar yang
  digeser atau diperbesar kamera memakai pelat yang diam di layar
  (`still_pakai.pelat_layar`), dipasang renderer. Asal gambar dibaca
  dari MANIFEST; gambar AI baru wajib ditulis `gambar_ai: true`.
- [2026-12-29, blok 5 clip review; motion LOCKED in the prologue
  model] A fullscreen still is never frozen: it grows linearly from
  the centre for the whole beat (`model_30s.WAJIB
  still_kenburns_persen`), and the label plate stays put. The
  renderer does this by itself; a plan cannot switch it off. The
  opener's own still hold is Skipper's choice and stays still.
- [LOCKED Skipper, date unknown] Usage logging + AI ledger (ST-48):
  every still incl. drafts/failures in project `log-usage.md`;
  ledger `ai_generated`, tool, date, `prompt_ref`, on-screen label.

## §5 QC, manifest, licence (ST-49–ST-56)

- [LOCKED Skipper, date unknown] QC at generation with
  continuity-review rules (ST-49): full-size period/heraldry/face/
  glyph/AI-tell/style/label inspection, one ledger line per still
  (`qc_glif`, `qc_wajah_bernama`, `qc_anakronisme` PASS/FAIL); any
  FAIL regenerated. Batch QC all stills, not a sample (ST-50);
  labelled contact sheet for Skipper + full-size period check;
  monetisation audit checks ALL stills for empty/grey frames.
- [LOCKED Skipper 2026-12-24; wash clause aligned 2026-12-27,
  lane A rescan P0-5] Combined contact-sheet gate (ST-51):
  empty/placeholder panel, label≠content/manifest, panel <480 px on
  a 1920 sheet (operational threshold, not a Skipper number) =
  sheet FAIL. Wash: a map panel is judged against its declared
  wash_state — a non-wash beat (world map first appearance, area
  without event) without wash PASSES; FAIL is wash present where
  non-wash is declared, wash missing/unreadable where the event
  beat declares wash, or wash on a polity the VO does not name.
  "Panel without readable wash" alone is no longer a FAIL:
  wash hanya area event (Skipper 2026-12-27).
- [LOCKED Skipper, date unknown] Credits manifest `credits-manifest/1`
  (ST-52) is the single licence record; unclear = `belum-jelas`,
  never guessed, blocks final render/publication; attribution on end
  card + description from the same manifest. Licence verification
  itself is footage-finder's home (ST-53), pointed at not copied.
- [TEST pending Skipper] Combined manifest per unit as sole
  integration source, fallback count 0, duplicate content FAIL,
  pop-up remapping + collision checks (ST-54, 2026-12-25); reuse by
  ID + hash with LOCKED/TEST/CANDIDATE/WITHDRAWN statuses, final
  render accepts only LOCKED or sheet-verdicted TEST, reuse only on
  place/year/figure/action match (ST-55); defect-tell thresholds
  (ST-56). Tells already locked elsewhere stay full FAIL.

## §6 Style and generation detail pulled from ex-nano-banana-artwork (ST-57–ST-64)

Pulled 2026-12-26 on Skipper's correction ("Dulu kan ada skill still
kan yaitu terkait style dan aturan aturan tertentu") from the v1
story-and-shots sections that absorbed `nano-banana-artwork`
(2026-12-21): period check, generate still/artwork, panel image
route. Only gaps not already carried in ST-01–ST-56 are written
here; the rest stays in its existing rule above.

- [LOCKED Skipper 2026-12-08] Episode period profile before any
  still is made (ST-57): year range + region, then per culture/party
  shown — civilian and clergy dress, armour/weapons, mounted troops,
  fleet/ships, buildings/castle/city, heraldry, everyday objects —
  an allowed list and a forbidden (anachronism) list, each item
  sourced. The profile's contents are episode data, not skill rules.
  A fact sheet without material culture is not enough; an unknown
  visual fact is recorded as a gap, never guessed by the model, and
  composition avoids unsourced items (distance, silhouette, crop)
  or is simplified when in doubt.
- [LOCKED Skipper 2026-12-08] Heraldry follows the emblem used on
  the episode map (ST-58); plain when in doubt or when the emblem is
  not recorded as used by that party in that period.
- [LOCKED Skipper 2026-12-08] Period-end boundary (ST-59): nothing
  that first appeared after the episode's year range, including
  things that appeared after the event year but inside the range
  when the shot claims that event year.
- [LOCKED Skipper 2026-12-21] AI tells are rejected (ST-60):
  malformed hands/fingers, broken figurant faces, fake letters,
  uncanny symmetry, 3D-render sheen. One failed category in the
  per-still QC (period profile per party, heraldry, named figure
  face not frontal/three-quarter, AI tells, consistent style, "AI generated" label) =
  regenerated, not noted and kept.
- [LOCKED Skipper 2026-12-21] Crop/inpaint is valid only if it
  passes full-size re-QC (ST-61). The ledger line per still carries
  `qc_glif`, `qc_wajah_bernama`, `qc_anakronisme` (PASS/FAIL, a FAIL
  naming the object/area); a still referenced by the plan without
  all three fields, or with any FAIL, is not handed over.
- [LOCKED Skipper 2026-12-21] Record the actual output dimensions;
  never a 2:3 poster ratio (ST-62). Resolution floor: file width
  ≥1,280 px AND the crop area actually used ≥ the episode panel
  slot size in native pixels; below that is rejected `RES` with a
  visible decision.
- [LOCKED Skipper 2026-12-21] No real person's photo as identity
  anchor for a historical figure (ST-63) — that produces a fake
  portrait; references are painting style anchors only. A
  different-style original (miniature, engraving) is not a panel
  image: it may serve as artefact data or as visual reference for
  an AI still.
- [LOCKED Skipper 2026-12-21] Usage log completeness (ST-64): every
  attempt incl. failures records tool, exact model, inputs, outputs,
  dimensions, Flow credit when any, fail/retry; the ledger carries
  `ai_generated: true`, tool, date, `prompt_ref`,
  `ai.label_layar: "AI generated"`. No AI ledger entry = not handed
  over, and the label never disappears on reuse. Original-image
  search runs in parallel with date verification, not after it.
  The G0 gate (no final panel execution before Skipper approves the
  event/arc list) is shot-plan's home, pointed at not copied.

## Kapan dipakai (lane A + Opus review 2026-12-26)

- Still episode: dampak manusia/aksi cerita/interlude
  ("starved / wept / begged / prayed"), generate per
  episode, bukan pustaka terkunci. Pop-up: kalimat aktif
  tokoh bernama di beat peta, terikat kata nama/kerja.
  Orang diperkenalkan = kartu tokoh (`../data-sheets/`).
  Api dihapus semua termasuk Baghdad [LOCKED Skipper
  2026-12-27, shot-plan shot-rules Prolog]: kota terbakar
  tidak ditandai pin-api/flame; gedung/manusia terbakar =
  still. Still scroll kota watercolour-sepia
  hanya di dalam scroll; di luar scroll gaya episode.
- Bila lambang pada still memakai aset `../flag/` atau
  `../coa/`, kredit ganda wajib menurut aturan kredit
  folder asal; tanpa keduanya still gagal review.
- Set still Baghdad di result/ episode-material (materi/bukti
  episode), bukan pustaka terkunci dan tidak menunggu
  pemilihan sebagai set (Skipper 2026-12-26 12:49 WIB; kelas
  `episode-material` di asset-manifest-contract, bukan
  UNSELECTED pending selection).

## Jalur produksi (vonis Skipper 2026-12-28 20:27 WIB)

- Beat `peran: still` ber-`mode_still: fullscreen` kini dirender jalur sah: adapter `beat_still` -> `render_still_mp4` (1920x1080@24, bersih subtitle). Aturan ukuran `scripts/still_pakai.py`: potongan cover-crop 16:9 maks 10%, lebar minimal 1280 [TEST].
- Leader-line rel ada di pembuka blok (`../../rel-timeline/`). Kontinuitas dinilai `08-qc/continuity-review`; renderer tidak menjalankannya.
- BELUM ADA jalur render: `mode_still` popup/artefak (still non-fullscreen = unmapped). Data sheet: peran data (`data_pakai.py`); Rel: peran rel. Still layar penuh sudah bergerak sendiri (Ken Burns, di atas).
