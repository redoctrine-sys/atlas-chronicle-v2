# banner-label review checklist

Rules in `../creator/banner-label-rules.md`.

- Banner only marks troop units at world/regional/tactical
  (far/mid zoom) [LOCKED 2026-12-26]; war/micro frames show
  troop + leader CoA shield and no banner. Per-zoom
  behaviour/dynamic scale: environment §1A locked
  2026-12-26 (never banner+troop together, no morph).
- Model banner pasukan aktif hanya set troop generatif fill
  dua layer 20261227 (layer1 base alpha + layer2 CoA aset
  centered margin >=8px, `status_kunci: "UJI"` belum dikunci
  [LOCKED Skipper 2026-12-28 07:03 vonis 5]; klaim terkunci
  FAIL, fixture manifest menolak entri `-uji-` locked). Set gemini-detail 20261226
  (80 file) DIHAPUS 2026-12-27 perintah Skipper 19:50 WIB;
  memakainya gagal review.
  The CoA sits
  directly on the cloth, no empty shield filled first, no
  invented emblem [LOCKED 2026-12-26]; fan-source +
  Paradox credit attached wherever the banner is used.
- Kain banner aktif: base troop generatif fill 20261227
  lima bentuk, CoA aset layer 2 centered margin >=8px.
- Cloth colour never collides with its CoA [LOCKED
  2026-12-26]: gate aktif dua layer
  `banner_layers.check_layers` menjalankan
  `banner_coa.collides` warna kain dominan layer1 lawan
  warna signifikan CoA layer2 (B2); `cloth_colour` tangga
  pengganti kainnya. Check passes
  against every significant CoA colour (>= 15% interior
  cluster); colliding party cloth is modified by changing
  the dominant colour (darkened lightness 0.11, then
  lightened 0.82, then neutral companion), and the
  dominant/cloth values are in `result/MANIFEST.json`.
- Banner base aktif: lima bentuk troop generatif (swallowtail,
  shield, membulat, lancip V, Hravenian) dengan variasi
  warna + tekstur; crest swallowtail/membulat/lancip V belum
  digenerate ulang (twist lewat code, jangan diklaim
  regenerate).
- Banner base is generative, CoA is the real locked asset
  stacked on top [LOCKED Skipper 2026-12-26 11:17-11:18
  WIB]; a generator-drawn emblem fails review. Base cloth
  colour comes from the 10-colour base set and passes the
  anti-collision check against its CoA.
- Riwayat (bukan butir aktif): set gemini-detail 20261226
  (crest/pita/bearer sketsa) DIHAPUS 2026-12-27; checklist
  tidak lagi menuntut crest, pita, atau bearer sketsa model
  itu (review Sonnet raw1-5 B5, vonis Skipper 2026-12-28
  18:42 "Perbaiki"). Memakai set terhapus tetap gagal review
  (butir model aktif di atas).
- Banner-nama [LOCKED Skipper 2026-12-26 20:48 WIB]: three
  separate alpha layers (banner / CoA / font) on one aligned
  canvas, corner alpha 0, stacked banner -> CoA -> font;
  generative torn-parchment plaque with swallowtail notch and
  no generator text/emblem; CoA is the real locked shield token
  at x1.5879 plaque height overlapping the left edge, never
  clipped; label Cormorant SC SemiBold centred right of the CoA
  and left of the notch; `banner_name.py --check` PASS against
  the placement example in the rules. Flattened-only asset,
  generator letters/emblem, or a superseded candidate sheet
  fails review.
- Ornamen bawaan bentuk terkunci (crest, finial, device
  Hravenian) bukan emblem pihak; yang gagal: emblem pihak
  buatan generator atau ornamen menggantikan CoA nyata.
- Kapan pakai: banner kain hanya pasukan beraksi di zoom
  jauh; banner-nama bukan di samping banner kain pihak sama
  (rules §Kapan dipakai).
- Legend = drawn parties only; labels uncovered.
- Ownership checker PASS with `banner-label` registered; code only
  in `creator/scripts/`, images only in `result/`.

- [ ] CoA di bendera centered (pusat = pusat kain, ±1px)
  dan margin border CoA ke border bendera >= 8px semua
  sisi, tidak beririsan [LOCKED Skipper 2026-12-27 19:23;
  gate `creator/scripts/coa_placement.py`].
