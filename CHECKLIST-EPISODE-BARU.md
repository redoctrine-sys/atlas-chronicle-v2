# Checklist episode baru

Satu daftar yang wajib diisi/dibuat baru sebelum episode selain
Baghdad (1251–1264) diproduksi. Sumber celah: review Sonnet
2026-12-28 blocker 5 (`20261228-review-sonnet-repo-cukup-detail-
agent-episode-berbeda.md` §4–§5). File ini daftar periksa, bukan
rumah aturan: aturan tetap di skill pemiliknya, di sini hanya
penunjuk + bukti selesai. Data di luar repo: `MANIFEST-DATA-LUAR.md`.

Cara pakai: salin tabel ini ke catatan episode, isi kolom
"Episode ini" per baris. Baris kosong = belum siap, bukan lolos
diam-diam. Jangan menyalin data Baghdad (header `episode`,
`data_blok`, mask, road, panel) ke episode lain.

| # | Wajib dibuat/diisi baru | Rumah / penunjuk | Keadaan sekarang (celah) | Bukti selesai |
|---|---|---|---|---|
| 1 | **PARTIES**: registri pihak episode ini (id kanonik → aset coa/flag persisnya) | `skill/03-raw-asset/shield/creator/scripts/shield_flag_coa.py` `PARTIES` | 25 pihak: 18 terkunci, 7 berstatus UJI (`PIHAK_UJI`: Venice, Genoa, Norway, Lithuania, Golden Horde, Ilkhanate, Ayyubid) sampai lambangnya dilihat Skipper; pihak lain tidak dikenal gate/renderer | Setiap pihak yang disebut VO/plan ada di `PARTIES`, aset sumbernya ada di `coa/result/` atau `flag/result/`, token shield ter-render + entri MANIFEST shield |
| 2 | **Alias**: nama bukti VO per pihak (ejaan yang benar-benar diucapkan) | `skill/03-raw-asset/environment/creator/scripts/tier_render.py` `NEGARA_ALIAS` | 24 pihak itu + `ayyubid`/`france`; kata ambigu ("song", "latin", "china") sengaja bukan bukti | Alias tiap pihak baru tercatat; uji mask-gate lolos untuk nama VO episode ini dan gagal untuk pihak tak disebut |
| 3 | **Tahun mask**: tahun irisan mask wilayah episode ini + pemetaan id→nama Cliopatria | `skill/03-raw-asset/environment/creator/scripts/buat_mask_wilayah.py` (`TAHUN`, `PETA_NAMA`) | `buat_mask_panel.py --cliopatria … --pihak id="Name" --tahun <tahun> --panel-meta …` membuat mask Mercator tahun mana pun (dataset di luar repo). 24 mask di repo Robinson 1258/1264: tidak bisa dipakai panel Mercator, status TEST | Mask per pihak+tahun episode ini terbuat dari Cliopatria (lihat manifest data luar), metadata mencatat rentang FromYear–ToYear + pihak BELUM ADA beserta alasannya; poligon tak dikarang |
| 4 | **Road**: layer jalan alpha wilayah episode ini | `skill/03-raw-asset/environment/result/road/` | Hanya alpha Baghdad (zoom dekat/luas; versi 20261229 dari data fakta); pembuatnya `environment/creator/scripts/buat_sheet_font_pin_kecil.py` (`road_layer`), tetapi daftar rute `ROADS` di sana baru wilayah Baghdad: daftar rute wilayah lain BELUM ADA. Wilayah yang belum punya data jalan boleh dirender tanpa jalan (keputusan Skipper 2026-12-29 10:51 WIB): tulis alasannya di `data_blok.jalan_tidak_ada` tiap beat; ditolak untuk wilayah yang datanya sudah ada | Road episode ini ada + asal datanya tercatat, atau `data_blok.jalan_tidak_ada` berisi alasan (bukan road wilayah lain dipakai ulang) |
| 5 | **Daftar kota**: kota label per wilayah/zoom episode ini (nama, lon/lat, kelas penting/cerita/tambahan) | `skill/03-raw-asset/environment/result/kota/20261226-umum-environment-kota-koordinat-zoom-kontinu.json` | Daftar umum terkunci 2026-12-21, sumber koordinat asli tidak tercatat di file itu; cakupan wilayah episode baru belum tentu cukup | Wilayah frame episode ini tercek: kota penting/cerita ada, koordinat terverifikasi, kekurangan dicatat — bukan diasumsikan lengkap |
| 6 | **`data_blok`** per beat: subjek kota, kota regional/lokal, label wilayah + koordinatnya, sungai wajib, chip tanggal, prioritas label | beat shot-plan 04; cek di `environment/creator/scripts/model_30s.py` (Daftar Sonnet 1–9) | Nama/daftar sudah pindah dari engine ke `data_blok`, tetapi contoh yang ada data Baghdad; gate Sonnet 1–9 hanya jalan bila beat menulis `cek_sonnet_1_9` | Tiap beat zoom episode ini mengisi `data_blok`-nya sendiri + flag ceknya; tidak ada nama Baghdad tersisa di data blok |
| 7 | **Collage Rel Timeline**: kartu peristiwa episode ini (tahun, caption, still, posisi) | `skill/03-raw-asset/rel-timeline/creator/support/data-episode/episode-*.json` (collage, arc, kartu, tata; dipilih lewat header `episode_id`/`episode`/`tahun_episode`) | Hanya data Baghdad yang ada; header tanpa data sendiri ditolak gate 04, adapter, renderer | Collage episode ini ter-render dari datanya sendiri; still tiap kartu ada; tidak ada kartu/tahun Baghdad tersisa |
| 8 | **Thumbnail (Rel Thumbnail)**: layer font judul episode ini saja | `skill/03-raw-asset/rel-thumbnail/creator/rel-thumbnail-rules.md` | Terkunci: per episode hanya font digenerate ulang, background+wash tetap; script komposit multiply belum tersimpan, render ulang gabungan BELUM TERBUKTI | Font judul baru terverifikasi huruf per huruf + gabungan ter-render dengan script multiply di `creator/scripts/` + catatan sha256 layer vs MANIFEST |
| 9 | **Leksikon VO**: daftar kata/nama sulit episode ini + cara bacanya | `skill/02-voice-over/` | Review Sonnet: file leksikon `.tsv` yang dirujuk SKILL 02 tidak ada; suara terkunci "Helio" = `tts speak` di Muse, `avocado_v2:MAI_03`, bahasa en, speed 88 (vo-manifest blok05 v1.2.0); versi layanannya tidak diketahui | Leksikon episode ini ada di rumahnya dan dirujuk plan VO; nama pihak/kota episode ini tercakup. Layanan/ID suara: catat apa adanya bila sudah diketahui, jangan karang |
| 10 | **Periode flag**: rentang tahun episode + daftar tolak flag anakronistik untuk periode itu | `skill/03-raw-asset/flag/creator/scripts/flag_periode.py` + `flag-rules.md` | Rentang dibaca dari header `tahun_episode` atau data episode; beat <=1264 digate di episode mana pun. Daftar tolak hanya sahih s.d. 1264: negara yang baru berdiri antara tahun episode dan 1264 belum tercakup | Periode episode ini dinyatakan di header plan dan gate membacanya; fixture flag anakronistik periode ini FAIL, flag pihak periode lolos |
| 11 | **rel_blok / TATA / ARCS**: file data Rel Timeline episode + still-card per blok; beat pembuka tiap blok | `skill/03-raw-asset/rel-timeline/creator/scripts/episode_data.py` + `rel_blok.py` | Satu file (Baghdad) | `episode-*.json` episode ini lolos `episode_data.muat`, rect pembuka lolos gate 04; still-card tiap blok 16:9 dan lebar >= 1280 px (tampil layar penuh di pembuka) |
| 12 | **Nomor episode** header plan | header `episode` / `episode_id` | 1 = riwayat engine lama (ditolak adapter dan assembly), 2 = Baghdad 1251–1264, 3 = produksi ulang 1204 (keputusan Skipper 2026-12-29 10:51 WIB: nomor baru yang belum dipakai). Episode berikutnya memakai nomor berikutnya | Nomor yang diputuskan tertulis di header + data Rel |
| 13 | **Base war/micro** wilayah episode ini | `skill/03-raw-asset/environment/result/` + MANIFEST | Fakta keadaan: base war/micro terkunci keduanya Baghdad; beat war/micro jadi segmen zoom pelan | Base wilayah ini ada di MANIFEST dengan statusnya apa adanya |
| 14 | **Data fakta peta**: tiap kota dengan nama zamannya, rentang tahun, status, sumber; sungai bernama; bentuk alam; ruas jalan | `skill/03-raw-asset/environment/result/kota/20261229-umum-environment-fakta-peta.json`; aturan environment-rules "Cek fakta peta dan label alam" | 87 kota terisi (Mesopotamia, Prancis, Konstantinopel, Dali); ruas jalan baru `baghdad`. Kota tanpa data = HELD di final | |

## Contoh: menutup celah satu pihak

Venice dulu hanya punya file lambang dan kota, tanpa terdaftar, jadi
beatnya ditolak. Yang membuatnya sah: satu baris `PARTIES`
(`shield_flag_coa.py --hanya <pihak>` membuat token dan entri MANIFEST),
satu baris `NEGARA_ALIAS` berisi ejaan yang diucapkan VO, dan mask tahun
episode dari `buat_mask_panel.py`. Pihak lain mengikuti tiga langkah yang
sama; satu saja yang terisi = masih ditolak.

## Di luar daftar ini

Still, family tree, dan kartu tokoh memang per episode menurut
repo, tetapi rumah aturannya di skill masing-masing
(`03-raw-asset/still/` dst) — checklist ini hanya memuat yang
review Sonnet buktikan tertanam Baghdad atau hilang. Renderer
still/data/Rel antarblok dan contoh rantai utuh adalah blocker
lain (3 dan 4), bukan baris checklist ini.

## Menunggu vonis Skipper (jangan diterapkan atau diputuskan diam-diam)

Rumah daftar tahan hasil review Opus 2026-12-29. Perilaku kode tidak
diubah untuk butir ini.

- Lambang tujuh pihak UJI (baris 1).
- Kunci panel DEM, mask, road, collage, banner kain, ukuran ikon dan
  contact.
- Port atau pensiun `efek_beat.py`.
- Border putih frame (aturan `qc_frame` asal engine v1) untuk renderer
  sah ep2+: preflight melaporkannya TIDAK DIUKUR.

## Produksi blok dengan `buat_blok.py` (2026-12-31)

Diminta user 2026-12-31: Muse harus bisa memproduksi (ulang) episode dari
repo ini. **Keadaan sekarang: alat baru terbukti untuk episode 2 di satu PC.
Untuk episode lain, termasuk produksi ulang episode 1, baris bertanda KODE di
tabel bawah harus dipindah ke data lebih dulu; alat belum bisa dipakai apa
adanya.**

### Aturan

1. Setiap blok mengikuti `skill/04-shot-plan/story-and-shots/model-blok.md`.
2. Urutan: rencana visual + tambalan -> `creator/scripts/buat_blok.py N` ->
   gate (`render_blok.py --cek`) -> `review-qc/scripts/cek_model_blok.py` ->
   lembar kontak diperiksa -> video hanya atas perintah user.
3. Perbaikan per baris ditulis di data tambalan, bukan di kode.
4. Pengecualian model ditulis beralasan di `pengecualian_model`; pemeriksa
   mencetaknya.
5. Data episode lain tidak dipakai ulang (naskah, kota, jalan, wilayah,
   kartu, banner, collage).

### Menjalankan

```
python -X utf8 skill/04-shot-plan/story-and-shots/creator/scripts/buat_blok.py N \
  --kerja FOLDER_KERJA --titipan REPO_TITIPAN --audio FOLDER_AUDIO --unduh
```

`FOLDER_KERJA` (di luar repo): `naskah-v3.md`, `clio/cliopatria.geojson`,
`peta/dari-muse/peta-mentah/ne_10m_rivers_lake_centerlines.zip`,
`muse-v2/micro-20-baghdad-v2-UJI.png`; alat menambah `tiles/`, `vo/`,
`kerja-blok/`. Asal berkas: `MANIFEST-DATA-LUAR.md`.
`FOLDER_AUDIO`: `senyap.wav` dan `masuk/`.

### Yang diganti setiap episode

| # | Hal | Sekarang di mana | Bentuk |
|---|---|---|---|
| A | Naskah terkunci (baris berkode, TAHUN, jeda) | `FOLDER_KERJA/naskah-v3.md` atau `--naskah` | data |
| B | Rencana visual per blok | titipan `dari-claude/serah-terima-sonnet/MALAM-20261230/RENCANA-VISUAL.json` atau `--rencana` | data (jalur bawaan KODE) |
| C | Tambalan per baris (still pengganti, tahun, sorot jalan, sungai padam, kartu di peta, banner kain, pengecualian) | `result/rencana/*tambalan-rencana-ep2*.json` | data (nama berkas KODE) |
| D | Rekaman VO per baris | titipan `dari-muse/vo-v3.0.0`, `vo-v3.0.1` | KODE (`VO_DIR`) |
| E | Folder gambar kiriman | titipan `dari-muse/gambar-*`, `kartu-tanpa-halo` | KODE (daftar di awal skrip) |
| F | Identitas episode: nomor, `episode_id`, rentang tahun | `HEAD` dan `plan` | KODE |
| G | Rel Timeline: data episode, collage, still-card | `skill/03-raw-asset/rel-timeline/...` (baris 7 dan 11) | data + nama collage KODE |
| H | Peta dunia pembuka: basemap, kota jangkar, nama yang dibuang per blok | bagian "pembuka Rel" skrip | KODE |
| I | Pemecahan beat khusus (B4-10b, B15-05b, B25-05/05b) dan wash Kilikia B4-07 | skrip | KODE |
| J | Adegan perang/denah (war map, micro map, pasukan) | `PERANG`, `pakai_perang` + plan blok04 lama | KODE, khusus Baghdad |
| K | Data fakta peta: kota + status per tahun, sungai, kekuasaan, jalan per wilayah | `environment/result/kota/*fakta-peta.json` (baris 14) | data |
| L | Lapis jalan: wilayah, bbox cakupan, tahun pergantian (Raqqa 1260) | skrip bagian "lapis jalan"; `cek_model_blok.BBOX_JALAN` | KODE |
| M | Pihak, alias, lambang, mask wilayah, luas perkiraan | baris 1-3; `wilayah_perkiraan.py` | data + kode gate |
| N | Daftar nama negeri (bukan kota), titik laut, warna wash | `BUKAN_KOTA`, `LAUT`, `WARNA` | KODE |
| O | Kartu tokoh (tanpa halo), nama berkas, `kotak_kartu` | `data-sheets/result/MANIFEST.json` | data |
| P | Banner kain: lambang dan layer pihak | skrip (hanya Mongol) | KODE |
| Q | Still adegan dan penamaannya (`*-baghdad-still-episode-1258-*`) | `still/result/scene-still` | data + pola nama KODE |
| R | Slug nama berkas keluaran (`baghdad`) | skrip | KODE |
| S | Acuan field kontrak beat | plan blok05 v1.6.0 | KODE |
| T | Musik dan suara ruang | `peta-suara` dibuat skrip (bgm03/bgm07) | KODE |

Bukti siap untuk episode baru: tidak ada baris KODE yang masih berisi data
Baghdad, semua blok lolos gate, dan `cek_model_blok` tanpa pelanggaran yang
tidak beralasan.
