# Manifest data di luar repo

Data yang dibutuhkan produksi tetapi **tidak ada di repo ini**,
sehingga clone bersih belum bisa membuat ulang panel, mask, dan
base tanpa mengambilnya dulu (review Sonnet 2026-12-28 blocker 2).

**Script fetch ADA** (perbaikan atas vonis Skipper 2026-12-28
19:41 WIB "Lah? Perbaiki dong"):
`skill/03-raw-asset/environment/creator/scripts/fetch_data_luar.py`
(stdlib saja; tes tanpa jaringan di
`skill/03-raw-asset/environment/review-qc/tests/test_fetch_data_luar.py`).
URL di bawah terverifikasi pencarian web 2026-12-28. **Fetch
sungguhan sudah dijalankan** atas izin Skipper 2026-12-28 19:45 WIB
persis "Aku izinkan", ke HOME kosong
`~/workspace/uji-home-kosong-data-luar-20261228` (bukan cache
produksi lama, supaya tidak ada file dilewati): 160 tile world +
NE land + NE rivers + Cliopatria terunduh exit 0, provenance
`provenance-data-luar.json` tercatat di folder tujuan masing-masing,
sha256 hasil fetch di §1–§4 di bawah.

Aturan pakai script:

- Tanpa `--izinkan-unduh`: tidak mengunduh apa pun; rencana
  dicetak lalu exit 2. `--rencana`/`--dry-run` mencetak rencana
  yang sama dengan exit 0, nol unduhan, nol file ditulis.
- Tile DEM hanya set eksplisit `--tile z/x/y` atau
  `--tile z/x0-x1/y0-y1` (boleh diulang, dibatasi `--maks-tile`,
  default 2000). Tanpa `--tile` tidak ada tile diambil — tidak ada
  unduhan massal diam-diam. Contoh set world panel:
  `--tile 4/0-15/2-11`.
- File tujuan yang sudah ada dilewati (cache) kecuali `--timpa`;
  provenance mencatat status `sudah-ada-dilewati` apa adanya dan
  tidak mengklaim file lama berasal dari URL fetch.
- Zip divalidasi sebelum dipasang: member traversal (`../`,
  absolut, backslash, symlink) ditolak, ukuran unduhan/ekstrak
  dibatasi `--maks-unduh-mb` (default 1024).
- Road tidak diunduh: builder dan sumbernya BELUM ADA (§5).

Contoh satu perintah (sesudah izin unduh diberikan):

```text
python3 skill/03-raw-asset/environment/creator/scripts/fetch_data_luar.py \
    --izinkan-unduh --tile 4/0-15/2-11
```

Path lokal di bawah adalah path mesin produksi saat ini, bukan
janji untuk clone lain; ganti lewat argumen/env yang disebut.

## 1. Tile DEM Terrarium (panel/base DEM)

- Dipakai: `skill/03-raw-asset/environment/creator/scripts/render_panel_dem.py`
  (panel DEM palet v4, status UJI), `terrarium.py`.
- Di repo: tidak ada tile; cache lokal saja.
  Env `TERRARIUM_TILES_DIR`, default
  `~/workspace/produksi-1258/assets-ep2-20261223/terrarium`
  (argumen `--tiles-dir`). Layout cache `{z}/{x}/{y}.png`.
- URL terverifikasi 2026-12-28:
  `https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png`
  (endpoint yang sama sudah dipakai `unduh_tile` di
  `render_panel_dem.py`).
- Sumber: "AWS Terrain Tiles (Terrarium)"
  (`result/base-map/20261228-baghdad-environment-base-map-world-mercator-uji.meta.json`,
  field `terrarium.sumber`; juga `creator/support/open-source-synthesis.md`:
  "AWS Terrain Tiles (Terrarium) … per-constituent").
- Atribusi (wajib ikut, dicatat script di provenance): "Mapzen;
  Europe terrain data produced using Copernicus data and
  information funded by the European Union — EU-DEM layers; United
  States 3DEP and global GMTED2010 and SRTM terrain data courtesy
  of the U.S. Geological Survey; Global ETOPO1 terrain data U.S.
  National Oceanic and Atmospheric Administration."
  (`ATRIBUSI_TERRARIUM` di `render_panel_dem.py`, sama di meta
  panel world.)
- Lisensi: per-constituent menurut open-source-synthesis; teks
  lisensi utuh per konstituen **BELUM TERBUKTI** di repo.
- Sha256 terbukti: tile world z4 x0–15, y2–11 (160 tile)
  `sha256_gabungan`
  `89a75d6205dfcd31ba0cae20d7088a3e733a01615d53832dbf33c050ff57baf3`.
  Fetch ulang HOME kosong 2026-12-28 menghasilkan angka yang sama
  persis; sha256 per tile + set tercatat di provenance tujuan.
- Bukti clone belum bisa tanpa fetch: docstring
  `render_panel_dem.py` — "path tile + sungai di luar repo dicatat
  persis di meta (jujur: clone belum bisa recreate panel tanpa
  cache itu)".

## 2. Natural Earth land (NE land 110m)

- Dipakai: `base_map_palet_v4.py` (hole Kaspia dari poligon NE
  110m land), renderer world lama.
- Di repo: tidak ada. Tujuan fetch: argumen `--ne-land`, env
  `NE_LAND_GEOJSON`, atau `$NATURAL_EARTH_DIR/ne_110m_land.geojson`,
  default path terbukti repo
  `~/workspace/produksi-1204/peta/ne_110m_land.geojson`
  (konstanta `NE_LAND` di `base_map_palet_v4.py`).
- URL terverifikasi 2026-12-28:
  `https://naciscdn.org/naturalearth/110m/physical/ne_110m_land.zip`
- Zip itu berisi shapefile, sedangkan konsumen repo membaca
  GeoJSON; script fetch mengonversi shapefile poligon ke GeoJSON
  sendiri (stdlib, hole poligon dipertahankan lewat kedalaman
  sarang ring — hole Kaspia tetap hole) dan menyimpan zip sumber
  `ne_110m_land.zip` di samping tujuan. Teruji file asli fetch
  2026-12-28: 127 feature, 127 poligon, 1 hole.
- Lisensi terbukti: public domain
  (`creator/support/open-source-synthesis.md`: "Natural Earth …
  public domain"; `tier_render.py` TIER_INPUTS: "Natural Earth
  coastline/rivers vector (public domain)", env
  `NATURAL_EARTH_DIR`). Atribusi dicatat: Natural Earth.
- Sha256 hasil fetch 2026-12-28: GeoJSON
  `1b68c1465c8a8c5737fb5e12cdfcae58e4a85bdf78973e3692c7ed10565a856c`
  (217.271 byte), zip sumber
  `1926c621afd6ac67c3f36639bb1236134a48d82226dc675d3e3df53d02d2a3de`
  (69.700 byte).
- Catatan: base palet v4 terkunci juga bergantung bahan luar
  lain — frame sumber `/tmp/prolog-gerak`, script furniture
  `~/workspace/your_files/20261227-prolog-gerak-zoom-kontinu.py`,
  acuan war/micro `.webp` di `your_files/` (docstring
  `base_map_palet_v4.py` + `result/base-map/20261227-…-asal-aset.json`).
  Itu bahan mesin ini, bukan unduhan publik; clone tidak bisa
  me-render ulang sheet palet v4 tanpanya.

## 3. Natural Earth rivers (NE 10m rivers/lake centerlines)

- Dipakai: layer sungai alpha panel DEM (`render_panel_dem.py`).
- Di repo: tidak ada zip-nya. Env `NATURAL_EARTH_RIVERS_ZIP`
  (argumen `--rivers-zip`), default
  `~/workspace/produksi-1204/peta/regional/ne_10m_rivers_lake_centerlines.zip`.
  Zip dipasang apa adanya karena konsumen membaca zip langsung;
  script memvalidasi member zip (traversal ditolak, `.shp` wajib
  ada) sebelum memasang.
- URL terverifikasi 2026-12-28:
  `https://naciscdn.org/naturalearth/10m/physical/ne_10m_rivers_lake_centerlines.zip`
- Lisensi terbukti: "Natural Earth public domain" (meta panel
  world, field `sungai.lisensi`). Atribusi dicatat: Natural Earth.
- Sha256 hasil fetch 2026-12-28:
  `ded71b01870855ccfe19b51f2ec14c9bb48fae23c0e9f3c11974d426433b5c38`
  (2.079.507 byte).

## 4. Cliopatria (poligon wilayah historis, mask)

- Dipakai: `buat_mask_wilayah.py` (mask TEST), `tier_render.py`.
- Di repo: dataset tidak ada; hasil mask + poligon sumber
  Baghdad ada di `result/mask/`. Tujuan fetch: argumen
  `--cliopatria`, env `CLIOPATRIA_GEOJSON`, default
  `~/workspace/produksi-1258/assets-ep2-20261223/peta/cliopatria.geojson`
  (default `plain_tier.py`).
- URL terverifikasi 2026-12-28: repo
  `https://github.com/Seshat-Global-History-Databank/cliopatria`,
  file `cliopatria.geojson.zip` di root repo; script memakai raw
  URL `https://raw.githubusercontent.com/Seshat-Global-History-Databank/cliopatria/HEAD/cliopatria.geojson.zip`
  dan mengekstrak `cliopatria.geojson` dari zip secara aman.
  **Ref `HEAD` belum dipin** ke tag/commit (versi dataset bisa
  berubah mengikuti default branch); pin lewat
  `--cliopatria-url <raw-url-tag/commit>` bila versi persis
  dibutuhkan. Sha256 zip + GeoJSON hasil ekstrak dicatat di
  provenance saat fetch, jadi drift versi terlihat.
- Sumber + lisensi terbukti: Cliopatria (Seshat Global History
  Databank), **CC BY 4.0**, atribusi wajib: "Map data:
  Cliopatria (Seshat Global History Databank), CC BY 4.0 —
  borders approximate" (docstring + `LICENCE` di
  `buat_mask_wilayah.py`; `result/mask/20261226-…-mask-metadata.json`).
- Sha256 hasil fetch 2026-12-28 (ref `HEAD`): GeoJSON
  `b099e8dd5efb1e7572b3ad59f5b69e2229fcd1688a46aaaefcb45cd99eb6d8d9`
  (177.317.136 byte, 13.246 feature), zip sumber
  `20d8e38baf8ea958d149883bc9b8e10f72c703bfdc79cb655b4fe16534c2f003`
  (47.151.553 byte); identik byte-for-byte dengan dataset cache
  produksi lama di mesin ini.
- Snapshot bukan batas persis tahun irisan; rentang
  FromYear–ToYear dicatat per mask di metadata.

## 5. Road — builder BELUM ADA

- Yang ada di repo: dua hasil alpha Baghdad saja,
  `result/road/20261226-baghdad-environment-road-zoom-dekat-alpha.png`
  dan `…-zoom-luas-alpha.png` (status belum terkunci).
- **Script pembuat road BELUM ADA** di repo (review Sonnet §3:
  pencarian nama keluaran hanya menemukan pemakai dan uji;
  daftar `environment/creator/scripts/` tidak memuat builder
  road). Sumber data jalan, URL, sha256, lisensi: **BELUM
  TERBUKTI** — jangan karang (mis. jangan tulis OpenStreetMap
  tanpa bukti file).
- Script fetch melaporkan road sebagai BELUM ADA dan tidak
  mengunduh apa pun untuknya (`--hanya road --izinkan-unduh`
  ditolak exit 2).
- Akibat: road episode/wilayah lain tidak bisa dibuat ulang dari
  repo; lihat `CHECKLIST-EPISODE-BARU.md` baris 4.

## Bukti fetch + uji HOME kosong 2026-12-28

Atas izin Skipper 19:45 WIB "Aku izinkan", fetch ke HOME kosong
`~/workspace/uji-home-kosong-data-luar-20261228` exit 0 (road tetap
BELUM ADA, tidak diunduh). Dari data hasil fetch itu saja, tanpa
izin unduh tambahan:

- Panel world Mercator terbangun (`render_panel_dem.py`, bbox
  panel world repo): panel sha256
  `a8cb1d9c4c94fe55110f7a3e8236696832ee29a800a61756d8809aedab5f7a69`
  dan sungai alpha
  `c20d5429d032bf08c065b9e9fb4579e8057cd7739263b1d84cbe7a35b16f19d9`,
  identik dengan meta panel world di repo. Python sistem tanpa
  `cv2` gagal; yang jalan venv mesin `~/workspace/tools-venv`
  (OpenCV tercatat di `skill/00-tools/TOOLS.md`, venv-nya sendiri
  di luar repo).
- Mask terbangun (`buat_mask_wilayah.py`): 24 mask + 12 BELUM ADA,
  sama seperti repo. Awalnya 18 dari 24 PNG identik oid LFS repo
  dan 6 beda (latin/mongol/teutonic 1258/1264); diselidiki
  2026-12-28 atas vonis Skipper 19:52 WIB "Selidik dan perbaiki
  dong": penyebabnya versi library, bukan dataset/script —
  uji HOME kosong memakai venv tools (numpy 2.5.5 + Pillow
  13.0.0), mask repo dibuat python sistem (numpy 1.26.4 +
  Pillow 10.2.0). Koordinat poligon, outline globe, dan stream
  RNG identik di kedua versi; rasterisasi `ImageDraw.polygon`
  Pillow beda 1 px di kanvas 2x untuk ketiga polity itu.
  Dengan versi pin **24/24 PNG identik** oid LFS repo
  (terbukti jalan ulang dari dataset hasil fetch). Skrip kini
  memin versi (`VERSI_REPRODUCE`), menolak jalan exit 2 bila
  versi beda kecuali `--izinkan-versi-beda`, dan mencatat versi
  dipakai di metadata. Mask tidak butuh cv2 — jangan bangun
  mask dengan venv panel.

## Panel peta wilayah baru

Satu wilayah = lima panel, lebar 120, 64, 40, 24, dan 12 derajat,
berpusat di kota utama blok itu. Unduhan tile butuh izin Skipper per
wilayah; Dali diizinkan 2026-12-29 10:51 WIB (R-30). Dijalankan di
mesin yang bisa mencapai `s3.amazonaws.com` dan punya OpenCV, dari
folder repo:

```text
for S in 120 64 40 24 12; do
  python3 skill/03-raw-asset/environment/creator/scripts/render_panel_dem.py \
      --pusat <lon>,<lat> --span-deg $S --nama <wilayah>-span$S \
      --out skill/03-raw-asset/environment/result/base-map/<tanggal>-<wilayah>-environment-base-map-panel-dem-span$S-uji.png \
      --tiles-dir <folder tile> --rivers-zip <zip sungai> --izinkan-unduh
done
```

| Wilayah | `--pusat` | Tile (sekitar 100 KB per tile) |
|---|---|---|
| Dali | `100.17,25.69` | 1258 |

Sesudahnya: daftarkan panel dan `-sungai-alpha` di MANIFEST
environment dengan status uji, lihat gambarnya, baru buat mask
(`buat_mask_panel.py`) dan shot plan. Jalan wilayah itu belum ada
sumbernya (§5): tulis `data_blok.jalan_tidak_ada`.

## Sedang dikerjakan di luar repo

Pekerjaan yang hasilnya belum masuk repo, siapa pun pembuatnya. Baris
dibuat saat diminta dan dihapus sesudah hasilnya punya `catatan_kerja`
di rumahnya (`MULAI-DI-SINI.md` "Catat setiap pekerjaan"). Repo titipan =
`redoctrine-sys/atlas-titipan`. Keadaan 2026-12-29 17:25 WIB.

| Pekerjaan | Siapa | Diminta | Hasil ke | Keadaan |
|---|---|---|---|---|
| Peta Dali, lima lebar | Muse mengirim data mentah (tile dan zip sungai), Claude membuat petanya | R-30 diizinkan Skipper 10:51 WIB; 16:11 WIB "Kenapa ga minta raw datanya?" | titipan `dari-muse/peta-dali/`, lalu `environment/result/base-map/` | data mentah sudah di titipan `dari-muse/peta-dali/mentah/`; contoh petanya sudah dibuat Claude sebagai UJI, belum masuk repo. Dicatat saat dibuat: sha256 zip tile, z/x/y, versi OpenCV, perintah `render_panel_dem.py` |
| Data mentah peta 24 wilayah, 12.167 tile, sekitar 1,2 GB | Muse | Skipper 16:19 WIB "Boleh semua" | titipan `dari-muse/peta-mentah/` | 21 dari 24 wilayah sudah di titipan; sisanya menyusul |
| 12 gambar blok 4 | Muse | tabel narasi blok 4 dikunci, Skipper 16:17 WIB "Kunci" | titipan `dari-muse/blok-4/` dengan `MANIFEST-BLOK-4.json` | 12 gambar di titipan. Dua diminta ulang dan versi 2-nya sudah masuk: kartu al-Mustasim (huruf nama salah) dan surat Hulagu (pena logam, cap mirip stiker). Belum divonis Skipper |
| Suara blok 4, 18 baris v2.11 | Muse | Skipper 16:10 WIB "Udah pas" untuk nada suara seluruh episode | titipan `dari-muse/vo-v2.11/blok04/` | 18 rekaman dan kalimat pembuka JN3 sudah di titipan, speed 88 menurut log rekaman; belum disetujui Skipper |
| `JN5.wav`, kalimat jembatan sesudah blok 5 | Muse | satu setelan dengan blok 5, speed 88 | di luar repo; 11,054 detik, sha256 berawalan `a8c811fc` | ada, belum didengar Skipper |
| Musik dan efek suara Baghdad: peta emosi per adegan, calon lagu baru | Claude | Skipper 16:25 WIB "untuk bgm dan sfx juga kurang polesan, kurang megah, kurang sedih dan kurang membawa emosi"; penggantian dua aturan audio dijawab "Boleh ganti" | `06-audio/bgm-sfx-creator` | aturan, pencampur, dan pemeriksa sudah di main. Peta suara blok 5 versi A ditolak; versi A2 dijawab Skipper "ini udah oke" (17:13 WIB), belum masuk repo |
| Gerak peta war dan micro, enam gerakan | Claude | Skipper 16:18 WIB "Boleh lakukan dan tambahkan" | `05-video-creator/motion`, `03-raw-asset/troop` | paketnya jadi beserta klip uji, belum masuk repo; arah hadap dan kecepatan pasukan sedang dibetulkan atas koreksi Skipper |
| Pembawa banner Mongol, 2 versi prajurit Mongol 1258 | Muse | Skipper 17:14 WIB "Boleh" | titipan `dari-muse/banner-kain/`, lalu `banner-label/result/` | diminta 17:15 WIB, belum ada hasil. Teks permintaannya di `asset-manifest-contract.md` "Contoh: pembawa banner Mongol" |
| Kota dan warna wilayah semua blok | Claude | Skipper 16:00 WIB "Oke. Percepat" | `03-raw-asset/environment` | dikerjakan |

## Yang masih kurang untuk menutup blocker 2

- Builder road + sumber datanya (§5).
- Pin versi Cliopatria (tag/commit) dan teks lisensi Terrarium
  per konstituen.
- Bahan mesin ini untuk sheet palet v4 (§2 catatan), bukan
  unduhan publik.
- Venv OpenCV di luar repo (panel; mask sudah reproduce
  byte-identik dengan versi pin di atas).

Klaim yang sah sekarang: clone + fetch berizin bisa membuat ulang
panel world identik dan mask 24/24 byte-identik dari data luar
(mask dengan numpy/Pillow versi pin); road dan bahan
palet v4 tetap belum bisa.
