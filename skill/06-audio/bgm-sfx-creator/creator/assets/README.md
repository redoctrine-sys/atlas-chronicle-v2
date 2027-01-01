# BGM/SFX asset catalog

`asset-catalog.json` is the attached inventory of assets already used
or held: 9 BGM beds (Incompetech / Kevin MacLeod, CC BY 4.0, exact
attribution on closing credit card + description mandatory) and 15
collage SFX (Mixkit/Pixabay free licences, no attribution required,
asset page URL recorded per file). Each entry carries source,
licence, attribution text, URL, local file name, sha256, duration
and verification status.

Audio files themselves stay outside this repo: BGM files are
2.5–18.6 MB each and episode assets are not pushed. No example audio
is attached; the catalog plus sha256 is the attachment. Reuse is no
longer mandatory [Skipper 2026-12-29, `../audio-rules.md`]: a new file
gets its own entry here before it is mixed. The per-asset ear verdict recorded in the
catalog (`ear verdict pending`) still stands until heard. Catalog
status is provenance/ear state, never ledger `status: jelas`:
copying an entry into an episode manifest must pass
`../../review-qc/scripts/ledger_check.py`, the single licence judge.
Each entry's `lisensi_url` is the licence page the ledger matches
against `license`; `url` is only the file/download URL.

Setiap entri membawa `catatan_kerja` (siapa, tanggal, diminta, alat,
cara, versi_repo, diperiksa), diperiksa
`skill/03-raw-asset/asset_manifest.py --cek-catatan`. Tulis perintah
ffmpeg persis bila berkasnya dipotong atau dikonversi. Untuk 15 efek
suara di katalog ini perintah konversinya tidak tercatat, jadi tidak
bisa dibuat ulang persis; berkasnya dikenali dari sha256.

Perintah pengganti untuk wav baru (DITURUNKAN dari kode 2027-01-01,
bukan perintah asli, belum disetujui pemilik):

```text
ffmpeg -i unduhan.mp3 -ar 48000 -ac 2 -c:a pcm_s16le keluaran.wav
```

Dasarnya: `campur_suara.py` membaca aset lewat ffmpeg ke 2 kanal 48000 Hz
(`ASSEMBLY_SAMPLE_RATE`), jadi rate dan kanal sumber apa pun diterima;
`pcm_s16le` mengikuti kolom `format` katalog. Hasilnya tidak akan cocok
dengan sha256 lama: untuk 15 berkas lama tetap ambil dari titipan. Rekaman
VO tidak perlu dikonversi (`audio_vo.py` membuka mp3 langsung).

## Verified open sources (checked 2026-12-25)

| Source | Kind | Licence | Rule for Atlas |
|---|---|---|---|
| Incompetech | BGM | CC BY 4.0 | Exact 3-line credit, credit card + description; no-credit needs paid Standard License |
| Pixabay Music/SFX | BGM+SFX | Pixabay Content License | No attribution; no standalone distribution; check Content ID marker, keep licence certificate |
| Mixkit Music/SFX | BGM+SFX | Mixkit Free Licences (separate music/SFX) | No attribution; music barred in CD/DVD/games/TV-radio; never transfer SFX permission to music |
| Freesound | SFX | Per-file CC0 / CC BY / CC BY-NC | CC0 free; CC BY credit name+author+link+licence; CC BY-NC and Sampling+ rejected (monetised channel) |
| ZapSplat free | SFX+BGM | Standard License, Basic tier | Commercial allowed, clear credit to ZapSplat required, MP3 only |
| Bensound free | BGM | Free License with Attribution | Exact attribution text per video, one text per track per video; client/podcast paid |
| Uppbeat free | BGM+SFX | Free plan, own channels | Unique credit per video, monthly download cap; client/business paid |

Licence-checked but NOT in the verified allowlist [TEST pending
Skipper] — the ledger FAILs these as UNVERIFIED until Skipper adds
a source to the table in `../support/library-sources.md`:
YouTube Audio Library (standard no-credit or CC BY per track,
copyright-safe on YouTube only), wyzowl/sfx-kit, sfxfree, Free
Music Archive, OpenGameArt.

## Rejected / UNVERIFIED

- Openverse: search index only, does not verify licences — use only
  to find candidates, licence rechecked on the source page; filter
  CC0/CC BY, never NC/ND. Not an allowlist source by itself.
- Any NC, ND, Sampling+, or licence written ambiguously: fail-closed
  at the ledger gate, including long-form licence names.
- Royalty-free claims without a licence page: UNVERIFIED, rejected.

## Audio packs (`pack-catalog.json`, checked 2026-12-25)

- **SFX pack held locally:** Motion Asset Pack v1.0 (Szaaonly),
  197 audio files audited per folder — 180 WAV from wyzowl/sfx-kit
  (CC0 1.0 licence text checked upstream) and 2 keyboard MP3 from
  sfxfree (CC0 icons checked), both [TEST pending Skipper]: neither
  source is in the verified allowlist, so those 182 files cannot
  enter an episode ledger yet; 15 Mixkit SFX under the Mixkit Sound
  Effects Free License (Mixkit is allowlisted; no attribution, never
  redistribute raw files standalone). ZIP sha256 and per-folder file
  lists in `pack-catalog.json`; audio itself stays outside this repo
  at `~/workspace/audio-packs/`. UI-card code in the ZIP is not audio
  and is excluded.
- **BGM packs (catalog + URL + attribution, no bulk download):**
  Incompetech/Kevin MacLeod CC BY 4.0 (exact 3-line credit, card +
  description), Pixabay Music (Content License, no attribution,
  keep licence certificate), Mixkit Music (Stock Music Free License,
  separate from SFX). Free Music Archive and OpenGameArt are
  licence-checked only [TEST pending Skipper]: not in the verified
  allowlist, so no track from either enters an episode yet; the
  proposed acceptance if Skipper adds them is CC0 and CC BY only,
  NC/ND/SA/GPL/FMA-Limited rejected.
- Every pack asset still needs a per-episode ledger entry before use;
  pack-level licence never replaces the ledger gate.

## Results

This folder is a catalogue, not a result store. Work results of
this skill go in `../../result/` under the naming rule in the repository
root `README.md`; unreleased episode material never enters this
repository.
