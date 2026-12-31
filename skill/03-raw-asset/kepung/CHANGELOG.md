# Changelog — kepung

## [2.3.1] - 2026-12-31

- Who: Claude Opus 5.6; permintaan user 2026-12-31 (audit kode, kelompok A dan B).
- What: Berkas penunjuk LFS = FAIL, bukan lulus tanpa diukur.
- Why: audit kode 2026-12-31.

## [2.3.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 17:34 WIB: "oh iya di trebuchet dll bisa gak dipakai? di raw asset ada"; 17:35 WIB "Boleh", atas aturan trebuchet boleh muncul di pengepungan yang sumbernya mencatat alat itu [LOCKED]. Rupa dan geraknya: 17:50 WIB "boleh, kunci" [LOCKED].
- What: kepung_pakai.cek_sumber_mesin: mesin-kepung boleh dengan kata pengepungan bila `sumber` {kota, tahun, rujukan, kutipan} cocok. mesin_pakai.py: waktu, letak, dan gambar mesin serta batunya di beat bergerak; serpihan dan tepi keunguan dibersihkan saat digambar, berkas terkunci tidak diubah.
- Why: naskah tidak menyebut trebuchet, jadi asetnya tidak pernah terpakai walau sumbernya mencatat.
- Tests: kepung/review-qc/tests/test_kepung_pakai.py (sumber, waktu, letak, gambar; lulus dan gagal), test_kepung_renderer, test_gerak_peta.

## [2.2.0] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 19:26 WIB persis: "Aturan pakainya terapkan ke renderer" (kategori 8 kepung). Tanpa commit/push.
- What: modul validasi bersama creator/scripts/kepung_pakai.py (jenis->file terkunci persis, war/micro saja, kata_pemicu semantik aksi di VO, dikepung/besieged/crossed saja FAIL, lonlat/tinggi, ford ditolak belum ada aset + validasi ford skematik); kepung-rules propagasi renderer kini menggambar; tes test_kepung_pakai positif+negatif.
- Why: aturan kapan-pakai ditegakkan gate 04 + adapter + renderer satu definisi, bukan catatan saja.

## [2.1.0] - 2026-12-26

- Who: Kowalski (lane F2) menerapkan review Opus sungguhan
  per kelompok + laporan lane A kapan-pakai, atas perintah
  Skipper 2026-12-26 23:05-23:06 WIB. Model terkunci tidak
  diubah; yang belum divonis tetap [TEST pending Skipper];
  tidak ada file dihapus.
- What: Kapan-pakai per simbol + trigger VO, status tetangga terkini (contact/kompas LOCKED, scale bar tidak dipakai), checker kenal pointer LFS, fixture manifest baru.
- Review perbaikan Opus: temuan lanjutan diterapkan di paket yang sama.
- Why: status LOCKED/TEST/UNSELECTED dan aturan kapan-pakai
  harus konsisten antar SKILL/README/rules/MANIFEST/checker
  supaya perencana shot-plan tidak menebak dan aset
  superseded/NOT verified tidak lolos diam-diam.

## [2.0.0] - 2026-12-26

- Who: Kowalski, on Skipper's verdict 2026-12-26 19:56 WIB
  ("selain contact panah, kompas dan scale itu kunci"), after he
  asked whether the generative alpha symbols are general or
  by-story and was told general.
- What: ponton, tanggul and mesin kepung locked as the generative
  alpha symbols from that evening's sheet, replacing the v1.0.0
  code-painterly tokens under the same result filenames; proof
  contact sheet in `result/contact-sheet/`; manifest rewritten
  (generative source, locked status); `kepung.py` code renderer
  deleted (recoverable from git history), `kepung_check.py`
  checker added; stage README and data-sheets pointer updated.
- Why: Skipper locked these three only; panah-contact, kompas and
  scale-bar were explicitly excluded and stay unlocked by this
  verdict. Major bump: locked form replaces the [TEST] code form.

## [1.0.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 17:47 WIB
  ("Yaudah. Terapkan saran mereka" + "kalau perlu generatif
  gapapa"), applying the Opus+Gemini data-sheet/raw-asset review.
- What: new specific folder `kepung/` (ownership checker + stage
  README registered); code-painterly alpha tokens ponton,
  tanggul, mesin-kepung in `result/` via
  `creator/scripts/kepung.py --alpha-dir result`, deterministic.
- Why: siege tokens were a named gap with no home; specific
  folders, no container (Skipper 2026-12-26). Form is
  [TEST pending Skipper], not locked by this entry.
