# Open-source synthesis — 2026-12-25 [TEST]

Concepts adopted, tools not installed, nothing downloaded.
Engagement checked 2026-12-25; this niche is small — the strongest
evidence is official API documentation, not star counts.

| Source | Engagement | Licence | Adopted concept | Lane |
|---|---|---|---|---|
| Wikimedia Commons API (imageinfo + extmetadata) | official | per-file | machine-readable licence/author/dimensions per file, category walking, filtered extmetadata keys | creator |
| Openverse API | official, WordPress | per-item CC | licence-filtered candidate discovery (`license=cc0`, `license_type=commercial,modification`), attribution strings — candidate index only, never proof | creator |
| FreeFootage (AIPMAndy) | 0 stars | MIT code | candidate vs review status, refuse unknown licences, `.license.json` sidecar beside the file, refresh licence metadata before download | review-qc |
| web-media-getter-skill | 5 stars | MIT | one query fanned out over free APIs, licence-tagged results, `attribution.json` travelling with downloads | creator |
| nexai-footage | 0 stars | NOASSERTION | per-clip contact sheet + safety check before approval, credits file | review-qc |
| beegnyc remainder | trial proposal | — | motion-direction/entry-exit tagging, one registry line per source, trial before habit | creator |

Rejected: paid per-search B-roll APIs (Clypmint, signup + per-search
pricing — spending is Skipper's decision, and web mode returns
not-cleared shots); YouTube Creative Commons download via yt-dlp
(conflicts with the locked no-downloader rule; YouTube stays study
only); installing skill packs wholesale (vargHQ video-asset-sources
and similar — decision-procedure idea noted, 97-database stack not
adopted); scraping stock sites against their terms (Mixkit forbids
bots); treating any aggregator label as licence verification.
