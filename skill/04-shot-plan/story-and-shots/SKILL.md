---
name: story-and-shots
description: "Plan an Atlas episode shot by shot from the locked script, the G-VO vo-manifest, and the raw assets collected in stage 03: one beat per VO line, visual role (map/still/data/rel) per beat, VO-word triggers, continuous Vox zoom, Rel transitions, and a gated shot manifest. Use after raw assets exist and before video creation or contact sheets."
---

# story-and-shots (stage 04, shot plan)

Two lanes (Skipper, 2026-12-25):

- **Creator** — making the plan: `creator/shot-rules.md` (the single
  canonical home for shot-plan rules), `creator/support/`
  (manifest contract, selection ledger, superseded).
- **Review/QC** — checking the plan: `review-qc/review-checklist.md`
  (gate G-SHOT), `review-qc/support/` (recurring defects), and
  `review-qc/scripts/shotplan_check.py`.

This file holds only procedure and gates; rules are not copied here.
The `result/*/CLASSIFICATION.md` catalogs (index: `result/CLASSIFICATION.md`) are the unselected v1 material
this skill was selected from (2026-12-25); they are provenance, not
active rules. Where a catalog and `creator/shot-rules.md` disagree,
the rules file wins.

## Inputs and outputs

- In: locked script (`01-script`), `vo-manifest.json` past G-VO
  (`02-voice-over`), raw assets + locked-asset manifest (`03-raw-asset`:
  still, footage, environment, typography, data sheets).
- Out: one shot-manifest JSON per block (plus a generated Markdown
  table), naming per beat the raw asset it depends on.
- Downstream (`05-video-creator`, assembly) reads the manifest;
  nothing re-decides visual role, zoom, or timing there.
- Not here: script writing or arc audit (01), VO timing measurement
  (02), generating/collecting assets (03), map style/furniture/label
  rendering and camera execution (05), subtitle plaque design
  (typography), title/thumbnail (03).

## Procedure

1. Confirm inputs: script locked, G-VO passed, raw-asset manifest
   present. Raw assets come first [LOCKED Skipper 2026-12-25]:
   a beat may only plan a visual whose raw material exists or is
   recorded as a named gap — never lock a source class first and
   search later (superseded v1 order).
2. Tag every VO line (MANUSIA/MASSAL/WILAYAH/TITIK/GERAK/TEMPUR/
   GLOBAL/ANGKA/KEMBALI/NAPAS) and build one beat per line; merges
   are explicit in `baris[]`, no orphan lines.
3. Per beat write `inventaris_aset` over every raw-asset
   category folder really in `03-raw-asset` (checker derives
   the list from disk): dipakai+ref or tidak-dipakai+alasan,
   kosong tanpa alasan = FAIL (G-SHOT item 26, Skipper
   2026-12-27). Then choose the visual role `peta|still|data|rel` by the
   information the VO beat carries, bind effects/panels to an exact
   `kata_pemicu` substring of that beat's VO, and write continuous
   Vox zoom (or war/micro category) — never region/tactical levels.
4. Write block openings as Rel transitions; record the destination
   frame kind honestly (`peta_jenis`). Rel checklist item 5 is
   PENDING Skipper's verdict (see rules) — record it, do not decide it.
5. Run gate G-SHOT (`review-qc/review-checklist.md`):
   `shotplan_check.py` for automatic items (incl. [TEST] items
   15–18/22/24 WARN/INFO, which never hold the gate; item 23
   jangkar/furniture and ST-37 still lag FAIL [LOCKED]; 19–21 manual),
   contact sheets judged one by one by Skipper for taste.
   Unjudged sheet = not locked.
6. Hand the manifest downstream only with fallback = 0 and every
   asset reference resolved against the locked-asset manifest.

## Commands

```text
S=skill/04-shot-plan/story-and-shots
python3 -I $S/review-qc/scripts/shotplan_check.py --manifest block.json \
  --stage render --script script.md --vo-manifest vo-manifest.json \
  --asset-manifest aset.json --tulis-bukti bukti-gshot.json
  # missing inputs at render = HELD; PASS writes hash-bound bukti,
  # verified by the lawful ep2+ renderer render_frame_peta.py
  # [LOCKED Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu"; engine v1 history/ep1 only]
  # and preflight --final
python3 -I $S/review-qc/tests/run_fixtures.py

# susun plan + lembar kontak satu blok, waktu subtitle, cek model blok
python3 $S/creator/scripts/buat_blok.py <blok> --kerja <kerja> --titipan <clone> [--profil <profil.json>]
python3 $S/creator/scripts/isi_field_shotplan.py <plan.json> --waktu-subtitle <vo-manifest.json> --tulis
python3 -X utf8 $S/review-qc/scripts/cek_model_blok.py <plan.json>
```

## Model blok

Setiap blok mengikuti [model-blok.md](model-blok.md); jalankan
`review-qc/scripts/cek_model_blok.py` pada shot manifest sebelum render.
