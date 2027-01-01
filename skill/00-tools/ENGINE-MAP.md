# Mesin yang dipakai dan sisa mesin lama

Mulai dari `MULAI-DI-SINI.md`. Halaman ini hanya menjawab: skrip mana
yang dipanggil untuk membuat video, dan mana yang jangan dipanggil.

## 1. Dipakai untuk membuat video

| Tahap | Skrip |
|---|---|
| Waktu suara | `02-voice-over/vo-production`: `vo_manifest.py`, `audio_vo.py`; pemeriksa `gvo_check.py` |
| Shot plan | `04-shot-plan/story-and-shots`: `isi_field_shotplan.py`; pemeriksa `shotplan_check.py` |
| Render | `05-video-creator/motion`: `render_blok.py`, `plan_ke_beat.py`, `render_frame_peta.py`, `grammar_temporal_30s.py`, `label_alam.py`, `kemampuan_renderer.py`, `buat_penanda_uji.py` |
| Aset yang digambar | `03-raw-asset/*`: semua `*_pakai.py`, `rel_blok.py`, `rel_timeline_collage.py`, `fakta_peta.py`, `model_30s.py`, `wash_warna.py`, `banner_name.py`, `banner_layers.py`, `shield_flag_coa.py`, `troop.py`; gerak pasukan, panah tumbuh, bentrok, dan kota jatuh: `gerak_pakai.py` |
| Catatan kerja | `03-raw-asset/asset_manifest.py`: `--daftar`, `--cek-catatan` |
| Peta baru | `03-raw-asset/environment`: `render_panel_dem.py`, `buat_mask_panel.py`, `fakta_peta.py jalan`; `ndimage_np.py` pengganti scipy |
| Rakit | `07-assembly/assembly-and-delivery`: `susun_manifest.py`, `assemble_ep2.py`, `build_subtitles.py`; pemeriksa `manifest_check.py`, `assembly_qc.py` |
| QC | `08-qc/video-qa`: `video_qc.py`, `gate_aturan.py`, `preflight.py`, `checklist_pra_tampil.py` |

Renderer sah satu-satunya: `render_frame_peta.py` [LOCKED Skipper
2026-12-28 07:03 WIB, lima vonis].

## 2. Masih ada, jangan dipanggil untuk video baru

Bagian mesin lama yang belum bisa dihapus. Alasannya di kolom kanan.

| Skrip | Kenapa masih ada |
|---|---|
| `05-video-creator/effects`: `efek_beat.py`, `animasi_efek.py`, `animasi_wilayah.py`, `cut_scene_uji.py`; `07-assembly`: `efek_assembly.py` | 16 efek (belah, gabung, dan arsir wilayah, border berjalan, label bertahap, lembar data, dan lain-lain) belum ada penggantinya di renderer; pindah atau pensiun menunggu Skipper |
| `05-video-creator/scene`: `frame_beat.py`, `ep2_frame.py`, `blok_renderer.py`, `inset_anchor.py`, `landscape*.py`; `motion`: `kamera_world.py`, `beat.py`, `perf.py`, `selera_gerak.py`; `environment`: `api_world.py`, `render_peta_dunia_*.py`, `base_zoom_1258.py` | dibaca tes yang masih lulus |
| `motion`: `movement.py`, `rigging.py`, `war_anim.py`; `scene`: `kit.py`, `frame_furniture.py`; `typography`: `label_hierarki.py` | sebagian isinya masih dipakai `troop.py`, `gerak_pakai.py` (panah gradasi A), `render_panel_dem.py`, atau `preflight.py` |
| `panah_gerak.py`, `label_kota_negara.py`, `region_parchment.py`, `terrain_layer.py`, `partition.py` | memuat gaya atau gerak yang pernah dikunci Skipper dan belum dipindah ke renderer |
| `rel_fullscreen_engine.py`, `buat_config_baghdad_v29.py`, `assemble_full_episode.py`, `konversi_data_shot_ep2.py`, `beat_map.py` | jalur rakitan episode 1 dan draf v2.9 |

## 3. Dihapus 2026-12-29

[Skipper 13:34 WIB "Boleh hapus"] Syaratnya dua-duanya terpenuhi: tidak
diimpor atau dipanggil skrip lain, gate, tes yang lulus, maupun
MULAI-DI-SINI; dan tidak bisa berjalan di repo ini karena modul atau data
mesin lamanya tidak ikut dipindah. Mengambilnya lagi:
`git show 105712d:<path>`.

| Skill | Skrip |
|---|---|
| `03-raw-asset/environment` | `build_region16.py`, `build_tactical16.py`, `build_war16.py`, `region_v17.py`, `tactical_v17.py`, `war_v18.py` |
| `04-shot-plan/story-and-shots` | `gabung_config.py`, `siapkan_prolog.py` |
| `05-video-creator/effects` | `contoh_animasi_efek.py`, `contoh_belah_b21_02.py` |
| `05-video-creator/motion` | `block_engine.py` |
| `05-video-creator/scene` | `views.py`, `sheet_beat.py` |
| `05-video-creator/sync` | `apply_selingan.py` |
| `08-qc/video-qa` | `accept_region_v17.py`, `ukur_ms_frame_efek.py`, `qa_sea_as_land.py`, `bukti_perf_layers.py`, `bukti_efek_blok21.py`, `fallback_baghdad_1258.py`, `build_asset_tree.py`, `audit_routes.py` |

Bersama 14 tes yang hanya menguji mesin itu atau format plan versi 1
(rinciannya di CHANGELOG tiap skill).

## 4. Riwayat pemecahan mesin v1 (2026-12-25)

Catatan sejarah, bukan petunjuk kerja. Nama skrip di bawah bisa sudah
dihapus.

Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
23:21 WIB ("Oke coba pecah dulu").
Why: engine v1 was one block per episode (1204, 1258, Rel,
ship, thumbnail); v2 is split per stage 01-08. Each module was
copied into the `creator/scripts/` of the skill that owns its
rules; its tests live in that skill's `tests/`. Copied for
inventory — the copies are not called. (At split time only
pinned v1 ran; SUPERSEDED 2026-12-28 — episode 2+ renders
via `render_frame_peta.py`, v1 is history/episode 1 only.)

Source: v1 working tree `engines/` (HEAD 6268ab1 plus
uncommitted working files, incl. the code-animation modules).
106 of 131 Python files copied, byte-identical at copy time
2026-12-25 (sha256 verified), compile-checked; no behaviour
changed in the split itself. Since then some copies have
diverged from v1 (`region_v17.py`, `tactical_v17.py` edited
for city-pin; `sea_region.py` carried base-map option B, since
SUPERSEDED by palet v4 §1L [LOCKED Skipper 2026-12-27 15:03
WIB, sea hangat (204,195,169) one recipe all zoom; option B /
blue sea (172,199,217) rejected, old maps deleted];
`block_engine.py`, `war_v18.py`, `kit.py`, `label_hierarki.py`,
`pixel_qc.py`, `preflight.py` also differ — origins BELUM
VERIFIED except that palette history). The Files column below sums to
119, not 106: most rows are the 2026-12-25 split (98 files
recorded in skill CHANGELOGs; the other 8 copied files are
inferred to be the since-deleted ship/thumbnail/symbol modules
— BELUM VERIFIED against git history), while the
specific-asset and rel-timeline rows already reflect
2026-12-26. Measured 2026-12-26: environment 25 scripts,
data-sheets 11, typography 4, rel-timeline 4, banner-label 7,
specific-asset folders 14.

### Split

| Stage / skill | Files | What |
|---|---|---|
| 01-script/script-forge | 0 | no engine code; script gate already in v2 |
| 02-voice-over/vo-production | 0 | no engine code; VO manifest/gate already in v2 |
| 03-raw-asset/environment | 18 | map base builders: world/continuous-zoom/war/micro (region/tactical builders superseded, must not be called as frame levels), DEM terrarium, terrain, palet v4 base §1L, sea/river, masks, zoom base |
| 03-raw-asset/{troop,panah-gerak,shield,banner-label,flag,coa} | 14 | specific asset code per folder (Skipper 2026-12-26): troop, panah_gerak, shield+shield_flag_coa+shield_castle_banner, banner_* (7); ship code deleted with ship v4 Skipper 2026-12-26, single generative ship alpha only, ambil_flag, ambil_coa; terrain folder deleted Skipper 2026-12-26, its glyph/frame/region code is git history at a8933f5 |
| 03-raw-asset/data-sheets | 5 | data-sheet panel, info, family tree (pohon_keluarga), claim sheet + test |
| 03-raw-asset/typography | 2 | label hierarchy, subtitle plaque |
| 03-raw-asset/rel-timeline | 3 | Rel Timeline collage code (rel_timeline_collage.py) + per-arc/reference predecessors; old thumbnail engine deleted with thumbnail/ Skipper 2026-12-26 |
| 04-shot-plan/story-and-shots | 9 | beat map, ep2 shot-data conversion, prologue prep, thin-config merge + 5 tests |
| 05-video-creator/scene | 13 | landscape, frame furniture, inset/keymap, ep2 frame, kit, views, frame/sheet beat + 2 tests |
| 05-video-creator/motion | 13 | block_engine, movement, rigging, war anim, beat, motion taste, perf, world camera + 5 tests |
| 05-video-creator/effects | 11 | code animation: animasi_efek, animasi_wilayah, efek_beat, cut scene, regrading + examples + 4 tests |
| 05-video-creator/sync | 2 | apply_selingan + test |
| 06-audio/bgm-sfx-creator | 1 | build_audio_v4 |
| 07-assembly/assembly-and-delivery | 6 | assemble full episode, credits, effect assembly, Rel Fullscreen engine + config + test |
| 08-qc/video-qa | 18 | pixel QC, visual/panel gates, audits, preflight, proof/measure tools, contact sheet + 2 tests |

### Not migrated (25 files)

Absent from v2: `render_peta_regional_uji90` (only `block_engine.py`, now
deleted, imported it) and the `mapstyle` package (still imported by older
code such as `scene/frame_beat.py`; those paths fail until it is homed).

Superseded experiments:

- `peta/regional/*uji90*` (other than the live dependency
  above), `render_jalur_e`, `render_r1/r2`,
  `gate_peta_putaran7` (14): regional test renders 2026-12-14.
- `buat_mockup_layout{,_v5,_v6}.py` (3), `render_90s{,_v3,_v4}.py`
  (3), `render_peta_dunia_1204{,_v2,_v3}.py` (3): superseded by
  v4/v6.5 layout and the locked world map.
- `palet_peta.py` (1): test palette.
- Episode data/config/assets (shot JSON, block configs, PNG
  bases) did not move as code: assets already live in
  03-raw-asset `result/` (migrated assets; no `assets/` folder
  since Skipper 2026-12-25 23:32 WIB), episode data stays with
  the episode.

### Adjustments recorded, not yet applied

1. **Continuous zoom** [LOCKED Skipper 2026-12-25]: region and
   tactical are no longer frame categories; they are zoom
   levels of the one locked world map. The per-level drawers were deleted
   2026-12-29 (list above); shot plan writes continuous zoom as
   `frame_km`, not a level name and not region->tactical.
   War 350 km and micro 20 km remain.
2. **Import wiring**: v1 modules import each other by bare name
   (`from sym16 import *`) assuming one folder. After the split
   those names live in different skills, so running the engine
   from v2 needs a path adapter (add each owning
   `creator/scripts/` to `sys.path`) or import rewrites. Not done
   here: this split changed location only, not behaviour.
   A path adapter alone is NOT enough: modules the copies import
   are absent from v2 — `sym16`, `symbols`, `micro_dot`,
   `kota_region`, the `mapstyle` package, and
   `render_peta_regional_uji90` (imported at module level by
   `block_engine.py`, so it is a live dependency, not a
   superseded experiment as listed above). Engine tests that
   import `mapstyle` at module level cannot run from v2
   [TIDAK BISA JALAN DARI v2] until that package is homed.
3. Tree/pohon: there is no tree image asset; trees were drawn
   by code. `pohon_keluarga.py` (family tree) is in data-sheets.
4. **Furniture locks not yet in the copies** [LOCKED Skipper
   2026-12-26]: scale bar removed, compass world-zoom only
   then fade, inset/legend conditional war/micro only briefly
   after the cut then fade. `scene/creator/scripts/ep2_frame.py`
   `draw_kompas_scale` still draws compass + scale bar on
   war/micro; disable that path before any v2 engine proof.
   Base map is palet v4 §1L [LOCKED 2026-12-27, sea hangat
   (204,195,169)]; option B §1E is SUPERSEDED (blue sea
   rejected, old maps deleted) and per-zoom furniture is
   locked in environment §1A. Most copies predate both;
   `sea_region.py` and the 08-qc gates (preflight/pixel_qc/
   gate_aturan) already carry palet v4 and reject option B.
5. **Duplicate script pairs** (one home each, undecided):
   `label_kota_negara.py`≈`label_hierarki.py`,
   `shield_castle_banner.py`≈scene `kit.py`,
   `wash_label.py`≈data-sheets `info.py`, `panel_gate.py` in
   both data-sheets and video-qa. The ownership checker only
   detects duplicate `.md` rules, so these pass silently.
6. **Open, outside this lane** (recorded 2026-12-26 Opus fix
   review; owners are the named stages, not 00-tools):
   `scripts/tests/run_e2e_fixture.py`
   expects 7 manifests (17 exist) and crashes on a checkerless
   manifest; root README skill count (19 vs 28), stale
   icons/tokens + textures/frames row, and "README + TOOLS.md
   only"; hardcoded clone paths in three environment sheet
   scripts; scene layout-rules compass/scale-bar stale text.
   Home of this map itself (00-tools vs motion support) awaits
   Skipper.

## Skrip bukti/alat bantu (tidak dipanggil pipeline)

Dijalankan tangan untuk membuat lembar bukti; tidak ada gate yang
memakainya (dicatat 2026-12-30): `buat_bukti_renderer_opsi_c.py`,
`buat_sheet_bukti_panel_dem.py` (03 environment),
`buat_contact_sheet_rel.py`, `compare_frames.py` (08 video-qa).

> Catatan 2027-01-01: skrip sekali pakai yang disebut di berkas ini (`buat_sheet_bukti_panel_dem.py`, `build_audio_v4.py`) sudah dihapus atas perintah Skipper; ambil dari riwayat git bila perlu.
