# Source map — visual assets

Typical licence is a starting point, never proof: the licence that
counts is read on the file's own page on the download day
(`../footage-rules.md`). A source outside this map is UNMAPPED:
explorable, but its finds get full verification and the source
enters the map/registry only after delivering a gate-passing asset.

## Public archives and commons

| Source | Strength | Typical licence | Motion | Access route | Trap |
|---|---|---|---|---|---|
| Wikimedia Commons | Almost every archive subject: events, portraits, places, era equipment, maps; national-archive deposits | Per file: CC0, PD, CC BY, CC BY-SA — version decides | Some webm | API `commons.wikimedia.org/w/api.php`, generator=search / categorymembers, prop=imageinfo + extmetadata; category walking beats search | Wrong subject labels; AI fake-archive uploads; free and non-free side by side |
| Internet Archive | Archive film (Prelinger), era news, scanned books/maps | Per item; much unstated = rejected | Yes, main strength | Web + `advancedsearch.php` field queries, explicit `fl[]`, descriptive User-Agent | Licence often absent or uploader-asserted without authority; filled field is not quality |
| NASA | Space, earth from air, weather, aviation | NASA-Media, generally free, no implied endorsement | Yes | images.nasa.gov API; NASA collection on Commons | Third-party material inside (APOD, partner agencies) can be copyrighted; read per-file credit |
| Library of Congress | US history photos, maps, era prints | Much PD; some "no known restrictions" | Limited | JSON API `loc.gov/<format>/?fo=json`; item page for rights | "No known restrictions" is not certain public domain; read the rights advisory |
| DVIDS | US military operations, equipment, conflict regions | Generally PD-US-Gov | Yes | Web + API | Military subjects only; contractor/embedded work can differ; per-file credit |
| National archives via Commons | Nationaal Archief, Bundesarchiv, others: era events and portraits | Per deposit, e.g. Bundesarchiv CC BY-SA 3.0 DE | Rare | Commons category per institution | Licence version follows the deposit; descriptions often only in the institution's language |

## Museum open access

| Source | Strength | Typical licence | Motion | Access route | Trap |
|---|---|---|---|---|---|
| Met Open Access | Artworks and museum objects, artefacts, costume | CC0 where marked Open Access | No | `collectionapi.metmuseum.org`, no key | Studio-background objects only; not all holdings are OA |
| Smithsonian Open Access | Cross-museum: US history, nature, technology, portraits | CC0 where marked | Limited | `api.si.edu`, free key | Per-object status; publicity limits on people photos |
| Rijksmuseum | Dutch art/history, colonial-era maps | PD/CC0 digital collection | No | API, key required | Art focus; narrow outside its field |

## Free stock (photo + video)

| Source | Strength | Typical licence | Motion | Access route | Trap |
|---|---|---|---|---|---|
| Pexels | Modern stock: lifestyle, nature, city, work, detail | Pexels licence, no mandatory attribution | Yes, strong video | Web + official API, free key | No specific historical subjects; some AI content now mixed in |
| Pixabay | Very broad general stock, illustration | Pixabay Content License | Yes | Official API via the registered connector (discovery only, pageURL kept as provenance); direct domain fetch was blocked in the agent VM, recorded 2026-12-01 | Content ID registrations exist; AI content mixed without loud labels; API hit is not licence proof |
| Mixkit | Short stock clips, transitions, mood | Stock Video Free License where marked free | Yes, video focus | Web, manual download; terms forbid bots/scrapers | Free and premium mixed; per-clip licence marker; SFX licence is separate |
| Coverr | Short mood/nature/city clips | Coverr License | Yes, video only | Web | Small catalogue; specific subjects run out fast |

## Candidate indexes, not sources

| Index | Use | Limit |
|---|---|---|
| Openverse | Licence-filtered candidate discovery (`license=cc0`, `license_type=commercial,modification`) with attribution strings | Does not verify licensing; UNVERIFIED as a source until Skipper adds it to the verified table; landing page must be read |
| Image search | Finds pages, not licences | Every find verified on the origin file page |
| General web search | Pointers only | Same |

## Not production sources

Press archives (AP/Reuters/Getty/AFP/newspaper photo archives)
without an explicit written licence; YouTube/Vimeo/social (study
only); film/TV posters and clips. Appearing in search results is
not permission.

## Quick routing

- Past event/person/place: Commons category + national deposits,
  then Internet Archive, then LOC/DVIDS by subject geography.
- Nature/city/life today, generic action: stock video first
  (Pexels, Mixkit, Coverr, Pixabay via connector), motion preferred.
- Era object/artefact/document: museum open access + Commons.
- Space/weather/earth: NASA first, always.
- Atlas panel original: panel route/style in `03-raw-asset/still`
  + `04-shot-plan` (pointed to here); this map supplies the
  licence verification.
- Three routes empty for a specific subject = gap signal; climb the
  ladder in writing, never loosen verification.
