# OverSimplified - visual, sampel sepanjang video

- Source: OverSimplified, 'The Cold War (Part 1)' (YouTube, https://www.youtube.com/watch?v=I79TpDe3t2g, 16:03), sampled 2026-12-30
- Licence: Copyrighted video; study only, nothing copied
- Episode: umum
- Mode: video
- Target skill: shot-plan
- Status: [TEST pending Skipper]
- Verdict: none yet — [TEST pending Skipper]
- Recorded: 2026-12-30, frames read in the browser player (no download);
  nothing copied in.

## Question and sample

- Berapa porsi peta dan seberapa sering layar berubah? Sampel: 40 titik
  berjarak sama sepanjang 16:03, satu video.

## Measurements

- Counting rule declared before measuring: tiap titik dua frame berjarak
  3 detik (160x90); selisih rata-rata per kanal < 2 = layar praktis diam,
  > 20 = berubah besar. Jenis gambar dihitung dengan mata dari frame pertama.
- Jenis gambar (40 titik): sponsor/penutup 6, peta penuh 5, negara berbentuk karakter 6, adegan tokoh dan lainnya 23. Tanpa sponsor/penutup: peta penuh 15%, ditambah negara-karakter 32%.
- Layar praktis diam 3 detik: 5 dari 40. Berubah besar: 28 dari 40.
  Median selisih: 54.0.
- single-source: satu alat (canvas di pemutar browser) dan satu pembaca.

| Titik | Diam (<2) | Berubah besar (>20) | Median selisih |
|---|---|---|---|
| 40 | 5 dari 40 | 28 | 54.0 |

## Findings (trial proposals, not rules)

- [TEST pending Skipper] [measured] Negara dijadikan karakter berbentuk wilayahnya; bertabrakan gaya lukisan Atlas, tidak ditiru. Evidence: 5:49, 7:49
- [TEST pending Skipper] [measured] Peta penuh muncul singkat untuk menaruh posisi, lalu kembali ke tokoh. Evidence: 5:25, 10:13

## Comparison

- {banding}
- Atlas blok 6 (shot plan, menurut durasi): peta 58%, still 34%, pembuka 8%.

## Recommendation

- Dipakai sebagai arah desain; angka tidak dikunci sebelum vonis Skipper.
- Uji terkecil: satu beat peta blok 6 dirender dua versi (dengan dan tanpa
  temuan pertama); lulus bila Skipper memilih versi dengan temuan.

## Limitations

- Satu video per kanal; sampel titik, bukan hitungan potongan.
- Perubahan kecil (label baru) bisa di bawah ambang diam.
- Narasi, suara, dan tempo bicara tidak diukur di sini.

## Do not copy

Technique and structure only. No verbatim text, frames, artwork,
music or code from this source enters Atlas output or this repo
unless its licence above explicitly allows it and the credit is
recorded in the episode credits manifest.
