# Mulai di sini — satu halaman (Opus 2026-12-28 rek.9)

Repo ini membuat episode Atlas Chronicle dari naskah sampai MP4.
Target realistis: video sah dan konsisten, bukan identik antar-LLM.
Pilihan gambar tetap butuh vonis mata Skipper.

## Urutan kerja
1. `01-script` naskah (kata terkunci tidak diubah tanpa izin).
2. `02-voice-over` VO per baris; timing VO = penggaris shot plan.
3. `03-raw-asset` aset terkunci per kategori (daftar 1-19 di
   `skill/03-raw-asset/README.md`); status TEST/UJI tidak naik
   jadi terkunci tanpa vonis Skipper.
4. `04-shot-plan` manifest per blok; gate:
   `python3 skill/04-shot-plan/story-and-shots/review-qc/scripts/shotplan_check.py --manifest <manifest.json> --stage sheet`
   PASS gate BUKAN bukti gambar ada: efek[]/popup/peran data tidak
   digambar renderer sah (tabel satu sumber
   `skill/05-video-creator/motion/creator/scripts/kemampuan_renderer.py`,
   WARN EFEK-/POPUP-/PERAN-TAK-TERGAMBAR).
5. `05-video-creator` adapter `plan_ke_beat.py` (menulis `beats[]`)
   -> renderer sah `render_frame_peta.py --kode <KODE>`, satu beat per
   panggilan (ep2+ 1080p, fps 24). Beat war/micro keluar PNG, belum
   video (menunggu vonis). Perintah lengkap: README.md.
6. `06-audio`, `07-assembly` (subtitle dibakar di assembly),
   `08-qc` checklist pra-tampil + registri cacat.

## Episode baru
Ikuti `CHECKLIST-EPISODE-BARU.md` + `MANIFEST-DATA-LUAR.md`.
Data episode lama (Baghdad: collage, tahun, periode flag) tidak
boleh dipakai diam-diam untuk episode lain; pihak/mask yang belum
ada = penolakan menyebut data yang kurang, bukan tebakan lambang.

## Berhenti dan tanya Skipper bila
Daftar lengkap yang menunggu vonis: `CHECKLIST-EPISODE-BARU.md`
bagian "Menunggu vonis Skipper".

- mau mengunci still/ukuran/mask/banner UJI, mengubah kata
  terkunci, push, menghapus file/branch, mengeluarkan uang;
- port vs pensiun `efek_beat.py`, beat `tahan`, v2.9 vs v1.1:
  keputusan tertunda, jangan diputus sendiri.
