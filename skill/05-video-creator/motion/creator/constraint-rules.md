# Constraint rules — Atlas Chronicle

Single canonical home for hard shot constraints.
[LOCKED Skipper 2026-12-25] Newer wins only between [LOCKED] rules.
[TEST]/[PROPOSAL] never override [LOCKED]. An undated [LOCKED] rule
counts as older than any dated one; two undated rules in conflict go
to Skipper. Superseded/rejected items live in
`support/constraint-superseded.md`, one line each.

## Troops that may appear

- [LOCKED Skipper 2026-12-24] **Acting troops only.** A troop
  block is drawn only when it acts or moves. An **idle garrison
  that makes no contact is not drawn** — both conditions, exact
  wording: garrison idle AND no contact. A garrison that sorties,
  surrenders, or is contacted is acting and is drawn.
- [LOCKED Skipper 2026-12-24] A vassal contingent named in the VO
  gets its own labelled block, in a different colour from its
  overlord, labelled with its origin. Vassals are never silently
  merged into the overlord's block or colour.
- [LOCKED Skipper 2026-12-24] A contact shot must show contact:
  blocks meeting, morph/push at the contact point, contact mark.
  A shot before contact does not present idle defenders as a
  battle.
- [LOCKED Skipper 2026-12-24] Troops leave a castle only when the
  script says exit, surrender, or sortie. The rig never invents
  an exit to fill the frame (rig home: `../../motion`).
- [LOCKED Skipper 2026-12-24] The legend lists only parties that
  appear in that shot, plus drawn map symbols declared as such
  (e.g. Flood, vfx-shaders). Declared symbols come from the closed
  `legend_symbols` enum in `constraint_check.py` (flood,
  attack, flank, retreat, rout, route, sea-route, contact, siege,
  castle, port, capital, pin, ship, banner; fire/api dihapus
  semua [LOCKED Skipper 2026-12-27] and shield carries no legend
  entry, so neither is in the enum); a party name
  declared as a symbol FAILs, so an absent party cannot enter the
  legend disguised as a symbol. A legend entry for an absent party,
  or an appearing party with no legend entry where the frame
  carries a legend, FAILs.
- [LOCKED Skipper 2026-12-21] A siege must be encircled: the
  besieger ring is closed around the place. An open ring reads
  as a raid, not a siege, and FAILs. Drawn as troop blocks: rule and
  checker in troop-rules "Blok mengepung".

## Honesty constraints

- [LOCKED, date unknown] Approximate pins/routes are accepted
  only marked `schematic: true` / `[BELUM VERIFIED]`; an estimate
  is never claimed exact. Border/territory uncertainty is drawn
  dashed/hatched and labelled, never as a firm line.
- [LOCKED, date unknown] No invented relation between windows,
  no quote without attribution, no anachronistic portrait
  unlabelled.
- [LOCKED Skipper 2026-12-26] Paradox CK3 coat-of-arms / EU4 flag
  assets are locked and copied (full sets, homes 03-raw-asset/coa
  and 03-raw-asset/flag; shield tokens rendered from them) — not
  prohibited. Every use carries both credits (fan source
  ck3db.com/eu4db.com + Paradox Interactive mention, template in
  flag-rules); use without both credits fails review. No other
  Paradox original assets/icons/fonts beyond the locked CoA/flag
  sets.
- [LOCKED user 2026-12-30, replaces the older behind/far rule] Named
  historical figures show no frontal or three-quarter face (side
  profile, from behind, far, or silhouette); anonymous figurants may
  face camera. Stills are non-graphic: no blood, battle shown by
  consequence after contact, not gore. (Still production home:
  03-raw-asset/still; the constraint binds at shot use.)
- [LOCKED, date unknown] No production from an unlocked script,
  no falsified dates for the timeline axis, no hidden deviation:
  fallbacks, gaps, and accepted QC warnings are written in the
  log and review sheet.

## Locked-asset manifest and anti-revert

- [LOCKED 2026-12-23] One authoritative locked-asset manifest
  (file + sha256 + identifying features per asset) is the only
  locked reference; sheets, frames, and configs are not
  references unto themselves. A withdrawn asset fails even when
  freshly rendered and recently recorded.
- [LOCKED 2026-12-23] Superseded decisions are cleaned off active
  surfaces so they cannot revert; output is diffed against the
  locked reference (colour included) before Skipper sees it.
  Regrading/patching a locked background is forbidden — regenerate
  whole / re-render the base (colour home: `../../scene`).
- [TEST 2026-12-25] Required vs preferred constraints are
  declared with strengths (Cassowary concept): locked rules are
  required and fail closed; test preferences warn. A checker
  that cannot read its input FAILs as NOT MEASURED, never passes.

## Motion constraints (test layer)

- [TEST, date unknown] Seam/vector/causal motion: exit direction
  carries into the next entry, motion has a cause in the beat,
  stillness before the climax is designed. Donor doctrine
  (motion-doctrine) as test vocabulary; Atlas hard cuts and Rel
  transitions (state-machine) win where they conflict.
- [TEST 2026-12-25] Deterministic seek contract (HyperFrames
  concept): any frame must be reproducible from shot data +
  fraction, so QC can freeze start/middle/end. A shot that only
  exists in playback is reported by G-CONSTRAINT [TEST], does not hold the gate.

- [TEST 2026-12-25] Licence is recorded in three parts before any
  donor adoption: code licence, model-weight licence, data licence.
  A permissive code licence does not clear non-commercial weights
  or data. Unrecorded licence = concept only, in our own words.

## Render: serentak, pratinjau, ukur

[Skipper 2026-12-30: "perbaiki repo dan aturan ini"; alasan: VPS agen
tidak selalu punya GPU]

1. **Batasi serentak.** Jumlah beat serentak mengikuti memori yang
   bebas, bukan hanya jumlah inti (`render_blok.serentak_bawaan`,
   2,5 GB per beat). `--serentak` dipakai untuk menurunkannya;
   kode tidak membatasi ke atas, jangan dinaikkan.
2. **Pratinjau kecil dulu.** Tiap beat peta digambar frame awal,
   tengah, akhir (dan saat wash penuh) ke `<kerja>/pratinjau/`.
   Render penuh beat itu baru jalan sesudah lolos; `render_blok.py`
   menjalankannya sendiri pada `--video` atau `--mode final`; uji
   bawaan hanya membuat lembar kontak (`<kerja>/lembar`) tanpa
   pratinjau, jadi jalankan `--pratinjau` sendiri (berhenti di
   situ). FAIL =
   nama negara/kota wajib tidak tergambar, wash tidak menyala, wash
   terlihat penuh < 2 detik karena kamera telat berhenti, atau
   perender menolak. WARN = kamera diam > 3 detik, nama laut dobel,
   nama wajib baru tampil sesudah detik 3,5 [TEST pending Skipper],
   wash pendek karena negaranya disebut di akhir baris.
   Negara yang disebut di akhir baris: adapter memajukan wash supaya
   terlihat penuh 2 detik, durasi beat tetap, tidak mendahului kamera
   berhenti (Skipper 2027-01-01).
   Beat ber-wash: kamera berhenti sekitar detik 3 (Skipper 2026-12-30:
   "1"); diam sesudah zoom diterima, wash yang telat tidak.
   PNG-nya tetap dilihat mata: bingkai, label, kota yang disebut
   narasi.
   **Label uji bukan izin melewati fail QC** [Skipper 2027-01-01
   17:02 WIB: "Aku meloloskan label uji tapi bukan berarti semua
   fail dibiarkan begitu saja"]. Meloloskan status UJI/UJI aset
   atau perintah auto/langsung final tidak mengizinkan render
   tanpa pratinjau melewati fail QC. Pratinjau wajib bersih
   (fail material nol, atau sisa fail terbukti bukan cacat
   penonton dengan bukti per beat) sebelum render final; fail
   diperbaiki akarnya, bukan dicatat lalu dilewati.
3. **Ukur lalu percepat.** Catat waktu per bagian dulu
   (`pratinjau.py --profil`), benahi yang paling lambat, dan buktikan
   piksel tidak berubah (sidik frame sama sebelum dan sesudah).

## Forbidden

- Drawing idle non-contact garrisons, merging named vassals,
  contact shots without contact, castle exits the script does
  not state, legends for absent parties, open siege rings.
- Claiming the format is "proven" or "production grade" before
  its gates and real numbers say so.
- Weakening a checker to pass a shot; the shot data is fixed,
  or the rule goes to Skipper for a new verdict.
