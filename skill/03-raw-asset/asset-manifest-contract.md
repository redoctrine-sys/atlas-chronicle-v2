# Asset-manifest contract (03 ↔ 04, one shape)

Canonical home for the stage-03 asset manifest shape. Readers:
the `*/review-qc/scripts/*_check.py` gates in this stage and
stage 04 `shotplan_check.py`. Shared code: `asset_manifest.py`
(this folder) — classification and file verification live there
only, never copied per checker.

## The one shape

A plain JSON **list** of entries — the shape of the real
`*/result/MANIFEST.json` files. The legacy `{"items": [...]}`
wrapper is rejected by name; it is not a second accepted shape.

Two entry kinds share the list:

| Kind | Fields | Cited by |
|---|---|---|
| inventory (repo asset library) | `name`, `size`, `sha256`, `licence`, `status` (+ optional `source`, `old_name`) | `name` (path under the result dir) |
| selection (episode slot proof) | `id` (+ optional `slot_id`), `path`, `sha256`, `status`, `licence_status`, + the owning skill's domain fields | `id` / `slot_id` |

An entry is a selection entry iff it carries `id` or
`licence_status`. Domain fields (card_type, kind, token, route/QC,
surface, layer, element/font) are required and judged only on
selection entries; an inventory entry makes no domain claim, so the
domain check is NOT MEASURED for it, never passed by silence.

## Status classes

`status` is free text on inventory entries (it carries the verdict
record) and an enum on selection entries. `classify_status()` in
`asset_manifest.py` derives the one machine class:

- `locked` — verdict recorded (locked/terkunci, not negated:
  "not locked"/"belum kunci"/"belum terkunci"/"belum dikunci"/
  "tidak terkunci"/"not yet locked" are NOT locked — review
  Sonnet raw1-5 X2, vonis Skipper 2026-12-28 18:42 "Perbaiki";
  without a test/uji marker such text is `unclassified`).
- `test` — test/candidate material.
- `unselected` — text carries UNSELECTED: selection is **pending
  Skipper**. Reported as pending/HELD; never treated as locked,
  never decided by a checker. (256 of 370 repo entries at
  2026-12-25.)
- `episode-material` — materi per episode (still/data-sheets/rel
  hasil generate/cari per episode; text carries `episode-material`
  or `materi episode`/`materi/bukti episode`, lane A rescan P0-2
  2026-12-27). The model/rules are what gets locked; the material
  is not awaiting a selection verdict, so it is **not** HELD as
  pending selection and not counted `unselected`. It is not
  `locked` either: citing it at sheet stage warns (QC per asset
  still required), render requires locked/QC-pass recorded in the
  entry status. A leading test/locked verdict still wins over the
  material note ("test/locked — ...; UNSELECTED — materi/bukti
  episode" classifies test/locked, never unselected/HELD; the
  178 still entries so written were the audit 2026-12-27
  misclassification). Selection entries keep the LOCKED/TEST enum;
  episode-material is an inventory class.
- `superseded` — withdrawn/superseded entry (leading verdict,
  bracketed or not: `[SUPERSEDED … by locked model]` is
  superseded, never locked).
- `unclassified` — no verdict class in the text (74 of 370 at
  2026-12-25). Inventory reports it; citing it in a shot plan
  fails NOT MEASURED until a human classifies it.

Usage rules: render requires `locked`; `test` warns at sheet stage
and fails at render; `unselected` is HELD at sheet stage (pending
Skipper) and fails at render; `episode-material` warns at sheet
(not HELD) and fails at render without locked/QC-pass recorded;
`superseded` fails at any stage.

## Skema inventaris per beat (03 ↔ 04)

Canonical home for the per-beat raw-asset inventory field schema
(lane A rescan P0-1, 2026-12-27). The beat field itself is
`inventaris_aset` in the shot manifest (04 manifest-contract);
this section owns what each category entry must carry so the
inventory is machine-readable, not prose. Enforced by 04
`shotplan_check.py` (missing fields FAIL render, WARN sheet).

Every category folder under `03-raw-asset` (read from disk at
check time) gets exactly one entry per beat:

| Field | `dipakai` | `tidak-dipakai` |
|---|---|---|
| `status` | `dipakai` | `tidak-dipakai` |
| `ref` / `alasan` | `ref`: specific asset/ref (string or list) | `alasan`: non-empty reason |
| `trigger` | wajib: kata/beat pemicu pemakaian kategori ini | — |
| `ukuran` | wajib: `[w,h]` px at 1080p, or text (`fullscreen`, `50x61`, …) | — |
| `wash_state` | wajib: `wash` \| `non-wash` \| `tidak-relevan` | — |
| `palet` | wajib: palette/recipe the asset is rendered in (`palet-v4` for environment/map material; Rel categories declare `rel-terkunci-dikecualikan-palet-v4`, Rel is exempt from palet v4 — see rel-thumbnail/rel-timeline rules) | — |
| `zoom_frame_km` | wajib numerik km on map beats, equal to beat `frame_km`; absent/null off map beats | — |

Cross-checks: `environment` dipakai on a map beat must declare
`palet: palet-v4` (environment §1L) and `wash_state` matching the
beat `mask[]` (`wash` iff mask non-empty — wash only event/VO
area, never wash-all); beat content (peran/pasukan/furniture/
simbol) may not contradict `tidak-dipakai`; `pin-api` dipakai
FAILs (api dihapus semua, Skipper 2026-12-27). Sublayer
kota/label/jalan on kontinu beats: 04 manifest-contract.

## Georeferensi (panel, jalan, mask)

Entri gambar yang ditempel di panel peta mencatat koordinatnya:
`bbox [lon0,lat0,lon1,lat1]`, dan untuk mask wilayah juga
`proyeksi: mercator`. Gate 04, adapter 05, dan renderer menolak mask
tanpa keduanya, dan menolak bbox plan (panel/jalan) yang beda dari
bbox entri. 24 mask world 20261226 bertanda `proyeksi: robinson`:
arsip, tidak bisa dipakai di panel Mercator. Buat versi Mercator
dengan `environment/creator/scripts/buat_mask_panel.py`; field
`entri_manifest` di meta-nya siap disalin ke MANIFEST. (R-14,
2026-12-29)

## Catatan kerja

[Skipper 2026-12-29 16:11 WIB "Jadi walaupun muse yang mengerjakan.
Harusnya tetap bisa di record"] Setiap berkas hasil kerja, siapa pun
pembuatnya, membawa `catatan_kerja`. Ukurannya: orang yang tidak ikut
bekerja bisa membuat ulang berkas itu dari catatannya saja.

| Field | Isi |
|---|---|
| `siapa` | nama agent atau orang yang membuat; bila yang mencatat orang lain, sebut juga |
| `tanggal` | tanggal dibuat, dengan jam WIB bila ada |
| `diminta` | kata asli permintaannya, siapa yang meminta, kapan |
| `alat` | nama alat atau model dan versinya, juga versi library yang menentukan hasil |
| `cara` | perintah persis dari folder repo, atau prompt utuh yang benar-benar dikirim (teks, gambar acuan dan sha256-nya, seed, percobaan ke berapa) |
| `versi_repo` | commit repo yang dipakai |
| `diperiksa` | siapa memeriksa, bagaimana, hasilnya, dan apa yang belum diperiksa |

Di entri yang sama tetap wajib: nama berkas, `sha256`, `licence`
(atau `license`), dan `status` UJI atau terkunci. Gambar AI juga
`gambar_ai: true`.

- **Tidak tahu ditulis tidak tahu.** Isinya `tidak diketahui:
  <sebabnya>`, minimal satu alasan. Kosong ditolak; mengarang dilarang.
  Aset yang `cara`-nya tidak diketahui tetap boleh dipakai, tetapi
  pemeriksa menyebutnya `TIDAK BISA DIULANG`.
- **Jangan menyalin permintaan sebagai `cara`** bila yang dikirim ke
  alat berbeda. Yang dicatat adalah yang dikirim.
- **Rumah catatannya.** Aset di repo: MANIFEST kategorinya. Gambar yang
  menunggu vonis dan belum masuk repo: `celah_aset.calon[]` di shot plan.
  Suara: `catatan_kerja` di kepala vo-manifest. Musik dan efek suara:
  `asset-catalog.json` di 06.
- **Aset sebelum aturan ini** (3068 berkas) didaftar di
  `aset-sebelum-catatan.txt`. Daftar itu hanya boleh menyusut: begitu
  berkasnya dibuat ulang atau diganti, sha256-nya baru dan catatannya
  wajib. Jangan menambah baris untuk meloloskan aset baru.

```text
# mencatat satu berkas; sha256 dan ukuran dihitung sendiri
python3 skill/03-raw-asset/asset_manifest.py --daftar <berkas hasil> \
    --manifest skill/03-raw-asset/<kategori>/result/MANIFEST.json \
    --siapa "<nama>" --diminta "<kata asli permintaannya>" \
    --alat "<alat dan versinya>" --cara "<perintah persis>" \
    --versi-repo <commit> --diperiksa "<siapa, bagaimana, hasilnya>" \
    --source "<asal>" --licence "<lisensi>" --status "<UJI: ...>"

# memeriksa semuanya: 0 lengkap, 1 ada yang ditolak
python3 skill/03-raw-asset/asset_manifest.py --cek-catatan
```

Prompt panjang: `--cara-berkas <prompt.txt>` menggantikan `--cara`.
Mask wilayah: `buat_mask_panel.py --masuk-manifest` menulis catatannya
sendiri dan menolak bila `--siapa`, `--diminta`, atau `--diperiksa`
kosong.

Contoh lengkap yang terbukti bisa diulang (sha256 sama sesudah dibuat
lagi):

```json
"catatan_kerja": {
  "siapa": "Claude (sesi cloud)",
  "tanggal": "2026-12-29",
  "diminta": "\"Tambahkan ketiganya\": Kairo, Damascus, Baghdad, dan Mekkah satu layar di prolog (Skipper 2026-12-29 12:31 WIB)",
  "alat": "Pillow",
  "cara": "python3 -c \"from PIL import Image; Image.open('<panel span120>').crop((1376, 439, 3680, 1735)).save('<berkas.png>')\"",
  "versi_repo": "1027d0f",
  "diperiksa": "Claude 2026-12-29 16:18 WIB: dibuat ulang dengan perintah ini, sha256 sama. Belum dilihat Skipper"
}
```

Yang menegakkan: `--cek-catatan` (tes `scripts/tests/test_catatan_kerja.py`)
dan adapter `plan_ke_beat.py`: aset tanpa catatan lengkap ditahan di
mode uji dan ditolak di final. Penanda uji dikecualikan, karena final
memang menolaknya.

## Meminta atau mengganti aset lewat agent lain

[Skipper 2026-12-29 17:17 WIB "jangan lupa setiap flowmu dicatat dan
dipush ya, seperti permintaan pasukan mongol ini"] Berlaku untuk
kategori mana pun dan episode mana pun.

1. **Lihat dulu.** Buka aset yang ada dan lihat gambarnya. Baca aturan
   pakainya di kategori itu, lalu cek apakah ada shot plan yang
   memanggilnya.
2. **Tulis yang salah dan yang harus tetap.** Yang tetap ditulis dengan
   angka: ukuran px, transparansi, letak lapisan yang menumpang di
   atasnya.
3. **Minta izin Skipper** untuk perubahannya, sebelum meminta gambar.
4. **Kirim satu permintaan lengkap**: berkas asal, yang diganti, yang
   dilarang, yang tetap, tempat dan tahunnya, jumlah versi, tempat
   simpan, nama berkas, dan catatan yang harus ikut kembali. Teksnya
   disimpan utuh, bukan diringkas.
5. **Hasil masuk repo titipan** `atlas-titipan`, berstatus UJI, dengan
   catatan per berkas: prompt yang benar-benar dikirim, alat dan
   versinya, seed bila ada, percobaan ke berapa, sha256. Berkas lama
   tidak ditimpa; hasil baru memakai nama lama dengan versi baru.
6. **Periksa hasilnya** dengan daftar di bawah. Yang salah diminta ulang
   dengan menyebut yang salah saja dan "selain itu sudah benar".
7. **Skipper memilih versinya.** Baru sesudah itu berkasnya masuk repo
   ini dengan `--daftar`, lalu `--cek-catatan` harus lulus.

Selama belum sampai langkah 7, pekerjaannya satu baris di
`MANIFEST-DATA-LUAR.md` "Sedang dikerjakan di luar repo".

Yang diperiksa di langkah 6, buka gambarnya, jangan hanya catatannya:

- sha256 sama dengan catatan; ukuran dan transparansi sama dengan yang
  diminta;
- bagian yang harus tetap tidak bergeser: tumpuk dengan versi lama atau
  dengan lapisan di atasnya;
- pakaian, senjata, alat, lampu, tanaman, dan bangunan benar untuk tahun
  dan tempat itu. Yang pernah lolos dari pembuatnya: alat bidik mirip
  teropong, lampu kaca, pena bermata logam, cap merah mirip stiker,
  ksatria Eropa membawa banner Mongol;
- huruf di dalam gambar: ejaan, jenis huruf, dan letaknya persis seperti
  yang diminta;
- tidak ada lambang, tulisan, atau tanda yang tidak diminta;
- area subtitle tenang, dan tulisan "AI generated" ada bila gambarnya
  tampil sendiri di layar.

### Contoh: pembawa banner Mongol (belum selesai)

Asal: Skipper 2026-12-29 17:10 WIB "lalu logo banner kain ga pernah
dipakai?". Izin mengganti pembawanya: 17:14 WIB "Boleh". Banner berlambang
Mongol itu dibawa ksatria Eropa berhelm dan berzirah pelat, dan ada
bercak krem di sudut kiri bawah kainnya. Yang tetap: kain, tiang,
377x1000 px, dan letak lambang lapis 2 (x 94 sampai 281, y 206 sampai
393). Langkah 1 sampai 4 selesai; langkah 5 sampai 7 belum. Teks yang
benar-benar dikirim ke Muse, 17:15 WIB:

> Satu permintaan gambar lagi, Ridho sudah setuju: pembawa banner kain
> Mongol. File sekarang di atlas-chronicle-v2:
> skill/03-raw-asset/banner-label/result/20261227-baghdad-banner-label-banner-mongol-swallowtail-layer1-base-alpha-uji-v0.1.0.png
> (377x1000, latar transparan). Pembawanya masih ksatria Eropa. Ganti
> hanya orangnya menjadi prajurit Mongol sekitar tahun 1258: baju zirah
> lamelar kulit dan besi, jubah deel, helm kerucut dengan pelindung
> leher, sepatu bot kulit, perisai bundar kecil. Tanpa jubah putih, zirah
> pelat, atau lambang apa pun. Kain, tiang, posisi, ukuran, dan gaya
> gambarnya tetap sama persis, supaya lambang layer 2 tetap pas di tengah
> kain. Tolong bersihkan juga bercak krem di sudut kiri bawah kain. Buat
> 2 versi. Simpan ke atlas-titipan main, dari-muse/banner-kain/, nama
> lama dengan v0.2.0-a dan v0.2.0-b, tetap UJI, beserta catatan utuh per
> berkas: prompt yang benar-benar dikirim, alat dan versinya, seed bila
> ada, percobaan ke berapa, sha256.

## Licence

Selection entries: `licence_status` against the allowlist in
`asset_manifest.py`. Inventory entries: free-text `licence` mapped
onto the same allowlist by phrase; unresolved text (e.g. "verify
before reuse") is licence-pending — reported in inventory, fails
when the entry is selected/cited. Unlisted licences (BELUM,
unclear, NC-SA, all-rights-reserved…) fail. A recorded
"licence NOT verified" (scroll border clipart, compass, kartu
tokoh and family-tree references) is always licence-pending,
even when another part of the entry is OFL or own work; it never
passes by silence. Own/project generative work recorded as such
is `own-generated`; a provenance gap written in the entry
("prompt/model not recorded") stays on record but is not a
third-party licence question. Paradox game art passes only with
both recorded credits (fan source ck3db.com/eu4db.com + Paradox
Interactive credit), per the locked credit rule in
`flag/creator/flag-rules.md`. Free-text phrases match as whole
words/phrases, never as substrings inside other words (X1):
"limited editorial use" contains "mit" but is not MIT, "disc"
is not ISC, "absurd" is not BSD; such text stays pending/fail,
never `ok` by substring. One exception (R3, review Sonnet
ulang 2026-12-28): the GPL family matches by pattern
`(?<![a-z0-9])[al]?gpl` with no trailing word boundary, so
versioned variants ("GPLv3", "AGPLv3", "LGPLv2.1",
"GPLv2 only") FAIL, including mixed with an ok phrase
("own code, GPLv3" is fail, never ok). Fixture negatif in
banner-label and flag `review-qc/tests/run_fixtures.py`.

## File proof

`sha256` (+ `size` when declared) is verified against the file
under `--assets-dir`. A Git LFS pointer file is verified against
its `oid`/`size` — the pointer is the repo's stored form for large
assets and its oid is the object's sha256. Pointer/manifest
disagreement fails exactly like a bad hash.

## Checker modes

Default: `checker manifest.json slots.json --assets-dir DIR` —
slot coverage (a slot citing an `unselected` entry is HELD exit 2,
pending Skipper) plus file proof. Missing slots/assets-dir is
NOT MEASURED exit 2, never PASS.
`--inventory`: `checker manifest.json --assets-dir DIR --inventory`
— integrity of a whole library manifest, with pending counts
(unselected / unclassified / licence-pending) printed. Exit 0 means
integrity measured and clean; it does **not** select anything.
