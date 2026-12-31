# Flag rules (EU4)

One rule, one home: neighbouring materials are pointed at,
not copied. CK3 coats of arms live in `../coa/`; shield
tokens that display these flags live in
`../shield/`; this folder owns only the copied
EU4 country flag images.

## Set and status

- [LOCKED Skipper 2026-12-26 11:02 WIB, "kunci 1 dan 2"]
  The full copied EU4 set — all 974 flags, one per country
  tag — is locked. Ordered by Skipper 2026-12-26 10:10 WIB
  ("Disalin gapapa. Ambil semua aset benderanya"), expanded
  10:14 WIB ("Kok cuma 18 flag. Semua flag aja"), split
  into its own folder 10:53 WIB ("flag, coa dll ini
  difolder sendiri sendiri").
- A game flag is a game invention until checked: it never
  proves a period charge, and the shield
  verified-charge note still records which charges are
  historically verified for 1251–1264.

## Source and licence, as found

- EU4 flags copied from eu4db.com `country-tags/` page
  (game version 1.37.5), `/img/flags/<TAG>.webp`, 64x64 as
  served, converted WebP to PNG with the mode as served:
  measured in `result/MANIFEST.json` 964 RGB + 10 RGBA
  (GAZ-gazikumukh, HOB-hobyo, HWK-hathawekela, ILI-illinois,
  INN-innu, MJO-majorca, MSG-mississage, NAK-nakawe,
  NEH-nehiyaw, SHU-shu). Alpha is neither invented nor
  stripped; a refresh that changes the mode counts or the
  RGBA names fails `review-qc/tests/run_fixtures.py` until
  this rule and the checklist are updated in the same package
  (vonis Skipper 2026-12-28 18:42 WIB "Perbaiki": checklist
  said no alpha, 10 files are RGBA). EU4DB creators page allows reuse in a guide, video,
  wiki or blog with the page named as source; the
  underlying game art belongs to Paradox Interactive.
- No licence beyond that statement is claimed anywhere in
  this folder. Per-file source URL and licence note are
  recorded in `result/MANIFEST.json` (`external-name:
  true`, specific name per tag). A party with no EU4 flag
  is reported as missing, never invented or substituted
  silently.

## Credit rule [LOCKED Skipper 2026-12-26]

Skipper's decision 2026-12-26 10:52 WIB on the CK3/EU4
flag licence: "gapapa lampirkan keduanya, web source fan
itu lalu juga mentioning" — attach both. Every use of an
EU4 flag from this folder must carry both credits, in the
video description and in the channel About:

1. eu4db.com, the fan web source it was copied from.
2. A mention of Paradox Interactive as the owner of the
   game art, and of Europa Universalis IV as inspiration.

Ready-to-paste description template (the only template,
for EU4 and CK3; drop the CK3 line when no coat is used
and the EU4 line when no flag is used):

```
Flag and coat-of-arms artwork: Paradox Interactive
(Crusader Kings III / Europa Universalis IV), which also
inspired this series' map presentation.
CK3 coats sourced via ck3db.com (unofficial fan reference):
https://ck3db.com/coat-of-arms
EU4 flags sourced via eu4db.com (unofficial fan reference):
https://eu4db.com/country-tags/
```

The About page carries the same two mentions in short
form: Paradox Interactive (CK3/EU4 art and inspiration)
plus ck3db.com and eu4db.com as the fan sources. A video
that uses a flag from this folder without both credits in
its description fails review; the per-file source URL and
licence note in `result/MANIFEST.json` are the record
behind the credit, not a substitute for it.

## How to refresh

Run `python3 creator/scripts/ambil_flag.py` from this
folder. It re-fetches eu4db.com, downloads only missing images into
`result/` and merges `result/MANIFEST.json` (a re-fetched
entry is replaced; only its old `status` is kept), and prints the total plus every
failure by tag. A failed fetch is reported, never filled
from another party.

## Daftar izin flag + tutup flag mentah [vonis Skipper 2026-12-28 20:23 WIB]

Vonis persis (bagian flag): "Oke minta sonnet terapkan."
("terapkan" = dua saran: daftar izin flag dan tutup pin flag
mentah; kalimat lanjutannya soal troop, rumahnya `../troop/`).

1. **Daftar izin.** Ref file flag sah hanya bila file itu sumber
   flag pihak terpetakan `PARTIES` (`../shield/`, game `eu4`; kini
   `MAM-mamluks.png` dan `TEU-teutonic-order.png`). Berlaku di slot
   mana pun termasuk pencatatan sumber, semua tahun dan episode.
   Pihak di luar `PARTIES` tidak boleh menyatakan `sumber_coa`
   `flag`. Kategori inventaris `flag` yang dipakai wajib ref file
   izin. Menambah pihak = satu baris `PARTIES` + vonis Skipper.
2. **Tutup flag mentah.** PNG `result/` (termasuk pihak sah, salinan
   ganti nama, symlink) tidak boleh di slot tampil: pin, aset,
   furniture, banner, simbol, base, jalan, dst. Flag hanya tampil
   lewat token shield. Field pencatatan sumber (`inventaris_aset`,
   `asal_aset`, `coa_id`, `coa_ref`, `sumber_coa`) bukan slot
   tampil dan tetap boleh menyebut file sumber (tunduk butir 1).

Satu definisi `creator/scripts/flag_izin.py`, fail-closed di gate 04,
adapter `plan_ke_beat`, renderer `render_frame_peta`/grammar, gate 08.
Daftar tolak anakronistik di bawah tetap berlaku sebagai **lapis
kedua**: tidak ada di daftar tolak BUKAN izin tampil.

## Flag anakronistik beat periode [vonis Skipper 2026-12-28 18:42 WIB "Perbaiki"]

Perpustakaan ini memuat flag semua era; set terkunci bukan
izin tampil di semua beat. Aturan digate [2026-12-29, review
Opus T10; menggantikan aturan "beat episode 2 Baghdad" yang
SUPERSEDED]: beat bertahun ≤1264 di episode mana pun FAIL
(termasuk kilas balik dan episode 1204), tahun >1264 bebas;
beat tanpa tahun digate bila rentang episodenya berakhir ≤1264.
Rentang episode dibaca dari header plan `tahun_episode`
[awal, akhir], lalu data episode (rel-timeline/creator/support/data-episode). Header
`episode: 1` legacy tanpa rentang tidak digate. 1264 = batas
sah daftar tolak, bukan rentang satu episode; daftar ini tidak
memuat negara yang baru berdiri antara tahun episode dan 1264.
Flag negara modern/formable pasca-periode FAIL — daftar tolak eksplisit
49 tag di
`creator/scripts/flag_periode.py` (`FLAG_TOLAK_PERIODE`, satu
definisi dipakai gate 04 `shotplan_check` dan gate 08
`gate_aturan`), termasuk USA, AUS Australia, CAN Kanada,
MEX Meksiko, BRZ, CHL, COL, PEU, VNZ, PRG, CUB, HAT, CAM,
ALA, CAL, TEX, LOU, FLO, QUE, AOT, NZL, GER, ITA, SPA, RUS,
GBR, NED, AUH, PRU, GRE, SWI, RMN, ROM, TUR Ottomans, ISR,
IRQ, SYR, LEB, ARB, PER, EGY, AFG, KOR, KHA, MUG, MNG, QNG,
YUA Yuan, EIC. Ref `<TAG>-<slug>` ditolak dengan atau tanpa
ekstensi `.png` (R4: `USA-united-states` saja FAIL), dan
nilai party/pihak/negara nama modern sama-sama ditolak,
termasuk slug egypt, korea, mongolia, persia (R4); prosa VO
yang menyebut nama itu tidak digate di sini. Pengecualian
wash (R4): wash/mask negara bernama wilayah/entitas periode
Syria, Iraq, Arabia, Rus LOLOS — nama itu label wilayah,
bukan flag; hanya ref flag-nya (`SYR-syria.png` dst) yang
ditolak, dan di luar konteks wash nilai party nama itu
tetap ditolak. Polity yang
sungguh ada 1251–1264 (England, France, Portugal, Norway,
Sweden, Scotland, Bulgaria, Serbia, Croatia, Byzantium,
Holy Roman Empire, Mamluks, Teutonic Order) tidak ada di
daftar tolak; pihak periode tetap wajib aset pihak persisnya,
jangan substitusi negara modern penerusnya (Goryeo bukan
Korea, Mamluk bukan Egypt modern, Mongol bukan Mongolia
modern). Menambah/mengurangi tag tolak = edit
`flag_periode.py` + seksi ini paket yang sama, tes negatif
di fixture flag/04/08.

## Kapan dipakai

Folder ini perpustakaan sumber, bukan simbol siap tayang
(penegakan: seksi daftar izin di atas).
Flag EU4 dipakai hanya bila CK3 tidak punya CoA pihak itu
(kini Mamluk dan Teutonic), dan di peta tampil lewat
`../shield/` atau `../banner-label/`; jangan tempel PNG
64x64 mentah ke frame atau menyebutnya bendera asli periode
itu. Template kredit di atas satu-satunya untuk EU4 dan CK3:
hapus baris CK3 bila tidak ada CoA, baris EU4 bila tidak ada
flag. Verified-charge record:
`../shield/creator/scripts/shield.py`. Refresh script hanya
mengunduh gambar yang belum ada; tarik objek LFS dulu.
