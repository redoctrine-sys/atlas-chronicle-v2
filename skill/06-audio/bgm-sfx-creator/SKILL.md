---
name: bgm-sfx-creator
description: "Choose and prove background music (bed) and sound effects for an Atlas episode: cue list from beats, library-first selection, licence audit per asset, and Skipper listening gate. Outputs a decision document and credit-manifest entries for assembly; it does not mix or master."
---

# bgm-sfx-creator

Two lanes (Skipper, 2026-12-25):

- **Creator** — deciding the sound: `creator/audio-rules.md` (the
  single canonical home for BGM/SFX rules), `creator/support/`
  (output contract, library sources, episode music map, superseded),
  and `creator/scripts/cue_check.py`. Skill-level `support/` holds
  cross-lane synthesis notes.
- **Review/QC** — proving the sound: `review-qc/review-checklist.md`
  (gate G-AUDIO), `review-qc/support/recurring-defects.md`, and
  `review-qc/scripts/ledger_check.py`.

This file holds only procedure and gates; rules are not copied here.

## Inputs and outputs

- In: locked script / beat list, production case, target duration,
  VO manifest when it exists (`02-voice-over/vo-production`).
- Out: `bgm-sfx-<slug>.md` decision document plus one credit-manifest
  entry per asset, in the exact shapes of
  `creator/support/output-contract.md`. Assembly places cues from
  measured VO onsets; cue anchors are script line IDs, never seconds.
- Credit manifest schema home: `04-shot-plan/story-and-shots`
  (`credits-manifest/1`). Master loudness
  lives in `07-assembly/assembly-and-delivery/creator/assembly-rules.md`.
- Not here: VO production, voice casting, final mixing/mastering and
  the master loudness number (owned by `07-assembly`), tier-1
  synthetic beds and in-app music (source doctrine, not this skill).

## Procedure

1. Gate 0 — need decision per lane (bed / SFX / silence) with the
   case reason recorded (`creator/audio-rules.md`). Silence is a
   valid result; stop there when the case forbids added sound — the
   cue/ledger scripts are not run on an empty list.
2. Optional [TEST]: spotting sheet per act before searching (moment
   leader VO/bed/SFX, layer order), per `creator/audio-rules.md`.
3. Cue list from beats: one cue = one sound, anchored to a script
   line ID + offset, trigger pointable in the beat. Designed silence
   is a cue of its own. Run `cue_check.py` on the cue list, with
   `--vo-manifest` when it exists so dead anchors FAIL.
4. Library first: every cue and bed need is searched in the verified
   library table (`creator/support/library-sources.md`) before any
   generate/synthesise idea; those routes are locked off.
5. Bed choice per scene (audio-rules, 2026-12-29): mood follows the beat, no
   competing vocals, Content ID marker checked before a track is
   called chosen.
6. Licence audit: every asset gets a credit-manifest entry
   (`credits-manifest/1` fields; jenis `sfx` and sha256/file fields
   are [TEST pending Skipper], so sha256/file ride in `catatan`).
   Run `ledger_check.py` — the single licence judge — with
   `--assets-dir` (required).
7. Gate G-AUDIO-A (pre-assembly, `review-qc/review-checklist.md`):
   need decision, cue list, licence ledger, Content ID. Pass =
   CANDIDATE, may be placed in an ANIMATIC premix only.
8. Hand decision document + `cues.json` + manifest entries to
   assembly for a premix and separate VO/bed/SFX stems. Assembly
   writes `sfx_cues.json` from measured VO onsets, keeping the original
   cue id in field `cue_id` (row `id` = unique instance) so density
   and asset links stay traceable. Scope
   (all cues vs key moments only) is [TEST pending Skipper]: 07
   assembly rules currently state key moments, this skill does not
   settle the conflict; a subset of cue ids in `sfx_cues.json` is
   readable either way, an unknown/renamed id FAILs `cue_check.py`.
9. Gate G-AUDIO-B (post-premix): VO protection per line ID, designed
   silence, ambience, attribution placement, Skipper listening test.
   Pass = USABLE. [TEST pending Skipper] Whether assembly may mark a
   render FINAL only with G-AUDIO-B = PASS (USABLE) recorded in the
   decision document (otherwise ANIMATIC) is Skipper's decision; 06
   carries the checklist line, this skill does not claim code
   enforcement of it.

## Commands

Urutan musik satu blok: tabel narasi terkunci -> peta emosi
(`peta-suara/1`, output-contract bagian 5) -> lagu dan suara dipilih
Skipper -> campur -> periksa -> kredit -> telinga Skipper. Gambar dan
suara narator tidak disentuh.

Berkas audio tidak ada di repo. Siapkan dulu, diverifikasi sha256:
`python3 -X utf8 skill/06-audio/bgm-sfx-creator/creator/scripts/unduh_audio.py
--keluar <audio> [--titipan <repo atlas-titipan>]`. Tanpa `--titipan` (repo
privat) hanya sebagian musik yang bisa diunduh; efek suara wav tidak bisa
direproduksi karena perintah konversinya tidak tercatat.

```text
A=skill/06-audio/bgm-sfx-creator
C=skill/07-assembly/assembly-and-delivery/creator/scripts/campur_suara.py
python3 $A/creator/scripts/ukur_lagu.py <lagu.mp3> [<lagu2.mp3>]
python3 $C --peta <peta-suara.json> --vo-manifest <vo-manifest.json> --vo-dir <rekaman> \
    --cari-onset --aset-dir <audio> --video <klip-blok.mp4> --nama <hasil>.mp4 --out <kerja>
python3 $A/review-qc/scripts/suara_check.py --klip <kerja>/<hasil>.mp4 --campur <kerja> \
    --peta <peta-suara.json> --baris <jumlah baris tabel> --laporan <kerja>/periksa.json
python3 $A/creator/scripts/kredit_suara.py --campur <kerja> --aset-dir <audio> --out <kerja>/kredit \
    --manifest-rakit <manifest rakit>   # tanpa ini exit 3, TIDAK DIUKUR
python3 $A/tests/test_suara.py
```

`--cari-onset` untuk klip yang sudah jadi; saat merakit dari segmen,
isi `audio.peta_suara` dan `audio.katalog` di manifest rakit.

Rekaman VO kiriman luar, sebelum jadi vo-manifest: periksa per folder
blok terhadap lembar rekam (ambang [TEST]; kata yang diucapkan tetap
perlu ASR atau telinga). Acuan = minimal 5 rekaman yang sudah diterima.

```text
python3 -I skill/06-audio/bgm-sfx-creator/review-qc/scripts/periksa_suara.py \
    lembar.json <acuan>[,<acuan2>] <folder-blok> [...] --json hasil.json
python3 skill/06-audio/bgm-sfx-creator/tests/test_periksa_suara.py
```

```text
A=skill/06-audio/bgm-sfx-creator
python3 -I $A/creator/scripts/cue_check.py --cues cues.json --vo-manifest vo-manifest.json --manifest credits-manifest.json
python3 -I $A/creator/scripts/cue_check.py --cues cues.json --onsets sfx_cues.json
python3 -I $A/review-qc/scripts/ledger_check.py --manifest credits-manifest.json --assets-dir audio/
python3 -I $A/review-qc/scripts/ledger_check.py --manifest credits-manifest.json --assets-dir audio/ --description description.txt --credit-card credit-card.txt
python3 -I $A/tests/run_fixtures.py
```
