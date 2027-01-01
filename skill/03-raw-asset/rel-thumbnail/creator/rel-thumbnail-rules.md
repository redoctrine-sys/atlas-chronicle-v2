# Rel Thumbnail rules

One rule, one home: canonical locked layers live here
(T2a/T2b, since textures-frames was deleted on Skipper's order
2026-12-26) and in typography (font); `result/` here holds the
layers grouped specific (Skipper 2026-12-26: "kelompokkan,
lalu tambah 1 folder yaitu gabungan"). The same copies also sit in rel-timeline/result/
(rel-background/, wash/, title/) for the rail collage.

- [LOCKED Skipper 2026-12-26] The first Rel Fullscreen screen —
  the episode-title parchment background — is renamed
  **Rel Thumbnail** and is the thumbnail surface. It is no longer
  called Rel Fullscreen; that name stays with the
  block-transition rail (Rel Timeline collage).
- [LOCKED Skipper 2026-12-26] Layers, grouped in `result/`:
  - `result/background/` — plain parchment, canonical here (T2a) (no font, no map silhouette in the
    sheet): `20261226-umum-rel-thumbnail-background-parchment-polos.webp`
  - `result/wash/` — full blurred-brush wash map, canonical here (T2b):
    `20261226-umum-rel-thumbnail-wash-map-kuas-kabur-terkunci.webp`
  - `result/font/` — generative gradient old-style font locked
    in typography:
    `20261226-baghdad-rel-thumbnail-font-judul-terkunci.webp`
  - `result/gabungan/` — the composited cover (gabungan =
    background + wash + font multiplied):
    `20261226-baghdad-rel-thumbnail-gabungan-cover-terkunci.png`
  Font and wash layers are generated on white (generator emits
  no alpha), never patched — regenerate to change them.
- [LOCKED Skipper 2026-12-26] Composition: background + wash map
  multiplied over it + font multiplied over both, **centred and
  large**. Per episode, only the font layer is regenerated (new
  title/year, same locked lettering style, exact text verified
  letter by letter); background and wash map stay the locked
  layers. Code in `creator/`, images in `result/`.

- [LOCKED Skipper 2026-12-27, lane A rescan] Rel dikecualikan
  palet v4: layer parchment/wash/font Rel terkunci 2026-12-26
  tidak di-regenerate/di-regrade ke resep base map palet v4
  (environment §1L berlaku untuk base map world/zoom kontinu,
  bukan permukaan Rel). Inventaris per beat mendeklarasikan
  palet Rel sebagai `rel-terkunci-dikecualikan-palet-v4`.

## Kapan dipakai (lane A + Opus review 2026-12-26)

- Hanya permukaan thumbnail/judul episode. Jangan untuk
  transisi antarblok (`../rel-timeline/`), still panel
  (`../still/`), atau peta. Tidak dipicu baris VO.
- Per episode hanya layer font digenerate ulang;
  background + wash tetap terkunci, tidak dipatch.
- [Disetujui pemilik 2027-01-01] Script multiply:
  `python3 skill/03-raw-asset/rel-thumbnail/creator/scripts/gabung_cover.py --font LAYER_FONT.webp --out COVER.png`
  (menolak menimpa tanpa `--timpa`; menulis
  `COVER.png.sha256.json`, catatan sha256 layer vs MANIFEST).
  Geometri font dari cover terkunci: 1700x850 BICUBIC di
  (174,111); dengan layer terkunci hasilnya sama piksel demi
  piksel. Tanpa catatan sha256 = NOT MEASURED, bukan PASS.
- Jalur render prolog kini ada (lane REL, 2026-12-28):
  gabungan terkunci `result/gabungan/20261226-baghdad-
  rel-thumbnail-gabungan-cover-terkunci.png` adalah fase
  pertama `rel-thumbnail` urutan prolog terkunci (Rel
  Thumbnail -> Rel Timeline tile world map -> match-zoom
  tile -> world non-wash), dideklarasikan plan 04 sebagai
  `rel_prolog.thumbnail_ref`, dipetakan adapter
  `05-video-creator/motion/creator/scripts/
  plan_ke_beat.py`, dirender segmen bersih subtitle/label
  UJI oleh `render_frame_peta.py` (burn-in assembly 07).
  Batas jujur: jalur ini mengonsumsi gabungan terkunci
  apa adanya (hold fullscreen 1920x1080); ia BUKAN script
  komposit multiply di atas; episode baru menjalankan script
  itu dan menyimpan catatan sha256-nya.

## Jalur produksi (vonis Skipper 2026-12-28 20:27 WIB)

- Rel Thumbnail hanya judul episode. Gate 04 menolak beat pembuka blok yang mendeklarasikan inventaris `rel-thumbnail` dipakai; pembuka blok adalah Rel Timeline (`../../rel-timeline/`).
