# BGM/SFX asset catalog

`asset-catalog.json` is the attached inventory of assets already used
or held: 7 BGM beds (Incompetech / Kevin MacLeod, CC BY 4.0, exact
attribution on closing credit card + description mandatory) and 15
collage SFX (Mixkit/Pixabay free licences, no attribution required,
asset page URL recorded per file). Each entry carries source,
licence, attribution text, URL, local file name, sha256, duration
and verification status.

Audio files themselves stay outside this repo: BGM files are
2.5–18.6 MB each and episode assets are not pushed. No example audio
is attached; the catalog plus sha256 is the attachment. Reuse across
episodes still needs Skipper's verdict and an ear check.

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
| YouTube Audio Library | BGM+SFX | Standard (no credit) or CC BY per track | Copyright-safe on YouTube only; CC BY tracks credit in description |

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
  CC0 1.0 (no attribution), 2 keyboard MP3 from sfxfree CC0, 15
  Mixkit SFX under Mixkit License (no attribution, never redistribute
  raw files standalone). ZIP sha256 and per-folder file lists in
  `pack-catalog.json`; audio itself stays outside this repo at
  `~/workspace/audio-packs/`. UI-card code in the ZIP is not audio
  and is excluded.
- **BGM packs (catalog + URL + attribution, no bulk download):**
  Incompetech/Kevin MacLeod CC BY 4.0 (exact 3-line credit, card +
  description), Pixabay Music (Content License, no attribution,
  keep licence certificate), Mixkit Music (free licence, separate
  from SFX), Free Music Archive and OpenGameArt (per-track licence;
  Atlas accepts CC0 and CC BY only — NC/ND/SA/GPL/FMA-Limited
  rejected for monetised episodes).
- Every pack asset still needs a per-episode ledger entry before use;
  pack-level licence never replaces the ledger gate.
