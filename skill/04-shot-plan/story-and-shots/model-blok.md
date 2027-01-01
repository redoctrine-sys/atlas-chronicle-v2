# Model blok

Satu model untuk semua blok: blok 5 versi 29 Des (yang disetujui) ditambah
perbaikan 31 Des. Diminta user 2026-12-31. Pemeriksa:
`python -X utf8 review-qc/scripts/cek_model_blok.py PLAN.json`.

| Aturan | Isi | Field di shot manifest |
|---|---|---|
| kota | peta regional (span <= 24) memuat >= 12 kota bersumber: subjek, regional, lokal | `pin`, `data_blok.kota_regional/kota_lokal`, `gelombang` |
| jalan | peta di wilayah berdata jalan (30-60 BT, 26-43 LU) memakai lapis jalan | `jalan`, `data_blok.sumber_jalan` |
| sorot | kartu di peta selalu didahului jalur jalan menyala ke kotanya | `jalan.sorot` |
| sungai | sungai yang disebut narasi dinamai di peta | `labels` kelas `sungai` |
| sungai-menyala | narasi bicara air tanpa menyebut nama: sungainya menyala; klaim dibantah: menyala lalu padam | `sungai_sorot`, `sungai_padam` |
| banner-nama | wilayah berkuasa tampil sebagai plakat berlambang | `labels[].banner_nama.party` |
| banner-kain | pasukan bergerak jauh di peta lebar membawa banner kain berjejak | `jejak` |
| samudra | bingkai dunia menamai samudra | `world_furniture.label_samudra` |
| transisi | peta sesudah peta menyambung kamera, bukan cut | `transisi_masuk.jenis: zoom-kontinu` |
| kartu-bergerak | perkenalan tokoh = kartu bergerak; disebut lagi dengan tempat = kartu di peta | `kartu.transisi`, `kartu_peta` |
| data-bersumber | fakta bertanggal = gulungan data dengan sumber nyata | `kartu.varian: scroll` |

Field rencana/tambalan untuk alat: `jejak` = [{dari:[jenis,nama,lonlat], ke, kata}]
(jenis: kota-utama atau wilayah-naskah yang disebut VO), `kartu_peta`, `sungai_padam`,
`peta.jalan_sorot`, `tanpa_kota`. Skema lengkap rencana dan tambalan:
`creator/support/rencana-visual.md`.

Kartu tokoh tanpa halo dijaga perender. Aturan yang sengaja tidak dipakai di
satu beat dicatat: `"pengecualian_model": {"<aturan>": "<alasan>"}`.
