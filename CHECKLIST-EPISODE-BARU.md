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
| 1 | **PARTIES**: registri pihak episode ini (id kanonik → aset coa/flag persisnya) | `skill/03-raw-asset/shield/creator/scripts/shield_flag_coa.py` `PARTIES` | Isinya 18 pihak Baghdad saja; pihak baru tidak dikenal gate/renderer | Setiap pihak yang disebut VO/plan ada di `PARTIES`, aset sumbernya ada di `coa/result/` atau `flag/result/`, token shield ter-render + entri MANIFEST shield |
| 2 | **Alias**: nama bukti VO per pihak (ejaan yang benar-benar diucapkan) | `skill/03-raw-asset/environment/creator/scripts/tier_render.py` `NEGARA_ALIAS` | 18 pihak Baghdad + `ayyubid`/`france`; kata ambigu ("song", "latin", "china") sengaja bukan bukti | Alias tiap pihak baru tercatat; uji mask-gate lolos untuk nama VO episode ini dan gagal untuk pihak tak disebut |
| 3 | **Tahun mask**: tahun irisan mask wilayah episode ini + pemetaan id→nama Cliopatria | `skill/03-raw-asset/environment/creator/scripts/buat_mask_wilayah.py` (`TAHUN`, `PETA_NAMA`) | `buat_mask_panel.py --cliopatria … --pihak id="Name" --tahun <tahun> --panel-meta …` membuat mask Mercator tahun mana pun (dataset di luar repo). 24 mask di repo Robinson 1258/1264: tidak bisa dipakai panel Mercator, status TEST | Mask per pihak+tahun episode ini terbuat dari Cliopatria (lihat manifest data luar), metadata mencatat rentang FromYear–ToYear + pihak BELUM ADA beserta alasannya; poligon tak dikarang |
| 4 | **Road**: layer jalan alpha wilayah episode ini | `skill/03-raw-asset/environment/result/road/` | Hanya dua alpha Baghdad (zoom dekat/luas); pembuatnya `environment/creator/scripts/buat_sheet_font_pin_kecil.py` (`road_layer`), tetapi daftar rute `ROADS` di sana baru wilayah Baghdad: daftar rute wilayah lain BELUM ADA. Boleh-tidaknya episode tanpa road dirender (model 30s mewajibkan jalan di zoom menengah/dekat) MENUNGGU VONIS SKIPPER | Road episode ini ada + asal datanya tercatat, atau dinyatakan BELUM ADA tertulis di plan (bukan road Baghdad dipakai ulang) |
| 5 | **Daftar kota**: kota label per wilayah/zoom episode ini (nama, lon/lat, kelas penting/cerita/tambahan) | `skill/03-raw-asset/environment/result/kota/20261226-umum-environment-kota-koordinat-zoom-kontinu.json` | Daftar umum terkunci 2026-12-21, sumber koordinat asli tidak tercatat di file itu; cakupan wilayah episode baru belum tentu cukup | Wilayah frame episode ini tercek: kota penting/cerita ada, koordinat terverifikasi, kekurangan dicatat — bukan diasumsikan lengkap |
| 6 | **`data_blok`** per beat: subjek kota, kota regional/lokal, label wilayah + koordinatnya, sungai wajib, chip tanggal, prioritas label | beat shot-plan 04; cek di `environment/creator/scripts/model_30s.py` (Daftar Sonnet 1–9) | Nama/daftar sudah pindah dari engine ke `data_blok`, tetapi contoh yang ada data Baghdad; gate Sonnet 1–9 hanya jalan bila beat menulis `cek_sonnet_1_9` | Tiap beat zoom episode ini mengisi `data_blok`-nya sendiri + flag ceknya; tidak ada nama Baghdad tersisa di data blok |
| 7 | **Collage Rel Timeline**: kartu peristiwa episode ini (tahun, caption, still, posisi) | `skill/03-raw-asset/rel-timeline/creator/support/data-episode/episode-*.json` (collage, arc, kartu, tata; dipilih lewat header `episode_id`/`episode`/`tahun_episode`) | Hanya data Baghdad yang ada; header tanpa data sendiri ditolak gate 04, adapter, renderer | Collage episode ini ter-render dari datanya sendiri; still tiap kartu ada; tidak ada kartu/tahun Baghdad tersisa |
| 8 | **Thumbnail (Rel Thumbnail)**: layer font judul episode ini saja | `skill/03-raw-asset/rel-thumbnail/creator/rel-thumbnail-rules.md` | Terkunci: per episode hanya font digenerate ulang, background+wash tetap; script komposit multiply belum tersimpan, render ulang gabungan BELUM TERBUKTI | Font judul baru terverifikasi huruf per huruf + gabungan ter-render dengan script multiply di `creator/scripts/` + catatan sha256 layer vs MANIFEST |
| 9 | **Leksikon VO**: daftar kata/nama sulit episode ini + cara bacanya | `skill/02-voice-over/` | Review Sonnet: file leksikon `.tsv` yang dirujuk SKILL 02 tidak ada; layanan TTS di balik suara terkunci "Helio" tidak disebut di repo | Leksikon episode ini ada di rumahnya dan dirujuk plan VO; nama pihak/kota episode ini tercakup. Layanan/ID suara: catat apa adanya bila sudah diketahui, jangan karang |
| 10 | **Periode flag**: rentang tahun episode + daftar tolak flag anakronistik untuk periode itu | `skill/03-raw-asset/flag/creator/scripts/flag_periode.py` + `flag-rules.md` | Rentang dibaca dari header `tahun_episode` atau data episode; beat <=1264 digate di episode mana pun. Daftar tolak hanya sahih s.d. 1264: negara yang baru berdiri antara tahun episode dan 1264 belum tercakup | Periode episode ini dinyatakan di header plan dan gate membacanya; fixture flag anakronistik periode ini FAIL, flag pihak periode lolos |
| 11 | **rel_blok / TATA / ARCS**: file data Rel Timeline episode + still-card per blok; beat pembuka tiap blok | `skill/03-raw-asset/rel-timeline/creator/scripts/episode_data.py` + `rel_blok.py` | Satu file (Baghdad) | `episode-*.json` episode ini lolos `episode_data.muat`, rect pembuka lolos gate 04; still-card tiap blok 16:9 dan lebar >= 1280 px (tampil layar penuh di pembuka) |
| 12 | **Nomor episode** header plan | header `episode` / `episode_id` | `episode: 1` ditolak adapter dan assembly; nomor produksi ulang 1204 MENUNGGU VONIS SKIPPER (jangan memakai 2 supaya lolos) | Nomor yang diputuskan tertulis di header + data Rel |
| 13 | **Base war/micro** wilayah episode ini | `skill/03-raw-asset/environment/result/` + MANIFEST | Fakta keadaan: base war/micro terkunci keduanya Baghdad; beat war/micro keluar PNG, belum video | Base wilayah ini ada di MANIFEST dengan statusnya apa adanya |

## Contoh celah: Venice (episode 1204)

Venice membuktikan checklist ini perlu — asetnya sebagian ada,
registrinya tidak:

- Flag EU4 ada: `skill/03-raw-asset/flag/result/VEN-venice.png`.
- Kota ada: "Venice" 12.34, 45.44 kelas cerita di daftar kota
  (`result/kota/…zoom-kontinu.json`, region france).
- **Tidak ada** di `PARTIES` (`shield_flag_coa.py`, 18 pihak
  Baghdad) dan **tidak ada** di `NEGARA_ALIAS` (`tier_render.py`).
  Pembanding: `france` ada sebagai alias tetapi tidak ada di
  `PARTIES` — dua registri bisa tidak sinkron.
- Akibatnya beat Venice hari ini: mask-gate menolak/tidak
  mengenalnya, token shield tidak ter-render, `coa_id` tidak sah
  di gate 04/renderer — walau flag dan kotanya sudah di repo.

Menutup Venice = baris 1, 2, 3, 9, 10 di atas untuk pihak itu
(PARTIES + alias + mask tahun 1204 + leksikon + periode flag),
bukan sekadar menunjuk file flag yang sudah ada.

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

- Venice didaftarkan sebagai pihak (shield/CoA vs flag butuh mata).
- War/micro menjadi video: tahan diam, Ken Burns, atau gerak lain.
- Beat `tahan` satu panel: didukung atau tidak.
- JN diucapkan di atas Rel pembuka blok, dan batas 1,4 detik.
- Episode tanpa road: boleh render atau road wajib.
- Nomor episode produksi ulang 1204.
- Kunci panel DEM, mask, road, collage, banner kain, ukuran ikon dan
  contact.
- Janji/payoff naik dari WARN menjadi penahan gate.
- Port atau pensiun `efek_beat.py`; naskah v2.9 vs v1.1.
- Border putih frame (aturan `qc_frame` asal engine v1) untuk renderer
  sah ep2+: preflight melaporkannya TIDAK DIUKUR.
