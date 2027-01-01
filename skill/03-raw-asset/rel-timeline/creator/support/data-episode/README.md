# Data Rel Timeline per episode

Satu berkas `episode-*.json` per episode; dipilih lewat header plan
(`episode_id` / `episode` / `tahun_episode`). Pembacanya
`../../scripts/episode_data.py`. Berkas Baghdad hanya contoh bentuk:
jangan salin isinya.

## Urutan membuat

1. Still-card tiap blok di `../../../result/still-card/` (16:9, lebar
   minimal 1280 px, nama memuat `still_card_mengandung` dan berakhir
   `blokNN.png`). Pembuat gambarnya: `MULAI-DI-SINI.md` "Menunggu owner".
2. Layer judul episode (font) dan world map.
3. Tulis `episode-*.json`.
4. Render collage, perintahnya di `../../rel-timeline-rules.md`
   (`rel_timeline_collage.py … --episode <nomor>`); episode selain Baghdad
   wajib memberi `--alpha --gabungan --judul --naskah --world-map`.
   Collage ditolak bila bagian naskah, tahun, atau tata letak tidak cocok.
5. Isi nama collage di field `collage` dan di profil episode
   (`rel_timeline`).

## Field wajib

| Field | Isi |
|---|---|
| `episode_id`, `episode`, `tahun` | identitas; `tahun` = `[awal, akhir]` |
| `collage` | nama berkas collage gabungan |
| `still_card_mengandung` | penanda nama still-card episode ini |
| `epilog_blok` | nomor blok epilog (judulnya diawali "Epilog") |
| `arcs` | `[[kunci, label, [r,g,b], [blok…]]]`, urut rel atas ke bawah |
| `cards` | per blok: `blok, sisi, stem, x, y, w, h, fokus [x,y], tanggal, caption, src, tahun_src`. `src` = kode baris; `tahun_src` harus sama persis dengan isi `[TAHUN: …]` baris itu |
| `kartu_prolog` | bentuk sama, `blok: "P"` |
| `tahun_x_per_arc`, `tahun_x_collage` | `{"tahun": x piksel}` pada rel |
| `tahun_pemisah_fase` | tahun yang diberi garis pemisah tegak |
| `tata` | per blok dan `"P"`: `[sisi "atas"/"bawah", kolom, [rasio lebar, rasio tinggi], stem x, letak teks "kanan"/"kiri"/"kiri-bawah"/"luar", blok_di_bawahnya (opsional, untuk tumpukan)]`. Daftarnya harus sama dengan bagian naskah (`### Blok N` dan `## PROLOG`) |

Posisi di `tata` ditata dengan mencoba: render menolak bila kartu
bertabrakan atau garis penunjuk memotong kartu lain.
