# Atlas Chronicle v2

The v2 repository is being built in stages since 2026-12-25 because the
old repository had too much overlap. The old repository is not deleted
and not modified.

The folder structure follows the stages of making a video: stage folders (`skill/01-script/` … `skill/08-qc/`), lalu rak hasil `skill/09-block-result/`, each with
its own `README.md`, holding 29 skills in total. Before those
stages sits root `reference/`: `reference/skill/` holds the
reference-deconstructor skill, `reference/episode/` the shelves
(episode, then `raw/` cards and `result/` findings, each grouped
by target skill), in one door;
see `reference/README.md`. Every skill folder
carries `SKILL.md` (the rules — one rule, one home), `VERSION`,
`CHANGELOG.md`, its own `README.md`, and a `result/` folder for
work results. Supporting documents inside a skill (open-source
synthesis, superseded records, contracts) live in `support/`
folders — renamed from `references/` on 2026-12-25 so they are
not confused with root `reference/`. Start from the stage README, then the skill README,
then `SKILL.md`. Tools to install per stage/skill (version,
licence, required vs optional, VM status) live in
`skill/00-tools/TOOLS.md`, before the production stages;
root-level changes are logged in root `CHANGELOG.md`. Episode
assets enter this repository under their owning skill (Skipper
2026-12-25 17:05); unreleased episode MP4/VO and credentials
never enter — kecuali hasil render di 09-block-result yang
Skipper perintahkan upload (prolog 30s UJI 2026-12-27).

```text
reference/             BEFORE the skill stages
  skill/               reference-deconstructor skill
  episode/             shelves: <episode>/raw + <episode>/result,
                      each grouped by target skill
skill/
  00-tools/           README + TOOLS.md + ENGINE-MAP.md: which
                      tools are used at which stage/skill and
                      the engine map (setup, before the
                      production stages; not a skill, no result/)
  01-script/          script-forge (filled and approved)
  02-voice-over/      vo-production (filled)
  03-raw-asset/       still, footage-finder (filled), environment,
                      typography, data-sheets, rel-thumbnail, rel-timeline,
                      flag, coa, troop, panah-gerak,
                      panah-contact, shield, ship, city-pin,
                      pin-api, banner-label, kepung
                      (thumbnail floral system,
                      textures-frames and terrain deleted
                      Skipper 2026-12-26; locked surfaces
                      moved to environment/typography/rel-*,
                      terrain base-map-only rule to
                      environment §1C)
  04-shot-plan/       story-and-shots
  05-video-creator/   scene, motion, effects, sync
                      (four function skills, slimmed 2026-12-25
                      from ten disciplines + four pointer folders)
  06-audio/           bgm-sfx-creator (filled)
  07-assembly/        assembly-and-delivery (filled)
  08-qc/              continuity-review, video-qa (filled)
  09-block-result/    hasil render terkirim: uji/ (klip UJI),
                      blok-final/ (blok terkunci), episode-final/
                      (episode final terkunci). Rak hasil, bukan
                      tahap produksi, tidak memuat aturan;
                      kategori eksplorasi raw asset no. 9, Skipper
                      2026-12-28 20:10, daftar di
                      skill/03-raw-asset/README.md
```

## Isi satu folder skill

| Bagian | Isinya |
|---|---|
| `SKILL.md`, `README.md` | kapan skill ini dipakai |
| `creator/*-rules.md` | aturan yang berlaku; aturan yang sudah diganti pindah ke `creator/support/superseded.md` |
| `creator/scripts/` | skrip; yang dipanggil untuk membuat video ada di `skill/00-tools/ENGINE-MAP.md` bagian 1 |
| `review-qc/` | pemeriksa dan checklist |
| `result/` | aset atau hasil jadi, dengan `MANIFEST.json` |

Tes ada di dua tempat dan keduanya sah: `tests/` menguji skrip di
`creator/`, `review-qc/tests/` menguji pemeriksanya. Skill yang dibuat
lebih dulu menaruh semuanya di `review-qc/tests/`. Jangan dipindah: nama
foldernya dipakai pemeriksa struktur. Menjalankan semuanya:

```text
git ls-files | grep -E '/(test_[^/]*|run_[^/]*fixture[^/]*)\.py$' \
    | xargs -P 4 -I{} sh -c 'python3 {} >/dev/null 2>&1 || echo GAGAL {}'
```

`scipy` tidak wajib: tanpa scipy, `ndimage_np.py` dipakai dan diuji
`test_ndimage_np.py`. `data-sheets/run_fixtures` gagal karena bingkai scroll dan pohon keluarga masih bertepi merah
muda; gambarnya akan diganti Skipper.

## Ownership map: one kind of material, one home

This section is the canonical home of the ownership rule.
New material is named its home before it enters; a rule that
belongs to another skill is pointed to, never copied.
`python3 scripts/check_ownership.py` enforces this map
(duplicate rule text in two homes FAILs, wrong-room files FAIL;
fixtures in `scripts/tests/run_fixtures.py`).

| Material | Home |
|---|---|
| Reference source cards / findings | `reference/episode/<episode>/raw/` / `result/`, grouped by target skill |
| Reference deconstruction rules | `reference/skill/reference-deconstructor/` |
| Tool install list | `skill/00-tools/TOOLS.md` (list only) |
| Script rules, templates, lint | `skill/01-script/script-forge/` |
| VO rules, manifest contract, pace | `skill/02-voice-over/vo-production/` |
| Asset files + asset rules (still, footage, environment, typography, data sheets, rel thumbnail, rel timeline, flag, coa, troop, panah, shield, ship, city-pin, banner-label, kepung) | `skill/03-raw-asset/<skill>/` (`result/` for migrated asset files) |
| Shot choice, beat grammar, zoom levels, Rel plan | `skill/04-shot-plan/story-and-shots/` |
| Frame building: layout/lighting/colour, camera/motion/rigging, effects/state, VO sync | `skill/05-video-creator/scene|motion|effects|sync/` |
| BGM/SFX choice, licence ledger | `skill/06-audio/bgm-sfx-creator/` |
| Joining shots, whole subtitles, loudness master, encode, upload | `skill/07-assembly/assembly-and-delivery/` |
| Continuity + final video QC gates | `skill/08-qc/continuity-review|video-qa/` |
| Work results | producing skill's `result/` (naming below) |
| Hasil render (UJI / blok final / episode final) | `skill/09-block-result/uji/` · `blok-final/` · `episode-final/` (rak hasil, bukan tahap) |
| Root structure/workflow/versioning rules | this README |
| New-episode checklist (what must be made/filled per episode) | `CHECKLIST-EPISODE-BARU.md` (root; pointers only, rules stay in owning skills) |
| External-data manifest (data production needs but the repo lacks) | `MANIFEST-DATA-LUAR.md` (root) |

Similar-boundary rulings (the places wrong-foldering happens):

- **Raw-asset vs video-creator**: raw-asset owns what an asset
  *is* (file, style, licence); video-creator owns what it *does*
  in a frame (placement, motion, effect). A ship drawing is
  raw-asset; its sailing path is motion.
- **Shot-plan vs sync**: shot-plan decides *which* visual and
  zoom per beat; sync owns *when* it lands on the VO word.
- **Reference vs skill**: reference holds source material and
  trial findings; a finding becomes a rule only after Skipper's
  verdict, and then lives in the target skill, pointed back to.
- **Typography vs sync vs assembly**: subtitle style/font =
  typography; timing to VO = sync; whole-subtitle gate and
  burn-in = assembly.
- **Audio vs assembly**: BGM/SFX choice and licence = audio;
  ducking, loudness master and encode = assembly.

## Workflow: what is sequential, what is parallel, what is last

This section is the canonical home of the workflow order; stage
READMEs only state their own position in it.

```text
PARALLEL with research, before the stage it feeds
  reference/ deconstructor + shelves (findings are trial
  proposals until Skipper's verdict; blocks only its target
  stage's start)

SEQUENTIAL (each waits for the previous)
  01-script -> 02-voice-over -> 03-raw-asset -> 04-shot-plan

PARALLEL per shot, after the shot plan exists
  05-video-creator/scene    (layout + lighting)
  05-video-creator/motion   (camera, curves, rigging, constraint)
  05-video-creator/effects  (vfx look, beat/Rel state)
  06-audio                  (BGM/SFX choice, after VO; parallel
                             with the shot lanes above)

SEQUENTIAL inside 05, after the parallel lanes
  05-video-creator/sync     (only after VO timing is locked)
  scene colour pass         (LAST inside 05: colour judges the
                             combined frame, so it runs after
                             layout/lighting/motion/effects)

FINAL, sequential
  07-assembly  (after shots + audio are done)
  08-qc        (last; nothing ships before QC)
```

Rules of thumb: a stage starts only when its input above exists;
parallel lanes never wait for each other, only for the shot plan
(and audio only for VO); sync and colour are deliberately late
because they judge timing and the combined frame; assembly and QC
close the line in that order.

## Results: where work goes and how it is named

This section is the canonical home of the result rule; stage and
skill READMEs only point here.

Work produced with a skill is stored in that skill's `result/`
folder, named:

```text
YYYYMMDD-<episode-or-project>-<skill>-<result-type>-v<major.minor.patch>.<ext>
```

- `YYYYMMDD` — date the result was produced.
- `<episode-or-project>` — short slug, e.g. `baghdad`.
- `<skill>` — the producing skill's folder name.
- `<result-type>` — what the result is, e.g. `script`, `shot-plan`,
  `qc-report`.
- `v<major.minor.patch>` — version of the result, bumped by the
  versioning rules below.
- `<ext>` — file extension.

Example: `20261225-baghdad-script-forge-script-v4.0.0.md` in
`skill/01-script/script-forge/result/`.

**External-name exception** (Skipper, 2026-12-25 18:06 WIB): a
file that comes from an external source or repository whose
licence or credit terms prescribe its own naming keeps its
original name — the naming rule above does not apply to it.
Examples: the Alegreya fonts, Cliopatria, Natural Earth. Such
files are marked `"external-name": true` in their asset
`MANIFEST.json`, with the source and licence recorded there;
renaming them to fit the rule is prohibited.

Episode assets enter this repository (Skipper 2026-12-25
17:05). Migrated asset files live in the owning raw-asset
skill's `result/` with a manifest entry there — there is no
`assets/` folder; a raw-asset skill's folders are only
`creator/`, `result/`, and `review-qc/` (Skipper 2026-12-25
23:32 WIB). Inside a raw-asset `result/`, folders are named
for the asset type only (Skipper 2026-12-25 23:35-23:38 WIB):
no `calon-*` candidate folders, no status folders (`locked/`,
`test/`, `*-terkunci/`), no episode folders (`episode-*/`,
city names) — status and episode live in the file name and
`MANIFEST.json`, never in the folder name. Loose files do not
sit in `result/` root (only `MANIFEST.json` and `README.md`);
every asset sits in its type folder. Work products of other skills likewise live
under the producing skill's `result/`. Unreleased episode
MP4 and VO audio never enter, including any `result/` folder.

## Versioning and changelogs

This section is the canonical home of the versioning rule; skill
READMEs and changelogs only point here.

Every skill has a `VERSION` file (`major.minor.patch`) and a
`CHANGELOG.md`. `VERSION` always matches the top (newest) changelog
entry. Every changelog entry records the date, the version, who
changed it, what changed, and why. Any change to a skill bumps its
version and adds a changelog entry in the same commit:

- **Major** — an existing rule or output becomes incompatible, or
  its meaning changes fundamentally.
- **Minor** — a new capability, rule, template or result type is
  added compatibly; existing work stays valid.
- **Patch** — a correction, clarification or gate fix that does not
  change meaning.

Result files carry their own version in the file name (above),
bumped by the same rules.

## Format laporan aset terpakai/belum [Skipper 2026-12-27 19:04]

Bila Skipper bertanya aset apa yang sudah dan belum
dipakai: per kategori urut dari paling atas, dua bubble
terpisah — bubble 1 image yang sudah terpakai +
deskripsinya, bubble 2 image yang belum dipakai +
deskripsinya. Bukan tabel/sheet gabungan. "Sudah
terpakai" hanya bila masuk shot-plan instance + jalur
renderer produksi; frame uji manual disebut uji, bukan
terpakai (koreksi banner 19:07).

## Entry point: persiapan, perintah yang ada, urutan QC

Bagian ini hanya menunjuk perintah yang benar-benar ada di
repo; aturan tetap di rumah skill masing-masing. **Lima
vonis terkunci Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu"**: (1) FPS episode 2+ = 24; (2) jalur
renderer sah episode 2+ = `render_frame_peta.py`, engine
v1 hanya riwayat/episode 1; (3) burn-in subtitle pemiliknya
assembly 07, segmen 05 bersih kecuali pratinjau UJI;
(4) wash hilang dihitung sejak wash penuh; (5) mask
statusnya TEST dan banner UJI, keduanya belum dikunci.
Render full episode tetap ditahan sampai perintah baru
Skipper.

Persiapan clone baru:

```text
git lfs install
git lfs pull        # binary raw-asset/09-block-result adalah objek LFS;
                    # tanpa ini font/peta terbaca pointer, bukan file
```

Episode selain Baghdad: isi `CHECKLIST-EPISODE-BARU.md`
(PARTIES, alias, tahun mask, road, daftar kota, `data_blok`,
collage Rel, thumbnail, leksikon, periode flag) sebelum
produksi; data yang tidak ada di repo (tile DEM, Natural
Earth, Cliopatria, road) terinventaris di
`MANIFEST-DATA-LUAR.md` — clone bersih belum bisa membuat
ulang panel/mask/road tanpanya.

Baca berurutan: README ini -> README tahap -> README skill
-> `SKILL.md` skill itu -> file aturan yang ditunjuknya.
Contoh plan yang bisa dirender dan tabelnya terkunci: plan blok05 v1.6.0,
ditunjuk `MULAI-DI-SINI.md` "Blok baru, episode mana pun".
Contoh BENTUK plan prolog (bukan contoh siap render: panel/mask dummy,
P-01 `gerak: tahan` ditahan adapter, belum bisa dirender):
`skill/04-shot-plan/story-and-shots/result/shot-manifest/20261228-baghdad-story-and-shots-shot-manifest-prolog-contoh-inventaris-v3.0.0.json`
(v2.0.0/v1.0.0 di folder yang sama SUPERSEDED bentuk lama,
jangan ditiru).

Urutan lengkap dari clone kosong sampai video, untuk satu blok atau
satu episode: `MULAI-DI-SINI.md` bagian "Merender satu blok sampai
satu episode penuh". Di bawah ini perintah satuannya.

Perintah yang ada (dari root repo):

```text
# kepemilikan satu-aturan-satu-rumah
python3 scripts/check_ownership.py

# siapa mengerjakan apa, dengan perintah atau prompt apa
python3 skill/03-raw-asset/asset_manifest.py --cek-catatan

# gate 04 shot-plan (sheet = sebelum render; render menulis bukti G-SHOT)
python3 skill/04-shot-plan/story-and-shots/review-qc/scripts/shotplan_check.py \
  --manifest <plan.json> --stage sheet
python3 skill/04-shot-plan/story-and-shots/review-qc/scripts/shotplan_check.py \
  --manifest <plan.json> --stage render --script <naskah.md> \
  --vo-manifest <vo-manifest.json> --asset-manifest <MANIFEST.json> \
  --tulis-bukti <bukti-gshot.json>

# adapter 04 -> 05: keluaran berisi beats[] (mode uji berlabel; mode
# final menambah --mode final --gshot-bukti <bukti-gshot.json>);
# exit 2 = ada beat held/tak tergambar, bukan sukses penuh
python3 skill/05-video-creator/motion/creator/scripts/plan_ke_beat.py \
  --shot-plan <plan.json> --vo-manifest <vo-manifest.json> \
  --asset-manifest <MANIFEST.json> --mode uji --out beat.json

# segmen dari satu beat keluaran adapter; jalur renderer sah
# episode 2+ [LOCKED Skipper 2026-12-28 07:03 WIB]; engine v1
# hanya riwayat/episode 1. Semua beat keluar sebagai mp4
python3 skill/05-video-creator/motion/creator/scripts/render_frame_peta.py \
  --beat beat.json --kode <KODE> --out seg/<KODE>.mp4

# render FINAL satu beat: tambahkan bukti yang sama dengan adapter
# --mode final. Tanpa empat opsi ini segmen selalu berstatus UJI,
# walau beat.json mengaku asetnya locked (R-10)
python3 skill/05-video-creator/motion/creator/scripts/render_frame_peta.py \
  --beat beat.json --kode <KODE> --out seg/<KODE>.mp4 \
  --shot-plan <plan.json> --gshot-bukti <bukti-gshot.json> \
  --vo-manifest <vo-manifest.json> --asset-manifest <MANIFEST.json>

# segments[] manifest assembly dari segmen mp4 + deklarasi render
python3 skill/07-assembly/assembly-and-delivery/creator/scripts/tulis_segments.py \
  --manifest <assembly.json> --segmen seg/<KODE>.mp4 --out <assembly-baru.json>

# gate 08 jalur sah ep2+: plan 04 + deklarasi render; exit 2 FAIL,
# 3 ada TIDAK DIUKUR (label/sungai/elemen belum dideklarasikan
# renderer, jadi beat peta saat ini belum bisa exit 0)
python3 skill/08-qc/video-qa/creator/scripts/preflight.py \
  --plan <plan.json> --segmen-dir seg --beat beat.json \
  --gshot-bukti <bukti-gshot.json>

# checklist pra-tampil: --klip wajib untuk klaim PASS
python3 skill/08-qc/video-qa/review-qc/scripts/checklist_pra_tampil.py \
  <asal-aset.md> --klip <klip.mp4>

# file hasil assembly (preflight --assets hanya untuk engine v1)
python3 skill/08-qc/video-qa/review-qc/scripts/video_qc.py --help
```

Urutan QC (satu urutan, murah dulu): `check_ownership.py`
-> gate 04 `shotplan_check.py --stage sheet` -> contact
sheet divonis mata Skipper -> gate 04 `--stage render` +
bukti G-SHOT terikat hash -> render segmen -> preflight 08
`--plan` (gate aturan + `qc_frame` atas frame render; yang tidak bisa
diukur = TIDAK DIUKUR; bukti G-SHOT diverifikasi `--cek-bukti`) -> continuity-review -> assembly
07 -> `video_qc.py` + checklist 08 -> mata/telinga Skipper.
NOT MEASURED bukan PASS di tahap mana pun.
