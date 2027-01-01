# Shot-manifest contract

One JSON per block is the source of truth; tables are generated.
Field names keep their v1 Indonesian spellings so existing beat data
stays readable.

## Header (per block file)

| Field | Meaning |
|---|---|
| `blok` | block code |
| `naskah_sha256` | sha256 of the locked script this plan was built from; a mismatch voids locked Rel descriptions |
| `vo_manifest` | path/id of the G-VO-passed `vo-manifest.json` (timing ruler); stage-02 shape `unit[].id_baris` + `teks_kanon` |
| `aset_manifest` | path/id of the stage-03 asset manifest; plain list per `03-raw-asset/asset-manifest-contract.md` (inventory `name`/`status` or selection `id`/`status`), the only source of asset status class |
| `baris_wajib[]` | every VO line code this block must cover (orphan check) |
| `jn_hening[]` | JN codes allowed 3 s silence (act boundary / heaviest) |
| `beats[].tag_vo` | opsional [TEST]: tag baris VO (shot-rules "Beat grammar"), teks atau daftar; di luar daftar WARN, tanpa tag dilaporkan TIDAK DIUKUR |
| `rel_checklist` | five inputs background/rel/script/still/map, each `pass|fail|pending`; item 5 conflict recorded HELD + `pending_skipper: true` (see rules) |
| `grammar_sambungan` | optional [TEST 2026-12-25]: non-Rel join kind → device → duration, one device per join kind per episode; Rel joins exempt (locked) |
| `episode` | int nomor episode; kontrak ini kontrak episode 2+ (episode 1 = legacy schema-2 di bawah, tidak diperluas), jadi header tanpa `episode` dinilai episode 2+; `episode: 1` hanya untuk riwayat |
| `fps` | [LOCKED Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu"] episode 2+ wajib 24 (konstanta tunggal `model_30s.FPS_KANONIK`, gate 04 mengimpornya); nilai lain FAIL. Beat boleh mengulang `fps`, nilainya sama diceknya |
| `jalur_renderer` | [LOCKED Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu"] episode 2+ wajib `"render_frame_peta.py"`; nilai engine v1/`block_engine`/engine lama FAIL episode 2+ (engine v1 hanya riwayat/episode 1). Beat boleh mengulang, sama diceknya |
| `subtitle_dibakar_di` | [LOCKED Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu"] wajib `"07-assembly"`: burn-in subtitle pemiliknya assembly 07 |
| `subtitle_terbakar` + `mode_uji` | segmen 05 wajib `subtitle_terbakar: false`; `true` hanya sah bersama `mode_uji: true` (pratinjau UJI), selain itu FAIL. Boleh di header dan/atau beat |
| `status_kunci` | [LOCKED Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu"] `{mask: "TEST", banner: "UJI"}`: mask wilayah TEST dan set banner dua layer UJI, keduanya **belum dikunci**; klaim `"terkunci"`/`"locked"` untuk salah satunya FAIL |
| `kunci_narasi` | opsional; ada sesudah Skipper menyetujui tabel narasi blok itu. `{status, vonis, yang_dikunci, tidak_ikut, baris[{no, kode, kalimat, tampil, isi, mulai_detik, selesai_detik}]}`. Yang terkunci: kalimat mana tampil sebagai apa, isinya, dan berapa detik. Mengubahnya butuh vonis baru Skipper. Gambar pengganti dengan isi yang sama boleh ditukar tanpa mengubah tabel. Contoh: plan blok05 v1.6.0 |

## Beat (mandatory)

| Field | Meaning |
|---|---|
| `kode` | unique beat code |
| `baris[]` | VO line codes covered (explicit merges) |
| `vo` | exact locked-script text of the beat |
| `peran` | `peta\|still\|data\|rel` |
| `aset_ref` | raw-asset manifest reference(s) this beat depends on: a string or list of strings, no duplicates; wrong type FAILs readably (lane D2); `null` only with `celah_aset` naming the gap |
| `efek[]` | `{jenis, kata_pemicu, durasi_detik, data, mulai, target, redup[], keadaan_akhir}`; `kata_pemicu` exact substring of `vo`; uninstalled effect `jenis` carries `[BELUM ADA DI ENGINE]`. Internal-beat fields [TEST 2026-12-26 Opus A1/A5, WARN item 22]: `mulai` seconds from beat start in [0, `durasi_detik`), entries ordered by `mulai`; `target` what it acts on; `redup[]` names dimmed (`[]` = none, explicit); `keadaan_akhir` state left behind. Motion mode is derived from `jenis` by the checker (stepped: route-draw/arrow-grow/leader-grow/highlight/dim/container-fill/label-stagger/pin-drop/contact-pop/hatch-grow/counter + engine arsir-tumbuh/dim-wilayah/border-chase/rute-draw-on/panah-lengkung/pin-spring/leader-line/data-sheet; kontinu: wash-reveal/border-morph/merge/trail-fade + engine belah-wilayah/gabung-wilayah/wash-menyebar/jejak-memudar/kamera-drift/momentum-handoff — the 16 `efek_beat.JENIS` names are the same vocabulary, sync-probed lane D2), never typed — a typed `mode_gerak` disagreeing with the derived mode WARNs, an unlisted `jenis` is NOT MEASURED |
| `teks_layar[]` | English viewer text only; no codes/status |
| `catatan` | production notes, codes, verification status |
| `inventaris_aset` | [LOCKED Skipper 2026-12-27 14:19] per-beat inventory of **every** raw-asset category: object keyed by category folder name under `03-raw-asset` (checker reads the real `SKILL.md` folders at check time — 18 at 2026-12-27, new folder auto-required, unknown/stale category FAILs), each `{status: dipakai, ref}` with a specific asset/ref (string or list) or `{status: tidak-dipakai, alasan}` with a non-empty reason (short is fine, absent is not). Missing/empty inventory, a missing category, dipakai without ref, or tidak-dipakai without alasan FAILs at every stage. Dipakai entries also carry the machine fields of the raw-asset inventory schema (canonical home `03-raw-asset/asset-manifest-contract.md` "Skema inventaris per beat"): `trigger`, `ukuran` ([w,h] px or text), `wash_state: wash|non-wash|tidak-relevan`, `palet`, and on map beats `zoom_frame_km` numerik km equal to beat `frame_km` (missing FAIL render, WARN sheet). `environment` dipakai must declare `palet: palet-v4` and `wash_state` matching `mask[]`. Cross-checked against beat content (peran/pasukan/furniture/simbol may not contradict tidak-dipakai; furniture `legend` mewajibkan inventaris `environment` dipakai+ref aset legend — pindah dari typography vonis Skipper 2026-12-28 18:31 "Pindahkan legend ke environment"; kontinu map beat environment entry carries `sublayer{kota,label,jalan}` each dipakai+ref/tidak-dipakai+alasan, furniture road/label/city-pin forces jalan/label/kota dipakai (§1G/§1H); `pin-api` dipakai FAILs, api dihapus; `footage-finder` dipakai FAILs — data saja daftar calon+bukti lisensi, tidak diterapkan langsung ke video, still terpilih lewat `still` dipakai+ref, vonis Skipper 2026-12-28 19:09). G-SHOT bukti binds the category list. Example: `result/shot-manifest/20261228-...-prolog-contoh-inventaris-v3.0.0.json` (v2.0.0/v1.0.0 bentuk lama) |
| Flag anakronistik | Beat bertahun <=1264 di episode mana pun (beat tanpa tahun: bila rentang `tahun_episode`/data episode berakhir <=1264) tidak mereferensi flag negara modern/formable: satu rumah `03-raw-asset/flag/creator/flag-rules.md` + `flag_periode.py`, FAIL gate 04 + 08 |

## Skema kanonik 04–08 (review Opus P0-5/P0-7, 2026-12-28)

Satu skema untuk shot-plan 04 dan QC 08; bagian ini rumah
tertulisnya, definisi ceknya satu modul bersama
`03-raw-asset/environment/creator/scripts/model_30s.py`
(`cek_model_30s_beat`, `cek_kartu_subtitle`,
`persen_environment_overlay`, `cek_banner_dua_layer`,
`merah_rgb`) yang dipanggil `shotplan_check.py` (04) dan
`gate_aturan.py` (08) — bukan salinan per gate. Plan yang
lolos 04 tidak boleh gagal 08 hanya karena nama field.

| Hal | Kanonik | Deprecated (diterima, ditandai) |
|---|---|---|
| Penanda zoom | `zoom.jenis: kontinu\|war\|micro` (08 membaca `level` setara; `world` = ujung zoom kontinu, bukan kategori frame) | `level: region\|tactical` superseded, FAIL |
| Model 30s §1O | Beat **kontinu** wajib `model_acuan: "prolog-30s-manual"` + `deklarasi_model_30s{...}` lengkap; hilang/tidak lengkap FAIL di 04 dan 08. Beat **war/micro tanpa deklarasi 30s lolos** gate model 30s (road dilarang §1G, base generatif — deklarasi 30s di sana hanya bisa palsu); aturan war/micro lain tetap berlaku | — |
| Environment ≤5% | `environment_overlay{frame_px:[W,H], bbox_terburuk:[{jenis,bbox_px:[x0,y0,x1,y1]}]}`; checker menghitung persennya (jumlah luas bbox frame terburuk / luas frame, tumpang-tindih dobel) | `environment_persen` (dan `environment_pct`/`persen_environment`/`environment_screen_pct`, `inventaris_aset.environment.persen`) angka jadi: 08 menerimanya sebagai cadangan, 04 WARN dan tetap mewajibkan overlay; dinyatakan bersama overlay tetapi beda >0,1 poin FAIL |
| Banner dua layer | `pasukan[].banner{bentuk, warna_kain, tekstur, layer1_ref, layer2_ref, coa_centered, margin_px, coa_id, checklist_coa, sumber_coa: coa|flag}` (sumber_coa vonis 2026-12-28 17:26 "Betulkan": kategori bahan sumber coa/flag wajib dipakai di inventaris beat) + `pasukan[].unit_id` + `pasukan[].negara`; banner tampil (furniture `banner` / `wujud: banner`) tanpa deklarasi ini FAIL di 04 dan 08. Aturan banner-CoA-konsistensi [TERKUNCI Skipper 2026-12-28 16:44 WIB persis: "Aturannya juga. Penggunaan banner type harus udah checklist dengan COA nya dan pastikan unit dengan bannernya konsisten sepanjang episode. Dan harus berbeda antara unit 1 dan lainnya. Jkka ada 2 unit dari negara atau vassal yang sama pastikan colour benderanya sama namun logonya beda"]: checklist CoA wajib (`coa_id` + `checklist_coa: true`), unit sama banner konsisten sepanjang episode, banner antar-unit berbeda, negara/vassal sama warna bendera sama logo beda — pelanggaran FAIL gate 04 lintas-beat | Field atas `banner[].layer1`/`layer2` (+`coa_centered`, `margin_px`): 08 menerimanya, 04 WARN; isinya tetap dicek |
| Subtitle | `subtitle_kartu[]{teks, mulai_detik, selesai_detik}` kartu detik tetap: **boleh banyak asal satu pada satu waktu** (interval tidak tumpang tindih, kartu berganti di dalam beat sah); `furniture_tunggal{subtitle:1}` berarti satu tampil pada satu waktu, bukan satu kartu per beat. Fill kanonik bersarang `deklarasi_warna.subtitle_fill` | `subtitle`/`subtitle_teks`/`teks_subtitle` daftar kartu berwaktu sama diceknya; daftar string >1 tanpa waktu FAIL (tidak membuktikan satu-pada-satu-waktu); `subtitle_fill` lepas alias lama. **Pemilik burn-in subtitle = assembly 07** [LOCKED Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu"]: header `subtitle_dibakar_di: "07-assembly"`, segmen 05 `subtitle_terbakar: false` kecuali `mode_uji: true` (pratinjau UJI) |
| Ambang merah chip | Satu konstanta checker `model_30s.AMBANG_MERAH_*` (R≥120, selisih ≥50) dipakai 04 dan 08; angka checker, bukan angka Skipper | — |

Lima vonis terkunci Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu" dan
ditegakkan gate 04: (1) `fps` episode 2+ = 24
(`model_30s.FPS_KANONIK`); (2) `jalur_renderer` episode 2+
= `"render_frame_peta.py"`, engine v1 riwayat/episode 1
saja; (3) `subtitle_dibakar_di: "07-assembly"`, segmen 05
`subtitle_terbakar: false` kecuali `mode_uji: true`;
(4) wash hilang dihitung sejak wash penuh
(`penuh_detik`/`hilang_mulai_detik` di deklarasi wash);
(5) `status_kunci{mask: "TEST", banner: "UJI"}` — set
file banner dua layer UJI dan mask wilayah TEST, keduanya
belum dikunci (struktur deklarasinya yang wajib, bukan
kunci asetnya), klaim terkunci untuk keduanya FAIL.
Plain tier bukan permintaan Skipper.

Map beats (`peran: peta`) additionally: `zoom{jenis: kontinu|war|micro, dari, ke,
dari_km, ke_km, gerak: zoom-in|zoom-out|pan|tahan, kata_pemicu}`
(`kata_pemicu` mandatory except `gerak: tahan` — camera holds, no
landing word [2026-12-26 Opus A2], and requires `dari == ke` (a
hold does not move); a declared trigger must be a word/phrase in
the beat VO), `pusat`, `alasan_zoom`, `durasi_detik`, and
`alasan_peta_lama` when the longest empty gap (below) runs over
6 s. `zoom.jenis: region|tactical` is invalid — superseded
categories. War = 350 km, micro = 20 km frame.

- `frame_km` [LOCKED Skipper 2026-12-27, lane A rescan P0-10]:
  wajib numerik satuan km tiap beat peta = lebar frame akhir
  (ke). `zoom.dari_km`/`zoom.ke_km` wajib numerik km (dari/ke
  rasio tanpa satuan tidak menggantikan), `frame_km == ke_km`,
  `kanvas{id, frame_km}` bila disebut wajib sama, zoom-in
  `ke_km < dari_km`, zoom-out `ke_km > dari_km`, tahan sama.
  Kosong/bukan angka FAIL render (WARN sheet), beda FAIL.
- Field peta sejak 2026-12-29 [TEST], aturannya di environment-rules
  "Cek fakta peta dan label alam":
  `tanggal_cerita` "YYYY-MM" atau "YYYY-MM-DD" (wajib bila penguasa
  kota berganti di tahun beat itu); `mask_ref[].gabung[{negara, tahun,
  alasan}]` (wilayah yang sudah direbut ikut diwarnai);
  `sungai_sorot[{sungai, kata_pemicu, durasi_detik}]` (sungai menyala
  walau namanya tidak disebut); `sungai_padam[{sungai, kata_pemicu}]`
  [UJI] (nyalanya hilang di kata yang membantah); `event_negara[]` (wash untuk peristiwa
  tanpa nama pihak di VO); `deklarasi_warna.wash[].kata_pemicu_hilang`
  (wash dan banner pihak itu padam di kata ini);
  `labels[]/pin[].tampil_sejak_span`; `vo_potongan: true` (satu baris VO
  dibagi dua beat).
- `landmark_terrain[]` [LOCKED Skipper 2026-12-27]: ≥1 entri
  `{jenis: pegunungan|laut|sungai|danau|pantai, nama, cara_baca}`
  per beat peta/level zoom, nama geografi nyata; jangkar terrain
  wajib ada di daftar; berlabel butuh label furniture. Kosong
  FAIL render.
- `environment_overlay{frame_px:[W,H], bbox_terburuk:[{jenis,
  bbox_px:[x0,y0,x1,y1]}]}` [environment ≤5%, definisi ukur lane
  A rescan P0-11]: pembilang jumlah luas bbox overlay
  environment (inset/legend/kompas/terrain-dressing) di frame
  terburuk, penyebut luas frame, overlap dihitung dobel;
  checker menghitung (satu definisi bersama gate 08, skema
  kanonik 04–08 di atas), >5% FAIL, kosong FAIL render,
  `[]` = 0%. `environment_persen` deprecated, lihat tabel
  kanonik.
- `tahun_layar` (int, wajib bila furniture `tahun`) +
  `deklarasi_warna{subtitle_fill:[r,g,b], tahun_berubah:bool,
  tahun_fill:[r,g,b]|null, wash:[{negara,rgb,model,tint,border,garis_temu,reveal,giliran,hilang_setelah_detik,penuh_detik,hilang_mulai_detik}]}` (reveal sesudah-kamera-settle, giliran bergantian-sesuai-vo, hilang_setelah_detik 2-5; level dunia tint saja tanpa border (border/garis_temu tanpa-border-tint-saja)). Wash hilang dihitung sejak wash penuh [LOCKED Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu"]: `penuh_detik` = detik wash mencapai penuh, `hilang_mulai_detik` wajib >= `penuh_detik` + 2 detik durasi tampil minimum (2 detik = batas bawah `hilang_setelah_detik` 2-5 yang sudah ada, operasionalisasi checker `wash_warna.WASH_HILANG_SETELAH_DETIK_MIN`, bukan angka Skipper) dan `hilang_mulai_detik - penuh_detik == hilang_setelah_detik` (satu timing sejak penuh); hilang sebelum itu FAIL:
  wash wajib bila beat peta punya wash/mask, satu entri per
  negara mask; kosong/bukan rgb/ΔE CIE76 pigmen < 35 terhadap
  ramp darat/sea/inti sungai palet v4 FAIL (environment §1M
  [LOCKED Skipper 2026-12-27 15:55], satu definisi di
  wash_warna.py dipakai gate 04 + 08; ambang operasionalisasi
  checker, pigmen deklarasi bukan tint 0,20 opsi C).
  subtitle_fill wajib light bila
  furniture subtitle tampil (hitam/gelap FAIL); tahun merah
  hanya saat tahun berganti dari beat sebelumnya (tampil
  pertama = berganti): berganti wajib tahun_fill merah (blip
  0,6 detik §1O), tetap tahun_fill parchment/null (merah tetap
  FAIL); deklarasi berubah salah FAIL. Ambang warna =
  operasionalisasi checker, bukan angka Skipper (shot-rules
  Prolog section).

Map beats also carry, checked by G-SHOT item 23:

- `jangkar_lokasi{nama, jenis, cara_baca}` [LOCKED environment §1B
  2026-12-26 13:48; missing/empty/invalid FAILs]: `jenis` in
  `laut|sungai|pegunungan|danau|garis-pantai|kota-berlabel|wilayah-berlabel|inset`,
  `cara_baca` in `berlabel|bentuk` (`kota-berlabel`,
  `wilayah-berlabel`, `inset` require `berlabel` — the label/inset
  is the anchor). `nama` must be a real geographic name (no
  `-`/placeholder); a labelled city/territory anchor needs its
  label declared (`label-kota`/`label-wilayah` in `furniture[]`,
  or `label_baca`/`teks_layar` naming it); sungai/laut/danau/
  pegunungan anchors read `berlabel` likewise need
  `label-sungai`/`label-laut`/`label-danau`/`label-pegunungan`
  (lane D2); an inset anchor needs a declared temporary inset in
  `furniture[]`.
- `furniture[]` [behaviour LOCKED environment §1A 2026-12-26 13:46;
  gate tightened 2026-12-26 Opus pre-render review, Skipper
  approved]: entries are names from
  `banner|banner-nama|pasukan|shield|inset|legend|kompas|label-wilayah|label-kota|label-sungai|label-laut|label-danau|label-pegunungan|tahun|kartu-tanggal|subtitle|border|contact|city-pin`,
  or `{jenis, sifat: sementara|permanen}` (inset/legend must use
  this form). Undeclared on a map beat HELDs at render (WARN at
  sheet); non-list/bad entry and unknown names FAIL; `scale-bar`
  FAILs (removed, Skipper 2026-12-26 "scale ga perlu"). FAILs:
  banner on war/micro or non-map, banner together with troop block
  (`furniture` pasukan or beat `pasukan[]`), pasukan/shield
  furniture outside war/micro, inset outside war/micro (a declared
  temporary inset as the §1B anchor passes also on kontinu),
  inset/legend without `sifat`, permanent inset/legend (legend
  permanent on kontinu included), kompas on war/micro or non-map
  (world zoom only, then fade; sketch compass locked 2026-12-26),
  contact outside war/micro, `kartu-tanggal` outside war/micro,
  `tahun` on war/micro. Furniture is matched to beat content
  (lane D2): `banner` cloth (kontinu unit marker) needs
  `pasukan[]` and never coexists with troop-block furniture;
  `banner-nama` (name plaque) needs a name text; `shield` (leader
  CoA, war/micro) needs `pasukan[]`; `pasukan[]` kontinu without
  banner cloth, war/micro without pasukan+shield furniture,
  `kontak` without a positioned `simbol` contact entry (or the
  reverse; `contact` furniture alone is not enough), and
  `furniture: []` on a map beat (subtitle+border §1A) FAIL.
  Singleton furniture (inset/legend/kompas/tahun/kartu-tanggal/
  subtitle/border) declared twice, or any kind with conflicting
  `sifat`, FAILs. Numeric zoom bands stay [TEST] in §1A.
  `furniture[]` may be declared on non-map beats, checked the same.
- `negara_vo[]` + `mask[]` [LOCKED environment §1D mask gate]:
  polities named in this beat's VO, and polities whose
  wash/border/label is drawn. Mask outside `negara_vo` FAILs
  (`tier_render.check_mask_gate`, alias table there: 18 locked
  Baghdad parties + ayyubid/france [TEST pending Skipper, lane
  D2]; ambiguous bare words like "song"/"latin" are not VO
  evidence); mask drawn without `negara_vo` FAILs; either field
  missing HELDs at render (WARN sheet); a `negara_vo` entry the
  alias table cannot evidence in the beat VO FAILs (lane D2 — it
  was WARN, which let a planner assertion pass). Unknown polity
  and duplicate entries FAIL.
- `jenis_base: komposit|polos` [LOCKED environment §1D]: on
  continuous-zoom beats, from the beat or the asset-manifest entry
  (manifest wins; known locked world PNGs are komposit, declaring
  them polos FAILs). `polos` needs asset-manifest evidence — a
  beat declaration alone FAILs when an asset manifest was supplied
  (lane D2). Composite HELDs a zoom sheet and FAILs render;
  undeclared HELDs at render. Plain base: panel DEM polos ADA, status UJI (03 environment MANIFEST; teks
  "BELUM ADA" SUPERSEDED); the gate never reads the [LOCKED] composite PNG as a
  render base.

Geometri renderer sekuens (paket 1 Lane B, 2026-12-28,
rencana komponen B): beat peta kontinu wajib membawa
geometri yang selama ini tidak bisa dihitung adapter dari
plan — `05-video-creator/motion/creator/scripts/
plan_ke_beat.py` mengubahnya jadi beat JSON
`render_frame_peta.py` (`sekuens{panel,areas,labels,pin,
jalan,chip,subtitle,zoom,durasi_detik}`), dan gate 04
memvalidasi field ini (`check_geometri_renderer`) supaya
adapter bukan gate bayangan. Kosong = FAIL render / WARN
sheet; bentuk salah FAIL semua stage. Contoh:
`result/shot-manifest/20261228-...-prolog-contoh-
inventaris-v3.0.0.json` (v2.0.0 bentuk sebelum geometri;
v3 memakai fixture dummy panel/mask, mode_uji, HELD FINAL
— bukan panel produksi; panel DEM
Lane A kini ADA berstatus UJI di 03 environment MANIFEST).

- `panel[]{base_ref, bbox, span_deg, frame_km,
  anchor_lonlat}` panel langkah zoom kontinu (≥2 untuk
  zoom-in/out/pan): `base_ref` id manifest 03 (path base
  tidak dikarang adapter; entri `jenis_base: polos` +
  sha256 adalah bukti polos §1D, komposit/plain-tier
  ditolak), `bbox [lon0,lat0,lon1,lat1]` georeferensi
  panel, `span_deg` = lebar bbox (span dari bbox, tidak
  ada rumus sah frame_km→span), `frame_km` panel pertama
  = `zoom.dari_km` dan panel terakhir = `zoom.ke_km`,
  span mengecil pada zoom-in / membesar pada zoom-out,
  `anchor_lonlat [lon,lat]` jangkar zoom di dalam bbox
  (nama `pusat` saja tidak cukup; adapter menghitung
  `anchor_xy` Mercator). Pengecualian sempit leg world
  §1O vonis 15 [LOCKED Skipper 2026-12-27 19:58]: `panel[0]`
  nominal dunia `frame_km>=8000` boleh base komposit world
  terkunci NE+SR grade v4 bila `deklarasi_model_30s.
  base_zoom_leg` persis `ne-sr-grade-v4-world-ke-menengah-
  syarat-1o` dan panel akhir menengah/dekat DEM `polos`;
  gate 04 + adapter menolak komposit di panel lain/flash
  (diimplementasikan integrasi paket 1 2026-12-28).
  **Definisi frame_km disamakan
  integrasi paket 1 2026-12-28:** `frame_km` beat dan
  `panel[].frame_km` = **nominal zoom beat** (`panel[0] ==
  dari_km`, `panel[-1] == ke_km == frame_km` beat; contoh
  span 24° → nominal 2000, span 12° → nominal 800), sedangkan
  lebar geografis panel aset dicatat meta panel + MANIFEST
  03 sebagai **`frame_km_panel = span_deg × 93`** (span 24°
  → 2232, span 12° → 1116) bersama `span_deg`. Dua besaran
  beda, tidak saling menggantikan; `panel[].frame_km_panel`
  opsional di plan, bila dinyatakan checker mewajibkan
  `== span_deg × 93`. Checker `panel[-1].frame_km == ke_km`
  tetap.
- `zoom.mulai_detik` + `zoom.durasi_detik` timing zoom
  detik dari awal beat, `mulai+durasi ≤ durasi_detik`
  beat. Beat kontinu `gerak: tahan` = peta diam
  (keputusan Skipper 2026-12-29 10:37 WIB): tepat satu
  `panel[]`, tanpa timing zoom; label, wash, dan chip
  tetap berjalan. Base komposit tetap HELD.
- `zoom.skala_akhir` (war/micro, 1.0-1.10, bawaan 1.04
  [UJI]): beat war/micro jadi segmen video dengan kamera
  zoom pelan sepanjang beat; `durasi_detik` wajib.
- `labels[]{kelas, teks, lonlat, offset_xy?, set?,
  sudut?, sudut_tactical?, tinggi?, tinggi_tactical?,
  offset_xy_tactical?}`, `pin[]{aset_ref, lonlat, tinggi,
  kelas?, set?, tinggi_tactical?}`, `jalan{aset_ref, bbox,
  set?}|null` — atau satu `dataset_geometri_ref` (id
  manifest 03; isi dataset inline `dataset{labels,pin,
  jalan}` di entri manifest atau file JSON asetnya;
  inline+dataset dobel FAIL). `kelas` label kosakata ramp
  renderer `negara|geografi|pegunungan|laut|danau|sungai|
  kota-penting|kota-cerita|kota-tambahan|jalan` —
  `kelas: wilayah` FAIL (KeyError renderer, jebakan
  contoh v2; pakai `negara`), pin `xy` mentah tanpa
  `lonlat` FAIL (posisi `xy_panel` dihitung adapter dari
  lonlat+bbox panel, Mercator). `set:
  region|tactical|bersama`. Furniture `city-pin` mewajibkan
  `pin[]`, furniture `road` mewajibkan `jalan` ber-bbox
  (di-warp per frame, tidak ditempel statis). Label
  <12 pada `frame_km<8000` FAIL render sebelum render
  (kepadatan kaya-30s §1O; label tergambar tetap dicek
  renderer, deklarasi saja tidak cukup), kecuali beat
  ber-`data_blok.label_alam: true` (isi ditentukan kota yang
  terbukti ada). Field lama
  `label_renderer_contoh` superseded bentuk ini (WARN).
- `mask_ref[]{negara, ref, tahun, kata_pemicu_wash,
  mask_panel_ref?}` satu entri per negara `mask[]`: `ref`
  id manifest 03 file mask, `tahun` int snapshot mask,
  `kata_pemicu_wash` kata/frasa di VO beat (adapter
  menghitung `disebut_vo_detik` dari kata_ts VO 02, dihitung sejak
  suara mulai di beat (`vo_mulai_detik`, atau kartu subtitle pertama);
  `ts_sumber: estimated` dinyatakan; tanpa kata_ts dari kartu
  subtitle),
  `mask_panel_ref` opsional list sepanjang `panel[]`
  (`null` = panel tanpa mask). Entri 03 tiap mask wajib
  `proyeksi: mercator` + `bbox`; bbox mask boleh beda dari
  bbox panel (di-warp), asal menutup wilayahnya di panel itu. Warna/`hilang_setelah_
  detik` tetap dari `deklarasi_warna.wash` per negara.
- `pasukan[].posisi{lonlat, tinggi}` posisi pasukan/
  banner (tinggi px layar wajib sekuens kontinu maupun
  still; posisi/ukuran tidak dikarang adapter). Banner
  kain sekuens kontinu digambar grammar per frame
  (tersambung lane B 2026-12-28, review Sonnet B1;
  sebelumnya NOT MEASURED): adapter `plan_ke_beat`
  meneruskan `sekuens.banner[]` (layer1/layer2 hasil
  rename `layer*_ref`, xy_panel per panel dari lonlat,
  status UJI, checklist CoA + sumber_coa wajib),
  renderer `grammar_temporal_30s` menggambarnya di
  layer troop-banner §1N dengan jangkar tengah-bawah
  sprite pada titik posisi/ujung jejak.
- `pasukan[].jejak{dari{jenis,nama,lonlat}, ke{jenis,nama,lonlat},
  kata_pemicu, warna_rgb, durasi_detik?}` [TERKUNCI Skipper
  2026-12-28 16:42 WIB "Nice kunci", klip contoh sha 608daf71;
  vonis asal 16:32 WIB]: banner kain world map zoom menandai unit
  pasukan/leader yang akan bertindak terhadap wilayah lain, dengan
  animasi jejak garis bulat-bulat (dotted) dari asal ke tujuan.
  `jenis` hanya `kota-utama` (kota utama ke kota utama) atau
  `wilayah-naskah` (dari/ke wilayah spesifik yang disebutkan
  naskah; `nama` wajib muncul di VO beat). `lonlat` wajib, posisi
  tidak dikarang adapter. `kata_pemicu` wajib: adapter menghitung
  `mulai_detik` draw-on dari kata_ts VO (estimated dinyatakan),
  renderer menggambar bertahap selama `durasi_detik` jejak atau
  sampai akhir beat, banner mengikuti ujung, jejak bertahan
  sampai beat selesai. `warna_rgb` [r,g,b] warna pihak wajib
  (atau `deklarasi_warna.wash` pihak), tidak dikarang adapter/
  renderer. Jejak hanya pada `wujud: banner` beat peta kontinu;
  di war/micro/still FAIL (di sana troop + leader shield).
  Opsional: `henti` 0,3–1 (berhenti sebelum tujuan), `busur_balik`,
  `lengkung` 0,12–0,35, `laju: "rata"` (jalan terus, tolak >260 px/dtk).
  Wash: `deklarasi_warna.wash[].lanjutan {sisa 0,3–1, turun_detik}` =
  meneruskan wash beat sebelumnya, `penuh_detik` 0.
  Beat yang narasinya menggerakkan pasukan tanpa banner mengisi
  `alasan_tanpa_banner` (WARN bila kosong; aturan: banner-label-rules
  "Kapan banner kain dipakai").
  Tanpa `jejak` = banner tanpa garis, sah hanya bila unit belum
  bergerak di beat itu.
- `chip_tengah[]{detik, teks, tahun_berubah}` chip tahun
  berubah di tengah beat (detik urut naik di dalam beat);
  chip awal beat dihitung adapter dari `tahun_layar` +
  carry-forward antar-beat yang dinyatakan di report.
  Subtitle renderer dari `subtitle_kartu` + gap-fill kartu
  kosong pada jeda antar/sesudah kartu.
- Status aset geometri dibaca dari manifest 03, bukan
  deklarasi beat: mask TEST, banner UJI, dan panel uji
  **HELD apa adanya** di render (vonis 5 + panel belum
  vonis mata), tidak lolos FINAL dan tidak dapat bukti
  G-SHOT; header `mode_uji: true` membuat aset TEST/UJI
  HELD berlabel (pratinjau UJI), bukan PASS. Adapter mode
  final wajib bukti G-SHOT render hash-bound dan menolak
  beat beraset belum terkunci; mode uji mengeluarkan beat
  berlabel `mode_uji` + `asal_aset[]` per beat. Still non-fullscreen, dan beat data di luar varian `data_pakai.VARIAN`, bukan beat renderer ini (unmapped di report
  adapter, tidak dikarang); still `mode_still: fullscreen`, rel prolog, dan
  pembuka blok Rel Timeline (`rel_blok`) dipetakan adapter [vonis 2026-12-28
  20:27; teks lama "still unmapped, rel antarblok milik 07" SUPERSEDED].

Urutan prolog terkunci (lane REL, 2026-12-28; cacat bukti
prolog mulai langsung world): beat prolog pertama/peran
rel wajib membawa urutan terkunci Rel Thumbnail -> Rel
Timeline (tile prolog = world map, prolog+epilog di rel)
-> match-zoom tile prolog -> world non-wash -> zoom
kontinu beat berikutnya, sebagai field mesin:

- `urutan_prolog: ["rel-thumbnail", "rel-timeline",
  "match-zoom-tile-prolog", "world-non-wash"]` persis;
  hilang/tertukar FAIL gate 04 semua stage + adapter
  menolak beat rel tanpa urutan persis (bukan unmapped).
- `rel_prolog{thumbnail_ref, timeline_ref, world_ref,
  tile_prolog: "world-map", tile_rect_collage,
  map_rect_collage, fase[{nama, durasi_detik}]}`: tiga ref
  id manifest 03 (Baghdad: gabungan rel-thumbnail LOCKED,
  collage gabungan rel-timeline v1.6.0 (v1.5.0 SUPERSEDED, dihapus) status manifest
  test — model v7 LOCKED, render gabungan menunggu vonis,
  HELD mode uji/final ditolak — dan world palet v4
  LOCKED), rect dalam koordinat collage, `fase` urut
  persis `urutan_prolog` dan jumlah durasinya =
  `durasi_detik` beat (contoh P-R 1.5+1.5+3.2+0.8 = 7.0).
  `tile_prolog` selain `world-map` FAIL (tile prolog
  bukan still, Skipper 2026-12-27 14:19).
- `aset_ref` wajib memuat ketiga ref; inventaris
  `rel-thumbnail`/`rel-timeline`/`environment` dipakai
  ber-ref persis file itu (environment `wash_state:
  non-wash`, `palet: palet-v4`).
- Adapter memetakan jadi beat `{kode, urutan_prolog,
  rel_prolog{thumbnail, timeline, world, tile_prolog,
  tile_rect_collage, map_rect_collage, fase, subtitle,
  durasi_detik}}`; renderer `render_frame_peta.py`
  menghasilkan segmen mp4 1920x1080@24 bersih subtitle +
  tanpa label UJI terbakar (burn-in assembly 07),
  deklarasi memuat urutan/fase/aset/`subtitle_terbakar:
  false`/cue SFX momen match-zoom. Script lama
  `rel-timeline/creator/scripts/
  rel_timeline_zoom_ke_world.py` (hardcode path clone
  bersih/your_files + bakar subtitle/UJI/chip) bukti
  teknik kamera saja, bukan jalur produksi.
- Batas: gate memaksa skema ini pada beat prolog
  (blok prolog/kode P-R/bagian prolog) dan beat rel yang
  mendeklarasikannya; rel transisi antarblok tanpa
  deklarasi prolog tidak dipaksa urutan prolog di gate,
  tetapi adapter `plan_ke_beat` menolaknya (jalurnya
  assembly 07). Contoh: `result/shot-manifest/
  20261228-...-prolog-contoh-inventaris-v3.0.0.json`
  beat P-R.

Longest empty gap (jeda kosong terpanjang) [TEST 2026-12-26 Opus
A6, item 22]: generated by the checker from timed known internal
beats on map beats (head 0→first, interior, tail
last→`durasi_detik`), reported in seconds per beat/block, never
typed. >3 s WARNs, >6 s without `alasan_peta_lama` WARNs. Unknown
`efek.jenis`, efek/pop-up the sanctioned renderer does not draw
(`kemampuan_renderer.py`), and untimed acting troops do not fill the gap; a
troop party with numeric `mulai` counts. ("pop-up with `mulai` counts"
SUPERSEDED, shot-rules "Gate jujur".)

Every non-rel beat: `fungsi_kalimat` [TEST 2026-12-26 Opus A4,
item 24] in `di-mana-ke-mana|siapa|hubungan-keluarga|angka-diperselisihkan|sebab-akibat|dampak-manusia|peristiwa`,
checked against the visual-choice table in shot-rules (deviation
records `alasan_visual`); data beats also `keluarga_data` in
`tokoh|peristiwa|klaim-banding|relasi|rantai` (five families, 03
data-sheets). Missing/mismatch WARNs, never holds the gate.
[LOCKED Skipper 2026-12-28 18:13 WIB "Oke buat aturan. Jima nanti ada perlu data sheet. Bisa recrete baru dengan folder yang baru juga"] A data sheet
recreated in a new folder group (03 data-sheets, Skipper
verdict + CATALOG/rules/gate record) is referenced by the beat
in the data-sheets inventory (dipakai + ref to the new group);
a new `keluarga_data` value enters this contract in the same
package as the folder record.

Sync fields (one tolerance table per kind in shot-rules, item 17):
`lag_cut_detik` cut vs VO onset [TEST +0.3…+0.8 s, WARN];
effect/panel `lag_detik` entry vs trigger word [TEST −0.5…+0.6 s,
WARN], effect `konten_lag_detik` ≤1 s [TEST, WARN]; beat `lag_detik` is judged by the ST-37 row only
(−0.5…+1 s passes, >1 s or <−0.5 s FAILs [LOCKED still ST-37],
missing/non-numeric HELDs at render — never an INFO pass, and
never also WARNed by the efek/panel row). Data beats also carry
form vocabulary (lane D2): data/tokoh `kartu_tokoh_variasi:
panel-lengkung|sketsa-sepia` (data-sheets §9 locked variations)
and data/relasi `family_tree_model: lima-layer-base-parch`
(data-sheets §10); invalid or wrong-family values FAIL, missing
declaration WARNs NOT MEASURED. [LOCKED Skipper 2026-12-28
18:33 WIB "Iya boleh gitu. Lalu juga kartu tokoh selalu generate baru ketika tokoh berbeda namun konsisten di sepanhan video dengan kartu yang sama. Acuan qcnya adalah style dama dengan yang kita kunci. Begituoun dengan family tree"] Data/tokoh beat
also carries `tokoh_id`, `kartu_ref`, `pemakaian:
perkenalan-pertama|pengulangan` (tepat satu perkenalan-pertama
per tokoh), `acuan_qc_style` menunjuk style terkunci
data-sheets §9; data/relasi beat carries `silsilah_id`,
`tree_ref`, `alasan_pakai: silsilah-menentukan-keputusan`,
`acuan_qc_style` §10. Tokoh/silsilah sama wajib kartu/tree
sama sepanjang video, tokoh/silsilah berbeda wajib kartu/tree
baru; gate data-sheets FAIL pelanggaran (rules §11).
Filler: `creator/scripts/isi_field_shotplan.py` derives derivable
fields from data already in the manifest (fungsi/keluarga,
negara_vo alias scan, jangkar from pusat+label, jenis_base from
asset manifest) and reports the rest BELUM TERISI; timing fields
are never invented.

Still beats: `still{file, asal_popup}`. Asset status class is read
from the stage-03 asset manifest list for the beat's `aset_ref`,
never from a status typed into the beat: render requires `locked`;
`withdrawn`/`superseded` fail at any stage, `candidate`/`TEST` fail
at render, `UNSELECTED` is HELD at sheet stage (selection pending
Skipper) and fails at render; `episode-material` (materi per
episode, 03 contract) warns at sheet — not HELD — and fails at
render without locked/QC-pass recorded; unclassified fails NOT
MEASURED. `vonis_fullscreen` when a pop-up-origin asset is used
fullscreen [TEST: missing verdict WARNs, does not hold the gate].
Pop-ups live on map beats only [TEST: WARN]: `popup{aset_ref, kata_pemicu}`.
Every beat: `durasi_detik` > 0, `fallback` integer 0, optional
`jeda[]{jenis, detik, sumber}` (VO gaps owned by stage 02, referenced
not re-owned), `lag_detik`, `tag` (VO line tag). Rel beats:
`hening_detik` only for codes in header `jn_hening[]`.
Images: `gambar[]{aset_ref, sha256, potong_kata}`; duplicate sha256
across beats fails without `echo_of` (declared prologue echo).
Multi-image units carry `potong_kata` (a word in the beat VO)
[TEST: missing or non-VO `potong_kata` WARNs, does not hold the
gate until Skipper locks it].
Field mapping to 07/08: `kode`→`id`, `vo`→`teks_kanon`,
`fallback`→`fallback_tier` (0 = no fallback).

Troop beats: `pasukan[]{pihak, pemimpin, unit, aksi, kata_pemicu,
mulai, selesai, gerak|kontak, wujud, varian, induk, label_asal,
warna, posisi{lonlat, tinggi?}, banner{bentuk, warna_kain,
tekstur, layer1_ref, layer2_ref, coa_centered, margin_px}}`
(posisi paket 1 Lane B, lihat geometri renderer di atas) — a listed party
with neither motion nor contact that beat must not be drawn or
legended; the gate fails it so the plan removes it.
Representation follows zoom (§1A): `wujud: banner` cloth marks
the acting unit at kontinu (banner cloth + `pasukan[]` passes;
FAIL is only banner meeting the `wujud: blok` form), `wujud:
blok` + leader shield at war/micro, `wujud: kapal` for a fleet
unit; `varian: infanteri|leader|cav|arch|vassal` (vassal blok
needs `label_asal` and a colour differing from `warna_induk`;
vassal banner on kontinu is [TEST pending Skipper] WARN).
`banner.bentuk: swallowtail|shield|membulat|lancip-v|hravenian`;
banner dua layer (struktur deklarasi wajib, skema kanonik
04–08 di atas; set file banner `status_kunci: "UJI"` belum
dikunci [LOCKED Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu"], klaim terkunci FAIL): layer1_ref + layer2_ref wajib file
result banner-label terpisah, coa_centered:true,
margin_px>=8 — hilang = FAIL gate 04 dan 08.
form+cloth colour stay fixed per party per episode (change
WARNs [TEST]). Missing `wujud`/`varian`/`banner{}` WARNs NOT
MEASURED — FAIL only enforces [LOCKED] rules (lane A).

Lane A fields (raw-asset kapan-pakai, Opus 2026-12-26 23:05):
- `simbol[]{jenis, pihak, di, kata_pemicu, mulai, selesai,
  skematik, lonlat, tinggi, aset_ref}` — `jenis:
  panah-serang|panah-flank|panah-mundur|panah-rout|
  panah-tembakan|kapal|ponton|tanggul|mesin-kepung|ford|
  contact|pin-besar|pin-sedang|pin-kecil`. Unknown jenis
  FAILs. Api dihapus semua termasuk Baghdad [LOCKED Skipper
  2026-12-27]: furniture `pin-api`, simbol `api`, and efek
  `api-berdenyut` FAIL unconditionally — a city pin beside them
  does not save them; they are not contract vocabulary.
  Kepung ponton/tanggul/mesin-kepung [vonis Skipper
  2026-12-28 19:26 WIB "Aturan pakainya terapkan ke
  renderer", satu definisi `03-raw-asset/kepung/creator/
  scripts/kepung_pakai.py` gate 04 + adapter + renderer]:
  war/micro saja, `kata_pemicu` semantik aksinya wajib di VO
  (ponton=jembatan perahu/ponton/bridge of boats/boat
  bridge, tanggul=tanggul/pekerjaan tanah/earthwork/ramp/
  dike, mesin-kepung=trebuchet/katapel/catapult/mesin
  kepung/siege engine; kata generik dikepung/besieged/
  crossed saja FAILs), `lonlat` sah, `tinggi`>0, `aset_ref`
  file terkunci persis jenisnya
  (`20261226-umum-kepung-<jenis>-alpha.png`). Adapter
  memetakannya ke beat still `kepung[]{jenis,aset,aset_ref,
  xy,tinggi,kata_pemicu,vo,zoom_jenis}` + asal_aset; beat
  kontinu ber-simbol kepung ditolak jelas.
  Mesin-kepung boleh ber-`kata_pemicu` pengepungan ("siege") bila punya
  `sumber {kota, tahun, rujukan, kutipan}` dan beat-nya punya
  `kepung.kota`; di beat bergerak ditambah `muncul {kata, geser}` dan
  opsional `lempar [{ke_lonlat, mulai, lama}]` (kepung-rules). Panah on
  prolog/rel FAILs, on kontinu WARNs [TEST].
  Contact [vonis Skipper 2026-12-28 20:07 WIB persis: "Oke. Minya sonnet terapkan ini dan saran penerapan flag", satu definisi
  `03-raw-asset/panah-contact/creator/scripts/contact_pakai.py`]:
  `{jenis: contact, lonlat (PUSAT tanda), pihak: [A, B],
  kata_pemicu, aset_ref, tinggi? (default 72 [TEST]),
  skematik?}`; war/micro saja (kontinu/Rel/non-peta FAIL);
  `kontak: true` <-> entri contact; `kata_pemicu` di VO memuat
  clashed/clashes/met/meets/fought/stormed/won/attacked (dua yang
  terakhir hanya untuk pertempuran yang terjadi); kedua pihak ada di
  `pasukan[]`; aset hanya
  `20261226-umum-panah-contact-pedang-silang-alpha.png`.
  Adapter -> beat still `kontak: true` + `kontak_tanda[]{aset,
  aset_ref,xy,lonlat,tinggi,pihak,kata_pemicu,vo,schematic,
  zoom_jenis}`. `ford`/neutral-march/flood assets are BELUM ADA —
  ford schematic + `skematik: true` tercatat belum ada only
  until Skipper verdicts a form; ford claiming a locked
  kepung asset/`status_kunci` terkunci FAILs, and the
  renderer never draws ford.
- `identitas_pihak[]{pihak, cara, alasan}` — `cara:
  label-wilayah|banner-nama|label-pasukan|popup|kartu-tokoh`.
  Banner-nama introduces/re-anchors a party (record `alasan` for
  re-anchoring) and never sits beside that party's banner cloth;
  two map names (`label-wilayah` + `banner-nama`) for one party
  FAIL. A `negara_vo` party without an entry WARNs.
- `kredit_game: ck3|eu4|keduanya|tidak` — mandatory when
  shield/banner/banner-nama furniture shows CoA/flag-derived art
  (both credits locked); missing/`tidak` then FAILs.
- `rute_aset: pakai-ulang|tumpuk-kode|render-data|generate|
  cari-footage|belum-ada` — `belum-ada` without `celah_aset`
  FAILs; missing WARNs.
- `kartu{varian, border, peletakan, model}` — `model`
  `kartu-layar-penuh` (bawaan); model kedua ditulis sebagai
  `kartu_peta`, lihat bawah; `varian: tokoh-a|
  tokoh-b|tree|rantai|scroll|quote` (`t3|p3|a3` dihapus
  2026-12-28, jangan dipakai); scroll border never the
  same two in a row (FAIL, data-sheets scroll locked);
  `deskripsi{teks, sumber[]}` wajib untuk scroll (data-sheets §6);
  tokoh-a/b
  must agree with `kartu_tokoh_variasi`. Data beat without
  `kartu{}` WARNs.
- `kartu.transisi{nama, gelar, nama_detik, vo_selesai_detik, bidik}`
  [UJI] di beat data/tokoh: kartu layar penuh bertransisi. `nama`
  kosong bila kartunya sudah memuat nama besar. `bidik` = bagian kartu
  (0..1) di tepi atas layar saat kartu dekat, lalu di akhir beat.
  Kepala tokoh harus utuh di kedua ujungnya; lihat frame terakhirnya.
  Tanpa `transisi`, gerak lama (turun ke plakat nama) tetap berlaku.
  Kartu 16:9: `bentuk: mendatar`, `nama` dan `gelar` kosong,
  `deskripsi_detik[]` satu angka tiap baris deskripsi di gambarnya, dan
  `bidik` = [x, y] titik tetap kamera (0..1) di dekat tokohnya.
- `kartu_peta{model: kartu-di-peta, tokoh_id, kartu_ref, potong, nama,
  gelar, nama_detik, kota, kota_detik, vo_selesai_detik}` [UJI] di beat
  peta zoom kontinu. `potong` [x0,y0,x1,y1] bagian gambar 0..1 untuk
  bingkai lonjong; tanpa `potong` kartunya tegak utuh, `nama` dan
  `gelar` kosong, dan letak pelatnya dari MANIFEST `kotak_kartu`. `kota`
  harus tampil di peta itu. `kartu_ref` kosong wajib `celah_aset`.
- Semua `*_detik` di dua field ini adalah detik beat saat kata itu
  mulai diucapkan: `subtitle_kartu[0].mulai_detik` (awal rekaman di
  beat) + `mulai_s` kata itu di `kata_ts` vo-manifest; jangan ditebak
  dari jumlah huruf. Contoh terpakai: plan blok05 v1.6.0.
- Blok pasukan war/micro (`pasukan[].wujud: blok`): `varian`,
  `posisi.lonlat`, dan `warna_rgb` (atau wash pihak itu) wajib;
  vassal wajib `label_asal`. Legend: `environment-rules` §1A.
  Blok yang masuk ke tempatnya: `posisi.dari_lonlat` dan `masuk
  {mulai_detik, selesai_detik}`; wajib untuk `mengepung: true`.
- Gerak peta (war/micro, opsional; kapan dipakai: troop-rules "Gerak
  peta"). Detik boleh angka atau `{"kata": "attacked", "geser": -0.3}`
  yang dihitung dari rekaman.
  - `pasukan[].langkah[]`: `ke_lonlat`, `lewat [lonlat | "nama
    gerbang"]`, dua dari `mulai|tiba|lama`, `gerak
    maju|memutar|mundur|lari`, `kata_pemicu`, `panah`, `menyeberang`,
    `siap_di_kata`. Pasukannya wajib `unit_id`, `posisi.dari_lonlat`,
    `posisi.lonlat` = tujuan langkah terakhir, `sumber`, `skematik`
    (false wajib `sumber_rute`). Tidak bersama `masuk`.
  - `pasukan[].hadap: "kota" | "jalur" | unit_id | [lon, lat]`:
    sasaran yang dihadapi saat berhenti. Biasanya tidak perlu diisi.
  - `pasukan[].skala`: 1 = ukuran standar. Pembesaran 1,33 dan pekatnya
    dipasang kode (troop-rules), tidak ditulis di plan.
  - `gerak_peta.bertahap: true`: pasukan tiba bergiliran.
  - `gerak_peta.bentrok {mulai, lama, menang, kalah, unit, pecah
    [unit_id], pecah_mulai, pecah_lama}`; wajib `kontak: true` dan satu
    simbol contact, yang menentukan letaknya.
  - `gerak_peta.kepung_tutup {mulai, selesai, dari_unit [unit_id]}`:
    mengisi `masuk` tiap blok `mengepung`; `dari_unit` = yang tiba dulu
    menurut sumber.
  - `gerak_peta.kota_jatuh {pihak, warna_rgb, gerbang [nama], mulai,
    selesai, kata_pemicu, sumber}`: micro, base yang punya `denah`
    (tembok, gerbang, garis tengah dan lebar sungai) di MANIFEST.
  Contoh isian yang lulus dan yang ditolak:
  `05-video-creator/motion/tests/test_gerak_peta.py`.
- `panel[0].bingkai_px [x0,y0,x1,y1]` (war/micro): bagian gambar base
  yang dipotret kamera, 16:9, dalam piksel gambar. Untuk membuang
  sambungan di tepi atau memberi ruang subtitle; `bbox` tetap bbox
  gambar utuh.
- `mode_still: fullscreen|popup|rel|scroll|artefak` — still beat
  without it WARNs. Every AI image (still, kartu tokoh, still scroll,
  still pembuka) carries the text "AI generated" inside the picture
  (ST-47); its place is `label_ai{teks, kotak}` in the stage-03
  manifest entry. An AI image without it is stamped by the renderer; a
  wrong text or box = FAIL at render, HELD in mode_uji. An
  asset marked `akan_diganti` is held the same way.
- Furniture vocabulary also: `label-pasukan`, `label-geografi`,
  `road` (kontinu region/tactical-equivalent only, war/micro
  FAILs), `kapal`, `judul-act`, `kartu-quote` (subtitle hidden),
  `label-ai`, `shield-kota` (HELD render pending Skipper: T-09
  faction shield on city labels vs §1A leader shield).
Deferred WARN-later fields (lane A §6.6, not added): `bagian`,
`fungsi_sumber`, `frame_km_akhir`.

G-SHOT bukti (lane D2): a render-stage PASS can write a hash-bound
proof (`shotplan_check.py --tulis-bukti bukti.json`: manifest +
checker + input sha256). Jalur renderer sah episode 2+ adalah
`render_frame_peta.py` [LOCKED Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu"];
engine v1/`block_engine.py` hanya riwayat/episode 1 dan bukan
jalur render episode 2+. Preflight verifies an explicit pair and
requires it on `--final` ep2+. A sheet-stage PASS never
authorizes render.

Rel beats: `peta_jenis` records the honest destination frame kind
(`peta|still|data`).

Fallback: `fallback` integer 0 mandatory per beat. A recorded asset
gap `celah_aset{aset, alasan, keputusan_fallback}` makes the plan
DRAFT/HELD, not sheet/render ready.

Optional [TEST] fields from the motion-thesis integration:
`transisi_masuk{jenis, hubungan, alasan}`, per effect `kelas_tujuan`,
`kaitan_tesis`, `alasan_dekorasi` (decoration class only), per block
`tesis_gerak`, `konsep_blok`, `anggaran_gerak{kelas, alasan}`.
Missing on old data = reported finding, not retro-faked.

Optional [TEST 2026-12-25] fields (G-SHOT 15–18 WARN only):
`transisi_masuk.alasan` closed vocabulary
`info-baru|ikut-gerak|orientasi|napas` (non-Rel beats; missing or
free-text WARNs), `jangkar_mata{dari,ke}` screen regions,
`pertanyaan_peta` on the first beat of a consecutive map segment,
`label_baca{teks, rumus: beegnyc|agent-video-editor, lantai_detik,
tahan_detik?, baru?, mulai_detik?}` and `zoom.selesai_detik?`
(both seconds from beat start; overlap is measured only when both
are recorded, otherwise NOT MEASURED) (`teks` = place name as spoken; `baru: true`
marks a newly appearing label whose reading hold must not overlap a
zoom move), beat/effect `lag_detik` (signed seconds vs trigger word:
negative = enters early) and effect `konten_lag_detik` (seconds from
entering to carrying content). Pacing distribution figures are
generated by the checker from `durasi_detik`/roles/effects/labels/
actors, never typed into the manifest.

## Legacy schema-2

The pilot `shot_plan.json` schema-2 contract (`format:
"map-timeline"`, per-shot `event`/`mt` fields) is archive for episode
1 and is not extended; new blocks use this contract. v1 lint scripts
(`rencana_cek.py`, `validasi_rencana_episode.py`,
`bangun_rencana_segmen.py`) are not copied; `review-qc/scripts/
shotplan_check.py` is the v2 gate for this contract.

## data_blok wilayah (2026-12-28 18:21 WIB)

`data_blok` beat peta wajib `wilayah` (slug),
`sumber_jalan` (ref road wilayah itu), `sumber_daftar_kota`
(ref dataset kota umum atau wilayah itu). Beat wilayah lain
memakai data Baghdad FAIL `cek_data_wilayah` gate 04/08.

## Field sisa aset (2026-12-28 20:27)

| Objek | Field wajib |
|---|---|
| header (opsional) | `pengecualian_pembuka_rel{jenis: "blok-pertama-sesudah-prolog", tile_sama: true, alasan, vonis}` |
| beat pembuka blok | `peran: rel`, `urutan_blok[rel-timeline, match-zoom-tile-blok, buka-still-landscape, still-layar-penuh, world-non-wash]` (keputusan 2026-12-29 09:34 dan 09:53); `world-non-wash` dan `world_ref` hanya bila beat berikutnya `peta` (12:06), `durasi_detik`, `rel_blok{timeline_ref, tile_ref, world_ref, tile_rect_collage, world_proyeksi, world_resep, fase[]}`; semua ref ada di `aset_ref` |
| simbol `kapal` | `lonlat` atau `armada[]`, `tinggi_frac`, `kata_pemicu`, `aset_ref` |
| simbol `panah-*` | `pihak`, `rute[]`, `lebar_frac`, `warna_rgb`, `schematic` (+`sumber_rute` bila false), `kata_pemicu`, `aset_ref` |
| simbol `shield` | `pihak`, `lonlat`, `tinggi_frac`, `sumber_coa`, `kata_pemicu`, `aset_ref` |
| pasukan `wujud: blok` | `kata_pemicu` |
| beat still | `mode_still: fullscreen`, `aset_ref` tunggal, `durasi_detik` |

## Field kemampuan/hook [TEST] (Opus 2026-12-28)

| Objek | Field |
|---|---|
| header | `hook{beat_akhir, siapa, mau_apa, penghalang, lapis{suara, visual, teks}}`, `janji[]{id, tanam, bayar, motif_visual, beda_saat_bayar}` |
| beat | `aksi_cerita{pelaku, tindakan, sasaran, akibat}`, `payoff{janji_id, tahan_detik}`, `rusak_bila_dihapus`, `jangkar_mata{dari, ke}` sembilan wilayah layar |
| beat | `efek[]`/`popup` = tidak-tergambar renderer sah (kemampuan_renderer.py); WARN bernama, tidak mengisi jeda; peran `data` tergambar untuk varian `data_pakai.VARIAN` |

## world_furniture (beat peta selebar dunia)

Ditulis di `beats[].world_furniture`, bukan `furniture[]` (A3,
2026-12-30). Kunci yang dibaca gate: `label-samudra`, `graticule`,
`kompas`, `atribusi`. Yang dibaca perender: `kompas_ref` (berkas
kompas; wajib bila `kompas: true`), `label_samudra` (daftar
`[teks, lon, lat]`), `atribusi`.
