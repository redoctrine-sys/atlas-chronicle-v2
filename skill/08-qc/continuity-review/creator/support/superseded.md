# Superseded / rejected — one line each

Newer wins [LOCKED Skipper 2026-12-25]; this file is the record, not
a rule home. Resolves conflicts from `riset-qc-continuity-20261225.md`
and `riset-qc-videoqa-20261225.md` (2026-12-25).

- video-analyzer as a G4 QC layer (layout v6.4, panel x=16/210) ->
  analyzer is reference dissection / comparison only, never a QC
  owner; two repo QC layers: continuity-review + video-qa
  [2026-12-21]. Fixed panel position retired the same way (dynamic
  per shot).
- Stale pointer "full wording in review_kontinuitas §Gate pilot 1204"
  (section does not exist there) -> not inherited; episode-1 pilot
  gates are episode-1 history in video-qa, pointed to, not copied.
- Period check written three times (shot plan, continuity, video-qa)
  -> prompt lock upstream in 04-shot-plan, verdict here, pointers
  both ways; no second copy of the wording.
- Claim-sentence ownership claimed by both map-timeline and video-qa
  -> claim sentence prepared by continuity creator, pre-render claim
  verdict here, rendered on-screen claim vs VO in video-qa
  [PROPOSAL placement from research, applied 2026-12-25; Skipper may
  move it].
- Same map two beats: sheet WARN vs beat-dispatcher refusal -> both
  kept at their own layer, levels not equalised without a verdict.
- Still reuse: one image per event (panel slots) vs declared prolog
  echo (manifest units) vs analyzer reuse budget (not used) ->
  duplicate content across units FAIL unless echo declared in writing
  [2026-12-25].
- Inset 272x154 map furniture vs inset-only-on-data-sheet -> different
  surfaces (map vs still/data sheet), distinction kept, not flattened.
- Rel 10-20 events as a standing requirement -> episode-1 only, and
  only after the rail has filled (about 4 min); an empty early rail
  is not a defect. Episode 2+ has no side rail.
- Cream+white margin gate vs implementation only refusing white ->
  resolved 2026-12-25: numbers' one home is continuity-rules.md
  [TEST, WARN], executor is video-qa `video_qc.py` on the assembled
  file; 07-assembly points there and restates no numbers.
- Skill description "map v4, layout v6.4" -> stale; episode-1 layout
  v6.5 and episode-2+ Rel Fullscreen / continuous zoom are separate
  surfaces, episode-1 gates never judge episode-2+ frames.
- HARD H3 wash -> wash dose +1 with graded edge [2026-12-23]; micro
  10 km -> 20 km [2026-12-23]; region/tactical frame categories
  deleted -> continuous zoom from the Vox world map [LOCKED
  Skipper 2026-12-25 10:28-10:29; rule home `04-shot-plan`
  shot-rules, pointed to here].
- Generic figurant archive (lineup, uniform/age ranks, sizing,
  signature accessories, render register, 12 generic checks) ->
  archived, not Atlas rules (named figures from behind/far/silhouette,
  anonymous figurants may face camera); not revived in v2.
- Identity-embedding triage (CLIP/face worst-frame) -> archived
  generic, not used for Atlas; no install.
- Retention lens as a gate -> retention is monitoring only
  [2026-12-21]; optional lens, never required in a QC report.
- Score without a locked rubric -> findings FAIL/WARN/INFO with
  evidence only [LOCKED].
- Self-confessed sheet/label evidence (`labels_match`,
  `collides_with`, declared panel width, invented image hashes,
  arbitrary `echo_of`) -> opened files, real hashes, measured panel
  width, panels matched to units; reviewer findings live in the
  verdict list [2026-12-25, Opus review fix].
- Fact pack + verdict list, Rel/specimen sheet formats, pop-up over
  still. Region/tactical retirement was downgraded to [TEST] in
  this skill 2026-12-25 and restored to [LOCKED Skipper
  2026-12-25 10:28-10:29] the same day (Vox zoom verdict, home
  `04-shot-plan`); the downgrade is superseded. [TEST] findings
  WARN and never hold the gate; FAIL only under [LOCKED] /
  evidence integrity.
