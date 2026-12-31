# Footage rules — Atlas Chronicle

Single canonical home for footage-finding rules.
[LOCKED Skipper 2026-12-25] Newer wins only between [LOCKED] rules.
[TEST]/[PROPOSAL] never override [LOCKED]. An undated [LOCKED] rule
counts as older than any dated one; two undated rules in conflict go
to Skipper. Superseded items live in `support/superseded.md`, one
line each.

This skill finds and proves visual assets. It does not plan shots,
generate stills, or assemble. The panel-image route and still style
live in `03-raw-asset/still` still-rules and `04-shot-plan`
shot-rules, pointed to here: panel style verdicts are judged
there / in 08-qc, never re-decided or cited from v1 here. The
`credits-manifest/1` shape is the one the 06-audio and
07-assembly judges in this repo read.

## Position

- [LOCKED Skipper 2026-12-28 19:09 WIB "Perbaiki yang basi. Sebenarnta footage ini sebagai data aja ga sih? Jadi tidak diterapkan secara langsung ke video?"] Footage-finder
  adalah **data saja**: keluaran kategori ini daftar calon
  (ranked candidate set) + bukti lisensi per file + gap/credit
  record. Ia **tidak diterapkan langsung ke video** — tidak ada
  beat yang menampilkan aset footage-finder apa adanya. Calon
  yang terpilih masuk video sebagai still lewat kategori
  `still` (inventaris beat: `still` dipakai+ref file still-nya,
  `footage-finder` selalu tidak-dipakai dengan alasan data saja;
  gate 04 FAIL `footage-finder` dipakai). Lisensi/era tetap
  dibuktikan di sini sebelum still terpilih dipakai.

- [LOCKED Skipper 2026-12-26 13:03 WIB] Footage assets are NOT
  locked as a set ("Footage finder juga gausah. Yang penting udah
  ada skill pencariannya kan?"): what carries over is this search
  skill — source map, licence verification, quality floor, gap
  ladder, and the G-FOOTAGE gate. Each episode searches and proves
  its own assets under these rules; a stored candidate list (e.g.
  `result/footage-list/`) stays an unselected search list, never a
  locked library, and no asset is cleared without per-file licence
  proof on its own page.
- [LOCKED Skipper 2026-12-21] Supporting skill, demoted from core:
  licence guard + era check for original images. Footage is not
  mandatory in the Atlas format (episode 1 was almost all generated
  stills); it returns to core only if an episode uses original
  footage/stills as its main material. It stays in the repo, not
  archived.
- [LOCKED, date unknown] Search first, produce later. Sourcing is
  its own stage, finished before production opens. No asset search
  mid-render, no silent substitution.
- [LOCKED, date unknown] The licence gate beats visual fit. A
  perfect subject outside the allowlist is rejected. Proven twice:
  every Juliane Koepcke photo on Commons is CC BY-SA 2.0 (outside
  the project allowlist) and the LANSA Electra photo is GFDL.
- [LOCKED, date unknown] Licence per file, not per site. Commons
  and Internet Archive hold non-free files beside free ones. What
  counts is the licence on that file's page, read on the download
  day — not a search snippet, not the site's reputation.
- [LOCKED, date unknown] Every shot is filled or its decision is
  visible. An unfilled shot is a gap with a written strategy in the
  gap report. Patching it quietly with whatever image is at hand is
  forbidden; a wrongly filled slot is worse than an honestly empty
  one.
- [LOCKED, date unknown] Quality is reported as it is. Resolution
  is recorded from the file. An upscaled small file is still a
  small file; upscaling never raises its quality status.
- [LOCKED, date unknown] Reference is not production. Style-study
  footage never enters a video and is not licence-gated; production
  footage never passes without the gate. Separate folders, separate
  rules. YouTube/Vimeo/social are study windows, never production
  sources.

## Gate 0 — freeze the shot list

- [LOCKED, date unknown] Input is a frozen shot list from a locked
  script or shot plan. A still-moving list is returned to its owner;
  searching over visual intent that will change is wasted work.
- [LOCKED, date unknown] Per shot, one search-spec line:
  asset_type · subject · era/year range · distinguishing variant
  (livery, uniform, geography, model) · medium · one-phrase
  narration context; `searched_types` records the asset types
  actually searched. Intent that cannot be written this way is too
  vague to search; say so, do not guess.
- [LOCKED 2026-12-25] The frozen shot list (`--shot-list`) and the
  project licence allowlist (`--allowlist`) are required inputs to
  the machine checks; missing, empty, or unrecognised-shape inputs
  FAIL, never skip. A deleted shot or an unlisted licence must not
  hide behind an omitted flag.
- [LOCKED, date unknown] The project licence allowlist and format
  spec are recorded at the head of the output document. Adding a
  licence or domain to the allowlist is the project owner's written
  decision, not the agent's. This skill consumes the allowlist; it
  never publishes a competing one or a competing ledger format.

## Candidate set

- [LOCKED, date unknown] At least 3 ranked candidates per shot when
  supply allows. Less supply is recorded as a fact ("supply: 1
  candidate across the whole source map"), never as a reason to
  lower the floor without a decision.
- [LOCKED, date unknown] One SELECTED + one BACKUP. Backup is
  mandatory when supply is thin or the licence is fragile (single
  uploader), so a late rejection does not reopen the search.
- [LOCKED, date unknown] Ranking order: subject fit, era/variant
  fit, resolution against the floor, medium, licence (lightest
  burden first among equals: public domain/CC0, then CC BY, then
  CC BY-SA with a conscious share-alike warning).
- [LOCKED, date unknown] Medium is decided per shot from the
  narration beat and recorded: motion for action/life beats, still
  is legitimate for evidence and documents. If the decided medium
  is unavailable that is a gap, not a silent medium swap.
- [LOCKED, date unknown] Hero shots (opening, climax, subject
  identity) may get a preview grid for human choice; for clips the
  grid is a 6-frame contact sheet spanning the clip, because the
  first frame does not represent the clip.
- [TEST 2026-12-25, beegnyc trial proposal] Tag each selected clip
  with motion direction and entry/exit continuity before packaging,
  so assembly inherits the continuity map instead of rediscovering
  it. Diagnostic only; never holds the gate.

## Visual classes and evidence

- [LOCKED 2026-12-03] Visual classes are not narrowed artificially:
  motion footage, archive stills, press cuttings, illustration
  (including generated), maps, diagrams, and data artifacts are
  equally legitimate; the class follows the beat. Generated
  illustration must never pose as evidence — data artifacts,
  documents, and press cuttings shown as evidence are the original
  files.
- [LOCKED 2026-12-03] Original data artifacts are used as-is, never
  redrawn. Redrawing data wastes time and invents factual errors
  (St. Helens seismogram lesson).
- [LOCKED 2026-12-03] A location beat defaults to a map when a map
  can carry the claim. Atlas exception: panel images follow the
  panel route (one style per episode; a modern photo that breaks
  the style is rejected `GAYA`); the route/style rules live in
  `03-raw-asset/still` + `04-shot-plan`, pointed to here, and
  the style verdict is judged there, not in this skill.
- [LOCKED, date unknown] Reconstruction is a named fill route, not
  a visual class: parallax-2.5D over a licensed flat base (base
  needs at least 1.15x display area for push-in headroom), or a
  built 3D scene whose modelling references are REFERENCE status
  and never enter the package. Data/document beats are never
  reconstructed. A real person as subject is faceless, silhouette or side profile [Skipper 2026-12-30 "B"].
  Reconstruction never poses as original recording; the honesty
  label is mandatory.


## Asset types — not only painting

- [LOCKED Skipper 2026-12-25] Footage is not only painting. Every
  shot's search spec names one asset type, and the type decides the
  sources searched first and the selection rules below. Generated
  imagery is the fallback for every type, never the first search.

| Asset type | First sources | Selection rules |
|---|---|---|
| Person photo | Commons category + national deposits, LOC, Smithsonian | Real-person photo only when licence AND context are right: correct person, correct era, no misleading crop. Episode stills of named figures stay behind/far/silhouette/side profile [Skipper 2026-12-30 "B": boleh terlihat menyamping]; a frontal real photo does not override it. [TEST pending Skipper] Whether a contemporary photo/portrait showing a named figure's face may appear as evidence is undecided; this skill does not clear it |
| Place / architecture photo | Commons, LOC, Rijksmuseum, Pexels/Pixabay for present-day | Era check on signage, vehicles, vegetation; modern photo in a period panel is `GAYA`/`ERA` unless labelled present-day |
| Historical map | Commons, LOC, Rijksmuseum, Internet Archive scans | Original map is a data artifact: used as-is, date labelled on screen when anachronistic, never redrawn and claimed original; borders are the mapmaker's claim, narration must not over-claim them |
| Manuscript / document | Commons, Internet Archive, LOC, museum OA | Evidence rules: original file, legible at display size, transcription claims checked against the page; generated document never poses as evidence |
| Museum artefact | Met OA, Smithsonian OA, Rijksmuseum, Commons | CC0-where-marked verified per object; studio background is fine for object beats, wrong for place/event beats |
| Satellite / terrain | NASA, Commons, DVIDS | Date of imagery recorded; terrain that decides an event must be true terrain, representative terrain labelled schematic |
| Painting | Commons, museum OA | Original only for the event it actually depicts; other-subject painting is not "atmosphere", it is unlabelled anachronism; flat scan, not museum-wall photo |
| Illustration | Commons, Pixabay, own graphics | Period illustration labelled with its real date; style-transferring a photo makes a labelled AI still, not an illustration pass |
| Generative (fallback) | own generation under the still rules (`03-raw-asset/still`, pointed to here) | Only after original routes for the type are exhausted or unfit, with `original_search_evidence` + `generative_brief` written in the candidate set, `AI generated` label from handover, named figures behind/far/silhouette/side profile, non-graphic |

- [LOCKED Skipper 2026-12-25] A candidate set that only searched
  paintings for a shot whose type is person/place/map/document/
  artefact/terrain is an incomplete search, recorded as such in the
  gap report, not a supply fact.

## Search craft

- [LOCKED, date unknown] Queries: official + popular + era names,
  explicit year/era terms, local-language variants with exact local
  spelling. On Commons, category walking beats the search box; one
  good file opens a same-era category from the same uploader.
- [LOCKED, date unknown] Stock queries are 4-dimensional (subject ·
  style · orientation · mood) in small reviewed sets, with the API
  size floor applied before ranking.
- [LOCKED, date unknown] Internet Archive field queries
  (`subject:`, `collection:`, `mediatype:`, date ranges) with
  explicit fields; a filled metadata field is not a quality field.
- [LOCKED, date unknown] Every query that produced a candidate is
  recorded (source + keywords). An unrecorded search cannot be
  audited or repeated.
- [LOCKED, date unknown] Source etiquette: descriptive User-Agent,
  sane pacing, 429/Retry-After obeyed, never circumvented. No bulk
  download or scraping against a source's terms; per-file download
  with provenance. Paid fallback only with the user's own
  pre-configured credential and the user's decision for that
  production; never register accounts in anyone's name.
- [TEST 2026-12-25] Discovery APIs are candidate finders, never
  licence proof: Pixabay connector hits, image-search results, and
  Openverse records all carry a page URL that must be opened and
  read before selection. Openverse does not verify licensing; it
  stays a candidate index, UNVERIFIED as a source, consistent with
  the audio stage.

## Licence verification

- [LOCKED, date unknown] Open the candidate's file page. Read the
  licence block exactly: name + version (CC BY-SA 2.0 is not 4.0),
  rights holder, attribution terms. Record licence-page URL and
  read date on the download day; licences change, memory is not
  evidence.
- [LOCKED, date unknown] A file with no licence statement that can
  be pointed at is unclear, and unclear is rejected for production,
  not noted and used.
- [LOCKED 2026-12-04] Two-layer test for third-party material:
  lawful and claim-safe are different tests; an asset must pass
  both. For Atlas only assets with a licence verified on the file
  page enter the manifest; attribution is recorded when the licence
  requires it.
- [TEST pending Skipper] CC BY-SA acceptance for Atlas visual
  assets: share-alike consequences for a monetised episode are not
  yet decided. Until Skipper decides, SA entries are WARN pending,
  never silently cleared and never silently banned. Same for
  "no known restrictions" (LOC): WARN pending, evidence on
  loc.gov/the source domain still required.
- [LOCKED 2026-12-25] Evidence matches the licence class, for PD
  and NASA exactly as for CC: PD needs the public-domain mark page
  or a rights page on the source domain; PD-US-Gov and NASA-Media
  need source and licence page on a matching government/Commons/
  NASA domain; stock needs source and licence page on the stock
  domain; CC0 needs its 1.0 version. A random `lisensi_url` proves
  nothing. "Own work" (a common Commons wording) exempts no
  evidence: `sumber_kelas` declares `ai` (AI-generated label, tool,
  date, prompt reference required) or `sendiri` (creator
  attribution, recorded date, own/allowlisted source); an external
  source such as YouTube under an own-work claim is rejected.
  Unknown `jenis` FAILs, and a visual file under a non-visual
  `jenis` FAILs instead of hiding from the judge.
- [LOCKED, date unknown] Subject cross-check at full size: image
  content against page description, distinguishing variant against
  the fact sheet, same-name place/person traps, and fake-archive
  suspicion (impossible anatomy/text, too-clean style for the
  claimed era, bulk uploader without provenance) coded `AIP`.

## Quality floor and rejection codes

- [LOCKED, date unknown] Full-frame 1920x1080: still at least
  1920 px wide (or 1080 px tall for a frame-filling portrait);
  clip at least 1080p and at least the shot duration. Below floor
  is marked `di_bawah_lantai` with the upscale risk written, and
  may be selected only by a visible decision: no above-floor
  equivalent anywhere on the source map, reason recorded.
- [LOCKED, date unknown — 2026-12-08 in v1, 2026-12-21 merge;
  TEST pending Skipper exact lock date] Atlas panel floor: file
  width at least 1280 px and the used crop area at least the panel
  slot size in native pixels; a panel shot without a declared slot
  FAILs, and format input may raise floors, never lower them
  (frame floor 1920x1080 likewise). Below floor is `RES` with a
  visible decision. (Stated here as the floor this skill enforces
  when sourcing panel originals; panel route/style live in
  ../still/ and 04-shot-plan.)
- [LOCKED, date unknown] Rejection taxonomy, one code per rejected
  candidate: `LIS` licence outside allowlist · `RES` below floor
  without visible decision · `ERA` material era/variant error ·
  `SUB` wrong subject/label · `WM` watermark/paid preview ·
  `AIP` AI fake-archive · `DUP` duplicate sha256 · `ULG` display
  budget exceeded · `GAYA` breaks the episode's one style (panel).
- [LOCKED 2026-12-03] Display budget: one asset (same sha, or
  near-duplicate dhash Hamming < 6) appears in at most 2 shots per
  production. A third appearance needs a clearly different
  crop/detail AND a different narration claim, written in the
  ledger. Atlas panel images are stricter: one image per event, no
  reuse across two events, crop difference is not enough.
  [TEST pending Skipper] This budget conflicts with 07 assembly,
  whose manifest check FAILs duplicate image content across VO
  lines with no exception: whether reuse is at most 2 shots
  (footage) or never across lines (07) is undecided, so any reuse
  WARNs and the footage exception does not guarantee assembly
  passes.
- [LOCKED, date unknown] The rejection table is evidence the winner
  beat real alternatives and stops the same dead candidate being
  re-searched next production.

## Gap ladder

- [LOCKED, date unknown] Gaps climb in order, rung + reason written:
  1 other archive (widen sources/queries, must really run) ·
  2 stock equivalent for a generic subject · 3 reframing to a
  related subject without changing the narration claim ·
  4 own graphics, labelled · 5 generated AI under project rules,
  never posing as archive · 6 propose shot change/removal to the
  script owner (this skill proposes with evidence; it does not
  decide). Atlas panel gaps follow the panel route order in
  `03-raw-asset/still` + `04-shot-plan` instead (pointed to
  here).
- [LOCKED, date unknown] No yt-dlp or similar downloader for
  production footage from any platform. No press-archive, creator
  clip, film/TV material without an explicit written licence.

## Packaging

- [LOCKED, date unknown] Package holds selected + backup only;
  rejected candidates live in the rejection table. Systematic names
  `<shot-id>__<slug>.<ext>`, backup suffix `__cadangan`; the name is
  the ledger value and does not change after handover.
- [LOCKED, date unknown] sha256 at packaging, recorded, immutable:
  a changed file is a new file and re-enters the gate. Package files
  are not re-encoded or trimmed here.
- [LOCKED, date unknown] Nearest rendition above display need, not
  always the giant original; recorded resolution is the rendition
  actually downloaded.
- [LOCKED, date unknown] Licence sidecar per file
  (`<file>.lisensi.json`: source, licence, origin URL, licence
  page, attribution) so provenance survives folder moves. A missing
  or empty sidecar FAILs the gate, and its licence/origin/licence
  page must match the manifest entry.
- [LOCKED 2026-12-25] A backup is packaged honestly as its own
  manifest entry: `peran: "cadangan"`, `dipakai_di: []`, same
  licence proof and sidecar as selected; a panel backup shares the
  selected entry's `event_id` (at most one backup per event, and
  only beside a selected image). A used asset is selected, not
  backup; an unused asset without the cadangan declaration FAILs.
- [TEST pending Skipper] Whether the legacy 1204 manifest must pass
  this gate or is exempted is undecided; this skill grants no
  exemption, and free-text licences / missing sha256 in old entries
  FAIL until Skipper decides. Package
  index one line per file: shot, name, subject, medium,
  duration/orientation, licence, used-in; clips also carry content
  tags from the contact sheet and the best-moment range when far
  longer than the shot.
- [LOCKED, date unknown] Relevance gate is human: per shot,
  `klaim_narasi` (the narration sentence served) and
  `bukti_terlihat` (what a human saw in the selected file that
  proves it), signed with name/role + date. An empty column means
  the shot cannot be FILLED, whatever the file status. Machine
  relevance scoring is not a substitute.
- [TEST 2026-12-25, beegnyc trial proposal] One registry line per
  source, status stated in one place only; a new sourcing rule
  needs one trial on own footage before it becomes habit.
  Diagnostic only.

## Kapan dipakai (lane A + Opus review 2026-12-26)

- Hanya bila narasi menyebut artefak/bukti asli (surat,
  koin, manuskrip, foto arsip) atau karya asli dicari
  sebelum generate. Footage tidak wajib di format Atlas;
  AI tidak memalsukan artefak. Lisensi dibuktikan per file
  di halamannya sendiri sebelum dipakai; CC BY-SA dan
  potret frontal [TEST pending Skipper].
- Rute dan gaya panel berumah di `../still/` dan
  04-shot-plan; skill ini menegakkan lisensi, era, dan
  lantai resolusi. Daftar kandidat bukan pustaka terkunci.
