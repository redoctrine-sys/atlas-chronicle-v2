# Shot-plan rules — Atlas Chronicle

Single canonical home for shot-plan rules. On conflict the newer rule
wins [LOCKED Skipper 2026-12-25]; superseded items live in
`support/superseded.md`, one line each.
[TEST 2026-12-25, pending Skipper] Newer wins only between [LOCKED]
rules; [TEST] and [PROPOSAL] never override [LOCKED].
Selected 2026-12-25 from the 66 classified v1 materials in
`../*/CLASSIFICATION.md`; the disposition of every material is in
`support/selection-ledger.md`. Taste verdicts are Skipper's eye;
nothing below decides a pending verdict.

## Cari aturan di sini

Semua bagian di berkas ini berlaku; yang sudah diganti ada di
`support/superseded.md`. Arti tiap field: `support/manifest-contract.md`.

| Yang dicari | Bagian |
|---|---|
| Kalimat ini ditampilkan sebagai apa, berapa lama | "Narasi ke tampilan" [TEST], lalu "Visual choice" |
| Pembuka blok | "Rel transitions", rel-timeline-rules "Pembuka blok" |
| Prolog | "Prolog: urutan, wash, api"; isinya environment-rules "Prolog versi 2" |
| Zoom, denah war dan micro | "Zoom", "Tangga panel zoom", "Panel wajib proyeksi" |
| Waktu terhadap suara, subtitle | "VO trigger and timing" |
| Pasukan dan tanda kontak | "Troops and contact", troop-rules |
| Kota, sungai, jalan, nama alam | "Peta: fakta kota…", environment-rules |
| Nama negara di peta | "Banner-nama country label", "Flag anakronistik" |
| Apa yang belum digambar renderer | "Kemampuan renderer" |
| Aset tiap beat | "Inventaris raw asset keseluruhan per beat" |

## Order of work: raw asset first

- [LOCKED Skipper 2026-12-25] Stage 03 raw assets are collected
  before stage 04 planning. Every beat names the raw material it
  depends on (still / footage / environment / typography / data
  sheet) by manifest reference. This inverts the v1 documentary
  order (lock a visual source class per shot, then search); that
  order is superseded, see `support/superseded.md`.
- [TEST 2026-12-25, integration gate] A missing raw asset is a recorded gap
  with a named fallback decision, never a silent substitution.
  Fallback frames in a plan ready for sheet/render = 0; a plan with
  fallback > 0 or duplicated content across beats of different context
  (a declared prologue echo is the only exception) is not ready. A
  multi-image unit without `potong_kata` WARNs [TEST] and does not
  hold the gate until Skipper locks it.
- [LOCKED Skipper 2026-12-23] One authoritative locked-asset
  manifest; still/asset status is read from the result manifest and
  the stale-asset check (`cek_aset_basi` equivalent), never typed by
  hand. A folder named "locked" is not proof of a lock.
- [LOCKED, date unknown] Data artifacts are the original file, never
  redrawn. Archive footage is used as collected in stage 03.
- [LOCKED user 2026-12-30] Named-figure stills show no frontal or
  three-quarter face: side profile, from behind, far, or silhouette
  (home still-rules); anonymous figurants may face camera.
  A pop-up asset used fullscreen requires a recorded
  `vonis_fullscreen` [TEST 2026-12-25].

## Inventaris raw asset keseluruhan per beat

- [LOCKED Skipper 2026-12-27 14:19 WIB "Lakukan"] Every beat
  carries `inventaris_aset` covering **every** raw-asset
  category — dipakai with a specific ref, or tidak-dipakai with
  a reason. Kosong/tanpa alasan = FAIL render (gate G-SHOT item
  26, sheet stage included). No category may silently vanish:
  the defect this kills is the prologue zoom beats that carried
  only base+wash while the city list / naming / road layers
  (environment §1G/§1H) disappeared unrecorded.
- The category list is **derived, never typed**: the checker
  reads the real folders under `skill/03-raw-asset` at check
  time (a directory carrying `SKILL.md`; 18 categories at
  2026-12-27). A folder added later is required automatically
  in every beat, a category that no longer exists FAILs as
  stale/karangan, and the hash-bound G-SHOT bukti binds the
  category list so adding a folder stales old proofs. There is
  no second hand-kept list to drift.
- Burden rule: a category that is clearly irrelevant to the
  beat still gets its one-line tidak-dipakai reason — short is
  fine ("tidak ada kapal di beat ini"), absent is not. The
  reason is the record that the category was considered, which
  is the whole point; an omitted category and a considered
  category must never look the same.
- `dipakai` names the specific asset/ref (file, manifest ref,
  or layer). On a continuous-zoom map beat the environment
  entry also carries structured `sublayer{kota, label, jalan}`,
  each dipakai+ref or tidak-dipakai+alasan (review Opus
  2026-12-27 P1-1: a zoom beat that never declares `road` must
  still decide jalan explicitly — free-text regex accepted
  "road/jalan belum" and is gone). Furniture `road` forces
  sublayer jalan dipakai (§1G), label furniture forces label
  dipakai (§1H), city-pin forces kota dipakai —
  kota/penamaan/jalan ride the zoom (camera-rules, Skipper
  2026-12-27 14:01) and may not be absent until the stop
  frame; jalan tidak-dipakai is honest only with its band
  reason (e.g. world band, road fades in at mid zoom).
- The inventory must match the beat: content that obviously
  uses a category (peran peta→environment, still→still,
  data→data-sheets, pasukan[]→troop, city-pin/shield/banner/
  kapal/contact furniture or simbol, label/subtitle furniture
  →typography, a rel beat→rel-timeline or rel-thumbnail) may
  not declare it tidak-dipakai. `pin-api` dipakai FAILs (api
  dihapus semua, Prolog section below); its honest entry is
  tidak-dipakai with that reason.
- Shape example (labelled CONTOH, not a locked plan; panels are
  dummies, so it does not render as a real clip):
  `result/shot-manifest/20261228-baghdad-story-and-shots-shot-manifest-prolog-contoh-inventaris-v3.0.0.json`
  (zoom kontinu tanpa loncat, deklarasi_layer/model 30s/
  environment_overlay/subtitle_kartu lengkap, base palet
  v4; jangan meniru v1.0.0 dan v2.0.0 di folder yang sama)
  — Rel Thumbnail/Rel Timeline (tile prolog = world map, not
  still P02, Skipper 2026-12-27 14:19) → world non-wash →
  zoom menengah → zoom dekat, kota/label/jalan dipakai on the
  zoom beats. No G-SHOT prologue manifest exists in the repo
  yet, so the example is declared an example, never passed
  off as the locked prologue plan.
  Versi 2 (UJI, P01-P04, naskah v2.10, izin Skipper 2026-12-29
  12:29 dan 12:31 WIB):
  `result/shot-manifest/20261229-baghdad-story-and-shots-shot-manifest-prolog-versi-2-uji-v1.0.0.json`.
  Aturan isinya: environment-rules "Prolog versi 2"; VO P01-P04
  belum direkam, jadi durasinya perkiraan.
- Enforcement is the existing render path, not a new orphan:
  `shotplan_check.py` is G-SHOT, called before contact sheets
  and render; a render-stage PASS writes the hash-bound bukti
  that the lawful episode-2+ renderer `render_frame_peta.py`
  [LOCKED Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu"; engine v1 is
  history/episode-1 only] and 08-qc preflight `--final`
  verify (`--cek-bukti`). A beat without a complete
  inventory cannot produce that bukti, so it cannot render.

## Beat grammar

- [LOCKED Skipper 2026-12-21] Production tree:
  episode → act → block → shot → VO line. A block opens with a
  fullscreen interlude (Rel, below); acts are script structure, not
  an on-screen act card — an act title may only ride the breathing
  interlude.
- [LOCKED, date unknown] One beat per locked VO line; merging lines
  into one beat is explicit in that beat's `baris[]`. No orphan VO
  line, no narration beat without a source line.
- [TEST 2026-12-25, active in v1, lock untraced — pending Skipper] Tag each VO line before deciding visuals:
  MANUSIA / MASSAL / WILAYAH / TITIK / GERAK / TEMPUR / GLOBAL /
  ANGKA / KEMBALI / NAPAS. Decisions run in order: visual role →
  zoom → still/fullscreen → animation/effect → legend → caption.
- [TEST 2026-12-25, ep2+ contract/active in v1, Skipper lock untraced] Plan joins, not just shots: every beat
  [TEST] records how it is entered (`transisi_masuk{jenis, hubungan,
  alasan}`); stacked transitions are disliked [Skipper verdict
  2026-12-21] — one transition device per join unless written reason.
- [TEST 2026-12-25, agent-video-editor (MIT reported, unverified) + beegnyc 02/04/06 trial]
  Every join answers one closed-vocabulary reason in
  `transisi_masuk.alasan`: `info-baru` (the picture changes what the
  viewer knows), `ikut-gerak` (cut on movement, motion hides the cut),
  `orientasi` (new place/time/actor must be located), or `napas`
  (deliberate hold/silence at a boundary the script already marks).
  A join with none of the four is noise: merge the beats or record why
  it stays. Never cut mid-word; the trigger word is never split.
  G-SHOT item 15 WARNs on missing/free-text reasons; it does not hold
  the gate.
- [TEST 2026-12-25, beegnyc 02 trial] Eye-flow anchor: a beat may record
  `jangkar_mata{dari, ke}` (screen region where attention ends / begins,
  e.g. `kiri-tengah` → `kanan-tengah`). A join whose anchor jumps across
  the frame without `orientasi` as its reason WARNs at review; the
  anchor is recorded, never auto-fixed by moving locked furniture.
- [TEST 2026-12-25] Block breathing architecture (heaviest block not
  at minute 50+, block-opening hook) is an Opus suggestion recorded
  2026-12-21, not a Skipper rule; breathing attaches to the act.
  Arc completeness/strength is a loose diagnosis owned by stage 01,
  never a gate, score, or tier here.
- [TEST 2026-12-25, active in v1, lock untraced] A new/changed VO line is read with its
  neighbours; dangling references are a script-stage defect reported
  back, never patched in the plan.

## Visual choice: map / still / data / rel

- [TEST Skipper-approved 2026-12-24] Map, still, and data sheet are equal
  information tools; the information in the VO beat chooses which
  appears. The map may be fullscreen or background to still/action.
- [TEST 2026-12-26, Opus bedah shot-plan A4] First question per beat:
  what does this VO sentence answer? Recorded as `fungsi_kalimat`
  (rel beats exempt); the table is the default visual, a deviation
  records `alasan_visual` instead of silently breaking it. Data
  sheets stay within the five families owned by 03 data-sheets
  (`keluarga_data`: tokoh / peristiwa / klaim-banding / relasi /
  rantai), recorded on every data beat. [LOCKED Skipper 2026-12-28 18:13 WIB "Oke buat aturan. Jima nanti ada perlu data sheet. Bisa recrete baru dengan folder yang baru juga"]
  A future data sheet that fits no locked group
  (family-tree/scroll-fact/kartu-tokoh) may be recreated in a
  new folder group in 03 data-sheets result/ with Skipper's
  verdict, recorded in its CATALOG + rules + gate; the beat
  references it in the data-sheets inventory (dipakai + ref)
  like any locked group, and a new `keluarga_data` value is
  recorded in the same package, never invented silently in a
  plan.

  | `fungsi_kalimat` | Visual |
  |---|---|
  | `di-mana-ke-mana` | peta |
  | `siapa` | kartu tokoh: dua model, `kartu-layar-penuh` (data/tokoh) atau `kartu-di-peta` (`kartu_peta` di beat peta); gambarnya diganti Skipper, transisinya [UJI] data-sheets-rules §9 |
  | `hubungan-keluarga` | data/relasi (family tree) |
  | `angka-diperselisihkan` | data/klaim-banding |
  | `sebab-akibat` | data/rantai |
  | `dampak-manusia` | still |
  | `peristiwa` | data/peristiwa (dense dates/quote; fifth family, not in the Opus table) |

  G-SHOT item 24 WARNs on missing `fungsi_kalimat`/`keluarga_data`
  and on a table mismatch without `alasan_visual`; it does not hold
  the gate. [LOCKED Skipper 2026-12-28 18:33 WIB "Iya boleh gitu. Lalu juga kartu tokoh selalu generate baru ketika tokoh berbeda namun konsisten di sepanhan video dengan kartu yang sama. Acuan qcnya adalah style dama dengan yang kita kunci. Begituoun dengan family tree"]
  Kartu tokoh beat = tokoh penting pertama diperkenalkan;
  kartu di-generate baru per tokoh dan tokoh yang sama memakai
  kartu yang sama sepanjang video (beat menyatakan
  `tokoh_id` + `kartu_ref` + `pemakaian` + `acuan_qc_style`
  style terkunci data-sheets §9). Family tree beat = silsilah
  menentukan keputusan; tree di-generate baru per silsilah
  dan silsilah yang sama memakai tree yang sama sepanjang
  video (`silsilah_id` + `tree_ref` + `alasan_pakai:
  silsilah-menentukan-keputusan` + `acuan_qc_style` §10).
  Gate data-sheets FAIL tidak-konsisten/tidak-generate-baru/
  acuan bukan style terkunci (data-sheets rules §11).
- [LOCKED Skipper 2026-12-24] Principle: "I do not want an empty map
  without action for too long." [TEST 2026-12-25] The 3 s warning /
  6 s second-action-or-`alasan_peta_lama` figures and the
  frame-similarity threshold are diagnostic proposals, not measured
  gates. [TEST 2026-12-26, Opus A6] The empty stretch is measured,
  not counted: longest empty gap (jeda kosong terpanjang) from
  `efek[].mulai` times of effects the sanctioned renderer
  draws (others do not fill; "Gate jujur" below, which wins) — head 0→first, interior gaps, tail
  last→beat end — reported in seconds per beat and per block
  (G-SHOT item 22). Two effects at 0 s and 1 s in a 10 s beat leave
  a 9 s tail and WARN, however many effects the beat lists. Acting
  troops / pop-up are untimed actions: the gap is then an upper
  bound and does not WARN. The same map frame does not run two
  beats in a row; fill alternates (still/zoom; fire removed
  [LOCKED Skipper 2026-12-27], see Prolog section below).
- [TEST 2026-12-21, Skipper-approved trial] Hybrid still/keymap
  ratios per mode (region 55–70% keymap, ordinary life 80–95%,
  world 25–35%, tactical 35–45%, war 20–30%) are test targets, not
  fail gates. Stills are clean: an inset anchor belongs on data
  sheets, not over a still; a place-marking fullscreen still is
  preceded by a zoom to its location.
- [TEST 2026-12-25, production rule ep2+, lock untraced] Pop-up stills of important figures
  for the active named-figure sentence, never fullscreen as a pop-up; reusing a pop-up-origin asset as a
  full still is a different use and needs `vonis_fullscreen` [TEST].
  [TEST 2026-12-25 propagation] On map beats only, never over a still.
- [TEST 2026-12-25, ep2+ contract/active in v1, Skipper lock untraced] Fullscreen interlude 3–4 s inside a shot, conditional; block transitions are Rel and the breathing interlude rides it;
  the breathing interlude carries verified quote + act title + spoken
  block/act summary (summary is written in the script and spoken).
  Verified quotes only at act boundaries / heaviest punches.
- [TEST 2026-12-25, beegnyc trial proposal] Pointed evidence /
  question chain per block. beegnyc taste is a trial proposal, not
  an Atlas rule, until Skipper's eye verdict; parts already live in
  script-forge review-qc — do not duplicate them here.
- [TEST 2026-12-25, beegnyc case 05 / skill 32 trial] One map segment,
  one question: a run of consecutive map beats records
  `pertanyaan_peta` (one sentence the map answers) on its first beat.
  A second question starts a new segment or a still/data beat — it is
  not stacked on the same frame. Diagnostic only; the map/still/data
  equality rule above still decides each beat.
- [LOCKED Skipper 2026-12-27 15:55 WIB, canonical home
  03-raw-asset/environment §1M] Label power (wilayah/negara),
  city, dan river boleh tampil saat zoom per hierarki furniture
  §1A/§1H: highlight wilayah adalah wash, label bukan
  highlight — label tampil tidak berarti wilayahnya
  di-highlight, dan wash tetap hanya negara disebut VO/area
  event. [TEST 2026-12-25, beegnyc 32 trial + Mayer signaling/
  spatial contiguity, lab medians, dilonggarkan §1M untuk tiga
  kelas label di atas] Label tempat tambahan di luar
  power/city/river hanya tampil bila namanya disebut di beat
  ini/berikutnya; yang tidak pernah disebut tetap tersembunyi.
  This never hides the locked label hierarchy
  (region/city/river/sea) owned by 05 scene layout-rules.
  The label sits next to its object (leader line if needed), not in a
  far legend the eye must search. Signaling marks the next target
  only: everything highlighted = nothing highlighted. This decides
  place labels only; furniture per zoom is [LOCKED Skipper 2026-12-26 13:46 WIB] furniture per zoom, canonical home 03-raw-asset/environment §1A.
- [TEST 2026-12-25, beegnyc case 05 trial] Map↔ground toggle states its
  function in `catatan` (bird's-eye concept vs ground consequence),
  not merely its duration. A route line gets a human at at least one
  end within the same block where the script supplies one; where it
  does not, the absence is recorded, not invented.

## Narasi ke tampilan: aturan pilih [TEST]

[Skipper 2026-12-29 11:45 WIB: "Ketika ada narasi A. Itu ditampilkan
via still, atau acrion di map, dan berapa lama ... yang ingin aku
kunci"] Satu kalimat narasi = satu beat. Baca tabel dari atas; baris
pertama yang cocok yang dipakai. Isi tabel ini [TEST] sampai Skipper
menguncinya. Angkanya tidak diulang di sini: lihat "Angka tampilan" di
`MULAI-DI-SINI.md`. `fungsi_kalimat` di atas tetap dicatat.

| # | Isi kalimat | Tampilan | Aksi | Masuk | Tahan | Keluar |
|---|---|---|---|---|---|---|
| 1 | Kalimat jembatan (JN), pembuka blok | Rel Timeline ke still blok | kamera masuk ke kartu, kartu membuka | awal blok | sampai kalimatnya habis | potong langsung |
| 2 | Pasukan menyerang, mengepung, bertemu, menyerah | denah war/micro | blok pasukan; tanda kontak hanya bila VO menyebut bentrok | potong langsung | sepanjang kalimat | potong langsung |
| 3 | Tokoh penting disebut pertama kali | kartu tokoh layar penuh (disebut lagi bersama tempat: kartu di peta) | kartu turun ke plakat namanya | awal kalimat | sepanjang kalimat | potong langsung |
| 4 | Siapa menguasai wilayah, wilayah jatuh | peta | wash pihak itu | kata nama pihak, sesudah kamera berhenti | 2-5 detik penuh | pudar, atau tepat di kata jatuhnya |
| 5 | Pindah atau letak: "di", "ke", "dari" kota | peta | plakat kota tujuan, jalur menyala dari kota asal | kata nama kota tujuan | sampai beat habis | potong langsung |
| 6 | Sungai, air, laut, gurun | peta | sungainya menyala | kata itu, walau namanya tidak disebut | sampai beat habis | potong langsung |
| 7 | Klaim yang diperdebatkan, angka, daftar | scroll fact | satu kalimat pendek di bingkai | awal kalimat | sepanjang kalimat | potong langsung |
| 8 | Orang biasa, kerja tangan, akibat, suasana | still layar penuh | gambar membesar pelan | awal kalimat | sepanjang kalimat | potong langsung |

Aturan pendamping:

- **Lama beat** = 0,3 detik sebelum suara + lama rekaman + 0,3 detik.
  Sorot di kata terakhir butuh waktu dilihat: beat-nya ditambah, bukan
  sorotnya dibuang.
- **Kamera peta** bergerak sejak sekitar 0,5 detik dan selesai saat
  sekitar 60-70% kalimat, supaya peta tidak membeku. Kalau kalimat itu
  butuh wash, kamera selesai lebih awal karena wash menunggu kamera.
- **Satu beat satu aksi utama.** Dua aksi = pecah kalimatnya jadi dua
  beat di batas koma (`vo_potongan: true`).
- **Dua beat berturut tidak memakai gambar yang sama.** Peta sesudah
  peta memakai jarak kamera lain; still sesudah still memakai still lain.
- **Peta kontinu sesudah peta kontinu** tidak dipotong:
  `transisi_masuk.jenis: zoom-kontinu` (model-blok). "Potong
  langsung" di tabel berlaku ke/dari jenis tampilan lain.
- **Tidak cocok dengan baris mana pun:** tulis `alasan_visual` dan
  pakai baris 8. Jangan mengarang jenis tampilan baru.

Contoh dari blok 5 dan prolog:

| # | Narasi | Benar | Salah, dan sudah pernah terjadi |
|---|---|---|---|
| 1 | JN4 "In the city, the people who were left still had to eat." | kotak 1258 muncul saat kartu membuka | kotak 1251-1264 menutupi judul di timeline |
| 2 | P04 "its caliph came out of the city" | 13 blok mengelilingi Baghdad, tanpa panah karena arahnya tidak terbukti | pasukan diam dijajarkan, atau cincin terbuka |
| 3 | B5-02 "Hulagu's wife, Doquz Khatun, was a Christian" | kartu turun sampai 90% kalimat, berhenti di plakat nama | kartu berhenti di tengah kalimat lalu diam 4 detik |
| 4 | B5-03 "So a Mongol queen had protected people" | wash Mongol memuat Irak, `tanggal_cerita: 1258-03` | wash Mongol 1258 tanpa Irak, Baghdad tampak di luar |
| 5 | B5-10 "Hulagu gave al-Tusi a hilltop at Maragha, to the north" | jalur Baghdad ke Maragha menyala, plakat hanya di dua kota itu | semua kota berplakat, mata tidak tahu harus melihat ke mana |
| 6 | B5-06 "It was water." | Tigris dan Efrat menyala di kata "water", beat ditahan 0,8 detik | peta hanya zoom, atau sorot mulai tepat saat beat dipotong |
| 7 | B5-08 "How much damage Hulagu added is still argued." | scroll "The canals were already failing" | kerusakan digambar di peta seolah pasti |
| 8 | B5-01 "somebody has to open the first shop" | still pedagang membuka toko, membesar 4% | still diam total 9,6 detik |

Penolaknya: layar beku, sorot yang tidak sempat terlihat, wash salah
tanggal, dan kota salah zaman ditolak `shotplan_check.py`, adapter, atau
renderer. Yang TIDAK bisa ditolak mesin: baris mana yang cocok untuk satu
kalimat. Itu diperiksa mata, beat demi beat.

## Zoom: continuous Vox, war/micro remain

- [LOCKED Skipper 2026-12-25 10:28–10:29; active decision, production proof pending] The
  Vox-style world map is the map; its differentiator is the zoom
  play. Region and tactical are deleted as frame categories. A map
  beat writes continuous zoom from the world map + trigger word +
  move kind (zoom-in landing on the place word / zoom-out flash /
  pan / hold). War (350 km) and micro (20 km) remain their own
  categories. This newer decision beats the five-level system
  (world / region 2000 / tactical 1000 / war 350 / micro 20 km,
  locked 2026-12-22/23), which is superseded as a category system;
  its war/micro scales survive inside this rule.
- [TEST 2026-12-25] Readability zoom figures (≈1× world, 2–3×
  area, 5–8× local, conditional on a large base) are proposals,
  not Skipper numbers.
[TEST 2026-12-25, active in v1, lock untraced] Zoom is economical: change zoom on arc/area
  change, not up-down every line; choose the scale at which the
  event is readable and record canvas + reason per map beat.
- [LOCKED Skipper 2026-12-27, lane A rescan P0-10] `frame_km`
  wajib numerik satuan km tiap beat peta: lebar frame akhir
  (ke) dalam km. `zoom.dari_km`/`zoom.ke_km` wajib numerik km
  (dari/ke rasio saja tanpa satuan tidak cukup),
  `frame_km == zoom.ke_km == kanvas.frame_km` bila kanvas
  disebut, zoom-in `ke_km < dari_km`, zoom-out sebaliknya,
  tahan `dari_km == ke_km`, war 350 km, micro 20 km. Kosong/
  bukan angka FAIL render (WARN sheet NOT MEASURED), beda angka
  FAIL. Checker: `shotplan_check.py` `check_frame_km_dan_landmark`.
- [LOCKED Skipper 2026-12-27, lane A rescan] Landmark terrain
  terdeklarasi tiap level zoom: tiap beat peta wajib
  `landmark_terrain[]` ≥1 entri `{jenis:
  pegunungan|laut|sungai|danau|pantai, nama, cara_baca}` bernama
  geografi nyata di level zoom beat itu sendiri — jangkar kota
  saja tidak cukup. Jangkar terrain harus ada di daftar ini;
  `cara_baca: berlabel` butuh label furniture-nya. Kosong FAIL
  render.
- [LOCKED Skipper 2026-12-26 13:46 WIB] Furniture per zoom is
  locked (canonical home 03-raw-asset/environment §1A, pointed to
  here, not restated): no permanent inset/legend under continuous
  zoom (conditional, brief after the war/micro cut, then fade),
  banner world-to-theatre only vs troop+leader shield war/micro
  only, never together, no morph. Numeric zoom bands stay [TEST].
  Shot-plan consequence only: every map beat declares `furniture[]`
  (names, or `{jenis, sifat: sementara|permanen}` for inset/legend;
  aset legend di environment sejak vonis Skipper 2026-12-28 18:31
  "Pindahkan legend ke environment", beat ber-legend mencatat
  inventaris `environment` dipakai+ref, bukan typography)
  and G-SHOT item 23 checks the declaration against §1A and against
  the beat's own content (lane D2 2026-12-26): three triggers are
  not conflated — `banner` cloth marks a troop unit at
  world-theatre/kontinu and needs `pasukan[]` (banner cloth +
  troop-block furniture FAILs, banner cloth + `pasukan[]` passes),
  `banner-nama` is a name plaque and needs a name text, `shield`
  is the leader CoA at war/micro and needs `pasukan[]` there.
  `pasukan[]` kontinu without banner cloth, war/micro without
  pasukan+shield furniture, `kontak` without a positioned `contact`
  simbol (or the mark without kontak), furniture `[]` on a map beat
  (subtitle+border §1A), singleton duplicates and conflicting
  `sifat` all FAIL. Banner on war/micro, troop/shield furniture
  outside war/micro, inset outside war/micro, permanent
  inset/legend, date card outside war/micro, year on war/micro,
  inset/legend without `sifat`, kompas on war/micro (world zoom
  only, then fade), unknown furniture names and `scale-bar`
  (removed Skipper 2026-12-26) FAIL too. Undeclared `furniture[]`
  HELDs at render (WARN at sheet): absence is not proof of
  compliance. Numeric zoom bands stay [TEST] in §1A.
- [LOCKED Skipper 2026-12-26 17:59] Mask only for VO-named
  polities + plain base separate layers: canonical home
  03-raw-asset/environment §1D, pointed to here. Shot-plan
  consequence only: map beats declare `negara_vo[]`/`mask[]` and
  `jenis_base`; G-SHOT item 25 FAILs mask outside the VO,
  `negara_vo` without alias evidence in the beat VO (a planner
  assertion is not evidence, lane D2), and composite base at
  render (plain DEM panels exist, status UJI, not locked; sheet/frame palet v4
  §1L are composite reference, lane A). [LOCKED Skipper 2026-12-27
  15:03 WIB] Base recipe is palet v4 only (canonical home
  03-raw-asset/environment §1L, pointed to here): a map beat
  declaring `resep_base` must declare `palet-v4`; old recipes
  (opsi-b, plain-tier, blue sea 172,199,217) FAIL G-SHOT item
  25 — old maps were deleted from the repo as prevention, do
  not resurrect them from history/your_files. One of
  `negara_vo[]`/`mask[]` missing HELDs
  at render. [LOCKED Skipper 2026-12-27 15:55 WIB, canonical
  home environment §1M] Wash adalah highlight wilayah, pigmen
  wash jangan mendekati warna land/sea palet v4: beat peta
  ber-wash/mask wajib `deklarasi_warna.wash=[{negara,rgb,model,tint,border,garis_temu,reveal,giliran,hilang_setelah_detik,penuh_detik,hilang_mulai_detik}]` per negara mask (reveal sesudah-kamera-settle, giliran bergantian-sesuai-vo, hilang_setelah_detik 2-5, dan hilang dihitung sejak wash penuh [LOCKED Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu"]: `hilang_mulai_detik` >= `penuh_detik` + 2 detik durasi tampil minimum, batas bawah hilang_setelah_detik 2-5 operasionalisasi checker bukan angka Skipper; level dunia tint saja tanpa border (border/garis_temu tanpa-border-tint-saja)); kosong/bukan rgb/ΔE CIE76
  pigmen < 35 terhadap ramp darat/sea/inti sungai v4 FAIL
  G-SHOT item 25 (ambang 35 + konstanta satu definisi di
  environment `creator/scripts/wash_warna.py`, dipakai gate
  ini dan 08-qc gate_aturan; ambang operasionalisasi checker
  bukan angka Skipper, pigmen deklarasi yang diukur bukan
  tint 0,20 opsi C; biru laut dilarang sebagai wash).
  Label power/city/river boleh tampil saat zoom (§1M/§1A/§1H)
  tanpa membuka wash negara tak disebut VO. [LOCKED user
  2026-12-31] Nama penguasa terhitung menyebut pihaknya sendiri,
  hanya pada tahun berkuasanya (`tier_render.PENGUASA`); kota dan
  "pasukannya" tidak. Wilayah yang batasnya tidak pasti tetap
  di-wash dengan area perkiraan (environment §1M; mask dan
  deklarasi bertanda `perkiraan`, tanpa garis batas). Wash rencana
  yang tidak terpasang wajib tercatat di `wash_dibuang` beserta
  alasannya, selain itu gate FAIL. `tahun_layar` wajib di dalam
  TAHUN baris naskahnya. Model wash area
  aktif opsi C [LOCKED Skipper 2026-12-27 18:24, canonical
  home environment §1M]: border tebal tinta warna area +
  tint 0,20, garis temu dua area satu border bersama tinta
  gelap netral, label di atas wash; motif D fill digantikan.
  Deklarasi wash wajib model/tint/border (+garis_temu bila
  >=2 area) + reveal/giliran/hilang_setelah_detik +
  penuh_detik/hilang_mulai_detik (hilang sejak wash penuh)
  §1M, level
  dunia tint saja tanpa border; salah/hilang FAIL item 25. `jenis_base: polos` is only valid with
  asset-manifest evidence; a beat declaration alone FAILs.
- [LOCKED Skipper 2026-12-27 17:23 WIB, canonical home
  environment §1N] Urutan layer peta: base-map (terbawah) ->
  base-wash -> wash-area-aktif opsi C -> sungai-jalan ->
  pin-kota -> troop-banner -> label -> furniture ->
  chip-tahun -> subtitle (paling atas). Shot-plan consequence
  only: tiap beat peta wajib `deklarasi_layer` daftar 10 nama
  layer persis urutan kanonik §1N (layer boleh kosong isinya,
  tidak boleh hilang/duplikat/asing/tertukar); hilang FAIL
  render (WARN sheet NOT MEASURED), urutan salah FAIL semua
  stage di `shotplan_check.py` dari satu definisi environment
  `creator/scripts/layer_peta.py`.
- [TEST 2026-12-26 lane A, Opus raw-asset kapan-pakai] Asset
  trigger fields are contract, severity FAIL only for [LOCKED]:
  `pasukan[].wujud banner|blok|kapal` (+ `varian`, `banner{}`),
  `simbol[]`, `identitas_pihak[]`, `kredit_game`, `rute_aset`,
  `kartu{}`, `mode_still`, wider label vocabulary — see
  manifest-contract. Banner cloth marks the acting unit at
  kontinu; banner-nama introduces/re-anchors a party and never
  sits beside that party's banner cloth; contact on kontinu/Rel
  FAILs (see the contact rule below);
  `shield-kota` HELDs pending Skipper (T-09 vs §1A).
- [Vonis Skipper 2026-12-28 19:26 WIB "Aturan pakainya
  terapkan ke renderer"] Simbol kepung ponton/tanggul/mesin-
  kepung (terkunci 2026-12-26, rumah aturan
  `03-raw-asset/kepung/creator/kepung-rules.md` Kapan
  dipakai): shot-plan consequence — war/micro saja, aksi
  dinarasikan VO (`kata_pemicu` semantik aksinya; dikepung/
  besieged/crossed saja FAIL), `lonlat`+`tinggi`>0+`aset_ref`
  file terkunci persis jenisnya wajib di simbol; gate 04,
  adapter plan_ke_beat (beat still kepung[] + asal_aset,
  kontinu ditolak jelas) dan renderer render_frame_peta
  (layer troop-banner §1N, fail-closed) menegakkan satu
  definisi `kepung_pakai.py`. Ford belum ada asetnya:
  skematik tercatat saja, klaim terkunci FAIL, tidak
  digambar renderer. Simbol kepung tidak menggantikan ring
  pengepung.
- [vonis Skipper 2026-12-28 20:07 WIB persis: "Oke. Minya sonnet terapkan ini dan saran penerapan flag"] Tanda contact pedang
  silang (rumah `03-raw-asset/panah-contact/creator/
  panah-contact-rules.md`): war/micro saja; `kontak: true` wajib
  `simbol` contact ber-`lonlat` pusat, `pihak` dua pihak di
  `pasukan[]`, `kata_pemicu` kata kontak di VO, `aset_ref` PNG
  terkunci. Kontak dinarasikan saat kontinu = cut ke war;
  sepintas = banner + jejak tanpa `kontak`, isi `alasan_visual`.
  Satu definisi `contact_pakai.py` (gate 04, adapter,
  renderer). Ukuran 72 px [TEST]; armada laut menunggu vonis.
- [LOCKED Skipper 2026-12-26 13:48] Zoom location anchor: canonical
  home `03-raw-asset/environment` §1B, pointed to here. Shot-plan
  consequence only: every map beat names `jangkar_lokasi{nama,
  jenis, cara_baca}` — `jenis` in laut / sungai / pegunungan /
  danau / garis-pantai / kota-berlabel / wilayah-berlabel / inset,
  `cara_baca` berlabel or bentuk (kota/wilayah-berlabel and inset
  are the label itself, so berlabel). Missing/empty/invalid FAILs
  G-SHOT item 23: a zoom never stops unnamed. This is not
  `jangkar_mata` (eye-flow anchor, item 15).
- [TEST 2026-12-26, Opus A2] `gerak: tahan` needs no
  `zoom.kata_pemicu` — the camera holds, there is no landing word;
  it requires `dari == ke` (a hold does not move).
  A declared trigger on a tahan beat must still be a word/phrase in
  the beat VO; zoom-in/zoom-out/pan without one still FAIL.
- [TEST 2026-12-25, beegnyc 32 trial + iart-ai map-animation
  (MIT reported, unverified from repo — idea only)]
  Continuous-zoom orientation chain: recognisable shape first, then
  highlight (target bright, context dimmed — never recoloured to a new
  meaning), then the zoom move, then a label hold. Moving to a
  different area zooms out before zooming in; close-up to close-up of
  another area without re-orientation WARNs. The consequence beat
  returns wide. This is a move order, not a level system: region and
  tactical stay deleted.
- [TEST 2026-12-25, beegnyc case 05 trial] Do not zoom while the viewer
  must read: a zoom move and a new label's reading hold do not overlap.
  Label reading floor is reported, not gated, by both candidate
  formulas until Skipper judges a sheet: beegnyc trial `words/3 + 1 s`
  and agent-video-editor house floor `max(1.5 s; words × 0.33 s + 0.5 s)`.
  The plan records which formula each label beat was checked against
  (`label_baca{teks, rumus, lantai_detik}`); the two figures are never
  averaged into one.
- [TEST 2026-12-25, beegnyc 32 trial] Route timing is owned by
  05 motion rigging-rules (speed follows the sentence, stop dot +
  label on the spoken place word, finished route fades only when
  a comparison needs the frame); the shot plan records the
  destination trigger word and does not restate the rule.

Source/licence table for trial figures in this file:
`support/open-source-synthesis.md` (study only where no licence).

## VO trigger and timing

- [LOCKED, date unknown] The plan is built after G-VO. Duration and
  onset per line come from `vo-manifest.json`, never from script
  estimates. Visual non-speech time (sweeps, transitions) is owned by the shot
  plan; VO gaps stay stage 02's. Episode duration = speech +
  directed silence (02) + visual time (04).
- [TEST 2026-12-25, ep2+ contract/active in v1, Skipper lock untraced] Every effect/panel binds to `kata_pemicu`,
  an exact substring of that beat's VO text. An effect not installed
  in the engine is marked `[BELUM ADA DI ENGINE]` and cannot enter
  a render.
- [TEST 2026-12-26, Opus A1/A5] Every `efek[]` entry is one internal
  visual beat and records `mulai` (seconds from beat start, in
  [0, `durasi_detik`)), `target` (what it acts on), `redup[]` (what
  is dimmed; `[]` = nothing dimmed, explicit), and
  `keadaan_akhir` (the state it leaves). Entries are ordered by
  `mulai`; spacing 1.5–3 s is the [TEST] figure (Vox annotation
  observed advancing every 0.7–1.5 s inside one hold), reported
  via the longest empty gap, not gated. Motion mode is derived
  from `jenis`, never typed: route/arrow/leader lines, highlight,
  dim, container-fill, label-stagger, pin-drop, contact-pop,
  hatch, counter are stepped; wash-reveal, border-morph, merge,
  trail-fade are kontinu; camera/troops kontinu as before. A typed
  `mode_gerak` disagreeing with the derived mode WARNs; a `jenis`
  outside the derived table is NOT MEASURED, not guessed. Missing
  fields WARN (G-SHOT item 22); they do not hold the gate until
  Skipper locks the contract.
- [TEST 2026-12-25, active in v1, lock untraced] Panels appear tied
  to their VO keyword; pause kinds are distinguished and keyword lag
  recorded. Stage 02 owns VO gaps; this stage only adds visual time
  and references the manifest gaps.
- [TEST 2026-12-24] Zoom on the place word, still on the event word,
  one slow camera move (prologue/Vox test rules).
- [TEST 2026-12-23, beegnyc origin] Cut/scene test rules: clean cut
  on the same anchor, beat tied to the VO word. Trial only.
- [LOCKED, date unknown] VO–subtitle–visual sync is measured on the
  assembled file (stage 08); subtitle plaque design is typography's,
  subtitles themselves are mandatory.
- [TEST 2026-12-25, agent-video-editor house rule, MIT reported unverified] A graphic is
  never empty: a panel/effect enters at most 0.5 s before its trigger
  word, carries content within 1 s of entering, and each element
  enters within 0.6 s of the word that names it. `lag_detik` outside
  these figures WARNs with the measured lag printed (G-SHOT item 17);
  it does not hold the gate. Two distinct quantities, never
  conflated: G-SHOT item 17 measures panel/effect entry vs its
  trigger word (early entry allowed, content deadline after
  entry); 05 sync-rules owns visual onset vs word onset
  (0-300 ms after, never before). A beat can pass one and warn
  on the other; both are reported.
  (Temporal contiguity, Mayer lab median
  d≈1.31, is the study-side reason; the figures themselves are house
  practice.)
- Sync tolerance, one table per kind [2026-12-26, Opus A3; the three
  figures that used to disagree are three different quantities,
  each with its owner — none overrides another]:

  | Kind | Field | Tolerance | Status / owner |
  |---|---|---|---|
  | cut | `lag_cut_detik` (cut vs VO onset) | +0.3 to +0.8 s after onset | [TEST] proposal (Fern/Vox median onset→cut 0.5/0.7 s); WARN G-SHOT 17 |
  | efek/panel entry | `lag_detik`, `konten_lag_detik` | entry −0.5 to +0.6 s of trigger word; content ≤1 s after entering | [TEST] house rule above; WARN G-SHOT 17 |
  | still/data panel | beat `lag_detik` | keyword lag −0.5…+1 s (this row only; the efek/panel row does not also judge it) | [LOCKED still ST-37] ep2+ ERROR beyond +1 s; below −0.5 s FAIL too (lane D2: a negative lag is not a pass); missing/non-numeric HELD at render |
  | subtitle card | `subtitle_kartu[].mulai_detik` vs the first word spoken | ≤0.25 s (`vo_manifest.SUBTITLE_SELISIH_MAKS`) | [TEST] FAIL at render; times are filled by `isi_field_shotplan.py --waktu-subtitle`, never by letter count |
  | visual onset | measured in 05 | 0–300 ms after word onset, max 1 s | [TEST] 05 sync-rules, pointed to, not re-measured here |
- [TEST 2026-12-25, Mayer pre-training/segmenting, lab context] Name
  before mechanism: a new actor/place/mechanism is named and shown
  (pop-up, label, or still) in the beat that introduces it, before a
  later beat asks the viewer to follow it acting. One new mechanism
  per beat; a beat introducing two records why they cannot split.
  Shown means pop-up/label/still only — never as an idle troop
  block or legend entry; acting-troops law (05 constraint) wins.
  Script-side naming home: 01-script script-rules.

## Pacing distribution [TEST]

- [TEST 2026-12-25] Pacing is reported per block as a distribution,
  never a score and never a target: median beat duration, longest
  hold, count of beats, and the longest run without new information
  (no role change, no triggered action, no new label/actor). Film
  average shot length ≈4–5 s [Cutting 2011, study, narrative film] is
  printed as a labelled reference only; Atlas beats are VO lines, so
  the comparison is diagnostic, not a norm. This complements, and
  does not change, the empty-map 3 s / 6 s figures above.
- [TEST 2026-12-25, beegnyc 02/18 trial] Varied, not metronomic: three
  consecutive beats of near-equal duration (±10%) with the same role
  WARN as a monotony candidate; a long hold after the heaviest beat
  is breathing, not a defect, when the script marks it. A run over
  45 s without new information [beegnyc 18 trial figure] is flagged
  for Skipper's eye with its beat codes — flagged, not cut by rule.

## Rel transitions

Transition grammar lives here. JN content (what the summary
says) is owned by `01-script` script-rules; the legal state
sequence by `05-video-creator/effects` state-rules; execution
and timing enforcement by `07-assembly`. Those stages point
here for the transition and are pointed to for their own part —
no stage restates another's rule.

- [LOCKED Skipper 2026-12-23] Every block transition is Rel
  Fullscreen: coloured rail per arc, still cards with leader lines,
  zoom out → travel the rail → the block opening below. One whole
  parchment background sheet, never patched; the timeline appears
  only in transitions.
  [Skipper 2026-12-29 09:34 WIB: "ketika ke still card, aku ingin
  sampai fullscreen, jadi awalan block tetap gambar still"] Order for
  block openings: Rel Timeline -> camera-only match-zoom into the block's
  still card until the card fills the frame top to bottom -> the crop
  opens left and right into the original landscape still (09:53 WIB
  "jangan still framenya diperbesar") -> that still held -> hard cut
  -> world non-wash (rel-timeline-rules "Pembuka blok").
- [LOCKED Skipper 2026-12-23] Block opening: the JN summary is spoken
  over the opening (Rel motion into the held still), then the map.
  The old limit "map within 1.4 s" is dropped (Skipper 2026-12-29
  10:37 WIB); the opening lasts as long as its JN needs. 3 s of silence only at act boundaries and after the
  heaviest block; the JN list is written at the episode head. A JN
  is never a map or a data sheet.
- [UJI 2026-12-29, usulan dari blok 4] Pembuka tanpa hening panjang.
  Sebabnya vonis Skipper atas klip blok 4, 17:07 WIB: "terlalu banyak
  hening di openingnya". Yang ia kunci hanya baris 1 sampai 3 blok 4
  (17:25 WIB: "oke boleh, kunci"; ditegaskan 18:51 WIB: "Tetap versi
  kunci"). Jeda 2,6 detik di klip blok 5 bukan acuan blok 4. Usul untuk blok lain:
  - Narator masuk sekitar detik 1 (blok 4: 0,8).
  - Sesudah kalimat JN selesai, potong dalam 0,2 detik.
  - Di batas babak: tidak ada perkamen kosong. Kutipan langsung
    muncul dan ditahan cukup untuk dibaca (4 kata per detik), jeda
    tanpa narator paling lama sekitar 6 detik.
  - Jeda itu tidak sunyi total: nada rendah atau angin pelan.
  Aturan terkunci "3 s of silence only at act boundaries" dan kutipan
  7 detik (01-script) belum berubah; blok lain yang mau lebih pendek
  mengisi `kutipan.tahan_detik` dan `kutipan.vonis_tahan`.
- [LOCKED, date unknown] Rel checklist, five inputs — Background,
  Rel, Script, Still, Map; a final render refuses on any failure.
  **Item 5 ("enter the map") is in conflict and PENDING Skipper's
  verdict — do not decide it here:** blocks opening on a data sheet
  or still have no levelled-map first frame, so the five-level
  reference-colour gate cannot run. Until judged: record the
  destination frame kind honestly (`peta_jenis`), never fake a map
  label, and record item 5 as HELD/pending for that transition (stage 07
  records WARN; aligning the two is part of the pending verdict).
  (Opus recommendation on file: data-sheet/still opening allowed if
  recorded, map gate only when the destination is a map.)
- [TEST 2026-12-25, ep2+ contract/active in v1, Skipper lock untraced] On every script version change, recheck the
  Rel block list, rail descriptions, plant/payoff, and the JN
  silence list before the plan is used. A locked description list is
  valid only with a matching script sha256; a different fingerprint
  voids the list, it does not pass it. Shifted unit codes remap
  panels, trigger words, Rel, pace samples, combined manifest,
  music onsets, and global subtitles together; old codes are never
  silently reused.
- [TEST 2026-12-25] Prologue→first-block Rel pattern (no origin
  card, prologue marker line spoken over the rail, act I boundary)
  and epilogue-without-JN using punch silence: feel/duration not yet
  judged by Skipper's eye/ear.
- [LOCKED Skipper 2026-12-11] A stale fact card is emptied in
  montage/rotation beats.

## Prolog: urutan, wash, api — canonical home

[LOCKED Skipper 2026-12-27] This section is the one canonical
home for the prologue sequence and its display rules;
environment, pin-api, and neighbouring folders point here and
do not restate them. It is the simple prologue Skipper
described after verdicting the overnight proof blocks bad
(2026-12-27 pagi); frames for his verdict come before any
regeneration.

- Urutan prolog: **Rel Thumbnail → Rel Timeline → world map
  non-wash → zoom dynamic**. The world map first appears
  without political wash; the zoom play is the continuous
  Vox zoom already locked 2026-12-25 (Zoom section above) —
  region/tactical as frame categories are basi/superseded
  and are not revived by this sequence. War/micro remain
  their own categories where the story needs them.
- [LOCKED Skipper 2026-12-27 16:24 WIB] Beat transisi Rel
  Timeline -> world map wajib match-zoom tile prolog (home:
  rel-timeline rules): zoom in kontinu dari tile PROLOG world
  map ke world full non-wash, bukan cut/dissolve.
- Wash hanya area event: an area with no event is not washed
  yet. Wash appears by a wash/non-wash transition on the
  event area when its beat arrives, and only there; the rest
  of the map stays non-wash plain. This sits on top of the
  mask gate (wash only for VO-named polities, environment
  §1D, pointed to above): named in the VO is necessary, and
  the event beat arriving is what turns the wash on.
  Wash adalah highlight wilayah [LOCKED Skipper 2026-12-27
  15:55 WIB, canonical home environment §1M]: pigmen wash
  jangan mendekati warna land/sea palet v4 (ΔE CIE76 >= 35,
  deklarasi `deklarasi_warna.wash` wajib per negara mask,
  kosong/bukan rgb/ΔE<35 FAIL gate 04 + 08 dari satu modul
  wash_warna.py). Label power/city/river boleh tampil saat
  zoom per §1A/§1H — highlight tetap wash, label bukan
  highlight, label tampil di area non-wash bukan pelanggaran
  wash-hanya-event.
- Environment ≤5% of screen/map: environment furniture and
  dressing stay within five percent of the frame; the map
  and its event carry the frame (measured reference sheets
  1.7–2.8%). Definisi ukur [lane A rescan P0-11, 2026-12-27]:
  pembilang = jumlah luas bbox overlay environment
  (inset/legend/kompas/terrain-dressing di atas peta; base
  map/wash/label/pasukan/banner/shield/subtitle/tahun bukan
  overlay environment, border tepi frame dikecualikan),
  penyebut = luas frame, diukur di frame terburuk beat itu
  (overlay terbesar), tumpang-tindih bbox dihitung dobel
  (konservatif). Deklarasi `environment_overlay{frame_px,
  bbox_terburuk[{jenis,bbox_px}]}` per beat peta; checker
  `shotplan_check.py` menghitung rasio dan FAIL >5%, kosong
  FAIL render.
- Tahun tampil sebagai pop-up merah, bukan fill hitam, dan
  merah hanya saat tahun berganti: the year marker pops up in
  red when the year changes (first appearance counts as
  changing); a black fill/box for the year is not used, and a
  red year fill while the year stays the same FAILs. Deklarasi
  `tahun_layar` + `deklarasi_warna{tahun_berubah, tahun_fill}`:
  berganti wajib `tahun_fill` merah terbaca (satu konstanta
  ambang merah checker bersama gate 04+08 di environment
  `model_30s.AMBANG_MERAH_*`; event red 154,44,36 dan blip
  179,38,30 lolos, INK/hitam/parchment gagal), tetap wajib
  `tahun_fill: null` atau parchment chip §1O
  (248,235,203) — merah menetap FAIL. Checker melacak tahun beat
  sebelumnya; deklarasi berubah yang salah FAIL.
- Subtitle box light/subtle, bukan hitam: the subtitle fill
  box is light and subtle, never a black box. Subtitles
  themselves stay mandatory (VO trigger and timing above);
  only the black fill is removed. Deklarasi
  `deklarasi_warna.subtitle_fill` [r,g,b] wajib bila furniture
  subtitle tampil; checker FAIL fill gelap/hitam (ambang
  operasional checker: rata-rata kanal ≥180 dan kanal minimum
  ≥140; plakat krem 250,242,222 lolos, 38,28,18 gagal — ambang
  ini operasionalisasi checker, bukan angka Skipper).
- **Api dihapus semua, termasuk Baghdad.** No fire marker on
  any city pin, in the prologue or elsewhere, Baghdad
  included — fire confused more than it marked. This
  supersedes the pin-api lock [LOCKED Skipper 2026-12-26,
  generative stop-motion fire at 70% opacity over the
  important-city pin] and the earlier Baghdad-only fire
  exception; newer wins. The pin-api folder and its frames were
  deleted (pin-api-rules), and no
  replacement fire marker is invented without a new Skipper
  verdict. A burning/sacked city is told by the VO, still,
  and map state the beat already carries — not by flame.
  Enforcement for frames shown to Skipper: the provenance
  checker fails any api use (environment §1J).

## Non-Rel joins [TEST]

- [TEST 2026-12-25, beegnyc 06/09 trial] Non-Rel joins use one device
  per join kind per episode, written as a small table in the block
  header (`grammar_sambungan`: join kind → device → duration).
  Deletion test: a transition that can be deleted with nothing
  breaking is decoration and is removed or justified in `catatan`.
  Rel Fullscreen block transitions are exempt — they are [LOCKED]
  and are not re-decided by this table.
- [TEST 2026-12-25] Audio lead/lag (J/L) may soften a non-Rel join only
  where it does not move a `kata_pemicu`, a JN silence, or a Rel
  boundary; the offset is recorded in `jeda[]`, owned as visual time
  here, never by re-timing VO (stage 02).

## Troops and contact

- [LOCKED Skipper 2026-12-24] Acting-troops law (idle garrison,
  VO-named vassal block, visible contact, castle exit, legend):
  home `05-video-creator/motion/creator/constraint-rules.md`,
  pointed to here, never restated. Shot-plan consequence only:
  a beat declares `pasukan[]` for acting parties alone, so the
  plan never asks the frame to draw a party the law forbids.
- Ukuran troop vs kastil war/micro (vonis 2026-12-28 20:23): home
  `03-raw-asset/troop/creator/troop-rules.md`, pointed to here.
  Ref flag di beat tunduk daftar izin + larangan flag mentah:
  `03-raw-asset/flag/creator/flag-rules.md`.

## Motion thesis and effects

- [TEST 2026-12-24, open-source synthesis] Per-block motion thesis:
  nothing on screen unjustified by the thesis (genjutsu origin).
  Effect purpose classes: decoration is a tell unless a written
  reason exists (Fluke-Motion taxonomy). Block concept menu: the
  same concept two blocks running is an audit warning (bang-motion
  origin). Through-line per block with an inter-block fingerprint;
  generic candidates are struck. Act motion budget: if every block
  climaxes, none does. All of these are test integrations, not
  locked rules; extra beat fields they imply
  (`transisi_masuk`, `kelas_tujuan`, `kaitan_tesis`,
  `alasan_dekorasi`, `anggaran_gerak`, …) are recorded when present
  and reported missing on old beat data, never retro-faked.
- [TEST 2026-12-25, beegnyc trial proposal] beegnyc editing taste
  for war/micro beats, until Skipper's eye verdict.
- [LOCKED Skipper 2026-12-24] Family-tree / data-sheet pruning shot
  states follow the data sheet as collected in stage 03; the plan
  records which pruning state each beat shows.

## Data-motion congruence [TEST]

- [TEST 2026-12-25, beegnyc 25 trial] Every animated change claims a
  change that exists in the data. A frozen mid-transition frame must
  still read as true data; interpolated values that never existed are
  labelled as moving or cut, not morphed/dissolved. Rescaling an
  axis/frame is a separate stage from changing values. A mark
  (colour, block, icon) is never reused for a different party without
  a visible identity change. Without a shared dimension,
  clean cut — do not morph/dissolve. `schematic: true` remains the locked
  exit for approximation; the acting-troops law stays pointed to
  stage 05, not restated here.

## Manifest

- [TEST 2026-12-25, ep2+ contract/active in v1, Skipper lock untraced] The block JSON is the source of truth; the
  Markdown table is generated from it. Mandatory beat fields and the
  header contract are in `support/manifest-contract.md`. A plan
  with 0 beats examined fails.
- [TEST 2026-12-25, ep2+ contract/active in v1, Skipper lock untraced] On-screen text is English, for viewers.
  Panel codes, verification status, and production notes live only
  in `catatan`. A hedge is written as plain words ("Mamluk accounts
  say"), never as a status code on screen.
- [TEST 2026-12-25, ep2+ contract/active in v1, Skipper lock untraced] Credits use the shared `credits-manifest/1`
  schema across stages; licence data is not re-invented per block.
- [TEST 2026-12-25] One combined manifest entry per image (order,
  cut word, kind, decision owner); fullscreen/panel branch per image.
  All blocks use the same beat-JSON shape — a block in a different
  shape is unfinished, not a variant.
- [TEST 2026-12-25] Optional beat fields, recorded when present and
  reported missing on old data, never retro-faked: `pertanyaan_peta`
  (first beat of a map segment), `jangkar_mata{dari,ke}`,
  `label_baca{teks, rumus, lantai_detik, tahan_detik?, baru?,
  mulai_detik?}`, `zoom.selesai_detik?` (seconds from beat start).
  Header may carry
  `grammar_sambungan`. Pacing distribution figures are generated from
  the manifest by the checker, never typed by hand.
- Contract fields added 2026-12-26 (Opus A1–A6; field shapes in
  `support/manifest-contract.md`): `efek[]{mulai, target, redup[],
  keadaan_akhir}` + derived mode, `jangkar_lokasi` and
  `furniture[]` on map beats, `fungsi_kalimat` (+ `keluarga_data`
  on data beats, `alasan_visual` on table deviation),
  `lag_cut_detik`. Severity follows the underlying rule: [LOCKED]
  §1A/§1B/ST-37 violations FAIL; [TEST] contract fields and figures
  WARN and never hold the gate until Skipper locks them.

## Contact sheets

- [LOCKED Skipper 2026-12-25] Contact sheets are judged one by one
  by Skipper; an unjudged sheet is not locked. [TEST 2026-12-24]
  Frame claim test per frame: named parties visibly present, contact
  visible where claimed. Style proof before sheets, one visual change
  per beat card, at most two revision rounds per gate [general craft,
  adopted as procedure].
- [TEST 2026-12-25, visual-notes (MIT) / OpenShotDesigner
  (GPL-3.0) idea only, no code copied] Before contact sheets, a block may be
  played as a timed animatic (still frames + VO timing from the
  manifest) to judge rhythm; the animatic judges pacing only and
  locks nothing — sheets are still judged one by one by Skipper.

## Scene cuts and internal visual beats [TEST]

- [TEST 2026-12-25, Opus+Gemini four-style review, Skipper order
  21:28 WIB; priority 2 of 4] Scene cuts stay slow; pace is made
  inside the shot by an ordered sequence of internal visual beats,
  one visual action per VO trigger word. What is new here is the
  beat-order discipline only — the VO trigger word itself is
  already owned by vo-trigger-timing and is not restated.
- [TEST 2026-12-25] Simultaneous-action exception: where the
  story event is simultaneous (contact, clash, a gate opening as
  troops exit), the actions stay simultaneous so contact remains
  whole; sequencing must never split one event into false order.
- [TEST 2026-12-25] Empty-map duration and shot duration are
  separate metrics and are reported separately: a long shot with
  internal beats is not an empty map, and a short empty map is
  not excused by a fast cut rate. Neither metric is a score or
  a target; both are reported for Skipper's eye verdict.
  [TEST 2026-12-26, Opus A1/A6] Internal beats are timed
  (`efek[].mulai`), so the empty stretch inside a hold is the
  longest empty gap between mulai times (head/tail included),
  reported in seconds (G-SHOT item 22); internal-beat spacing
  1.5–3 s is the test figure. Smallest test on file: A/B the
  24.8 s prologue hold, version B adding internal beats only —
  cut, VO, and music unchanged. Not run here; Skipper's eye.
- [TEST 2026-12-25] Risk recorded: micro-keyframing every word
  turns the shot into a slide. Internal beats follow spoken
  claims, not every word; a beat with no claim change does not
  move. Fern/Vox cut rates (19-39 and 21-29 cuts/min measured)
  are rejected for Atlas texture; Atlas measured 4.98 cuts/min,
  median shot 9.37 s, on the locked prologue sample only.

## Model acuan prolog 30s manual [Skipper 2026-12-27 19:38]

- Canonical home environment §1O; di sini konsekuensi
  shot-plan saja, angka tidak disalin. **Gate model 30s
  hanya mengenai beat zoom kontinu** (gate 04
  `shotplan_check.py` + gate 08 `gate_aturan.py`, satu
  definisi environment `model_30s.py`, skema kanonik 04-08
  di manifest-contract): beat kontinu menyatakan
  `model_acuan:"prolog-30s-manual"` +
  `deklarasi_model_30s` lengkap (pin aset berhierarki, jalan
  per pita zoom, base_sumber, furniture segar, tanpa warp/
  border frame, wash reveal sesudah kamera settle, chip
  merah hanya tahun berganti, SFX terikat reveal, encode
  medium, blend ujung zoom 7 frame awal + 8 frame akhir
  ala 30s); hilang/menyimpang FAIL gate 04 dan 08.
  Beat war/micro tanpa deklarasi model 30s lolos gate
  ini (road dilarang §1G, base generatif); aturan
  war/micro lain tetap berlaku.
- Shot-plan menulis momen reveal wash + cue SFX-nya, timing
  ganti kartu subtitle, dan durasi ken-burns still per beat;
  renderer tidak menggesernya diam-diam.
- Wash model selesai [Skipper 2026-12-27 19:41 "Opsi C"]:
  opsi C border+tint, dunia tint saja, reveal sesudah kamera
  settle; deklarasi wash wajib reveal itu (§1M, gate 04+08).
- Bug mask warp selesai [Skipper 2026-12-27 19:59 "Oh.
  Tanpa bingkai"]: beat warp panel menyatakan
  `mask_coverage_luar_panel:0` + `bingkai_pucat:false` +
  `warp_kanvas:"transparan-coverage-nol"` di
  deklarasi_model_30s; coverage luar panel bukan 0 /
  bingkai pucat = FAIL gate 04+08 `model_30s` (§1O).
- Blend ujung zoom selesai [Skipper 2026-12-27 19:43
  "Sesuai dengan yang 30s"]: blend 7/8 frame = grammar,
  dinyatakan di deklarasi_model_30s (§1O).
- Base flash selesai [Skipper 2026-12-27 19:43 "DEM
  dong"]: base tiap lokasi flash wajib DEM, deklarasi
  `base_sumber:"dem"`; NE+SR grade v4 ditolak walau
  terlabel UJI, tile DEM belum ada = BELUM ADA di plan,
  bukan fallback (§1O).
- Timing subtitle selesai [Skipper 2026-12-27 19:45
  "Ikuti 30s"]: ganti kartu subtitle pada detik tetap yang
  ditulis shot-plan per beat ala 30s manual, deklarasi
  `subtitle_timing:"detik-tetap"`; bobot panjang teks ala
  prolog full ditolak gate 04+08 `model_30s`, renderer/
  assembly tidak menghitung ulang (§1O). Kartu dinyatakan
  `subtitle_kartu[]{teks,mulai_detik,selesai_detik}`:
  boleh banyak asal satu tampil pada satu waktu (interval
  tidak tumpang tindih); pemilik burn-in subtitle =
  assembly 07 [LOCKED Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu"]:
  plan menulis `subtitle_dibakar_di:"07-assembly"`, segmen
  05 `subtitle_terbakar:false` kecuali `mode_uji:true`
  (pratinjau UJI); subtitle terbakar di 05 non-UJI FAIL
  gate 04.
- Kepadatan label selesai [Skipper 2026-12-27 19:45
  "Seperti 30s"]: kaya 12-24 label zoom menengah/dekat (minimum 12, user 2026-12-31, menggantikan 23),
  dinyatakan kepadatan_label+jumlah_label di
  deklarasi_model_30s (§1O); dunia renggang.
- Transisi label selesai [Skipper 2026-12-27 19:46
  "Transisi label muncul dll juga 30s itu ciamik"]: label/
  pin/jalan ramp alpha linear span derajat per kelas ala
  30s, dinyatakan di deklarasi_model_30s (§1O); plan tidak
  menulis pop/fade waktu tetap untuk label peta. Kurva
  visual 2026-12-28 11:08: kota-penting alpha1-sejak-
  world-360, region/cerita 32-ke-25, tambahan 30-ke-24;
  deklarasi ramp lama FAIL gate. Label kota tanpa offset
  eksplisit default samping pin (adapter), offset
  eksplisit dihormati.
- Area wash flash selesai [Skipper 2026-12-27 19:45]: area
  yang disebutkan VO bergantian, hilang beberapa detik
  setelahnya; deklarasi wash wajib giliran bergantian-
  sesuai-vo + hilang_setelah_detik 2-5 (§1M, gate 04+08).
  Titik hitung hilang terkunci Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu":
  sejak wash penuh — `hilang_mulai_detik` >= `penuh_detik`
  + 2 detik durasi tampil minimum (batas bawah
  hilang_setelah_detik 2-5, operasionalisasi checker).
  Shot-plan menulis urutan sebutan VO + momen hilang tiap
  area; wash menetap sepanjang beat/blok = menyimpang.
- Analisa deep 30s [Skipper 2026-12-27 19:48]: shot-plan
  menulis deklarasi deep §1O per beat (ease cubic/log-
  skala/anchor/satu proyeksi Mercator sepanjang leg
  (proyeksi morph Robinson->Mercator SUPERSEDED 2026-12-28,
  world Mercator terkunci Skipper 2026-12-28)/settle 6+7/
  match-zoom 3,2
  smoothstep/reveal 1,5 + hold/chip pop 0,6/marker pin
  terkunci sejak world tanpa handoff bentuk (vonis 14)/
  sungai masuk e/tabrak label/pin ring/
  jalan dash-glow-lengkung/ken-burns 4%/SFX offset/font
  dinamis/set morph); angka canonical di §1O, gate 04+08
  model_30s (zoom kontinu saja). Vonis §1O 8-11 selesai 19:53; 13-15 selesai
  19:58 (audio satu-pass hanya uji generate ulang full;
  marker pin terkunci sejak world; NE+SR khusus leg
  world->menengah syarat §1O, flash DEM); 12 chip code
  selesai 20:03: C3c dihapus (tidak pernah dikunci
  Skipper), chip tahun code merah blip putih 30s
  satu-satunya model (§1O).

- Catatan vonis 1-15 + bug mask [Skipper 2026-12-27 19:59]:
  canonical environment §1O/§1M, konsekuensi plan saja di
  sini (daftar di atas). Plan menyatakan deklarasi lengkap
  termasuk `mask_coverage_luar_panel:0` + `bingkai_pucat:false`
  (tanpa bingkai pucat, coverage luar panel 0); beat yang
  deklarasinya kurang = belum siap render, gate 04+08 FAIL.
  Vonis 12 selesai 20:03: plan menulis chip tahun code
  merah blip putih §1O; C3c/ribbon dilarang.

- Banner pasukan [Skipper 19:23/19:24]: plan menyatakan
  deklarasi dua layer skema kanonik 04-08
  `pasukan[].banner{bentuk,warna_kain,tekstur,layer1_ref,
  layer2_ref,coa_centered:true,margin_px>=8}` — layer1_ref
  + layer2_ref file result banner-label terpisah; banner
  tampil (furniture `banner` / `wujud:"banner"`) tanpa
  deklarasi ini FAIL gate 04 dan 08. Field atas
  `banner[].layer1`/`layer2` = alias deprecated (08
  menerima, 04 WARN), bukan bentuk yang ditulis plan baru.
  Struktur deklarasinya yang wajib; set file banner masih
  **UJI belum dikunci** (`status_kunci:"UJI"`, sama seperti
  mask wilayah `status_kunci:"TEST"` belum dikunci)
  [LOCKED Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu"] — jangan tulis
  terkunci, klaim terkunci FAIL gate 04. Pin kota sama: `pin:[{aset,xy,
  tinggi}]` dari city-pin terkunci.
- Lima vonis terkunci Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu":
  (1) `fps` episode 2+ = 24 (konstanta tunggal
  `model_30s.FPS_KANONIK`, gate 04 mengimpornya, bukan
  angka salinan); (2) `jalur_renderer` episode 2+ =
  `"render_frame_peta.py"`, engine v1/`block_engine` hanya
  riwayat/episode 1, nilai v1 di plan episode 2+ FAIL;
  (3) burn-in subtitle pemiliknya assembly 07
  (`subtitle_dibakar_di:"07-assembly"`, segmen 05
  `subtitle_terbakar:false` kecuali `mode_uji:true`);
  (4) wash hilang dihitung sejak wash penuh
  (`hilang_mulai_detik` >= `penuh_detik` + 2 detik durasi
  tampil minimum checker); (5) mask `status_kunci:"TEST"`
  dan banner `status_kunci:"UJI"`, keduanya belum dikunci,
  klaim terkunci FAIL. Header tanpa `episode` dinilai
  episode 2+ (kontrak ini kontrak episode 2+; episode 1
  legacy schema-2).

## Panel wajib proyeksi (cacat Madagaskar, Skipper 2026-12-28)

- Setiap `panel[]` beat zoom kontinu WAJIB `proyeksi` eksplisit:
  panel world = `mercator` (world DEM Mercator murni, satu
  proyeksi sepanjang leg zoom) [LOCKED Skipper 2026-12-28
  09:32 "Gapapa" + 10:37 seam P-R Mercator], panel DEM =
  `mercator`. **SUPERSEDED 2026-12-28:** aturan lama "panel
  world = `robinson1920`; panel span >60 derajat bukan
  robinson1920 = FAIL" — Robinson tidak lagi wajib untuk
  panel world/span besar. Tanpa proyeksi eksplisit, anchor
  lonlat tidak bisa ditempatkan di gambar panel (cacat
  Madagaskar: anchor dihitung proyeksi lain dari gambar
  panelnya). Contoh prolog v3 + fixture-good sudah berproyeksi.

## Tangga panel zoom (Skipper 2026-12-28 08:36)

Plan zoom kontinu wajib tangga panel dengan rasio langkah maks 3,2 dan
upscale efektif maks 3,0 (angka checker, gate 04 cek_rasio_upscale_zoom);
zoom world langsung ke region tanpa panel perantara FAIL. Panel
perantara Mercator span<180 sah; panel world span≥180 juga
Mercator (world DEM Mercator terkunci Skipper 2026-12-28).
mask_panel_ref sejajar jumlah panel. Mask dan panel ditempel
menurut `proyeksi`/`bbox` entri manifest 03
(asset-manifest-contract, bagian Georeferensi); mask Robinson dan
bbox plan yang beda dari bbox aset FAIL.

- [QC 2026-12-28] Beat zoom kontinu >2 panel: pemetaan
  span log-utuh satu easing beat (model 30s); plan boleh
  tidak mendeklarasikan pemetaan_span (adapter menulis
  log-utuh), deklarasi langkah-sama ditolak gate 04
  (kecepatan zoom patah di batas panel + furniture penuh
  sebelum settle, cacat Skipper 2026-12-28 08:59).

## Seam P-R Mercator (Skipper 2026-12-28 10:37)

Beat P-R `rel_prolog` wajib `world_proyeksi: mercator`, `world_resep: palet-v4`, `tile_world_ref` persis `world_ref` (world DEM Mercator murni), dan panel world beat zoom berikut wajib `base_ref`+proyeksi yang sama. Gate 04 `cek_rel_satu_proyeksi` lintas beat; Robinson di P-R = FAIL seam.


## Sonnet 1-9 (2026-12-28)

shotplan_check gate Sonnet 1-9 untuk beat cek_sonnet_1_9; contoh prolog v3 labels/pin berpasangan gelombang+sisi, panel sungai_ref, world_furniture, chip 10 Feb 1258.

Model prolog terkunci 2026-12-28 15:13 WIB ("Kunci ini. Perbaiki reponya juga jika ada", sha 18b48f32): contoh manifest prolog v3 memakai koordinat label wilayah terkunci Anatolia (42.0,37.8), Caspian Sea (51.2,37.9), MONGOL EMPIRE (53.0,34.6), sisi Antioch/Kermanshah kiri; gate 04 menolak koordinat lama via cek_sonnet_1_9. Canonical: environment-rules.

## Preventif U/P/L (2026-12-28 15:17 WIB)

Vonis Skipper persis: "Oke terapkan". Beat peta ber-flag
cek_sonnet_1_9 wajib `data_blok` (subjek_kota, kota
regional/lokal, label_wilayah_wajib + koordinat,
sungai_wajib, chip_tanggal, prioritas_label, lingkup L);
nama/daftar/koordinat blok tidak ditulis di engine/gate dan
manifest prolog tidak disalin jadi templat blok lain.
Canonical: environment-rules + registri cacat U/P/L.

## Banner-nama country label (Skipper 2026-12-28 17:06)

Vonis persis: "Besarkan 20%. Ini nanti kamu mengganti font
sebelumnya kan? Jadi tinggal kamu link raw asset banner ini
ke positioning nama negara sebelumnya kan?" Ya: label kelas
`negara` di zoom kontinu zoom-in wajib
`banner_nama{party, coa_id, checklist_coa: true,
sumber_coa: coa|flag, line, lebar_px, aset_ref,
coa_ref}`; positioning tetap lonlat
label negara yang sudah ada, renderer mengganti font teks
polos negara dengan plakat banner-nama raw asset terkunci
+ CoA shield terkunci. Label wilayah/laut/geografi tetap
teks polos dan banner_nama di kelas itu FAIL gate 04.
Lebar prolog 336/270/336px (contoh awal 560/450/560 ->
50% vonis 16:59 -> +20% vonis 17:06) di data label
lingkup L. Furniture `banner-nama` + inventaris
banner-label/shield dipakai + kredit_game keduanya wajib.
Inventaris bahan sumber jujur (vonis Skipper 2026-12-28 17:26 WIB persis: "Betulkan"):
`sumber_coa: "coa"` mewajibkan kategori `coa`
dipakai+ref file CK3 sumber token shield,
`sumber_coa: "flag"` mewajibkan kategori `flag`;
banner kain `pasukan[].banner.sumber_coa` sama.
Gate 04 FAIL turunan tampil tapi kategori sumber
tidak-dipakai, FAIL `sumber_coa` hilang, dan FAIL
shield furniture dengan coa+flag dua-duanya
tidak-dipakai. `coa_id`+`sumber_coa` juga dicocokkan
`PARTIES` shield_flag_coa (`validasi_coa_party`):
banner-nama coa_id wajib file sumber/token shield party
+ sumber kategori PARTIES (Mamluk/Teutonic `flag`);
banner kain sumber wajib kategori PARTIES negara itu,
coa_id logo unit bebas beda (B4/C1, vonis Skipper
2026-12-28 18:42 "Perbaiki").
TERKUNCI 2026-12-28 17:15 "Oke kunci dan push" atas
contoh +20% klip sha 95874f5ae76af3ef9668ab309fddb925540454478304ee740ee8fa9bd744699f.
Canonical: banner-label-rules.

## Jalan + daftar kota per wilayah (2026-12-28 18:21 WIB)

Vonis/pertanyaan Skipper persis: "Aturan jalan dan faftat kota
ketika area lain juga akan berubah juga kan?" / "Apakah aturan
udah tercatat". Beat cek_sonnet_1_9 wajib
`data_blok{wilayah, sumber_jalan, sumber_daftar_kota}`;
beat wilayah lain memakai data jalan/daftar kota Baghdad
FAIL gate 04 `cek_data_wilayah`. Aturan tampil tetap, isi
per wilayah. Canonical: environment-rules.

## Flag anakronistik beat periode (Skipper 2026-12-28 18:42 WIB)

Vonis persis: "Perbaiki". Beat periode 1251–1264 (semua
episode, flag-rules; kode juga memakai `tahun_layar` di rentang,
atau beat episode 2 tanpa tahun)
tidak boleh mereferensi flag negara modern/formable
pasca-periode — USA, AUS Australia, CAN Kanada, MEX Meksiko
dan 45 tag lain daftar tolak eksplisit satu definisi
`03-raw-asset/flag/creator/scripts/flag_periode.py`
(`FLAG_TOLAK_PERIODE`). Ref inventaris `flag`/`shield`/`coa`,
`coa_ref`, dan nilai party/pihak/negara nama modern FAIL gate
04 semua stage; pihak periode wajib aset pihak persisnya
(Mamluk bukan Egypt modern, Goryeo bukan Korea, Mongol bukan
Mongolia modern). Canonical: flag-rules.md seksi flag
anakronistik; gate 08 sama (`flag_anakronistik`).


## Footage-finder data saja (Skipper 2026-12-28 19:09 WIB)

Vonis persis: "Perbaiki yang basi. Sebenarnta footage ini sebagai data aja ga sih? Jadi tidak diterapkan secara langsung ke video?" Footage-finder adalah data saja: daftar
calon + bukti lisensi per file, tidak diterapkan langsung ke
video. Inventaris beat `footage-finder` selalu
tidak-dipakai dengan alasan data saja (atau tidak ada calon
dicari di beat ini); gate 04 FAIL `footage-finder` dipakai.
Calon terpilih masuk video sebagai still lewat kategori
`still` (inventaris `still` dipakai+ref file still-nya).
Canonical: footage-finder creator/footage-rules.md Position.

## Sisa aset 11-19: pembuka blok + ikon (Skipper 2026-12-28 20:27 WIB)

Vonis Skipper 2026-12-28 20:27 WIB persis: "Untuknsisa asset. Aku minta sonnet terapkan saja sesuai rekomendasinya. Pastikan ukuran dari asset yang berupa icon seperti ship itu proporsional terhadsp frame. Dan juga aturan rel timeleine sebagai pembuka block dengan model transisi sama dengan ketika prolog."

- Blok bukan prolog: beat pertama pembuka Rel Timeline (rumah aturan `03-raw-asset/rel-timeline/creator/rel-timeline-rules.md` "Pembuka blok"); gate menolak blok tanpa pembuka kecuali pengecualian tertulis blok 1.
- Simbol `kapal`, `shield`, `panah-*`: fail-closed dengan data wajib dan ukuran proporsi frame (`03-raw-asset/ikon_proporsi.py`, angka [TEST]); aturan di rules tiap kategori. Panah tanpa data wajib kini FAIL, penempatan kontinu tetap WARN.
- Pasukan `blok` wajib `kata_pemicu` di VO.

## Kemampuan renderer + hook/gerak mata/payoff [TEST] (Opus 2026-12-28)

Vonis Skipper 2026-12-28 persis: "Aku mau tidur habis ini. Nanti
jika ada masukan opus. Kamu terapkan. Dan minta review sekali
hasilnya ke sonnet lalu push". Yang diterapkan hanya rekomendasi
Opus yang tanpa vonis mata; sisanya tertunda (di bawah).

- **Gate jujur:** renderer sah tidak membaca `efek[]`, `popup`,
  `redup[]`, `keadaan_akhir`, `jangkar_mata`. Peran `data`
  tergambar hanya untuk varian di `data_pakai.VARIAN`; varian lain
  unmapped. Tabel satu sumber gate+adapter:
  `05-video-creator/motion/creator/scripts/kemampuan_renderer.py`.
  Efek/popup/peran-data memberi WARN bernama
  EFEK-/POPUP-/PERAN-TAK-TERGAMBAR dan **tidak dihitung pengisi
  jeda kosong**. PASS gate bukan bukti gambar ada.
- **Hook [TEST]:** top-level `hook{beat_akhir, siapa, mau_apa,
  penghalang, lapis{suara, visual, teks}}`; gambar awal
  menunjukkan pelaku, keinginan, penghalang. Kosong/premis >30
  detik (usulan uji) WARN. Tanpa kurva hook/rehook mekanis/skor.
- **Janji-payoff [TEST]:** top-level `janji[]{id, tanam, bayar,
  motif_visual, beda_saat_bayar}`; beat bayar membawa
  `payoff{janji_id, tahan_detik}` (hold 0,5-1,5 detik usulan uji).
  Motif sama kembali dengan keadaan berubah. Janji tanpa bayar
  dan bayar tanpa tanam WARN.
- **Aksi cerita [TEST]:** beat `aksi_cerita{pelaku, tindakan,
  sasaran, akibat}` + `rusak_bila_dihapus` opsional. Kata pemicu
  hanya menentukan waktu; siapa-melakukan-apa-kepada-siapa
  dinyatakan di sini. Kata ambigu (met/broke/crossed/...) dengan
  klaim contact/panah tanpa aksi_cerita lengkap = WARN
  PEMICU-AMBIGU; aturan terkunci tidak dilonggarkan.
- **Gerak mata [TEST]:** `jangkar_mata{dari, ke}` nama lama
  dipertahankan, nilai sembilan wilayah layar (kiri/tengah/kanan
  x atas/tengah/bawah). Kosong pada sambungan non-Rel WARN; titik
  keluar beat A dekat titik masuk beat B.
- Contoh benar/salah: `creator/support/hook-janji-aksi-payoff-contoh.json`.
  Contoh prolog isi v2.9 UJI: result shot-manifest v4.0.0.
- **Tertunda vonis Skipper:** v2.9 vs v1.1, port/pensiun
  `efek_beat`, kunci still, beat `tahan`, perluasan kata
  contact/panah, aset baru (peta pecah 1264, banjir/es), tile
  blok 22, collage 24 tile, ukuran contact/ikon, pembersihan
  worktree lama.

## Peta: fakta kota, sungai, jalan, nama alam (2026-12-29)

Rumah aturan: environment-rules "Cek fakta peta dan label alam".
Kewajiban planner untuk tiap beat peta zoom kontinu selain prolog:
`data_blok.label_alam: true`; kota hanya dari data fakta peta dan
hidup di tahun beat; kota dan sungai yang disebut VO ada di `labels`;
`jalan` memakai aset yang terdaftar di data fakta. Salah fakta FAIL,
belum dicek HELD. Dengan `label_alam` jumlah label minimum tidak
ditagih: isi ditentukan oleh kota yang terbukti ada.
Contoh lulus: shot manifest blok05 v1.2.0.

## Penonton tidak tersesat antarwilayah [TEST Skipper 2026-12-30]

Disetujui masuk skill ("boleh"), belum pernah dirender; dinilai pada
blok uji. Perender belum menggambar satu pun; sampai digambar, butir
ini rencana, bukan klaim gate.

1. Tiap alur cerita (misalnya Mongol, Baghdad, Mamluk, Song, Eropa)
   punya satu warna dan ikon kecil di rel timeline.
2. Pindah wilayah selalu dengan pola sama: tarik ke peta dunia, titik
   tujuan berdenyut, lalu masuk.
3. Bila blok mulai lebih awal daripada blok sebelumnya, rel terlihat
   bergerak mundur.
4. Tokoh lama yang muncul lagi mendapat kartu kecil di peta: siapa dan
   terakhir terlihat di blok mana.
5. Tiap babak dibuka rekap 20-25 detik yang dinarasikan, peta dunia
   dengan status tiap alur berwarna, teks layar bahasa Inggris.
6. Sambungan sebab-akibat antarwilayah digambar sebagai garis di peta.
