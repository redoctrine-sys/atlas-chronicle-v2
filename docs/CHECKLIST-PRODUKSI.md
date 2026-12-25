# Checklist produksi gabungan

Aturan lengkap: `docs/ATURAN-AKTIF.md`. Checklist ini hanya gerbangnya.

## Sebelum render final

- [ ] Naskah dikunci Skipper; kata terkunci tidak berubah; [BELUM
      VERIFIED] ber-hedge, bukan fakta persis.
- [ ] Rel Fullscreen 5 masukan lolos: Background, Rel, Script, Still,
      Peta — satu gagal, render final menolak.
- [ ] Quote layar hanya terverifikasi (ep2: Juwayni, tahan 7,0 dtk).
- [ ] Contact sheet semua blok lolos gate gabungan: panel ≥480px di
      sheet 1920, maks 4 kolom, tanpa slot kosong, label cocok manifest
      terakhir, QC review_kontinuitas saat generate.
- [ ] Frame peta fullscreen tepi-ke-tepi (berkotak = 0), lolos gate
      acuan terkunci `engine/cek_aset_basi.py`; zoom level terikat kata
      VO, pin/label code di atas base bersih.
- [ ] Pasukan: hanya yang beraksi; garnisun diam-tidak-kontak tidak
      digambar; vassal berlabel; kontak terlihat; legend hanya yang tampil.
- [ ] Peta kosong >6 dtk: nol, atau alasan tertulis per unit.
- [ ] Pop-up tokoh, panel kedua, duplikat, gaya antarblok seragam.
- [ ] VO pace vonis telinga Skipper; subtitle plakat tidak menutup panel.
- [ ] BGM/SFX terpasang, atribusi CC BY siap; loudness terukur
      −16 LUFS ±0,5, TP ≤−1,0; ffprobe resolusi/durasi.
- [ ] Animasi code terbukti bergerak di jalur render (frame berurutan/
      klip), digerakkan data/mask/kata VO, bukan tempelan.

## Monetisasi dan upload

- [ ] Pindai baris kekerasan naskah; still non-grafis; nada dokumenter.
- [ ] Badge AI kecil/samar; label Altered/synthetic.
- [ ] Upload Unlisted dulu; deskripsi + About menyebut inspirasi
      CK3/EU4 Paradox Interactive; kredit CC BY di deskripsi.
- [ ] Thumbnail border diregenerasi dari reference, tidak di-scale gepeng.

## Repo

- [ ] Hasil ditunjukkan dan divonis Skipper sebelum commit/push.
- [ ] Tidak ada mp4/VO/aset belum rilis, kredensial, review-image.
- [ ] Skill terkait diperbarui bersamaan dengan revisi produksi.
