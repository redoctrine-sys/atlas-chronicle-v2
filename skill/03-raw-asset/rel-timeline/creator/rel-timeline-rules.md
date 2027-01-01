# Rel Timeline rules

One rule, one home: neighbouring materials are pointed at, not
copied.

## Identity and layers

- [LOCKED Skipper 2026-12-26] The block-transition rail —
  coloured arc rails, stills with leader lines to rail nodes over
  the episode parchment background, camera zoom out, travel along
  the rail, zoom into the next block still with the rail still
  visible, then enter the map — is **Rel Timeline**. Its first
  screen is Rel Thumbnail (`../../rel-thumbnail/`), no longer part
  of this surface.
- [LOCKED Skipper 2026-12-26] Rel Timeline uses the same locked
  layers as Rel Thumbnail, copied into this folder: plain
  parchment background (`result/rel-background/`), full
  blurred-brush wash map (`result/wash/`), generative gradient
  old-style font (`result/title/`), and the locked composition
  cover (`result/cover/`). Per episode only the font layer is
  regenerated, in the same locked lettering style with the new
  title and years, text verified letter by letter; background and
  wash map stay locked. Layers are generated on white (no alpha),
  composited by multiply so the white disappears into the
  parchment, never patched — a wrong layer is regenerated whole,
  never patched or background-removed.
- [LOCKED Skipper 2026-12-26] The small boxes on the rail are
  stills — one still per script part, connected by leader lines
  to rail nodes. Baghdad source set in `result/still-card/`
  (25 cards, Blok 1-25, copied from still/result/rel-still);
  which of them appear follows the current script, see below.

- [LOCKED Skipper 2026-12-27, lane A rescan] Rel dikecualikan
  palet v4: layer parchment/wash/font Rel terkunci 2026-12-26
  tidak di-regenerate/di-regrade ke resep base map palet v4
  (environment §1L berlaku untuk base map world/zoom kontinu,
  bukan permukaan Rel). Inventaris per beat mendeklarasikan
  palet Rel sebagai `rel-terkunci-dikecualikan-palet-v4`.

## Locked model: collage v7 [LOCKED Skipper 2026-12-26 09:29 WIB]

Skipper's verdict on the v7 render: "Nice. Kunci. Cara membuat,
aturan peletakan font, relnya, codenya dll" — the whole model
below, as built by `creator/scripts/rel_timeline_collage.py`, is
locked. Canvas 2048x1152. Two outputs: an alpha PNG (rails,
stills, descriptions, leader lines, years — no background, wash
or title) and the composite (alpha over parchment + wash +
title). Baghdad locked result:
`result/collage/20261226-baghdad-rel-timeline-collage-alpha-v1.2.0.png`
and `...-collage-gabungan-v1.2.0.png`. Naskah v3.0.0 memakai v1.7.0
(20261231, status test); v1.6.0 hanya untuk plan naskah lama.

### How to make it (cara membuat)

1. Start from the locked layers: plain parchment background,
   blurred-brush full wash map multiplied over it, generative
   gradient old-style title font multiplied over both. Never
   patch a layer; regenerate whole.
2. Place the title in the top left corner (rule below).
3. Draw one thin rail per arc below frame centre, arc labels
   small at left, years under the lowest rail (rules below).
4. Lay the stills as a collage above and below the rails: one
   still per script part, uniform width, 5 px negative space,
   stacks rising and falling (rules below).
5. Write each part's description borderless beside its still,
   small font, date and caption from the script (rule below).
6. Connect every still to its arc rail with a leader line ending
   in a round dot 10 px inside the rail-facing border (rule
   below).
7. Render with the code, never by hand:
   from the `rel-timeline/` folder (the script defaults point
   outside the repo, so give the paths; outputs are new files,
   never the locked ones):
   `python3 creator/scripts/rel_timeline_collage.py
   --bg result/rel-background/20261226-umum-rel-timeline-rel-background-parchment-polos.webp
   --wash result/wash/20261226-umum-rel-timeline-wash-map-kuas-kabur.webp
   --judul result/title/20261226-baghdad-rel-timeline-title-font.webp
   --naskah <naskah> --alpha <out-alpha.png> --gabungan <out-gabungan.png>
   --episode <nomor> --world-map <world.png>`
   (`--plan <shot-plan>` or `--data <file>` instead of
   `--episode`; `--stills` defaults to `result/still-card`;
   another episode needs its own title layer and world map).
   The script reads arcs, dates and captions from
   `rel_timeline_per_arc.py`, checks the part list against the
   script file, and refuses to write on any deviation from the
   locked constants below. A refused render is fixed in the
   data/layout, never by weakening a check.

### Title placement (aturan peletakan font)

- [LOCKED 2026-12-26] The title fills the remaining space in
  the top left corner, with about 15 px of negative space
  ("negatif space sekitar 15 px") between its letter pixels and
  the parchment safe edge, left and top (`SELA_JUDUL` = 15;
  Baghdad letters start x 81, y 61, safe edge x 66, y 46).
  Measured to the actual letter/ornament pixels, not the layer's
  white margin.
- The locked font layer moves as one piece: no scaling, no
  re-aligning of its centred lines, still multiply. Per episode
  only the font layer is regenerated (see layers above); its
  placement follows this rule.

### Rails (relnya)

- [LOCKED 2026-12-26] Every arc has its own coloured rail
  ("Harusnya per arc relnya sendiri"), never one shared axis
  with period bars. Rails are thin (2 px) and not dominant,
  below frame centre, small arc labels at left; leader line and
  node take the arc colour; each still connects to its own arc's
  rail.
- [LOCKED 2026-12-26] The whole composition — rails, arc
  labels, years, dividers, stills, descriptions — sits shifted
  up about 20% from the first per-arc layout ("geser secara
  keseluruhan posisi rel ini ke atas sekitar 20%"): one constant
  `GESER` = 132 px for Baghdad, 19.9% of the v4 top rail y
  (662 to 530; lowest rail 764 to 632). Title, wash and
  background do not move. Keep at least 20 px (`JARAK_JUDUL`)
  clear of the title's letter pixels; if only a description
  blocks the shift, move that description beside its own still,
  never the still (Baghdad Blok 3 reads at the lower left of its
  still).
- Years run under the lowest rail; thin vertical dividers mark
  phase years (Baghdad 1258-1262), stop short of the stills and
  never run inside a gap. Year spacing follows the layout grid,
  not proportional time.

### Still collage

- [LOCKED 2026-12-26; tile prolog diperbarui Skipper
  2026-12-27 14:19 WIB] One tile per script part: prologue +
  blocks + epilogue ("sesuai dengan blok+epilog+prolog"), each
  labelled PROLOGUE / PART n / EPILOGUE (changed 2026-12-31, approved by the user; arcs stay as rail colours and arc names); parts deleted from the
  script get no still. Baghdad v2.9: 1 + 22 + 1 = 24 entri (23 still + 1 tile peta prolog)
  (Blok 7 and 9 deleted, numbering jumps 6 to 8 to 10). The
  script reads the parts from the script file and refuses to
  write on a mismatch. Dates and captions come from the script.
- [LOCKED 2026-12-26] Stills form a collage mosaic
  ("Still collagenya seperti ini") above and below the rails:
  small upright or square tiles (width/height at most 1.0,
  never landscape — "Rasio stillnya terlalu landscape sehingga
  terlalu penuh") stacking into columns away from the rails,
  stack heights rising and falling irregularly ("Dibuat acak
  naik turun"), never two tidy rows. Layout slightly tight
  ("Minta rapatkan sedikit"), not cramped; the top of the frame
  stays open parchment except for the title, placement
  proportions after the old Baghdad rail.
- [LOCKED 2026-12-26] The fixed tidy reference is WIDTH
  ("aturan kerapian itu lebarnya"): every still has the same
  width (`LEBAR` = 124 px for Baghdad, 13 columns filling the
  rail), never varied per still ("acuan yang ga boleh diacak").
  Height varies per still through its upright/square ratio
  (1:1 to 2:3). Stills sit on one column grid shared by both
  sides of the rails; the rise and fall comes from one- and
  two-still columns plus varied heights, never from width.
- [LOCKED 2026-12-26] Negative space between neighbouring
  stills, side by side or stacked, is exactly 5 px
  ("Buat negatif spacenya 5px", `CELAH` = 5); only leader lines
  may cross it. No still may override `LEBAR` or `CELAH`; the
  script refuses to write on a deviation.

### Descriptions

- [LOCKED 2026-12-26] A description may take the place of a
  still frame in the collage ("Deskripsi bisa mengganti frame
  still"): date + caption text sits directly on the parchment
  beside its own still, no border, fill or notch
  ("ga usah pakai border"); stills keep their thin frame. No
  leader line crosses the text.
- [LOCKED 2026-12-26] Description font is small
  ("font dari deskripsi lebih kecil"): date 14, caption 13, part
  label 11 px on a 2048 px canvas, readable when the camera
  moves in.

### Leader lines

- [LOCKED 2026-12-26] The leader line stops just inside its
  still, about 10 px from the border that faces the rails
  ("Berhenti di bagian bawah image still. Sekitar 10px dari
  border bawah", `MASUK` = 10, measured to the end dot's
  centre): bottom border for stills above the rails, mirrored
  to the top border below them. It never runs to the middle of
  the image and never covers the still's subject.
- [LOCKED 2026-12-26] Both ends are round ("End header nya
  berbentuk bulat"): a ring node on the rail and a filled
  arc-colour dot with a thin light rim (`R_UJUNG`) in the still,
  never an arrowhead. In a stack, the outer still's line runs
  straight across the inner still and the 5 px gap, then stops
  10 px inside its own still; the inner still shows its own dot
  plus that passing line.

### Not part of the lock

- Placeholder stills are not locked with the model: the Blok 22
  still is the old Jerez/Mudejar image under a Montaperti
  caption and still needs a real still before production use.
  Baghdad PROLOG tile is the **world map, not a still**
  [Skipper 2026-12-27 14:19 WIB: "prolog better di prolog ga
  pakai still tapi pakai world map. Sehingga ketika zoom itu
  natural"]: world map palet v4 non-wash (environment §1L;
  base regional A wash-baked 2026-12-25 SUPERSEDED) inside
  the v7 prologue tile, match-zoom to world full palet v4
  non-wash below — one natural zoom-in, no wash jump. The P02
  prologue still (installed 2026-12-27 morning replacing the
  Blok 5 borrow, `result/still-card/*-prolog.png`) stays an
  episode asset; it is simply no longer the prologue tile, and
  no file is deleted. Model v7 is unchanged (24 entries, width
  124 px, gap 5 px, leader dot+ring). A full Rel Timeline
  zoom-in mode is NOT built by this rule (14:03 note stays a
  note) — only the tile is zoom-ready.
- Arc grouping for Baghdad (which block belongs to which arc
  rail) is the arrangement under `arcs` in that episode's
  `support/data-episode/episode-*.json`, made
  because the script has no official arc list; it is data for
  this episode, not a series rule.

- [LOCKED Skipper 2026-12-27 16:24 WIB "Oke. Push"] Transisi
  Rel Timeline -> world map adalah match-zoom tile prolog:
  zoom in kontinu dua layer satu kamera dari tile PROLOG
  (world map) sampai world full palet v4 non-wash memenuhi
  frame. Layer world hi-res dari sumber tile yang sama
  ditempatkan persis di rect tile, keduanya diskalakan
  log-linear ease in-out, pusat tile bergerak ke pusat frame.
  Bukan dissolve antar skala, bukan crop-zoom PNG tile;
  perifer Rel keluar frame oleh zoom, bukan fade. Script
  bukti: `creator/scripts/rel_timeline_zoom_ke_world.py`;
  bukti contact sheet di `result/collage/20261227-baghdad-rel-timeline-zoom-ke-world-contact-sheet.png`.
  Jalur produksi kini ada (lane REL, 2026-12-28): urutan
  prolog terkunci Rel Thumbnail -> Rel Timeline -> match-
  zoom tile -> world non-wash dideklarasikan plan 04
  (`urutan_prolog` + `rel_prolog{thumbnail_ref,
  timeline_ref, world_ref, tile_prolog: world-map,
  tile_rect_collage, map_rect_collage, fase}`; Baghdad
  timeline_ref collage sesuai naskah plan (v3.0.0: v1.7.0; plan lama: v1.6.0) (v1.5.0 SUPERSEDED), tile rect
  [284,665,408,820], map rect [284,707,408,777] koordinat
  collage), gate 04 menolak hilang/tertukar, adapter
  `05-video-creator/motion/creator/scripts/
  plan_ke_beat.py` memetakan beat rel_prolog, renderer
  `render_frame_peta.py` menghasilkan segmen mp4
  1920x1080@24 bersih subtitle/label UJI (burn-in
  assembly 07) berdeklarasi urutan/fase/aset/cue SFX.
  Batas jujur: script bukti lama hardcode path clone
  bersih/your_files + membakar subtitle/UJI/chip, jangan
  dipakai apa adanya (geometri kameranya saja yang dipakai
  ulang dari rect beat); collage gabungan v1.6.0 status
  manifest test (model v7 LOCKED, render menunggu vonis)
  = HELD mode uji, final ditolak sampai vonis Skipper;
  rel pembuka blok dipetakan adapter lewat `rel_blok` (bagian "Pembuka blok"
  di bawah; teks lama "bukan jalur adapter" SUPERSEDED 2026-12-28 20:27).

## Rel Fullscreen background (T2, moved from textures-frames 2026-12-26)

- [SUPERSEDED 2026-12-26 oleh layer Rel Thumbnail + collage
  v7 LOCKED Skipper 2026-12-26 09:29 WIB; konfirmasi satu
  baris Skipper TEST pending] T2 lama: one whole generated
  parchment sheet per episode, title inside sheet. Disimpan
  sebagai riwayat/contoh di `result/rel-background/`, bukan
  aturan render dan bukan blank pakai ulang. Larangan
  menambal lapisan tetap berlaku. Plain parchment + wash
  layers: rel-thumbnail (T2a/T2b canonical there).

## Kapan dipakai (lane A + Opus review 2026-12-26)

- Hanya pada pergantian blok (transisi Rel), ringkasan
  blok diucapkan di gerak rel; bukan bilah waktu tetap di
  atas peta dan bukan thumbnail (`../rel-thumbnail/`).
  Trigger/urutan/JN-VO mengikuti 04-shot-plan dan
  07-assembly.
- Render collage hanya lewat `rel_timeline_collage.py`;
  `ref` dan `per_arc` modul pendukung,
  `rel_timeline_alpha.py` SUPERSEDED. Default script
  menunjuk your_files/ di luar repo: isi --bg/--wash/
  --judul dari result/ dan tentukan --naskah/--alpha/
  --gabungan eksplisit. Segmen video prolog (hold +
  match-zoom) dirender jalur 05 di atas, bukan script
  bukti zoom lama.
  `ref` dan `alpha` memilih episode lewat `--data`/`--plan`/
  `--episode` (`ref` butuh kunci `referensi` di data episode);
  script zoom riwayat KHUSUS EPISODE 2, menolak episode lain.
- Acuan gaya awal Behance "Urban Lab. Millenium Mills";
  lisensinya NOT verified, hanya inspirasi tata letak.
- Still-card Baghdad [TEST pending Skipper] gambarnya
  belum divonis kunci; yang LOCKED model collage v7.
  Blok 7 dan 9 dihapus dari naskah v2.9, still-nya tidak
  dipakai. Placeholder Blok 22 belum produksi; tile PROLOG = world map terkunci (Skipper 2026-12-27 14:19), still P02 tetap aset episode bukan tile prolog.

## Tile prolog Mercator (Skipper 2026-12-28 10:37)

Tile PROLOG + world sesudah match-zoom = world DEM Mercator murni palet v4 yang sama dengan panel awal zoom kontinu berikutnya (collage v1.6.0, status test/model v7 LOCKED, world UJI). Robinson palet-v4-world superseded untuk P-R; collage v1.5.0 superseded dihapus dari result. Plan wajib `world_proyeksi: mercator`, `world_resep: palet-v4`, `tile_world_ref` = `world_ref`; gate `cek_rel_satu_proyeksi` FAIL seam lama.

## Pembuka blok (vonis Skipper 2026-12-28 20:27 WIB)

Vonis persis: "Dan juga aturan rel timeleine sebagai pembuka block dengan model transisi sama dengan ketika prolog."

- Tiap blok bukan prolog dibuka beat `peran: rel` ber-`urutan_blok` persis `rel-timeline` -> `match-zoom-tile-blok` -> `buka-still-landscape` -> `still-layar-penuh` -> `world-non-wash`, lalu zoom kontinu di beat berikutnya. Match-zoom memakai rumus prolog (dua layer satu kamera, log-linear ease in-out).
- Keputusan Skipper 2026-12-29 09:34 WIB, persis: "ketika ke still card, aku ingin sampai fullscreen, jadi awalan block tetap gambar still". Bentuknya 09:53 WIB, persis: "jangan still framenya diperbesar, tapi zoom berhentimu ketika screeen menjadi full, atau transisikan ketika udah full diatas dan bawah dari still timeline yang berbentuk kotak cropped lalu menjadi landscape still asli".
  - Zoom hanya kamera: ukuran dan letak kartu relatif ke collage tetap, kartu tetangga tidak tertutup. Zoom berhenti saat kartu penuh dari tepi atas sampai bawah layar.
  - `buka-still-landscape`: potongan membuka ke kiri dan kanan sampai layar penuh. Gambar di tengah tidak bergeser dan tidak berubah skala (tanpa crossfade), karena titik berhenti dihitung dari letak potongan itu di still aslinya: `fokus` kartu di `support/data-episode/episode-*.json` + rumus `rel_timeline_ref.kotak_crop` yang dipakai collage. Leader line tertarik keluar tepi atas/bawah saat membuka.
  - Syarat data: `fokus` tercatat dan potongan setinggi penuh still landscape. Potongan sebagian ditolak renderer (`rect_akhir_zoom`).
  - Kartu lain yang ikut terlihat digambar dari still aslinya (`rel_blok.tetangga`, diisi adapter dari manifest 03), bukan dari piksel collage yang diperbesar. Still tetangga yang tidak ada = HELD, final menolak.
  - Kotak tahun muncul saat `buka-still-landscape` mulai, berisi `tahun_layar` pertama di plan blok itu. Selama timeline tidak ada kotak: tempatnya dipakai judul episode (`rel_blok.detik_chip`, 2026-12-29). Detik baku tiap fase: `rel_blok.FASE_DETIK`; hanya still yang boleh lebih lama.
  - `still-layar-penuh` menahan gambar yang sama. SUPERSEDED: "rail dan node tetap terlihat di akhir zoom" dan urutan tiga fase (gate 04/08 menolak). Prolog terkunci tidak berubah.
- Hening antara kalimat JN dan kalimat pertama blok tidak diisi gambar kosong (Skipper 2026-12-29 12:06 WIB: "jeda hening antara rel timeline ke fullscreen itu ke still toko itu kurangi 1 detik"):
  - [Skipper 2026-12-30 "Setuju"] `still-layar-penuh` persis 2 detik.
    Sisa narasi JN tampil di atas `world-non-wash` yang bergerak pelan,
    juga bila beat berikutnya bukan peta. Butir berikut hanya berlaku
    bila tidak ada sisa narasi.
  - [Skipper 2026-12-30 "Better diisi nama wilayah, wash atau titik"]
    Peta itu diisi `rel_blok.tanda` (wilayah atau kota yang dibahas
    sebelum atau sesudahnya) dan kamera bergerak pelan ke arahnya.
    Lebih dari 2 detik tanpa tanda = FAIL. Wash tidak dipakai di sini:
    wash menunggu kamera berhenti, sedangkan peta ini terus bergerak.
  - `world-non-wash` hanya ada bila beat sesudah pembuka `peran: peta`. Bila beat itu still atau data, fase itu beserta `world_ref` dihapus dan `still-layar-penuh` dipotong langsung ke beat itu (`rel_blok.urutan_untuk`; gate, adapter, renderer menolak pasangan yang salah).
  - `rel-timeline` 1,3 detik; `still-layar-penuh` tetap 2 detik.
- Still ke peta: potong langsung ke `world-non-wash` (tanpa crossfade, sama dengan aturan umum). Still card wajib lolos `still_pakai.validasi_ukuran_gambar` (crop 16:9 <= 10%, lebar >= 1280 [TEST]); nilai awal membuka 1 detik dan tahan 2 detik, diatur `fase[].durasi_detik` dan bisa diubah per blok.
- Bentuk ini arahan Skipper 2026-12-29 10:05 WIB ("oke. lanjutkan" atas render uji blok 17) untuk pembuka semua blok selain prolog. Status tetap UJI sampai dilihat dengan gambar asli.
- `rel_blok{timeline_ref, tile_ref, world_ref, tile_rect_collage, world_proyeksi: mercator, world_resep: palet-v4, fase[{nama, durasi_detik}]}`. Rect tile dari tata collage (`rel_timeline_collage.susun`), bukan diketik bebas; timeline = collage sesuai naskah plan (v3.0.0: v1.7.0; plan lama: v1.6.0), tile = still-card blok itu.
- Pengecualian hanya header `pengecualian_pembuka_rel{jenis: "blok-pertama-sesudah-prolog", tile_sama: true, alasan, vonis}` untuk blok 1.
- Satu definisi `scripts/rel_blok.py` (gate 04, adapter, renderer `render_rel_blok_mp4`). Model prolog terkunci tidak diubah.
- Batas: tata tile masih data Baghdad; `world_ref` diperlakukan sebagai gambar jadi (kesamaan piksel dengan panel zoom berikutnya tidak diukur); durasi fase [TEST].
