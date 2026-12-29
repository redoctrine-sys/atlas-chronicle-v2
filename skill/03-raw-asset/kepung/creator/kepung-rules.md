# kepung rules

One rule, one home: neighbouring asset folders are pointed at, not
copied. This folder owns siege symbols only; troop blocks live in
`../troop/`, contact mark in `../panah-contact/`, bases and map
furniture (kompas) in `../environment/`, labels in
`../typography/`.

- [LOCKED Skipper 2026-12-26 19:56 WIB] Ponton (boat bridge),
  tanggul (earth ramp/dike) and mesin kepung (trebuchet) are the
  generative alpha symbols in `result/`
  (`20261226-umum-kepung-*-alpha.png`), locked from the generative
  symbol sheet shown that evening. They are general symbols, not
  story-specific: the same three serve any siege, and they claim
  no exact historical form for a named siege. Alpha is separate
  per symbol (corner alpha 0, verified by
  `creator/scripts/kepung_check.py`).
- [LOCKED Skipper 2026-12-26 19:56 WIB] Scope of that verdict:
  panah-contact, kompas and scale-bar from the same sheet were
  explicitly excluded ("selain contact panah, kompas dan scale
  itu kunci") and are not locked by it.
- A shot using one names the action in the shot plan
  (acting-troops law home: motion constraint rules, pointed to
  from `../troop/`); an idle siege symbol with no narrated action
  is not drawn. Production scale/placement stay shot data; the
  locked PNGs are not redrawn per story.
- Superseded: the code-painterly tokens and
  `creator/scripts/kepung.py` (v1.0.0, [TEST]) are replaced by
  the locked generative symbols and deleted, recoverable from git
  history before this lock. Do not regenerate code tokens over
  the locked files.

## Kapan dipakai (lane A + Opus review 2026-12-26)

- War/micro, hanya bila aksinya dinarasikan: ponton hanya
  bila jembatan perahu disebut ("bridge of boats")
  [TEST pending Skipper], bukan
  untuk VO "crossed" saja (ford belum ada asetnya); tanggul
  hanya bila pekerjaan tanah kepung disebut; mesin kepung
  hanya bila mesin pelontar disebut, atau bila sumbernya
  mencatatnya (bagian berikut). Kata "dikepung" saja
  tidak cukup untuk ketiganya.
- **Mesin kepung bersumber** [LOCKED Skipper 2026-12-29 17:35 WIB
  "Boleh", atas pertanyaan "Boleh aturannya kuubah: trebuchet boleh
  muncul di pengepungan yang sumber sejarahnya memang mencatat alat
  itu?"]. VO cukup menyebut pengepungannya ("siege", "besieged"), bila
  simbolnya membawa `sumber {kota, tahun, rujukan, kutipan}`: kota dan
  tahunnya sama dengan pengepungan di beat itu, dan kutipannya
  menyebut mesin pelontar. Tanpa itu tetap ditolak. Ponton dan tanggul
  tidak ikut aturan ini. Bentuk mesinnya simbol umum, bukan klaim
  bentuk persis tahun itu.
- Simbol kepung tidak menggantikan ring pengepung; shot
  pengepungan tetap wajib tertutup (acting-troops law,
  home di motion constraint-rules).
- [Vonis Skipper 2026-12-28 19:26 WIB persis: "Aturan
  pakainya terapkan ke renderer"] Aturan kapan-pakai di
  atas kini ditegakkan mesin satu definisi
  `creator/scripts/kepung_pakai.py` di tiga pintu: gate
  04 `shotplan_check.py` (simbol ponton/tanggul/mesin-
  kepung wajib zoom war/micro, kata_pemicu semantik
  aksinya di VO — "dikepung"/"besieged"/"crossed" saja
  FAIL — lonlat sah, tinggi>0, aset_ref file terkunci
  persis jenisnya; ford hanya skematik tercatat belum
  ada, klaim aset terkunci FAIL), adapter
  `plan_ke_beat.py` (simbol kepung -> beat still
  kepung[] xy dari lonlat panel + asal_aset; beat
  kontinu ber-kepung ditolak jelas, tidak hilang
  diam-diam), dan renderer sah `render_frame_peta.py`
  (kepung[] digambar layer troop-banner §1N gabung
  kanvas banner, di atas pin di bawah label; validasi
  penuh fail-closed sebelum gambar termasuk alpha sudut
  bersih; deklarasi memuat kepung[] apa adanya).
  Ponton [TEST pending Skipper] di atas tetap statusnya:
  yang diterapkan vonis ini adalah aturan pakainya ke
  renderer, bukan penguncian baru.
- Vonis 19:56 hanya mengunci tiga simbol ini. Status
  terkini tetangga: contact terkunci di `../panah-contact/`,
  kompas terkunci di `../environment/` §1A; scale bar
  tidak dipakai [LOCKED Skipper 2026-12-26 19:57 WIB].

## Mesin kepung di beat bergerak [LOCKED]

Tampilannya LOCKED Skipper 2026-12-29 17:50 WIB "boleh, kunci", atas
pertanyaan "Boleh tampilan trebuchet ini dikunci dan masuk repo?".
Acuannya klip 9 detik kepungan Baghdad (B4-12, lalu B4-15), sha256
berawalan `f6cb677a582f`, di luar repo. Yang terkunci: mesin muncul
bersama kalimatnya, lengannya diam, batunya melengkung ke tembok, dan
letak yang tidak tercatat sumber ditandai skematik.

Satu definisi waktu, letak, dan gambar: `creator/scripts/mesin_pakai.py`.
Contoh: B4-12, kepungan Baghdad 1258.

Alur:

1. Cari sumber yang menyebut mesin itu di pengepungan yang sama. Baca
   halamannya, salin kutipan pendeknya ke `sumber`. Tidak ketemu:
   jangan pakai mesinnya.
2. Tulis simbol `mesin-kepung` di `simbol[]`: `kata_pemicu` kata
   pengepungannya, `muncul {kata, geser}`, `tinggi` 80 sampai 150 px,
   `lonlat` pojok kiri atas gambarnya, `skematik: true` bila letaknya
   tidak disebut sumber.
3. Letakkan di belakang barisan pengepung, lengannya ke arah kota.
   Lengan di gambar terkunci mengarah ke kiri, jadi mesinnya di sisi
   kanan kota.
4. Batu: `lempar [{ke_lonlat, mulai, lama}]`, paling banyak dua per
   beat, minimal 1 detik, jatuh di tembok.
5. Jalankan adapter sampai 0 ditolak, render adegan itu, tonton per
   1/6 detik.

Yang tetap:

- Gambar terkunci tidak dipotong dan berkasnya tidak diubah; hanya
  batunya yang bergerak. Serpihan lepas dan tepi keunguan dibersihkan
  saat digambar.
- Tidak ada ledakan, api, atau retakan tembok.
- Ditolak: menutupi nama, subtitle, legend, tulisan "AI generated",
  atau pasukan; berdiri di air; batu jatuh jauh dari tembok; batu
  terlempar sebelum mesinnya terlihat.

Sumber Baghdad 1258 yang sudah dibaca (2026-12-29): Rashiduddin,
Jami'u't-Tawarikh, terjemahan Thackston, di deremilitari.org
(RESOURCES/SOURCES/baghdad.htm). Pelontar dipasang di depan Menara
Ajami dan menjebolnya; menara itu hancur Jumat 1 Februari 1258. Batu
didatangkan dari Jalula dan Jabal Hamrin, dan batang kurma ikut
dilempar. Halaman itu sendiri tidak mencantumkan penerjemahnya; namanya
dari halaman sumber Rashiduddin di situs yang sama. Letak Menara Ajami
di denah belum terukur, jadi letak mesin ditandai skematik.
