# Library sources and search keywords

Reference for `creator/audio-rules.md` — the verified source table and
search starting points. Rules live in audio-rules; this file is data.

## Verified sources (no attribution)

| Need | Source | Licence | Key note |
|---|---|---|---|
| Music | Pixabay Music | Pixabay Content License | No standalone sale/distribution. Some tracks are Content ID registered — check the marker. |
| Music | Mixkit Music | Stock Music Free License | No mass bot/scraper download; no rights-management registration. |
| SFX | Pixabay SFX | Pixabay Content License | Same rules as Pixabay music. |
| SFX | Mixkit SFX | Sound Effects Free License (separate from its music licence) | Never transfer SFX permission to music or the reverse. |

Attribution sources: Incompetech (CC BY 4.0), Uppbeat free, Bensound
free, Zapsplat free, Freesound CC0/CC-BY. This table is the verified
allowlist the ledger check enforces, matched by real domain
(pixabay.com, mixkit.co, incompetech.com, uppbeat.io, bensound.com,
zapsplat.com, freesound.org; subdomains count) or bare name;
attribution, UNVERIFIED and download/API rules live in
`../audio-rules.md`, not repeated here.

Halaman satu lagu Incompetech: `https://incompetech.com/music/royalty-free/index.html?isrc=<ISRC>`.
Teks atribusi disalin dari kotak "Attribution Code" di situs itu; tujuh
lagu di katalog dicocokkan 2026-12-29. Halamannya tidak memuat penanda
Content ID, dan FAQ-nya menyebut klaim otomatis tetap bisa muncul.

## Licence-checked, NOT verified [TEST pending Skipper]

Checked 2026-12-25, deliberately not in the table above: wyzowl/
sfx-kit (CC0 text upstream), sfxfree (CC0 icons), Free Music Archive
(per-track CC), OpenGameArt (per-track CC0/CC BY/CC BY-SA/GPL/
OGA-BY), YouTube Audio Library (standard/CC BY per track), Openverse
(index only). Licence-checked is not source-verified: the ledger
FAILs every one of these as UNVERIFIED until Skipper adds a source
to the verified table. Proposed acceptance if he does (not a rule):
FMA/OpenGameArt CC0 and CC BY only, NC/ND/SA/GPL rejected. Never
relabel a pending source as an allowlisted one to pass the ledger.

## Search keywords (starting points, not a closed list)

Music, act mood -> keywords: cinematic orchestral / epic trailer /
dramatic tension; dark suspense / horror tension / mystery thriller;
emotional piano / sad violin / melancholy; calm ambient / peaceful
piano; happy upbeat / fun cheerful; action rock / energetic drums;
electronic technology / digital futuristic.

SFX, cue content -> keywords: whoosh transition / swoosh; impact hit
/ boom; wind / rain / ocean waves / birds; notification ding / pop
click / bell; dramatic reveal / tension riser. Atlas collage cues:
paper slap, paper tear, typewriter key, marker scribble, soft
whoosh, wooden tick. Specific world events (thunder, steps, door)
take their keywords from the cue's one-sentence sound description.

Keyword-table mechanics imported from the MIT `pixabay-audio` skill
(myusp/image-video-gen-agent); cue method from the MIT
`sound-effects` skill (Barty-Bart). Licence of a donor is rechecked
on the next adoption day; this file is not legal advice.
