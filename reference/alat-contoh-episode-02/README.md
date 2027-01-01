# Alat dan rencana: contoh dari episode 2 (Baghdad)

Dipindahkan 2027-01-01 dari repo titipan (cabang
`claude/serah-terima-sonnet`, atas perintah Skipper) supaya agen lain bisa
melihat cara kerjanya. **Contoh, berlaku juga untuk episode lain sebagai
pola**, bukan jalur produksi resmi dan bukan rumah aturan: jalur resmi ada di
`MULAI-DI-SINI.md` dan `skill/`.

- `MALAM-20261230/RENCANA-VISUAL.json`: salinan asal; yang resmi dipakai
  builder ada di `skill/04-shot-plan/story-and-shots/result/rencana/`.
- `percepatan/`: skrip sekali pakai (blok 4, blok 6, pembuat peta, periksa
  suara, rencana musik).
- Jalur `/home/user/...` adalah mesin kerja waktu itu; sesuaikan dulu.
  Skrip tidak diuji ulang di repo ini.

Sudah punya versi resmi (yang asli di sini tetap sebagai contoh):

- `percepatan/kota-dan-warna/alat-pembuat-peta/` (panel.sh, panel120.sh,
  wil.sh, mask.py, semua_mask.sh):
  `skill/03-raw-asset/environment/creator/scripts/peta_wilayah.py`.
- `percepatan/periksa-suara/periksa_suara.py`:
  `skill/06-audio/bgm-sfx-creator/review-qc/scripts/periksa_suara.py`.

Media (gambar, suara, video) tetap di repo titipan.
