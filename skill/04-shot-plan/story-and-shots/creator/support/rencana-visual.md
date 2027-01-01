# Rencana visual: skema dan cara menulisnya

`RENCANA-VISUAL.json` adalah bentuk mesin dari tabel narasi terkunci:
tiap kalimat tampil sebagai apa. `creator/scripts/buat_blok.py` membaca
berkas ini, vo, dan gambar, lalu menulis shot manifest. Tidak ada skrip
yang membuatnya: ditulis agen. Skema ini diturunkan dari kode
`buat_blok.py` dan rencana episode 2 (titipan cabang
`claude/serah-terima-sonnet`,
`dari-claude/serah-terima-sonnet/MALAM-20261230/RENCANA-VISUAL.json`).
Ini catatan format, bukan aturan baru.

Letaknya: `<titipan>/<titipan_serah>/<rencana_visual>` (kunci profil),
atau berkas mana pun lewat `--rencana`.

Rencana episode 2 (dipakai builder, sekaligus contoh; baca sebelum menulis
yang baru):
`skill/04-shot-plan/story-and-shots/result/rencana/20261231-baghdad-story-and-shots-rencana-visual-ep2-v0.1.0.json`.

## Cara menulisnya

1. Naskah sudah terkunci, baris berkode (`- **B5-01** [TAHUN: 1258] — …`),
   judul `### Blok N — …`.
2. Buat tabel narasi dan minta dikunci (`MULAI-DI-SINI.md` "Blok baru").
3. Salin tiap baris tabel jadi satu entri: `kode`, `tampil`, lalu isi
   `still`, `peta`, atau `data`; alasan dari tabel masuk `alasan`.
4. Semua baris blok wajib punya entri, kecuali baris pembuka (kalimat
   `JN…` sebelum blok, atau baris pertama): pembuka dibuat alat dari
   data Rel Timeline, entrinya dilewati. Kalimat `JN` di ujung blok milik
   blok berikutnya.
5. Koordinat kota diambil dari data fakta peta
   (`03-raw-asset/environment/result/kota/*fakta-peta.json`). Kota yang
   belum ada ditambahkan alat dengan status `belum-dicek`; cari sumbernya
   dulu.
6. Jalankan `buat_blok.py`, baca baris `KURANG` dan `TEBAK`, perbaiki
   rencananya.

## Bentuk berkas

```json
{"blok": {"5": [
  {"kode": "B5-01", "tampil": "still", "still": "S-B05-01",
   "bidik": [0.3, 0.5], "tahun": 1258, "alasan": "toko pertama dibuka"},
  {"kode": "B5-02", "tampil": "peta", "tahun": 1258,
   "alasan": "orang Kristen kota: peta Baghdad",
   "peta": {"pusat": "Baghdad", "lonlat": [44.36, 33.31], "span": [24, 12],
            "kota": [["Baghdad", [44.36, 33.31], "kota-penting"]],
            "wilayah": [["IRAQ", [43.5, 32.3]], ["TIGRIS", [43.6, 34.6]]],
            "kapal": [], "wash": ["mongol"]}},
  {"kode": "B5-08", "tampil": "data", "tahun": 1258, "alasan": "fakta kanal",
   "data": {"judul": "THE NAHRAWAN CANAL",
            "isi": "Breached in 937, it had mostly silted up by the 1220s.",
            "sumber": ["https://en.wikipedia.org/wiki/Nahrawan_Canal"]}}
]}}
```

Kunci `blok` = nomor blok sebagai teks. Urutan entri = urutan tampil.

### Field entri

| Field | Isi |
|---|---|
| `kode` | kode baris naskah. Satu baris boleh beberapa entri (`RK2a`, `RK2b`); durasinya dibagi di batas kalimat atau koma |
| `tampil` | `still`, `peta`, atau `data` |
| `tahun` | tahun di layar; dijepit ke `[TAHUN: …]` baris itu |
| `alasan` | mengapa tampilan ini; dipakai sebagai catatan dan hubungan potongan |
| `still` | jalur `dari-…/…` di titipan, `scene-still/<berkas>` di repo, atau nama berkas tanpa ekstensi yang dicari di folder gambar profil. Still yang sama pada entri berurutan digabung; lebih dari 3 still berturut-turut diperingatkan |
| `bidik` | titik pusat gerak still, `[x, y]` 0–1; bawaan `[0.5, 0.5]` |
| `data` | `judul`, `isi` (paling banyak 15 kata, dipotong bila lebih; kartu yang hanya mengulang narasi ditolak), `sumber` (daftar; wajib, tanpa sumber alat berhenti `KURANG`, kecuali profil `khusus` episode 2). Boleh ditambah `still` untuk gambar di dalam gulungan |

### Field `peta`

| Field | Isi |
|---|---|
| `pusat`, `lonlat` | nama dan `[lon, lat]` pusat bingkai |
| `span` | `[awal, akhir]` lebar bingkai dalam derajat bujur; dibulatkan ke 12, 24, 40, 64, 120 |
| `kota` | `[[nama, [lon, lat], kelas]]`; nama negeri (profil `bukan_kota`) jadi label wilayah |
| `wilayah` | `[[NAMA, [lon, lat]]]`; nama sungai dan laut dikenali sebagai bentuk alam |
| `kapal` | `[[lon, lat]]`; dipasang hanya bila kalimatnya menyebut armada atau pelayaran |
| `wash` | id pihak (`mongol`). Dipasang hanya bila pihak disebut kalimat, punya poligon, dan beat ≥ 4,9 detik; yang dibuang dicetak |
| `jalan_sorot` | `[[dari, ke, kata_pemicu]]`; butuh kunci profil `jalan` |

### Field pilihan (`../../model-blok.md`)

| Field | Isi |
|---|---|
| `jejak` | `[{"dari": [jenis, nama, [lon, lat]], "ke": [...], "kata": "...", "unit": "..."}]`; jenis `kota-utama` atau `wilayah-naskah`; butuh profil `banner_jejak` |
| `kartu_peta` | `{"tokoh_id", "kartu_ref", "kota", "kata_nama"}`; `kota` dan `kata_nama` harus kata yang ada di kalimat |
| `sungai_padam` | `[{"sungai": "Tigris", "kata_pemicu": "legend"}]` |
| `tanpa_kota` | daftar nama kota yang tidak digambar |
| `pengecualian_model` | `{"<aturan>": "<alasan>"}` |

## Tambalan

Perbaikan per baris tanpa mengubah rencana. Berkas JSON di
`../../result/rencana/`, ditunjuk kunci profil `tambalan`:

```json
{"B1-07": {"tampil": "still", "still": "scene-still/<berkas>"},
 "B8-08": {"tahun": 1258},
 "B5-06": {"peta": {"tanpa_kota": []}, "tanpa_kota": ["Wasit"]}}
```

Kunci = `kode` entri. Field menimpa entri; isi `peta` digabung per field.
Memecah atau menambah beat lewat kunci profil `sisipan`
(`../../result/episode/README.md`).

## Batas

- `buat_blok.py` hanya menerima blok bernomor. Prolog tidak dibuat alat
  ini (MENUNGGU OWNER: dengan apa prolog naskah v3.0.0 diproduksi).
- Alat menulis ke repo: shot manifest, vo-manifest, panel, mask, salinan
  still beserta MANIFEST, dan kota baru di data fakta peta. Periksa
  `git status` sesudahnya; bahan UJI tidak ikut di-commit ke main.
