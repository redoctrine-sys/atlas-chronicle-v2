#!/usr/bin/env python3
"""Gate G-SHOT automatic items: validate one block shot-manifest JSON.

Contract: creator/support/manifest-contract.md.
Exit 0 PASS (manual items may still be open), 1 FAIL, 2 HELD
(recorded asset gap or Rel item-5 conflict pending Skipper).
Without --script/--vo-manifest/--asset-manifest those cross-checks
are reported NOT MEASURED, never passed silently.
Cross-stage shapes are the real ones: stage-02 vo-manifest
unit[].id_baris + teks_kanon; stage-03 asset manifest plain list
(03-raw-asset/asset-manifest-contract.md; inventory name/status or
selection id/status). Asset status class is read from that
manifest, never from a beat's own declaration:
withdrawn/superseded FAIL at any stage, candidate/TEST FAIL at
render (render requires locked), UNSELECTED is HELD at sheet
stage (selection pending Skipper) and FAIL at render,
unclassified FAILs NOT MEASURED.
[TEST] items (potong_kata, pop-up placement, vonis_fullscreen,
effect kata_pemicu, teks_layar/efek.data production codes,
frame_km vs kanvas.frame_km, alasan_zoom, and G-SHOT 15-18:
join reasons/eye anchor, spoken labels + reading floor, graphic
lag, pacing distribution) WARN only; they do not hold the gate
until Skipper locks them. Pacing is printed as an INFO distribution
(median/longest/count/longest no-new-information run; film ASL
~4-5 s [Cutting 2011, study] as labelled reference) — no score,
no target. Items 19-21 are manual (checklist). [LOCKED] items (zoom
trigger word, war/micro frame_km, fallback 0, coverage) FAIL.

2026-12-26 Opus bedah shot-plan A1-A6 contract: efek[] carries
mulai/target/redup/keadaan_akhir and its motion mode is derived
from jenis (never typed; a typed mode_gerak that disagrees WARNs),
the longest empty gap on a map beat is measured from efek mulai
times (head/interior/tail), fungsi_kalimat is checked against the
visual-choice table, and sync tolerance is one table per kind
(cut/efek/still). Those are [TEST] (G-SHOT 22, 24, and the cut row
of 17): missing fields WARN, figures WARN, gate not held. Two
parts FAIL because the underlying rule is already [LOCKED]:
jangkar_lokasi on every map beat (environment §1B, 2026-12-26
13:48) and declared furniture[] against environment §1A
(2026-12-26 13:46; banner on war/micro or with troops FAILs), plus
still/data keyword lag > 1 s (still ST-37). A zoom beat with
gerak=tahan needs no kata_pemicu (camera holds); a declared one
must still be in the VO.

2026-12-26 Opus pre-render gate review (Skipper approved the fix
21:48 WIB): locked rules that could still be violated without a
FAIL are now gated. Mask gate (§1D): map beats declare negara_vo[]
(polities named in the VO) and mask[] (polities whose wash/border/
label is drawn); mask outside negara_vo FAILs via
tier_render.check_mask_gate (alias table there), undeclared at
render HELDs. Composite base (§1D): jenis_base komposit|polos on
continuous-zoom beats (beat declaration or asset-manifest entry,
manifest wins); composite HELDs a zoom sheet and FAILs render —
plain tiers are BELUM ADA and the gate refuses honestly instead of
reading the [LOCKED] composite PNG as a render base. Furniture
(§1A): undeclared at render HELDs, unknown name FAILs, inset/legend
must declare sifat sementara|permanen (permanent FAILs, legend
permanent on continuous zoom included), compass on war/micro
FAILs (world zoom only, then fade; sketch compass locked
2026-12-26 20:08), scale-bar FAILs (removed, Skipper "scale ga
perlu" 2026-12-26). gerak=tahan requires dari == ke. Anchor names
must be real geographic names (no "-"/placeholder); a labelled
city/territory anchor needs its label declared; an inset anchor
needs a declared temporary inset (which then passes, also on
continuous zoom). Still/data lag_detik missing/non-numeric HELDs
at render (ST-37 not measured, never INFO-passed); the still/data
beat lag is judged by the ST-37 row only, not also the efek/panel
row. Unknown efek jenis does not fill the empty gap; untimed
troops/pop-up do not fill it either (timed mulai points do).
Wrong-typed input FAILs with a readable message, never a traceback.

2026-12-26/27 lane D2 (Opus gate review 612bd25, Skipper loop order
23:05 WIB): the planner-assertion holes are closed. negara_vo[]
without alias evidence in the beat VO FAILs (it was WARN; a beat
could write mamluk into negara_vo+mask and pass); mask[] missing
while negara_vo[] is declared HELDs at render (it was silent, and
that is the filler's default output); jenis_base polos is only
valid with asset-manifest evidence (a beat declaration alone
FAILs when an asset manifest was supplied). Furniture is matched
against beat content: pasukan[]/kontak vs pasukan/shield/contact
furniture both ways, banner cloth (kontinu unit marker, needs
pasukan[]) vs banner-nama (name plaque, needs a name text) vs
leader shield (war/micro + pasukan[]) are three different
triggers, empty furniture[] on a map beat FAILs (subtitle+border
§1A), singleton furniture duplicates / conflicting sifat FAIL.
Still/data lag below -0.5 s FAILs (ST-37 lower bound). River/sea/
lake/mountain anchors read berlabel need their label furniture
(label-sungai/laut/danau/pegunungan). aset_ref wrong type FAILs
readably and never masks other findings. efek jenis vocabulary is
the union of the derived-mode table and efek_beat.JENIS (17 engine
kinds), kept in sync by a fixture probe. Kartu tokoh variations
(data-sheets §9) and the family-tree five-layer model (§10) are
contract vocabulary. --tulis-bukti writes a hash-bound G-SHOT PASS
proof (render stage only); --cek-bukti verifies it; block_engine
(full render, ep2+) and preflight (--final / explicit pair) call
--cek-bukti, so a PASS for another manifest/checker cannot render.

Api dihapus semua termasuk Baghdad [LOCKED Skipper 2026-12-27,
review Opus P0-2]: furniture pin-api, simbol api, dan efek
api-berdenyut FAIL tanpa syarat (city-pin di sampingnya tidak
menyelamatkan); ketiganya keluar dari kosakata kontrak.

Simbol kepung ponton/tanggul/mesin-kepung (terkunci
2026-12-26) ditegakkan satu definisi kepung_pakai bersama
adapter+renderer [vonis Skipper 2026-12-28 19:26 WIB "Aturan
pakainya terapkan ke renderer"]: war/micro saja, kata_pemicu
semantik aksinya di VO (dikepung/besieged/crossed saja
FAIL), lonlat sah, tinggi>0, aset_ref file terkunci persis
jenisnya. Ford belum ada asetnya: skematik tercatat saja,
klaim aset terkunci FAIL.

Inventaris raw asset keseluruhan per beat [LOCKED Skipper
2026-12-27 14:19 WIB "Lakukan"]: every beat carries
inventaris_aset covering EVERY category folder that really
exists in skill/03-raw-asset at check time (a directory with a
SKILL.md; the list is read from disk, never typed here, so a new
folder is caught automatically and a stale/unknown category
FAILs). Each category is dipakai with a specific ref, or
tidak-dipakai with a reason; missing/empty/reasonless FAILs at
every stage, sheet included — a category may not silently
vanish the way city/name/road layers vanished from the prologue
zoom beats (base+wash only). Cross-checks: beat content that
obviously uses a category (peran, furniture, pasukan, simbol)
may not declare it tidak-dipakai; furniture road requires the
environment ref to name the road/jalan layer (§1G) and label
furniture requires typography/environment ref to name the label
layer (§1H); pin-api dipakai FAILs (api dihapus semua). The
G-SHOT bukti binds the category list, so adding a raw-asset
folder stales old proofs.

Lane A raw-asset kapan-pakai (Opus review 2026-12-26 23:05 WIB,
applied same night): pasukan[].wujud banner|blok|kapal is the
representation field — banner cloth + pasukan[] on kontinu is the
locked §1A unit marker and passes, FAIL is only banner meeting
the blok form. pasukan[].varian/banner{}, simbol[],
identitas_pihak[], kredit_game, rute_aset, kartu{}, mode_still
and the wider label vocabulary (label-pasukan/geografi, road,
kapal, judul-act, kartu-quote, label-ai, shield-kota HELD pending
Skipper T-09 vs §1A) are contract fields. Severity: FAIL only
enforces [LOCKED] rules; new-field absence/figures WARN, pending
Skipper decisions HELD. Banner-nama introduces/re-anchors a party
and never sits beside that party's banner cloth (CoA doubled).
Contact on kontinu WARNs [TEST pending Skipper: cut to war or no
mark], it is not a new FAIL. Opsi-B composite panels are known
composite bases (§1E example, plain tier §1D BELUM ADA).

Lane A rescan P0 1-11 (2026-12-27): frame_km wajib numerik km
tiap beat peta (zoom.dari_km/ke_km, frame_km == ke_km; kosong/
bukan angka FAIL render, WARN sheet NOT MEASURED; war 350 /
micro 20 tetap); environment <=5% terukur (pembilang jumlah
luas bbox overlay environment di frame terburuk / luas frame,
checker ini yang menghitung dari environment_overlay);
deklarasi_warna subtitle light + tahun merah hanya saat tahun
berganti (hitam/bukan merah FAIL); landmark_terrain wajib
>=1 tiap beat peta/level zoom (pegunungan/laut/sungai/danau/
pantai, kosong FAIL render); inventaris_aset dipakai wajib
field mesin trigger/ukuran/wash_state/palet (+zoom_frame_km
di beat peta, skema rumahnya 03 asset-manifest-contract);
kelas episode-material bukan pending selection.

Wash highlight vs land/sea [LOCKED Skipper 2026-12-27 15:55 WIB,
environment §1M]: wash politik adalah highlight wilayah, pigmen
wash jangan mendekati warna land/sea palet v4. Beat peta
ber-wash/mask wajib deklarasi_warna.wash=[{negara, rgb:[r,g,b]}]
per negara mask; kosong/bukan rgb/ΔE CIE76 pigmen < 35 terhadap
ramp darat/sea/inti sungai v4 FAIL (ambang 35 + konstanta acuan
satu definisi di environment creator/scripts/wash_warna.py,
dipakai gate ini dan 08-qc gate_aturan; ambang operasionalisasi
checker bukan angka Skipper, pigmen deklarasi yang diukur bukan
blend fill 0,20). Label power/city/river boleh tampil saat zoom
(highlight tetap wash, label bukan highlight; §1M/§1A/§1H) —
label-wilayah tanpa mask bukan lagi temuan.

Urutan layer peta [LOCKED Skipper 2026-12-27 17:23,
environment §1N]: beat peta wajib deklarasi_layer 10 layer
urutan kanonik base-map -> base-wash -> wash-area-aktif
opsi C -> sungai-jalan -> pin-kota -> troop-banner ->
label -> furniture -> chip-tahun -> subtitle (boleh kosong
isi); hilang FAIL render/WARN sheet, duplikat/asing/tertukar
FAIL semua stage. Satu definisi layer_peta.py.

Skema kanonik 04-08 (review Opus P0-5/P0-7, 2026-12-28;
rumah tertulis creator/support/manifest-contract.md
"Skema kanonik 04-08"): gate model 30s hanya zoom kontinu
— beat kontinu wajib model_acuan prolog-30s-manual +
deklarasi_model_30s lengkap FAIL semua stage (sama dengan
gate 08, satu fungsi bersama model_30s.cek_model_30s_beat),
war/micro tanpa deklarasi 30s lolos. environment_overlay
kanonik (environment_persen deprecated, WARN + wajib
overlay), banner pasukan[].banner.layer1_ref/layer2_ref
kanonik (banner[] atas deprecated, WARN), subtitle_kartu[]
detik tetap satu pada satu waktu (berganti boleh, tumpang
tindih FAIL). Ambang merah, persen overlay, kartu subtitle,
banner dua layer: satu definisi model_30s.py bersama gate 08.

Lima vonis terkunci Skipper 2026-12-28 07:03 WIB "Kunci
kelimanya sesuai saranmu" (rumah tertulis manifest-contract
+ shot-rules): (1) fps episode 2+ wajib FPS_KANONIK
(model_30s, konstanta tunggal lane B, diimpor di sini);
(2) jalur_renderer episode 2+ wajib "render_frame_peta.py",
engine v1/block_engine hanya riwayat/episode 1; (3)
subtitle_dibakar_di wajib "07-assembly", segmen 05
subtitle_terbakar false kecuali mode_uji true; (4) wash
hilang dihitung sejak wash penuh: hilang_mulai_detik >=
penuh_detik + durasi tampil minimum 2 detik (batas bawah
hilang_setelah_detik 2-5, wash_warna.
WASH_HILANG_SETELAH_DETIK_MIN, operasionalisasi checker
bukan angka Skipper); (5) status_kunci mask "TEST" dan
banner "UJI", keduanya belum dikunci, klaim terkunci FAIL.
Header tanpa episode dinilai episode 2+ (kontrak ini
kontrak episode 2+; episode 1 legacy schema-2). Nilai salah
FAIL semua stage; deklarasi wajib kosong _kurang (FAIL
render, WARN sheet).

Urutan prolog terkunci (Skipper 2026-12-27; cacat bukti
prolog mulai langsung world 2026-12-28): beat prolog
pertama/peran rel (blok prolog, kode P-R, bagian prolog,
atau beat rel yang mendeklarasikan urutan_prolog/
rel_prolog) wajib urutan_prolog persis [rel-thumbnail,
rel-timeline, match-zoom-tile-prolog, world-non-wash] +
rel_prolog lengkap {thumbnail_ref, timeline_ref,
world_ref, tile_prolog world-map, tile_rect_collage,
map_rect_collage, fase urut persis ber-durasi jumlah =
durasi beat} + aset_ref ketiga ref + inventaris
rel-thumbnail/rel-timeline/environment dipakai ber-ref
persis file itu; hilang/salah urutan FAIL semua stage.
Flag anakronistik (vonis Skipper 2026-12-28 18:42 "Perbaiki"):
beat periode 1251-1264 (tahun_layar di rentang, atau episode 2
tanpa tahun) yang mereferensi flag negara modern/formable
pasca-periode (USA/AUS/CAN/MEX dst, daftar tolak eksplisit 49
tag satu definisi 03 flag_periode.py) FAIL semua stage.

Rel pembuka blok (bukan prolog) tidak dipaksa urutan prolog; ia
wajib urutan_blok + rel_blok (rel_blok.py, satu definisi gate 04,
adapter, renderer; vonis 2026-12-28 20:27).
"""
import argparse, ast, hashlib, json, math, os, pathlib, re, statistics, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4]
                       / "03-raw-asset"))
from asset_manifest import (classify_status, entry_path,
                            entry_refs, load_manifest)
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4]
                       / "03-raw-asset" / "environment" / "creator"
                       / "scripts"))
from tier_render import (NEGARA_ALIAS, canonical_negara, check_mask_gate,
                         pemicu_pihak,
                         pemicu_rujukan)
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4]
                       / "03-raw-asset" / "flag" / "creator"
                       / "scripts"))
from flag_periode import cek_flag_anakronistik
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from aturan_episode import cek_tag_vo, flag_tak_terukur
from flag_izin import (KUNCI_CATATAN, cek_flag,  # noqa: E402
                       cek_ref_sumber_flag)
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4]
                       / "03-raw-asset" / "troop" / "creator"
                       / "scripts"))
import troop as _troop  # noqa: E402  batas ukuran troop vs kastil
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4]
                       / "03-raw-asset" / "shield" / "creator"
                       / "scripts"))
from shield_flag_coa import (PIHAK_UJI,  # B4/C1 PARTIES
                             validasi_coa_party, validasi_tanpa_lambang)
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4]
                       / "03-raw-asset" / "kepung" / "creator"
                       / "scripts"))
from kepung_pakai import (konteks_kepung, validasi_ford_skematik,  # noqa: E402
                          validasi_kepung)
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4]
                       / "03-raw-asset" / "panah-contact" / "creator"
                       / "scripts"))
from contact_pakai import (validasi_pasangan,  # noqa: E402
                           validasi_tanda)
from wash_warna import cek_deklarasi_wash, WASH_HILANG_SETELAH_DETIK_MIN
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4]
                       / "05-video-creator" / "motion" / "creator"
                       / "scripts"))
import kemampuan_renderer as _kemampuan  # noqa: E402  tabel Opus 2026-12-28
for _k in ("ship", "panah-gerak", "shield", "troop", "rel-timeline",
           "data-sheets", "still"):
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4]
                           / "03-raw-asset" / _k / "creator"
                           / "scripts"))
import data_pakai  # noqa: E402
import kartu_tokoh  # noqa: E402
import rel_blok  # noqa: E402
sys.path.append(str(pathlib.Path(__file__).resolve().parents[4]
                    / "02-voice-over" / "vo-production" / "creator"
                    / "scripts"))
import vo_manifest as _vo_manifest  # noqa: E402  waktu kata
from still_pakai import cek_label_ai  # noqa: E402
from legend_pakai import kurang_legend  # noqa: E402
from panah_pakai import validasi_jumlah, validasi_panah  # noqa: E402
from shield_pakai import validasi_shield  # noqa: E402
from ship_pakai import validasi_kapal  # noqa: E402
import gerak_pakai  # noqa: E402
import troop_pakai  # noqa: E402
from troop_pakai import kurang_blok, validasi_blok  # noqa: E402
# Konstanta fps tunggal milik lane B di model_30s
# (FPS_KANONIK); gate ini mengimpornya seperti cek bersama
# lain, tidak menduplikasi angkanya sebagai konstanta baru.
import model_30s  # noqa: E402
from model_30s import (FPS_KANONIK, JALUR_RENDERER_SAH_EP2,
                       SUBTITLE_DIBAKAR_DI, MASK_STATUS_KUNCI,
                       BANNER_STATUS_KUNCI)  # konstanta lima vonis terpusat model_30s (profil de facto)
from layer_peta import cek_deklarasi_layer
from mask_geo import cek_bbox_plan, cek_geo, geo_dari_entri
import fakta_peta  # noqa: E402
from model_30s import (FRAME_KM_KAYA, KELAS_LABEL, LABEL_KAYA_MIN,
                       SPAN_WORLD_ROBINSON_MIN,
                       PEMETAAN_SPAN_SAH, cek_kontinuitas_zoom,
                       cek_timing_furniture,
                       cek_satu_proyeksi_zoom,
                       cek_rel_satu_proyeksi,
                       cek_rasio_upscale_zoom,
                       SET_LABEL, cek_model_30s_beat, cek_kartu_subtitle,
                       merah_rgb, persen_environment_overlay,
                       ENV_OVERLAY_JENIS, ENV_OVERLAY_MAKS_PERSEN,
                       cek_banner_dua_layer, cek_sonnet_1_9)

PERAN = {"peta", "still", "data", "rel"}
# Urutan prolog terkunci; definisi adapter
# plan_ke_beat.URUTAN_PROLOG, salinan persis di sini +
# renderer, kesamaannya dites (test_rel_prolog).
URUTAN_PROLOG = ("rel-thumbnail", "rel-timeline",
                 "match-zoom-tile-prolog", "world-non-wash")
ZOOM_OK = {"kontinu", "war", "micro"}
GERAK = {"zoom-in", "zoom-out", "pan", "tahan"}
ALASAN_SAMBUNGAN = {"info-baru", "ikut-gerak", "orientasi", "napas"}  # [TEST 2026-12-25] item 15
RUMUS_BACA = {"beegnyc", "agent-video-editor"}  # [TEST 2026-12-25] item 16, never averaged
# [LOCKED environment §1B 2026-12-26] zoom location anchor kinds
JANGKAR_JENIS = {"laut", "sungai", "pegunungan", "danau", "garis-pantai",
                 "kota-berlabel", "wilayah-berlabel", "inset"}
JANGKAR_BERLABEL = {"kota-berlabel", "wilayah-berlabel", "inset"}  # label/inset IS the anchor
CARA_BACA = {"berlabel", "bentuk"}
# furniture[] vocabulary; behaviour per zoom is environment §1A [LOCKED].
# scale-bar is NOT in the vocabulary: removed Skipper 2026-12-26
# ("scale ga perlu"); declaring it FAILs by name below. contact =
# crossed-swords contact mark A [LOCKED 2026-12-26]; banner-nama =
# name plaque [LOCKED 2026-12-26]; city-pin round pin besar gold
# ring/sedang/kecil [LOCKED 2026-12-26]. pin-api TIDAK di kosakata:
# api dihapus semua [LOCKED Skipper 2026-12-27]; mendeklarasikannya
# FAIL bernama di check_furniture.
FURNITURE = {"banner", "banner-nama", "pasukan", "shield", "inset",
             "legend", "kompas", "label-wilayah", "label-kota", "tahun",
             "kartu-tanggal", "subtitle", "border", "contact",
             "city-pin", "label-sungai", "label-laut",
             "label-danau", "label-pegunungan", "label-pasukan",
             "label-geografi", "road", "kapal", "judul-act",
             "kartu-quote", "label-ai", "shield-kota"}
# Furniture that exists once per frame; declaring it twice (or with
# conflicting sifat) is a duplicate-entry FAIL. Multi-instance kinds
# (label-*, city-pin, banner, banner-nama, pasukan) may repeat.
FURNITURE_TUNGGAL = {"inset", "legend", "kompas", "tahun",
                     "kartu-tanggal", "subtitle", "border"}
# Anchor jenis -> label furniture that evidences cara_baca=berlabel.
JANGKAR_LABEL = {"kota-berlabel": "label-kota",
                 "wilayah-berlabel": "label-wilayah",
                 "sungai": "label-sungai", "laut": "label-laut",
                 "danau": "label-danau",
                 "pegunungan": "label-pegunungan"}
# Data-sheet form vocabulary: kartu tokoh two locked variations
# (data-sheets §9, Skipper 2026-12-26 20:34) and family-tree
# five-layer base-parch model (§10, 23:02). Form is locked; which
# variation a figure gets is a placement choice, so a missing
# declaration WARNs, an invalid/wrong-family value FAILs.
KARTU_TOKOH_VARIASI = {"panel-lengkung", "sketsa-sepia"}
FAMILY_TREE_MODEL = {"lima-layer-base-parch"}
JENIS_BASE = {"komposit", "polos"}
# Base recipe [LOCKED Skipper 2026-12-27 15:03 WIB, environment
# §1L]: palet v4 is the only recipe; old recipes FAIL by name
# when a map beat declares resep_base (prevention: old maps
# deleted from the repo, do not resurrect them).
RESEP_BASE_TERKUNCI = "palet-v4"
RESEP_BASE_LAMA = ("opsi-b", "opsi_b", "plain-tier", "plain_tier",
                   "acuan-terkunci", "172,199,217", "172, 199, 217",
                   "sea-biru", "rapat")
# Sheet/frame palet v4 are composite reference look, never plain
# base (environment §1D/§1L): declaring them polos FAILs. Deleted
# old-map names stay listed as a denylist so a resurrected file
# cannot be declared polos either.
BASE_KOMPOSIT_DIKENAL = ("base-map-palet-v4-sheet.png",
                         "base-map-palet-v4-world.png",
                         "world-map-base-3840.png",
                         "world-map-base-dasar-3840.png",
                         "base-map-opsi-b-region.png",
                         "base-map-opsi-b-tactical.png",
                         "base-map-rapat-sheet.png",
                         "panel-b-region.png", "panel-b-tactical.png")
# Lane A contract vocabularies (2026-12-26).
WUJUD_PASUKAN = {"banner", "blok", "kapal"}
VARIAN_TROOP = {"infanteri", "leader", "cav", "arch", "vassal"}
BENTUK_BANNER = {"swallowtail", "shield", "membulat", "lancip-v",
                 "hravenian"}
SIMBOL_JENIS = {"panah-serang", "panah-flank", "panah-mundur",
                "panah-rout", "panah-tembakan", "kapal", "ponton",
                "tanggul", "mesin-kepung", "ford", "contact",
                "pin-besar", "pin-sedang", "pin-kecil", "shield"}
# simbol api keluar dari kosakata [LOCKED Skipper 2026-12-27]:
# mendeklarasikannya FAIL bernama di check_lane_a, bukan unknown.
SIMBOL_PANAH = {s for s in SIMBOL_JENIS if s.startswith("panah-")}
SIMBOL_KEPUNG = {"ponton", "tanggul", "mesin-kepung", "ford"}
IDENTITAS_CARA = {"label-wilayah", "banner-nama", "label-pasukan",
                  "popup", "kartu-tokoh"}
KREDIT_GAME = {"ck3", "eu4", "keduanya", "tidak"}
RUTE_ASET = {"pakai-ulang", "tumpuk-kode", "render-data", "generate",
             "cari-footage", "belum-ada"}
KARTU_VARIAN = {"tokoh-a", "tokoh-b",
                "tree", "rantai", "scroll", "quote"}
MODE_STILL = {"fullscreen", "popup", "rel", "scroll", "artefak"}
ANCHOR_PLACEHOLDER = {"-", "—", "–", "?", "tbd", "unknown", "belum",
                      "belum ada", "none", "null", "n/a", "x", "xx"}
# [TEST 2026-12-26 Opus A4] fungsi_kalimat -> expected visual.
# Value: (peran, keluarga_data or None, popup_ok)
FUNGSI_VISUAL = {
    "di-mana-ke-mana": ("peta", None, False),
    "siapa": ("data", "tokoh", True),            # kartu tokoh, or pop-up on map
    "hubungan-keluarga": ("data", "relasi", False),
    "angka-diperselisihkan": ("data", "klaim-banding", False),
    "sebab-akibat": ("data", "rantai", False),
    "dampak-manusia": ("still", None, False),
    "peristiwa": ("data", "peristiwa", False),   # 5th data family, not in Opus table
}
KELUARGA_DATA = {"tokoh", "peristiwa", "klaim-banding", "relasi", "rantai"}
# [TEST 2026-12-26 Opus A5] motion mode derived from efek.jenis, never
# typed: lines/circles/highlights stepped; wash/troops/camera continuous.
# Kinds not listed have no derived mode yet (NOT MEASURED, not guessed).
MODE_EFEK = {
    "route-draw": "stepped", "arrow-grow": "stepped",
    "leader-grow": "stepped", "highlight": "stepped", "dim": "stepped",
    "container-fill": "stepped", "label-stagger": "stepped",
    "pin-drop": "stepped", "contact-pop": "stepped",
    "hatch-grow": "stepped", "counter": "stepped",
    "wash-reveal": "kontinu", "border-morph": "kontinu",
    "merge": "kontinu", "trail-fade": "kontinu",
    # efek_beat.JENIS (05 effects dispatcher, 17 engine kinds) —
    # same names, no second vocabulary; a fixture probe asserts
    # every engine kind is a key here (lane D2 sync).
    "belah-wilayah": "kontinu", "gabung-wilayah": "kontinu",
    "wash-menyebar": "kontinu", "arsir-tumbuh": "stepped",
    "dim-wilayah": "stepped", "border-chase": "stepped",
    "rute-draw-on": "stepped", "panah-lengkung": "stepped",
    "jejak-memudar": "kontinu", "pin-spring": "stepped",
    "leader-line": "stepped",  # api-berdenyut dihapus 2026-12-27: FAIL eksplisit di loop efek
    "kamera-drift": "kontinu", "momentum-handoff": "kontinu",
    "data-sheet": "stepped",
}

def is_num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
CODE_RE = re.compile(r"(SP-\d+|BELUM ADA|vonis_|status\s*:|TODO|UNVERIFIED|\b[A-Z]\d+-\d+[a-z]?\b)")

PASUKAN_JAUH = re.compile(
    r"\b(?:march(?:ed|ing)|rode (?:out|west|east|north|south|with|into)|"
    r"riding|advanced|besieged|closed on|led (?:his|her|their) army|"
    r"sent an army|came with an army|(?:an?|his|main) army "
    r"(?:came|reached|back|toward))\b", re.IGNORECASE)


def tahun_baris(script_bytes):
    """{id_baris: (tahun awal, tahun akhir)} dari tanda [TAHUN: ...]."""
    out = {}
    teks = (script_bytes or b"").decode("utf-8", "replace")
    for lid, isi in re.findall(
            r"\*\*([A-Z]{1,4}\d+[a-z]*(?:-\d+[a-z]*)?)\*\*\s*"
            r"\[TAHUN:([^\]]*)\]", teks):
        th = [int(x) for x in re.findall(r"(?<!\d)1\d{3}(?!\d)", isi)]
        if th:
            out[lid] = (min(th), max(th))
    return out


def cek_tahun_naskah(beats, script_bytes):
    """[pesan FAIL] chip tahun = tahun_layar wajib di dalam TAHUN baris
    naskah beat itu; kartu rel wajib menyatakannya (tanpa itu adapter
    memakai tahun beat lain: chip 1251 pada baris 1257, 2026-12-31)."""
    naskah, out = tahun_baris(script_bytes), []
    for b in beats:
        baris = b.get("baris") if isinstance(b.get("baris"), list) else []
        rentang = [naskah[c] for c in baris if c in naskah]
        if not rentang:
            continue
        lo, hi = min(r[0] for r in rentang), max(r[1] for r in rentang)
        th = b.get("tahun_layar")
        if th is None:
            if b.get("peran") == "rel":
                out.append(f"{b.get('kode')}: kartu rel tanpa tahun_layar; "
                           f"naskah menyatakan TAHUN {lo}-{hi}")
        elif type(th) is int and not lo <= th <= hi:
            out.append(f"{b.get('kode')}: tahun_layar {th} di luar TAHUN "
                       f"naskah baris {baris} ({lo}-{hi})")
    return out


def ringkas_wash_rencana(beats, fails, warns):
    """Wash yang direncanakan (`wash_rencana`) wajib terpasang di mask[],
    atau dibuang dengan alasan tertulis (`wash_dibuang`). Mengembalikan
    baris hitungan untuk bagian atas laporan."""
    rencana = hilang = 0
    for b in beats:
        ingin = b.get("wash_rencana")
        if not ingin:
            continue
        k = b.get("kode")
        ada = {canonical_negara(str(x)) or str(x)
               for x in b.get("mask") or []}
        alasan = {canonical_negara(str(x.get("pihak"))) or str(x.get("pihak")):
                  str(x.get("alasan") or "").strip()
                  for x in b.get("wash_dibuang") or []
                  if isinstance(x, dict)}
        for nama in ingin:
            c = canonical_negara(str(nama)) or str(nama)
            rencana += 1
            if c in ada:
                continue
            hilang += 1
            if alasan.get(c):
                warns.append(f"{k}: wash rencana {nama!r} dibuang: "
                             f"{alasan[c]}")
            else:
                fails.append(f"{k}: wash rencana {nama!r} tidak ada di mask[] "
                             "dan tidak ada alasan di wash_dibuang")
    if not hilang:
        return None
    return (f"PERINGATAN WASH: {hilang} dari {rencana} wash yang "
            "direncanakan TIDAK terpasang")


def word_in(phrase, text):
    return bool(phrase) and re.search(r"(?<!\w)" + re.escape(phrase) + r"(?!\w)", text or "", re.IGNORECASE) is not None

def _cek_flag_beat(k, b, assets, fails):
    """Daftar izin flag + flag mentah atas beat DAN entri manifest
    aset yang di-ref (aset_ref = id; path aslinya yang tampil)."""
    pesan = cek_flag(b)

    def teks(v):
        if isinstance(v, str):
            yield v
        elif isinstance(v, dict):
            for kunci, x in v.items():
                if kunci not in KUNCI_CATATAN:
                    yield from teks(x)
        elif isinstance(v, (list, tuple)):
            for x in v:
                yield from teks(x)
    for ref in sorted(set(teks(b))) if assets else []:
        entri = assets.get(ref)
        if isinstance(entri, dict):
            isi = {"path": entry_path(entri),
                   "dataset": entri.get("dataset")}
            pesan += [f"aset_ref {ref!r} {p}" for p in cek_flag(isi)]
    inv = b.get("inventaris_aset")
    entri = inv.get("flag") if isinstance(inv, dict) else None
    if isinstance(entri, dict) and entri.get("status") == "dipakai":
        refs = entri.get("ref")
        for ref in refs if isinstance(refs, list) else [refs]:
            if not (isinstance(ref, str) and ref.strip()):
                continue  # ref kosong sudah FAIL cek inventaris
            aset = (assets or {}).get(ref)
            gagal = cek_ref_sumber_flag(
                ref, entry_path(aset) if isinstance(aset, dict) else None)
            if gagal:
                pesan.append("inventaris_aset['flag'] " + gagal)
    fails.extend(f"{k}: {p}" for p in dict.fromkeys(pesan))


_RE_UKURAN = re.compile(r"(\d+(?:\.\d+)?)\s*[x\u00d7]\s*(\d+(?:\.\d+)?)")


def _cek_ukuran_troop_beat(k, b, fails, warns, prolog=False):
    """Ukuran/skala troop yang DIDEKLARASIKAN beat war/micro:
    inventaris_aset['troop'].ukuran|skala dan pasukan[] blok
    .ukuran|skala. Ukuran = dimensi terpanjang px/1920."""
    level = (b.get("zoom") or {}).get("jenis") \
        if isinstance(b.get("zoom"), dict) else None
    if level not in _troop.BATAS_TROOP_KASTIL:
        return
    war = b.get("war") if isinstance(b.get("war"), dict) else {}
    denah = b.get("denah_crop") or war.get("denah_crop") or {}
    skala_denah = denah.get("skala", 1.0) if isinstance(denah, dict) else 1.0
    if not is_num(skala_denah):
        fails.append(f"{k}: denah_crop.skala {skala_denah!r} bukan angka")
        return
    kastil = _troop.kastil_px(level, skala_denah)
    inv = b.get("inventaris_aset")
    entri = []
    inv_troop = inv.get("troop") if isinstance(inv, dict) else None
    if isinstance(inv, dict) and isinstance(inv.get("troop"), dict) \
            and inv["troop"].get("status") == "dipakai":
        entri.append(("inventaris_aset['troop']", inv["troop"]))
    for p in b.get("pasukan") or []:
        if isinstance(p, dict) and p.get("wujud") in (None, "blok"):
            entri.append((f"pasukan {p.get('pihak')!r}", p))
    for asal, e in entri:
        px = []
        uk = e.get("ukuran")
        if isinstance(uk, list) and uk and all(is_num(x) for x in uk):
            px.append(max(uk))
        elif isinstance(uk, str):
            cocok = _RE_UKURAN.findall(uk)
            if cocok:
                px += [max(float(a), float(c)) for a, c in cocok]
            else:
                warns.append(f"{k}: {asal} ukuran {uk!r} tidak terukur: "
                             "batas troop vs kastil NOT MEASURED di gate 04")
        skala = e.get("skala")
        if skala is not None:
            if not is_num(skala) or skala <= 0:
                fails.append(f"{k}: {asal} skala troop {skala!r} invalid")
            else:
                # skala terhadap blok terkunci level (dengan badge
                # leader, bentuk terbesar).
                s = 1.0 if level == "war" else _troop.SKALA_BLOK_MICRO
                w, h = (36, 88) if level == "war" else (54 * s, 132 * s)
                if e is not inv_troop:
                    skala = troop_pakai.tampilan(e, prolog)["skala"]
                px.append(skala * _troop.ukuran_tampil(
                    w, h, leader=True, skala_logo=1.0 if level == "war"
                    else _troop.SKALA_LOGO_MICRO))
        for nilai in px:
            pesan = _troop.cek_ukuran_troop(level, nilai, kastil)
            if pesan:
                fails.append(f"{k}: {asal} {pesan}")


def _cek_gambar_tertahan(k, ref, assets, stage, fails, warns, held=None,
                         mode_uji=False):
    """Gambar AI tanpa tulisan "AI generated" dan aset bertanda
    akan_diganti: klip uji boleh (HELD), render final ditolak."""
    entry = (assets or {}).get(ref) if isinstance(ref, str) else None
    if not isinstance(entry, dict):
        return
    pesan = cek_label_ai(entry, ref)
    if entry.get("akan_diganti"):
        pesan.append(f"{ref!r} {entry['akan_diganti']}")
    for p in pesan:
        (warns if stage != "render" else held if mode_uji
         and held is not None else fails).append(f"{k}: {p}")


def _ref_gambar_turunan(b):
    """Ref gambar beat di luar aset_ref: kartu, scroll, pembuka."""
    kartu = b.get("kartu") if isinstance(b.get("kartu"), dict) else {}
    rel = b.get("rel_blok") if isinstance(b.get("rel_blok"), dict) else {}
    out = [b.get("kartu_ref"), kartu.get("still_ref"), rel.get("tile_ref")]
    if data_pakai.jenis_data(b) == "scroll" and kartu.get("border"):
        try:
            out += data_pakai.ref_scroll(kartu["border"])
        except ValueError:
            pass
    sudah = b.get("aset_ref")
    sudah = sudah if isinstance(sudah, list) else [sudah]
    return [r for r in out if isinstance(r, str) and r not in sudah]


def check_asset_status(k, ref, assets, stage, fails, warns, held=None, mode_uji=False):
    """Status class from the stage-03 asset manifest list, not the beat."""
    if ref not in assets:
        fails.append(f"{k}: aset_ref {ref!r} not in asset manifest")
        return
    entry = assets[ref]
    _cek_gambar_tertahan(k, ref, assets, stage, fails, warns, held,
                         mode_uji)
    status = classify_status(entry.get("status") if isinstance(entry, dict) else entry)
    if status == "locked":
        return
    if status == "superseded":
        fails.append(f"{k}: aset_ref {ref!r} status {status} in asset manifest: withdrawn asset is unusable")
    elif status == "test":
        if stage == "render" and mode_uji and held is not None:
            # Pratinjau UJI berlabel: aset TEST/UJI HELD apa
            # adanya, tidak lolos FINAL dan tidak dapat bukti
            # G-SHOT (bukti hanya PASS tanpa HELD).
            held.append(f"{k}: aset_ref {ref!r} status {status} in asset manifest: HELD UJI (belum dikunci, bukan FINAL)")
        elif stage == "render":
            fails.append(f"{k}: aset_ref {ref!r} status {status} in asset manifest: render requires locked")
        else:
            warns.append(f"{k}: aset_ref {ref!r} status {status} in asset manifest: not locked yet (sheet stage)")
    elif status == "episode-material":
        # Materi per episode (still/data/rel hasil generate/cari):
        # bukan pending selection Skipper, jadi tidak HELD di
        # sheet; render tetap butuh locked/QC-pass tercatat di
        # status aset, kelas ini sendiri tidak meloloskan render.
        if stage == "render":
            fails.append(f"{k}: aset_ref {ref!r} episode-material in asset manifest: materi episode, render requires locked/QC-pass recorded (bukan pending selection)")
        else:
            warns.append(f"{k}: aset_ref {ref!r} episode-material in asset manifest: materi per episode, bukan pending selection; QC per aset tetap wajib (sheet stage)")
    elif status == "unselected":
        if stage == "render" and mode_uji and held is not None:
            # Mask TEST/UNSELECTED vonis 5: HELD mode UJI
            # berlabel, bukan FINAL (integrasi paket 1).
            held.append(f"{k}: aset_ref {ref!r} UNSELECTED in asset manifest: HELD UJI (selection pending Skipper, bukan FINAL)")
        elif stage == "render":
            fails.append(f"{k}: aset_ref {ref!r} UNSELECTED in asset manifest: selection pending Skipper, render requires locked")
        elif held is not None:
            held.append(f"{k}: aset_ref {ref!r} UNSELECTED in asset manifest: selection pending Skipper, not decided here")
        else:
            warns.append(f"{k}: aset_ref {ref!r} UNSELECTED (sheet stage)")
    else:
        fails.append(f"{k}: aset_ref {ref!r} status {(entry.get('status') if isinstance(entry, dict) else entry)!r} in asset manifest not recognised: NOT MEASURED")

def furniture_jenis(b):
    """Declared furniture kinds (names only), [] if undeclared/bad."""
    furn = b.get("furniture")
    if not isinstance(furn, list):
        return []
    out = []
    for entry in furn:
        if isinstance(entry, str):
            out.append(entry)
        elif isinstance(entry, dict) and isinstance(entry.get("jenis"), str):
            out.append(entry["jenis"])
    return out

def valid_refs(k, value, fails, field="aset_ref"):
    """aset_ref as str or list[str]; wrong type FAILs readably and
    yields [] so the rest of the beat is still checked (one bad
    type never masks other findings, lane D2). Duplicates FAIL."""
    if value is None or value == "":
        return []
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        out = []
        for v in value:
            if isinstance(v, str) and v.strip():
                if v in out:
                    fails.append(f"{k}: {field} duplicate entry {v!r}")
                else:
                    out.append(v)
            else:
                fails.append(f"{k}: {field} entry {v!r} must be a "
                             f"non-empty string, got {type(v).__name__}")
        return out
    fails.append(f"{k}: {field} must be a string or list of strings, "
                 f"got {type(value).__name__} {value!r}")
    return []

def check_furniture(k, b, fails, warns, held, stage):
    """Declared furniture[] against environment §1A [LOCKED 2026-12-26].

    Entries are names, or {jenis, sifat: sementara|permanen} where the
    temporary/permanent distinction matters (inset/legend must use
    the dict form). Undeclared on a map beat HELDs at render (the
    §1A check cannot run; Opus gate review 2026-12-26, Skipper
    approved) and WARNs at sheet stage. Unknown names FAIL; a
    declared violation of §1A FAILs. Compass is world-zoom only
    then fades (§1A): on war/micro it FAILs. Scale bar is removed
    (Skipper 2026-12-26): declaring it FAILs. A temporary inset
    declared as the §1B location anchor passes also on continuous
    zoom; any other inset outside war/micro FAILs.
    """
    furn = b.get("furniture")
    if furn is None:
        if b.get("peran") == "peta":
            msg = (f"{k}: furniture[] not declared on map beat; §1A check "
                   "NOT MEASURED (declare furniture[]; absence is not proof "
                   "of compliance)")
            (held if stage == "render" else warns).append(msg)
        return
    if not isinstance(furn, list):
        fails.append(f"{k}: furniture must be a list of names / "
                     "{jenis, sifat}, got " + type(furn).__name__)
        return
    jenis_list, sifat, sifat_semua = [], {}, {}
    for entry in furn:
        if isinstance(entry, str):
            jenis_list.append(entry)
            sifat_semua.setdefault(entry, set()).add(None)
        elif isinstance(entry, dict) and isinstance(entry.get("jenis"), str):
            jenis_list.append(entry["jenis"])
            sifat[entry["jenis"]] = entry.get("sifat")
            _sf = entry.get("sifat")
            sifat_semua.setdefault(entry["jenis"], set()).add(
                _sf if isinstance(_sf, str) else repr(_sf))
        else:
            fails.append(f"{k}: furniture entry {entry!r} not a name or "
                         "{jenis, sifat}")
    for j in sorted(set(jenis_list)):
        if j in FURNITURE_TUNGGAL and jenis_list.count(j) > 1:
            fails.append(f"{k}: furniture {j!r} declared "
                         f"{jenis_list.count(j)}x; singleton furniture "
                         "is declared once (duplicate entry)")
        nyata = {s for s in sifat_semua.get(j, set()) if s is not None}
        if len(nyata) > 1:
            fails.append(f"{k}: furniture {j!r} declared with "
                         f"conflicting sifat {sorted(nyata)}; the last "
                         "entry does not silently win (§1A)")
    for j in jenis_list:
        if j == "pin-api":
            fails.append(f"{k}: pin-api furniture declared but api "
                         "dihapus semua termasuk Baghdad (shot-rules "
                         "Prolog, Skipper 2026-12-27); a city-pin "
                         "beside it does not save it — remove it")
        elif j == "scale-bar":
            fails.append(f"{k}: scale-bar furniture declared but scale bar "
                         "is not used (environment §1A, Skipper 2026-12-26 "
                         "'scale ga perlu'); remove it")
        elif j not in FURNITURE:
            fails.append(f"{k}: furniture {j!r} not in {sorted(FURNITURE)} "
                         "(unknown furniture cannot be checked against §1A)")
    present = set(jenis_list)
    zoom_jenis = (b.get("zoom") or {}).get("jenis") if b.get("peran") == "peta" else None
    war_micro = zoom_jenis in ("war", "micro")
    # Beat content the furniture must match (lane D2): pasukan[]
    # parties and contact. Three different triggers share similar
    # names and must not be conflated: banner = cloth marking a
    # troop unit at world-theatre/kontinu zoom (needs pasukan[]);
    # banner-nama = name plaque (needs a name text); shield =
    # leader CoA shield at war/micro (needs pasukan[] there).
    pasukan_data = [p for p in b["pasukan"]
                    if isinstance(p, dict)] \
        if isinstance(b.get("pasukan"), list) else []
    ada_pasukan = bool(pasukan_data)
    ada_kontak = b.get("kontak") is True or any(
        p.get("kontak") is True for p in pasukan_data)
    if "banner" in present and war_micro:
        fails.append(f"{k}: banner on {zoom_jenis} beat (environment §1A locked: banner cloth world-theatre only; war/micro uses troop block + leader shield)")
    if "banner" in present and b.get("peran") != "peta":
        fails.append(f"{k}: banner on non-map beat (environment §1A locked: banner cloth is map furniture, world-theatre only)")
    if "banner" in present and "pasukan" in present:
        fails.append(f"{k}: banner cloth together with troop-block furniture (environment §1A locked: never together, no morph; the change is the clean cut into war)")
    if "banner" in present and not ada_pasukan:
        fails.append(f"{k}: banner cloth declared but pasukan[] empty; "
                     "banner cloth marks a troop unit (environment "
                     "§1A) — declare the unit in pasukan[] or drop "
                     "the banner (a name plaque is banner-nama)")
    if ada_pasukan and b.get("peran") != "peta":
        fails.append(f"{k}: pasukan[] on non-map beat; troop units "
                     "are map content (banner cloth kontinu, troop "
                     "block + leader shield war/micro, §1A)")
    # Jejak dotted banner kain (vonis Skipper 2026-12-28 16:32 WIB):
    # asal/tujuan hanya kota-utama atau wilayah-naskah (nama di VO).
    for _p in pasukan_data:
        _j = _p.get("jejak")
        if _j is None:
            continue
        if war_micro or b.get("peran") != "peta":
            fails.append(f"{k}: pasukan {_p.get('pihak')} jejak dotted "
                         "di luar world map zoom kontinu (banner kain "
                         "world-theatre saja, vonis 2026-12-28 16:32)")
        if _p.get("wujud") not in (None, "banner"):
            fails.append(f"{k}: pasukan {_p.get('pihak')} jejak dotted "
                         f"wujud {_p.get('wujud')!r} bukan banner")
        if not isinstance(_j, dict):
            fails.append(f"{k}: pasukan {_p.get('pihak')} jejak bukan objek")
            continue
        for _sisi in ("dari", "ke"):
            _t = _j.get(_sisi)
            if not isinstance(_t, dict) or _t.get("jenis") not in (
                    "kota-utama", "wilayah-naskah") or not _t.get("nama") \
                    or not (isinstance(_t.get("lonlat"), (list, tuple))
                            and len(_t["lonlat"]) == 2):
                fails.append(f"{k}: pasukan {_p.get('pihak')} jejak.{_sisi} "
                             "wajib {jenis: kota-utama|wilayah-naskah, "
                             "nama, lonlat[2]} (vonis 2026-12-28 16:32)")
            elif _t["jenis"] == "wilayah-naskah" and str(
                    _t["nama"]).lower() not in str(b.get("vo") or "").lower():
                fails.append(f"{k}: pasukan {_p.get('pihak')} jejak.{_sisi} "
                             f"wilayah-naskah {_t['nama']!r} tidak disebut "
                             "di VO beat (wilayah spesifik naskah saja)")
    # Banner-nama country label (vonis Skipper 2026-12-28
    # 16:52-17:06): plakat raw asset banner-nama di-link ke
    # positioning label negara yang sudah ada, mengganti
    # font teks polos negara di world map zoom kontinu;
    # label wilayah/laut/geografi tetap teks polos.
    _cek_banner_nama(k, b.get("labels"), b, fails)
    for _p in sorted(pihak_uji_beat(b)):
        (held if stage == "render" else warns).append(
            f"{k}: lambang pihak {_p!r} masih UJI (shield_flag_coa."
            "PIHAK_UJI): HELD sampai dilihat Skipper")
    simbol_jenis = {s.get("jenis") for s in b["simbol"]
                    if isinstance(s, dict)} \
        if isinstance(b.get("simbol"), list) else set()
    if ada_pasukan and b.get("peran") == "peta" and not war_micro \
            and "banner" not in present:
        # Per party (Opus P1-6): one kapal does not exempt land
        # parties from banner cloth.
        tanpa = [p.get("pihak") for p in pasukan_data
                 if p.get("wujud") != "kapal"]
        if tanpa:
            fails.append(f"{k}: pasukan[] beraksi {tanpa} on kontinu "
                         "beat without banner cloth furniture; at "
                         "world-theatre zoom the acting unit is "
                         "marked by its banner (§1A), troop blocks "
                         "belong to war/micro")
    # Pasukan bergerak jauh = banner kain di zoom peta dunia (Skipper
    # 2026-12-29 17:13 WIB); yang tidak memakainya menulis alasannya.
    if b.get("peran") != "data" and "banner" not in present:
        gerak = PASUKAN_JAUH.search(str(b.get("vo") or ""))
        if gerak and not str(b.get("alasan_tanpa_banner") or "").strip():
            warns.append(f"{k}: narasi {gerak.group(0)!r} = pasukan "
                         "bergerak, tetapi tidak ada banner kain di zoom "
                         "peta dunia dan alasan_tanpa_banner kosong "
                         "(banner-label-rules, Kapan banner kain dipakai)")
    darat = [p for p in pasukan_data if p.get("wujud") != "kapal"]
    if darat and war_micro and "pasukan" not in present:
        fails.append(f"{k}: pasukan[] on {zoom_jenis} beat without "
                     "pasukan furniture declared; drawn troop blocks "
                     "must be declared (§1A furniture match)")
    # Leader shield is required only for a leader-variant party
    # (Opus F-1: infantry without badge is locked troop form);
    # a kapal party at war needs no troop/shield furniture (F-2).
    if any(p.get("varian") == "leader" for p in darat) and war_micro \
            and "shield" not in present:
        fails.append(f"{k}: leader pasukan on {zoom_jenis} beat "
                     "without leader shield furniture; the leader "
                     "CoA shield marks the formation (§1A)")
    if "pasukan" in present and not war_micro:
        fails.append(f"{k}: troop-block furniture outside war/micro (environment §1A locked: troop + leader shield war/micro only)")
    if "pasukan" in present and not ada_pasukan:
        fails.append(f"{k}: pasukan furniture declared but pasukan[] "
                     "empty; troop blocks without a party are not "
                     "drawn (§1A furniture match)")
    if "shield" in present and not war_micro:
        fails.append(f"{k}: leader shield furniture outside war/micro (environment §1A locked: kontinu units carry banner cloth, not leader shield)")
    if "shield" in present and not ada_pasukan:
        fails.append(f"{k}: leader shield declared but pasukan[] "
                     "empty; the shield belongs to a troop leader "
                     "(§1A furniture match)")
    # Tanda contact satu definisi contact_pakai (vonis Skipper
    # 2026-12-28 20:07 "Oke. Minya sonnet terapkan ini dan saran
    # penerapan flag"), sama dengan adapter dan renderer.
    simbol_data = b["simbol"] if isinstance(b.get("simbol"), list) else []
    tanda = [s for s in simbol_data
             if isinstance(s, dict) and s.get("jenis") == "contact"]
    for g in validasi_pasangan(ada_kontak,
                               bool(tanda) or "contact" in present
                               or "contact" in simbol_data,
                               zoom_jenis):
        fails.append(f"{k}: {g} (panah-contact-rules)")
    if war_micro and ada_kontak and "contact" in present and not tanda:
        fails.append(f"{k}: contact furniture tanpa simbol contact "
                     "berposisi (lonlat pusat tanda, kata_pemicu, dua "
                     "pihak, aset_ref) (panah-contact-rules)")
    for s in tanda:
        for g in validasi_tanda(
                s, b.get("vo"), zoom_jenis,
                pihak_pasukan=[p.get("pihak") for p in pasukan_data]):
            fails.append(f"{k}: {g} (panah-contact-rules)")
    anchor_inset = (isinstance(b.get("jangkar_lokasi"), dict)
                    and b["jangkar_lokasi"].get("jenis") == "inset")
    if "inset" in present and not war_micro and not anchor_inset:
        fails.append(f"{k}: inset outside war/micro (environment §1A locked: conditional brief inset only after war/micro cut, or as the §1B location anchor)")
    for j in ("inset", "legend"):
        if j in present and sifat.get(j) not in ("sementara", "permanen"):
            fails.append(f"{k}: {j} must declare sifat sementara|permanen "
                         "as {jenis, sifat} (environment §1A locked: "
                         "conditional/brief, then fade; undeclared sifat "
                         "cannot be checked)")
        if sifat.get(j) == "permanen":
            fails.append(f"{k}: permanent {j} (environment §1A locked: conditional/brief, then fade"
                         + ("; legend never permanent on continuous zoom)" if j == "legend" and zoom_jenis == "kontinu" else ")"))
    if war_micro:
        for g in kurang_legend(b):
            warns.append(f"{k}: {g}; adapter 05 menolak beat ini")
    if "kompas" in present and war_micro:
        fails.append(f"{k}: kompas on {zoom_jenis} beat (environment §1A locked: compass world zoom only, then it fades)")
    if "kompas" in present and b.get("peran") != "peta":
        fails.append(f"{k}: kompas on non-map beat (environment §1A locked: compass is map furniture, world zoom only)")
    for j in ("banner-nama", "city-pin", "label-sungai",
              "label-laut", "label-danau", "label-pegunungan",
              "label-kota", "label-wilayah"):
        if j in present and b.get("peran") != "peta":
            fails.append(f"{k}: {j} on non-map beat (map furniture only)")
    if "banner-nama" in present:
        teks = b.get("teks_layar") if isinstance(b.get("teks_layar"), list) else []
        label_teks = (b.get("label_baca") or {}).get("teks") \
            if isinstance(b.get("label_baca"), dict) else None
        if not any(isinstance(x, str) and x.strip() for x in teks) \
                and not (isinstance(label_teks, str) and label_teks.strip()):
            fails.append(f"{k}: banner-nama declared but no name text "
                         "(teks_layar[]/label_baca.teks empty); a name "
                         "plaque carries a name — troop cloth is "
                         "banner, leader CoA is shield")
    if "road" in present and war_micro:
        fails.append(f"{k}: road furniture on {zoom_jenis} beat; road "
                     "alpha is region/tactical-equivalent kontinu "
                     "only (environment §1G)")
    if "shield-kota" in present:
        msg = (f"{k}: shield-kota declared; T-09 faction shield on "
               "city labels vs §1A leader-shield war/micro is "
               "pending Skipper — HELD, not decided here")
        (held if stage == "render" else warns).append(msg)
    if "kartu-tanggal" in present and not war_micro:
        fails.append(f"{k}: date card outside war/micro (environment §1A locked: it replaces the year at war/micro)")
    if "tahun" in present and war_micro:
        fails.append(f"{k}: year furniture on {zoom_jenis} beat (environment §1A locked: date card replaces it)")
    if jenis_list.count("label-wilayah") > 3:
        warns.append(f"{k}: {jenis_list.count('label-wilayah')} territory labels declared; §1A allows at most 2-3 at close zoom "
                     "[TEST item 23: warns, does not hold gate]")
    if b.get("peran") == "peta":
        # Declared furniture is matched, not just scanned for
        # violations: furniture: [] on a map beat is a declaration
        # that nothing is drawn, which breaks §1A (subtitle always,
        # quote cards excepted; border is fixed frame furniture).
        if "subtitle" not in present and not b.get("quote") \
                and "kartu-quote" not in present:
            fails.append(f"{k}: subtitle not in furniture[] on map "
                         "beat (environment §1A locked: subtitle "
                         "always present, quote cards excepted)")
        if "border" not in present:
            warns.append(f"{k}: border not in furniture[] on map beat "
                         "(§1A fixes its screen size; asset still "
                         "[TEST]) [TEST: warns, does not hold gate]")

def _cek_tabrakan_banner_gate04(k, pihak, banner, assets,
                                fails, warns, stage="sheet", held=None):
    """Anti-tabrakan warna kain banner kain di gate 04.

    B2 review ulang Sonnet 2026-12-28: cek yang sama
    dengan build_layers dijalankan gate 04/adapter/
    renderer jalur render; England bertabrakan FAIL di
    sini bila file layer ter-resolve (path repo/skill/
    03-raw-asset atau path entri manifest). File tak
    terukur (id tanpa path nyata / pointer LFS) = WARN
    NOT MEASURED dinyatakan, bukan lolos diam-diam;
    adapter+renderer tetap fail-closed.
    """
    refs = []
    for f in ("layer1_ref", "layer2_ref"):
        ref = banner.get(f)
        entry = (assets or {}).get(ref)
        refs.append(entry_path(entry) if isinstance(
            entry, dict) and entry_path(entry) else ref)
    if not all(refs):
        return
    skill = pathlib.Path(__file__).resolve().parents[4]
    sys.path.insert(0, str(skill / "03-raw-asset"
                           / "banner-label" / "creator"
                           / "scripts"))
    try:
        from banner_layers import cek_tabrakan_file
    except ImportError as e:
        warns.append(f"{k}: pasukan {pihak!r} banner "
                     f"anti-tabrakan kain NOT MEASURED di "
                     f"gate 04: banner_layers tidak "
                     f"terimpor ({e})")
        return
    basis = (skill.parent, skill, skill / "03-raw-asset")
    tabrak, terukur, alasan = cek_tabrakan_file(
        refs[0], refs[1], banner.get("bentuk"), basis=basis)
    # file ada tapi belum di-pull (pointer LFS): di render = HELD, bukan lolos
    if not terukur and stage == "render" and held is not None and any(
            p.is_file() and p.read_bytes()[:40].startswith(
                b"version https://git-lfs")
            for r in refs for p in [pathlib.Path(str(r))]
            + [b / str(r) for b in basis]):
        held.append(f"{k}: pasukan {pihak!r} banner anti-tabrakan NOT "
                    f"MEASURED, layer masih pointer LFS ({alasan})")
        return
    if tabrak:
        fails.append(f"{k}: pasukan {pihak!r} banner "
                     + "; ".join(tabrak)
                     + " (B2 review Sonnet 2026-12-28: "
                     "anti-tabrakan kain di gate 04)")
    elif not terukur:
        warns.append(f"{k}: pasukan {pihak!r} banner "
                     f"anti-tabrakan kain NOT MEASURED di "
                     f"gate 04: {alasan}")


def check_lane_a(k, b, stage, fails, warns, held,
                 assets=None):
    """Lane A fields: pasukan wujud/varian/banner, simbol[],
    identitas_pihak[], kredit_game, rute_aset, kartu{}, mode_still.
    FAIL only enforces [LOCKED] rules; absence of new fields WARNs,
    pending Skipper decisions HELD. Returns banner form records
    [(pihak, bentuk, warna_kain)] for episode consistency."""
    zoom_jenis = (b.get("zoom") or {}).get("jenis") \
        if isinstance(b.get("zoom"), dict) else None
    war_micro = zoom_jenis in ("war", "micro")
    furn = set(furniture_jenis(b))
    pasukan = [p for p in b["pasukan"] if isinstance(p, dict)] \
        if isinstance(b.get("pasukan"), list) else []
    simbol = b.get("simbol")
    if simbol is not None and not isinstance(simbol, list):
        fails.append(f"{k}: simbol must be a list, got "
                     f"{type(simbol).__name__}")
        simbol = []
    simbol = simbol or []
    simbol_jenis = set()
    pin_di = set()
    for s in simbol:
        if not isinstance(s, dict):
            fails.append(f"{k}: simbol entry {s!r} must be an object")
            continue
        jenis = s.get("jenis")
        if jenis == "api":
            fails.append(f"{k}: simbol api declared but api dihapus "
                         "semua termasuk Baghdad (shot-rules Prolog, "
                         "Skipper 2026-12-27); a city pin for the same "
                         "place does not save it — remove it")
            continue
        if jenis not in SIMBOL_JENIS:
            fails.append(f"{k}: simbol jenis {jenis!r} not in "
                         f"{sorted(SIMBOL_JENIS)} (unknown symbol "
                         "cannot be checked)")
            continue
        simbol_jenis.add(jenis)
        if jenis in ("pin-besar", "pin-sedang", "pin-kecil"):
            pin_di.add(s.get("di") if isinstance(s.get("di"), str)
                       else repr(s.get("di")))
        if jenis in SIMBOL_KEPUNG:
            # Aturan pakai kepung satu definisi kepung_pakai
            # (vonis Skipper 2026-12-28 19:26 "Aturan
            # pakainya terapkan ke renderer"; gate/adapter/
            # renderer sama): ponton/tanggul/mesin-kepung
            # war/micro saja, kata_pemicu semantik aksinya
            # di VO (dikepung/besieged/crossed saja FAIL),
            # lonlat sah, tinggi>0, aset_ref file terkunci
            # persis jenisnya. Ford belum ada asetnya:
            # skematik tercatat saja, klaim terkunci FAIL.
            if jenis == "ford":
                for g in validasi_ford_skematik(s, b.get("vo")):
                    fails.append(f"{k}: {g} (kepung-rules "
                                 "Kapan dipakai)")
            else:
                for g in validasi_kepung(s, b.get("vo"), zoom_jenis,
                                         konteks=konteks_kepung(b)):
                    fails.append(f"{k}: {g} (kepung-rules "
                                 "Kapan dipakai)")
        if jenis in SIMBOL_PANAH:
            if b.get("peran") == "rel" or b.get("bagian") == "prolog" \
                    or (isinstance(k, str) and len(k) > 1
                        and k[0] == "P" and k[1].isdigit()):
                fails.append(f"{k}: simbol {jenis} on prolog/rel beat; "
                             "battle arrows belong to war/micro beats")
            elif zoom_jenis == "kontinu":
                warns.append(f"{k}: simbol {jenis} on kontinu beat "
                             "[TEST: warns, does not hold gate]")
            for g in validasi_panah(
                    s, b.get("vo"), zoom_jenis,
                    kontak=b.get("kontak") is True or any(
                        p.get("kontak") is True for p in pasukan)):
                fails.append(f"{k}: {g} (panah-gerak-rules)")
        if jenis == "kapal":
            for g in validasi_kapal(s, b.get("vo"), zoom_jenis):
                fails.append(f"{k}: {g} (ship-rules)")
        if jenis == "shield":
            for g in validasi_shield(s, b.get("vo"), zoom_jenis,
                                     pasukan=pasukan):
                fails.append(f"{k}: {g} (shield-rules)")
        if b.get("peran") != "peta":
            fails.append(f"{k}: simbol {jenis} on non-map beat; "
                         "map symbols belong to map beats")
    for g in validasi_jumlah(b.get("simbol") if isinstance(
            b.get("simbol"), list) else []):
        fails.append(f"{k}: {g} (panah-gerak-rules)")
    banner_forms = []
    for p in pasukan:
        pihak = p.get("pihak")
        wujud = p.get("wujud")
        if wujud == "blok":
            for g in validasi_blok(p, b.get("vo")):
                fails.append(f"{k}: {g} (troop-rules)")
            for g in kurang_blok(p, {
                    w.get("negara"): w.get("rgb") for w in
                    (b.get("deklarasi_warna") or {}).get("wash") or []
                    if isinstance(w, dict)}):
                warns.append(f"{k}: {g}; adapter 05 menolak beat ini")
        if wujud is None:
            warns.append(f"{k}: pasukan {pihak!r} without wujud "
                         "banner|blok|kapal (lane A field; form NOT "
                         "MEASURED) [TEST: warns, does not hold gate]")
        elif wujud not in WUJUD_PASUKAN:
            fails.append(f"{k}: pasukan {pihak!r} wujud {wujud!r} not "
                         f"in {sorted(WUJUD_PASUKAN)}")
        elif wujud == "blok" and not war_micro:
            fails.append(f"{k}: pasukan {pihak!r} wujud blok outside "
                         "war/micro (environment §1A locked: troop "
                         "block war/micro, banner cloth kontinu)")
        elif wujud == "banner" and war_micro:
            fails.append(f"{k}: pasukan {pihak!r} wujud banner on "
                         f"{zoom_jenis} beat (environment §1A locked: "
                         "banner cloth world-theatre only)")
        elif wujud == "banner" and "banner" not in furn:
            fails.append(f"{k}: pasukan {pihak!r} wujud banner but "
                         "banner furniture not declared (§1A match)")
        elif wujud == "kapal" and "kapal" not in furn \
                and "kapal" not in simbol_jenis:
            warns.append(f"{k}: pasukan {pihak!r} wujud kapal without "
                         "kapal furniture/simbol declared [TEST: warns]")
        varian = p.get("varian")
        if varian is not None and varian not in VARIAN_TROOP:
            fails.append(f"{k}: pasukan {pihak!r} varian {varian!r} "
                         f"not in {sorted(VARIAN_TROOP)} (troop locked "
                         "5 variants)")
        elif varian is None and wujud == "blok":
            warns.append(f"{k}: pasukan {pihak!r} wujud blok without "
                         "varian infanteri|leader|cav|arch|vassal "
                         "[TEST: warns, does not hold gate]")
        if varian == "vassal":
            if wujud == "blok" and not p.get("label_asal"):
                fails.append(f"{k}: vassal pasukan {pihak!r} blok "
                             "without label_asal; a VO-named vassal "
                             "is labelled by origin, never merged "
                             "into the parent colour (locked)")
            if p.get("warna") and p.get("warna_induk") \
                    and p["warna"] == p["warna_induk"]:
                fails.append(f"{k}: vassal pasukan {pihak!r} warna "
                             "same as induk; vassal colour differs "
                             "(locked)")
            if wujud == "banner":
                warns.append(f"{k}: vassal pasukan {pihak!r} wujud "
                             "banner on kontinu [TEST pending Skipper "
                             "vassal zoom-jauh: warns, does not hold gate]")
        banner = p.get("banner")
        if wujud == "banner" and not isinstance(banner, dict):
            fails.append(f"{k}: pasukan {pihak!r} wujud banner without "
                         "banner{{bentuk,warna_kain,layer1_ref,layer2_ref,coa_centered,margin_px}} (struktur dua layer; set banner UJI belum dikunci)")
        if isinstance(banner, dict):
            if banner.get("bentuk") is not None \
                    and banner["bentuk"] not in BENTUK_BANNER:
                fails.append(f"{k}: pasukan {pihak!r} banner.bentuk "
                             f"{banner['bentuk']!r} not in "
                             f"{sorted(BENTUK_BANNER)} (banner-label "
                             "locked 5 forms)")
            if wujud == "banner":
                if not banner.get("layer1_ref") or not banner.get("layer2_ref"):
                    fails.append(f"{k}: pasukan {pihak!r} banner wajib layer1_ref+layer2_ref terpisah (struktur dua layer; set banner UJI belum dikunci)")
                if banner.get("coa_centered") is not True or not isinstance(banner.get("margin_px"), (int, float)) or banner["margin_px"] < 8:
                    fails.append(f"{k}: pasukan {pihak!r} banner CoA wajib centered margin>=8px (struktur dua layer; set banner UJI belum dikunci)")
                # Banner-CoA-konsistensi [TERKUNCI Skipper 2026-12-28
                # 16:44 WIB]: checklist CoA + identitas unit/negara.
                if not banner.get("coa_id") or banner.get("checklist_coa") is not True:
                    fails.append(f"{k}: pasukan {pihak!r} banner tanpa checklist CoA (coa_id + checklist_coa: true wajib, vonis Skipper 2026-12-28 16:44)")
                if banner.get("sumber_coa") not in ("coa", "flag"):
                    fails.append(f"{k}: pasukan {pihak!r} banner tanpa sumber_coa coa|flag (bahan sumber CoA/flag wajib dinyatakan agar inventaris jujur, vonis Skipper 2026-12-28 17:26 \"Betulkan\")")
                else:
                    _neg = (p.get("negara") or p.get("induk")
                            or pihak)
                    _err = validasi_coa_party(
                        canonical_negara(_neg) or _neg,
                        banner.get("coa_id"),
                        banner.get("sumber_coa"),
                        coa_id_wajib_cocok=False)
                    if _err:
                        fails.append(f"{k}: pasukan {pihak!r} "
                                     f"banner {_err} (B4/C1 "
                                     "review Sonnet raw1-5, "
                                     "vonis Skipper 2026-12-28 "
                                     "18:42)")
                _cek_tabrakan_banner_gate04(
                    k, pihak, banner, assets, fails, warns, stage, held)
                if not (p.get("unit_id") or p.get("unit") or p.get("pemimpin")):
                    fails.append(f"{k}: pasukan {pihak!r} banner tanpa identitas unit (unit_id/unit/pemimpin wajib agar konsistensi episode bisa dicek, vonis 16:44)")
                if not (p.get("negara") or p.get("induk") or pihak):
                    fails.append(f"{k}: pasukan {pihak!r} banner tanpa negara/vassal (negara/induk/pihak wajib, vonis 16:44)")
            banner_forms.append({
                "unit": p.get("unit_id") or p.get("unit") or
                        (f"{p.get('pemimpin')}|{pihak}" if p.get("pemimpin") else None),
                "negara": p.get("negara") or p.get("induk") or pihak,
                "pihak": pihak,
                "tanda": (banner.get("bentuk"), banner.get("warna_kain"),
                          banner.get("tekstur"), banner.get("layer1_ref"),
                          banner.get("coa_id") or banner.get("layer2_ref")),
                "warna": banner.get("warna_kain"),
                "logo": banner.get("coa_id") or banner.get("layer2_ref"),
            })
        if p.get("kata_pemicu") and not word_in(p["kata_pemicu"],
                                                b.get("vo")):
            warns.append(f"{k}: pasukan {pihak!r} kata_pemicu "
                         f"{p['kata_pemicu']!r} not in vo [TEST: warns]")
    # identitas_pihak: one map name per party; banner-nama never
    # beside that party's banner cloth (CoA doubled, lane A §2.6).
    identitas = b.get("identitas_pihak")
    if identitas is not None and not isinstance(identitas, list):
        fails.append(f"{k}: identitas_pihak must be a list, got "
                     f"{type(identitas).__name__}")
        identitas = []
    banner_pihak = {p.get("pihak") for p in pasukan
                    if p.get("wujud") == "banner" or "banner" in furn}
    nama_peta = {}
    for e in identitas or []:
        if not isinstance(e, dict):
            fails.append(f"{k}: identitas_pihak entry {e!r} must be an object")
            continue
        cara, pihak = e.get("cara"), e.get("pihak")
        if cara not in IDENTITAS_CARA:
            fails.append(f"{k}: identitas_pihak cara {cara!r} not in "
                         f"{sorted(IDENTITAS_CARA)}")
            continue
        if cara in ("label-wilayah", "banner-nama"):
            if pihak in nama_peta:
                fails.append(f"{k}: pihak {pihak!r} has two map names "
                             f"({nama_peta[pihak]} + {cara}); one name "
                             "per place per frame (locked)")
            nama_peta[pihak] = cara
        if cara == "banner-nama" and pihak in banner_pihak:
            fails.append(f"{k}: banner-nama for {pihak!r} beside its "
                         "banner cloth; CoA/name doubled — use a "
                         "small label-pasukan instead (lane A §2.6)")
    if "banner" in furn and "banner-nama" in furn and not identitas:
        warns.append(f"{k}: banner cloth + banner-nama both declared "
                     "without identitas_pihak proving different "
                     "parties; banner-nama never sits beside the "
                     "same party's banner cloth [TEST: warns]")
    for name in b.get("negara_vo") if isinstance(
            b.get("negara_vo"), list) else []:
        if identitas is not None and not any(
                isinstance(e, dict) and e.get("pihak") == name
                for e in identitas):
            warns.append(f"{k}: negara_vo {name!r} without "
                         "identitas_pihak entry (how the viewer knows "
                         "this party NOT MEASURED) [TEST: warns]")
    # kredit_game: CoA/flag-derived art needs both credits (locked).
    kredit = b.get("kredit_game")
    if kredit is not None and kredit not in KREDIT_GAME:
        fails.append(f"{k}: kredit_game {kredit!r} not in "
                     f"{sorted(KREDIT_GAME)}")
    if any(isinstance(e, dict) and e.get("cara") == "banner-nama"
           for e in identitas or []) and "banner-nama" not in furn:
        warns.append(f"{k}: identitas_pihak banner-nama without "
                     "banner-nama furniture declared [TEST: warns]")
    game_art = furn & {"shield", "banner", "banner-nama"}
    if any(isinstance(e, dict) and e.get("cara") == "banner-nama"
           for e in identitas or []):
        game_art = game_art | {"banner-nama"}
    if game_art and kredit is None:
        fails.append(f"{k}: {sorted(game_art)} furniture shows "
                     "CoA/flag-derived art but kredit_game missing; "
                     "both credits are mandatory (fan ck3db/eu4db + "
                     "Paradox Interactive mention, locked 2026-12-26)")
    elif kredit == "tidak" and game_art == {"banner"}:
        # Plain cloth for a party without CoA awaits Skipper
        # (lane A decision 2, Opus F-8): HELD, not FAIL.
        msg = (f"{k}: banner cloth with kredit_game tidak (plain "
               "cloth, no CoA) pending Skipper — HELD")
        (held if stage == "render" else warns).append(msg)
    elif kredit == "tidak" and game_art:
        fails.append(f"{k}: {sorted(game_art)} furniture shows "
                     "CoA/flag-derived art but kredit_game tidak; "
                     "both credits are mandatory (locked 2026-12-26)")
    rute = b.get("rute_aset")
    if rute is not None and rute not in RUTE_ASET:
        fails.append(f"{k}: rute_aset {rute!r} not in {sorted(RUTE_ASET)}")
    elif rute == "belum-ada" and not b.get("celah_aset"):
        fails.append(f"{k}: rute_aset belum-ada without celah_aset "
                     "record; a missing asset is a recorded gap, "
                     "never silently planned")
    elif rute is None and b.get("peran") != "rel":
        warns.append(f"{k}: rute_aset not declared "
                     "pakai-ulang|tumpuk-kode|render-data|generate|"
                     "cari-footage|belum-ada [TEST: warns, does not "
                     "hold gate]")
    kartu = b.get("kartu")
    if kartu is not None:
        if not isinstance(kartu, dict):
            fails.append(f"{k}: kartu must be an object, got "
                         f"{type(kartu).__name__}")
        elif kartu.get("varian") not in KARTU_VARIAN:
            fails.append(f"{k}: kartu.varian {kartu.get('varian')!r} "
                         f"not in {sorted(KARTU_VARIAN)}")
        else:
            peta_varian = {"tokoh-a": "panel-lengkung",
                           "tokoh-b": "sketsa-sepia"}
            if kartu["varian"] in peta_varian and \
                    b.get("kartu_tokoh_variasi") not in \
                    (None, peta_varian[kartu["varian"]]):
                fails.append(f"{k}: kartu.varian {kartu['varian']} "
                             "conflicts with kartu_tokoh_variasi "
                             f"{b.get('kartu_tokoh_variasi')!r} (§9)")
    elif b.get("peran") == "data":
        warns.append(f"{k}: data beat without kartu{{varian,border,"
                     "peletakan}} (form NOT MEASURED) [TEST: warns]")
    if b.get("peran") == "data" and not b.get("celah_aset"):
        # celah_aset tertulis = HELD di jalur aset, bukan dua kali
        for g in data_pakai.kurang_data(b):
            _kurang(stage, fails, warns, f"{k}: {g}")
    kp = b.get("kartu_peta")
    if kp is not None:
        # kartu tokoh model kedua, menumpang di beat peta [UJI]
        try:
            z = b.get("zoom") or {}
            if b.get("peran") != "peta" or z.get("jenis") != "kontinu":
                raise ValueError("kartu_peta hanya di beat peta zoom "
                                 "kontinu")
            kartu_tokoh.hitung_peta(
                kp, float(b.get("durasi_detik") or 0),
                float(z.get("mulai_detik") or 0)
                + float(z.get("durasi_detik") or 0))
            if not kp.get("kartu_ref"):
                if not kp.get("celah_aset"):
                    raise ValueError("kartu_peta.kartu_ref kosong tanpa "
                                     "celah_aset")
                held.append(f"{k}: kartu_peta.kartu_ref belum ada: "
                            f"{kp['celah_aset']}")
        except (ValueError, TypeError, AttributeError) as e:
            _kurang(stage, fails, warns, f"{k}: {e}")
    mode_still = b.get("mode_still")
    if mode_still is not None and mode_still not in MODE_STILL:
        fails.append(f"{k}: mode_still {mode_still!r} not in "
                     f"{sorted(MODE_STILL)}")
    elif b.get("peran") == "still" and mode_still is None:
        warns.append(f"{k}: still beat without mode_still "
                     "fullscreen|popup|rel|scroll|artefak [TEST: warns]")
    return banner_forms

BASE_ZOOM_LEG_WORLD = "ne-sr-grade-v4-world-ke-menengah-syarat-1o"

def leg_world_ne_sr_ref(b):
    """Ref panel[0] leg world->menengah NE+SR grade v4 sah
    khusus §1O vonis 15 [LOCKED Skipper 2026-12-27 19:58]:
    deklarasi base_zoom_leg persis + panel[0] nominal dunia
    frame_km>=8000 + panel akhir menengah/dekat DEM polos.
    Di luar itu komposit tetap ditolak render (§1D); flash
    dan panel menengah/dekat tidak ikut pengecualian.
    Diimplementasikan integrasi paket 1 2026-12-28 (gate
    sebelumnya menolak leg world terkunci apa adanya)."""
    dek = b.get("deklarasi_model_30s") or {}
    panel = b.get("panel") or []
    if dek.get("base_zoom_leg") != BASE_ZOOM_LEG_WORLD:
        return None
    if len(panel) < 2 or not all(isinstance(p, dict)
                                 for p in panel):
        return None
    f0, f1 = panel[0].get("frame_km"), panel[-1].get("frame_km")
    if not (is_num(f0) and f0 >= FRAME_KM_KAYA
            and is_num(f1) and f1 < FRAME_KM_KAYA):
        return None
    return panel[0].get("base_ref")


def tahan_world_komposit(b):
    """Beat tahan world non-wash panel tunggal komposit LOCKED:
    arah prolog terkunci, tetapi base-nya bukan panel
    Mercator polos -> HELD, bukan FAIL komposit §1D
    dan bukan lolos render (integrasi paket 1 2026-12-28)."""
    z = b.get("zoom") or {}
    panel = b.get("panel") or []
    return (z.get("jenis") == "kontinu" and z.get("gerak") == "tahan"
            and is_num(b.get("frame_km"))
            and b["frame_km"] >= FRAME_KM_KAYA
            and len(panel) == 1 and isinstance(panel[0], dict))


def check_mask_dan_base(k, b, assets, stage, fails, warns, held, refs=()):
    """Mask gate + composite-base gate (environment §1D [LOCKED]).

    negara_vo[] = polities named in this beat's VO; mask[] = polities
    whose wash/border/label is drawn. Mask outside negara_vo +
    event_negara (area event §1D/§1N, kanonik alias) FAILs
    (tier_render.check_mask_gate, alias-aware). A negara_vo entry the
    alias table cannot evidence in the VO text FAILs (lane D2).
    jenis_base komposit|polos:
    composite HELDs a continuous-zoom sheet, FAILs render; plain
    tiers are BELUM ADA, so a render needing one is refused, never
    passed on the composite [LOCKED] PNG.
    """
    if b.get("peran") != "peta":
        return
    negara_vo, mask = b.get("negara_vo"), b.get("mask")
    for field, val in (("negara_vo", negara_vo), ("mask", mask)):
        if val is not None and not (isinstance(val, list)
                                    and all(isinstance(x, str) for x in val)):
            fails.append(f"{k}: {field} must be a list of polity names")
            return
    if mask and negara_vo is None:
        fails.append(f"{k}: mask {mask} drawn but negara_vo[] not declared; "
                     "wash for a polity the VO does not name fails review "
                     "(environment §1D mask gate)")
    elif negara_vo is None or mask is None:
        # One field declared, the other missing: the gate cannot run
        # (lane D2 — mask missing was silent, and that is exactly the
        # filler's default output; negara_vo missing with mask []
        # was silent too). HELD at render, WARN at sheet.
        missing = [f for f, v in (("negara_vo[]", negara_vo),
                                  ("mask[]", mask)) if v is None]
        msg = (f"{k}: {'/'.join(missing)} not declared on map beat; "
               "mask gate NOT MEASURED (environment §1D: wash only "
               "for VO-named polities; declare both, [] = none)")
        (held if stage == "render" else warns).append(msg)
    else:
        for field, names in (("negara_vo", negara_vo), ("mask", mask)):
            seen_canon = {}
            for name in names:
                canon = canonical_negara(name) or name.strip().lower()
                if canon in seen_canon:
                    fails.append(f"{k}: {field} duplicate entry "
                                 f"{name!r} (same polity as "
                                 f"{seen_canon[canon]!r})")
                seen_canon[canon] = name
        for name in negara_vo:
            canon = canonical_negara(name)
            if canon is None:
                fails.append(f"{k}: negara_vo {name!r} not in the "
                             "party alias table "
                             "(tier_render.NEGARA_ALIAS); an unverifiable "
                             "polity cannot be declared VO-named — add "
                             "it to the alias table on record or remove "
                             "it (§1D mask gate)")
            elif pemicu_pihak(canon, b.get("vo"),
                              b.get("tahun_layar")) is None \
                    and pemicu_rujukan(canon, b.get("vo"), b.get("vo_sebelum"),
                                       b.get("tahun_layar")) is None:
                fails.append(f"{k}: negara_vo {name!r} not evidenced "
                             "in vo by the alias table "
                             f"{NEGARA_ALIAS[canon]}; negara_vo is what "
                             "the VO names, not a planner assertion "
                             "(environment §1D mask gate)")
        # Area event sah tanpa nama VO (§1D/§1N: wash hanya negara
        # disebut VO/area event; selaras gate 08 wash_event).
        # event_negara wajib kanonik alias table, bukan karangan.
        event = []
        for kunci_ev in ("event_negara", "area_event", "event_area",
                         "negara_event"):
            nilai_ev = b.get(kunci_ev)
            if nilai_ev is None:
                continue
            if not (isinstance(nilai_ev, list)
                    and all(isinstance(x, str) for x in nilai_ev)):
                fails.append(f"{k}: {kunci_ev} must be a list of "
                             "polity names (area event §1D)")
                continue
            for nama_ev in nilai_ev:
                if canonical_negara(nama_ev) is None:
                    fails.append(f"{k}: {kunci_ev} {nama_ev!r} not in "
                                 "the party alias table; area event "
                                 "tak terverifikasi tidak membuka "
                                 "wash (environment §1D mask gate)")
                else:
                    event.append(nama_ev)
        for bad in check_mask_gate(list(negara_vo) + event, mask):
            fails.append(f"{k}: mask {bad!r} drawn but not named in VO "
                         f"or declared area event (negara_vo={negara_vo}, "
                         f"event_negara={event}); unnamed neighbours stay "
                         "plain parchment (environment §1D mask gate)")
        # Cross-checks (Opus P1-1): negara/mask [] must not silently
        # allow wash/labels/identity for unnamed parties, and a
        # VO-named party missing from negara_vo is visible.
        canon_vo = {canonical_negara(n) for n in negara_vo}
        furn = set(furniture_jenis(b))
        efek_jenis = {e.get("jenis") for e in b["efek"]
                      if isinstance(e, dict)} \
            if isinstance(b.get("efek"), list) else set()
        if not negara_vo and not mask and (
                efek_jenis & {"wash-reveal", "wash-menyebar"}):
            # Label power/city/river boleh tampil tanpa wash
            # (§1M: highlight di wash, label bukan highlight);
            # yang diperingatkan hanya efek wash tanpa mask.
            warns.append(f"{k}: negara_vo/mask [] but wash effect "
                         "declared; wash only for VO-named "
                         "polities/event area (§1D) [TEST: warns]")
        for canon, names in NEGARA_ALIAS.items():
            if canon not in canon_vo and any(
                    word_in(a, b.get("vo")) for a in names):
                warns.append(f"{k}: VO names {canon!r} but negara_vo "
                             "does not declare it (§1D mask gate "
                             "input incomplete) [TEST: warns]")
        for p in b["pasukan"] if isinstance(b.get("pasukan"), list) else []:
            if isinstance(p, dict):
                pc = canonical_negara(str(p.get("pihak") or ""))
                if pc and pc not in canon_vo:
                    warns.append(f"{k}: pasukan pihak {p.get('pihak')!r} "
                                 "not in negara_vo; acting party "
                                 "identity/mask unchecked (§1D) "
                                 "[TEST: warns]")
    # resep_base [LOCKED §1L]: bila dideklarasikan wajib palet-v4;
    # resep lama (opsi-b/plain-tier/sea biru 172,199,217) FAIL.
    resep = b.get("resep_base")
    if resep is not None and resep != RESEP_BASE_TERKUNCI:
        lama = isinstance(resep, str) and any(
            s in resep.lower() for s in RESEP_BASE_LAMA)
        fails.append(f"{k}: resep_base {resep!r} "
                     + ("is a superseded old recipe (deleted from "
                        "the repo 2026-12-27); " if lama else
                        "is not the locked recipe; ")
                     + f"only {RESEP_BASE_TERKUNCI!r} is locked "
                       "(environment §1L, Skipper 2026-12-27 15:03)")
    # jenis_base: asset-manifest entry wins over beat declaration.
    zoom_jenis = (b.get("zoom") or {}).get("jenis")
    declared = b.get("jenis_base")
    if declared is not None and declared not in JENIS_BASE:
        fails.append(f"{k}: jenis_base {declared!r} not in {sorted(JENIS_BASE)}")
        declared = None
    manifest_bases = set()
    leg_world_ref = leg_world_ne_sr_ref(b)
    for ref in refs:
        entry = (assets or {}).get(ref)
        if isinstance(entry, dict) and entry.get("jenis_base") in JENIS_BASE:
            if entry["jenis_base"] == "polos":
                # Evidence must look like a base asset (Opus P1-2):
                # kind naming a base/map and a sha256 on record.
                kind = str(entry.get("kind") or "")
                if kind and not any(w in kind for w in
                                    ("base", "map", "tier")):
                    fails.append(f"{k}: aset_ref {ref!r} jenis_base "
                                 f"polos but kind {kind!r} is not a "
                                 "base/map asset (§1D evidence)")
                    continue
                sha = str(entry.get("sha256") or "")
                if len(sha) != 64 or any(c not in "0123456789abcdef"
                                         for c in sha.lower()):
                    fails.append(f"{k}: aset_ref {ref!r} jenis_base "
                                 "polos without sha256 on record; "
                                 "plain-base evidence incomplete (§1D)")
                    continue
            # Leg world NE+SR §1O: panel[0] komposit terkunci
            # tidak dihitung jenis_base beat (beat = panel DEM
            # menengah/dekat polos); panel lain tetap dihitung.
            if not (ref == leg_world_ref
                    and entry["jenis_base"] == "komposit"):
                manifest_bases.add(entry["jenis_base"])
        if isinstance(ref, str) and ref != leg_world_ref and any(
                ref.endswith(n) for n in BASE_KOMPOSIT_DIKENAL):
            manifest_bases.add("komposit")
    if len(manifest_bases) > 1:
        fails.append(f"{k}: aset_ref entries disagree on jenis_base "
                     f"{sorted(manifest_bases)} in asset manifest; one "
                     "beat, one base kind (environment §1D)")
    # Deterministik: komposit dikenal menang atas polos
    # (set order membuat pesan declared hilang acak,
    # fixture opsi-B 2026-12-28).
    manifest_base = ("komposit" if "komposit" in manifest_bases
                     else next(iter(manifest_bases), None))
    if manifest_base and declared and manifest_base != declared:
        fails.append(f"{k}: jenis_base declared {declared!r} but asset "
                     f"manifest / known composite base says {manifest_base!r} "
                     "(environment §1D: locked world PNG is composite, "
                     "not plain base)")
    elif declared == "polos" and assets is not None \
            and "polos" not in manifest_bases:
        # Lane D2: polos is a claim about the asset, and the asset
        # manifest is its only evidence. A locked still/war asset
        # with no jenis_base in the manifest could be claimed polos
        # and pass render while plain tiers are BELUM ADA.
        fails.append(f"{k}: jenis_base 'polos' claimed on the beat "
                     "but no aset_ref entry in the asset manifest "
                     "carries jenis_base 'polos'; a plain-base claim "
                     "needs manifest evidence (environment §1D: "
                     "plain base tiers BELUM ADA)")
    jenis_base = manifest_base or declared
    if zoom_jenis == "kontinu":
        if jenis_base is None:
            msg = (f"{k}: jenis_base not declared on continuous-zoom beat; "
                   "composite-vs-plain NOT MEASURED (environment §1D; "
                   "plain base tiers BELUM ADA)")
            (held if stage == "render" else warns).append(msg)
        elif jenis_base == "komposit":
            if tahan_world_komposit(b):
                held.append(f"{k}: composite world base beat tahan "
                            "HELD: base komposit bukan Mercator polos, "
                            "ganti ke panel DEM; bukan render, bukan "
                            "FINAL")
            elif stage == "render":
                fails.append(f"{k}: composite base on continuous-zoom beat "
                             "cannot enter render (environment §1D: plain "
                             "base tiers BELUM ADA; the [LOCKED] composite "
                             "PNG is reference look, not a render base)")
            else:
                held.append(f"{k}: composite base on continuous-zoom beat "
                            "HELD for zoom sheet (environment §1D: plain "
                            "base tiers BELUM ADA)")

# --- Inventaris raw asset keseluruhan [LOCKED Skipper 2026-12-27] ---
def kategori_raw_asset():
    """Category list read from the real folders at check time.

    A category is every directory directly under
    skill/03-raw-asset except __pycache__/dot-dirs (18 at
    2026-12-27, each carrying SKILL.md). Nothing is typed here:
    a folder added later is required automatically even before
    its SKILL.md exists — and then FAILs by name for the missing
    SKILL.md (review Opus 2026-12-27 P1-3), so a new folder can
    never slip past by being unfinished."""
    root = (pathlib.Path(__file__).resolve().parents[4]
            / "03-raw-asset")
    if not root.is_dir():
        return []
    return sorted(d.name for d in root.iterdir()
                  if d.is_dir() and d.name != "__pycache__"
                  and not d.name.startswith("."))

def _teks_sah(v):
    if not isinstance(v, str):
        return False
    t = v.strip()
    return (len(t) >= 8 and any(c.isalpha() for c in t)
            and t.lower() not in ANCHOR_PLACEHOLDER
            and t.lower() not in ("tidak", "tidak dipakai",
                                  "tidak ada", "n/a -", "uji"))


# --- Lane A rescan P0 1-11 (2026-12-27): definisi terukur ---
LANDMARK_JENIS = {"pegunungan", "laut", "sungai", "danau", "pantai"}
LANDMARK_LABEL = {"sungai": "label-sungai", "laut": "label-laut",
                  "danau": "label-danau",
                  "pegunungan": "label-pegunungan"}
# Jenis bbox overlay environment + maks 5%: satu definisi
# bersama gate 08 di model_30s.py (ENV_OVERLAY_JENIS /
# ENV_OVERLAY_MAKS_PERSEN, diimpor di atas). Base map/wash/
# label/pasukan/banner/shield/subtitle/tahun bukan overlay
# environment; border tepi frame dikecualikan.
ENV_MAKS = ENV_OVERLAY_MAKS_PERSEN / 100.0
WASH_STATE = {"wash", "non-wash", "tidak-relevan"}

def _rgb(v):
    """[r,g,b] 0-255 -> tuple, else None."""
    if (isinstance(v, list) and len(v) == 3
            and all(is_num(x) and 0 <= x <= 255 for x in v)):
        return tuple(float(x) for x in v)
    return None

def _subtitle_light(rgb):
    # Ambang operasional checker (bukan angka Skipper): fill
    # light/subtle = terang di semua kanal; plakat krem terkunci
    # (250,242,222)-(232,214,178) lolos, fill hitam (38,28,18)
    # dan tinta gelap gagal.
    return sum(rgb) / 3 >= 180 and min(rgb) >= 140

def _merah(rgb):
    # Ambang merah satu konstanta bersama gate 08
    # (model_30s.merah_rgb; P2 selisih 50 lawan 60 disatukan).
    # Event red (154,44,36) lolos; INK (74,58,40) gagal.
    return merah_rgb(rgb)

def _kurang(stage, fails, warns, msg):
    """Deklarasi wajib kosong: FAIL render, WARN sheet."""
    (fails if stage == "render" else warns).append(msg)

# --- Geometri renderer sekuens (paket 1 Lane B, 2026-12-28) ---
# LABEL_KAYA_MIN/FRAME_KM_KAYA/KELAS_LABEL/SET_LABEL terpusat
# model_30s.py, diimpor di atas (dipindah integrasi paket 1
# 2026-12-28, TODO Lane B selesai).

def _lonlat_sah(v):
    return (isinstance(v, (list, tuple)) and len(v) == 2
            and all(is_num(x) for x in v)
            and -180 <= v[0] <= 180 and -85 < v[1] < 85)

def _bbox_sah(v):
    return (isinstance(v, (list, tuple)) and len(v) == 4
            and all(is_num(x) for x in v)
            and -180 <= v[0] < v[2] <= 180
            and -85 < v[1] < v[3] < 85)

def _status_ref_held(k, label, ref, assets, stage, fails, warns,
                     held, held_test=True, mode_uji=False):
    """Ref geometri vs manifest 03: hilang/superseded/
    unclassified FAIL; TEST/UJI HELD render (mask TEST, banner
    UJI, panel uji belum dikunci — vonis 5 + keputusan panel),
    WARN sheet. held_test=False: TEST FAIL render seperti
    aset_ref biasa."""
    if assets is None or not isinstance(ref, str):
        return
    if ref not in assets:
        fails.append(f"{k}: {label} {ref!r} not in asset manifest")
        return
    entry = assets[ref]
    status = classify_status(entry.get("status")
                             if isinstance(entry, dict) else entry)
    if status == "locked":
        return
    if status in ("superseded", "unclassified"):
        fails.append(f"{k}: {label} {ref!r} status {status} in "
                     "asset manifest: tidak bisa dipakai render")
    elif status in ("test", "unselected") and (held_test or mode_uji):
        msg = (f"{k}: {label} {ref!r} status {status} TEST/UJI/UNSELECTED in asset "
               "manifest: HELD belum dikunci (bukan FINAL; "
               "mode UJI berlabel saja)")
        (held if stage == "render" else warns).append(msg)
    elif stage == "render":
        fails.append(f"{k}: {label} {ref!r} status {status} in "
                     "asset manifest: render requires locked")
    else:
        warns.append(f"{k}: {label} {ref!r} status {status} in "
                     "asset manifest: belum dikunci (sheet)")

def _cek_geo_mask(k, negara, ref, assets):
    """Mask wajib Mercator + bbox di manifest 03 (R-14); ref yang
    tidak ada di manifest sudah ditegur _status_ref_held."""
    entri = (assets or {}).get(ref)
    if not isinstance(entri, dict):
        return []
    return [f"{k}: {g}" for g in
            cek_geo(geo_dari_entri(entri), f"{negara!r} {ref!r}")]

def pihak_uji_beat(simpul):
    """Pihak ber-lambang UJI yang disebut beat (party/pihak/negara)."""
    out = set()
    if isinstance(simpul, dict):
        for kunci in ("party", "pihak", "negara"):
            v = simpul.get(kunci)
            if isinstance(v, str) and v.strip().lower() in PIHAK_UJI:
                out.add(v.strip().lower())
        simpul = list(simpul.values())
    if isinstance(simpul, list):
        for v in simpul:
            out |= pihak_uji_beat(v)
    return out

def _cek_banner_nama(k, labels, b, fails):
    """Aturan plakat banner-nama untuk label inline maupun dataset."""
    for _lab in labels if isinstance(labels, list) else []:
        if not isinstance(_lab, dict):
            continue
        _bn = _lab.get("banner_nama")
        if _bn is not None and _lab.get("kelas") != "negara":
            fails.append(f"{k}: label {_lab.get('teks')!r} kelas "
                         f"{_lab.get('kelas')!r} banner_nama "
                         "ditolak; plakat hanya country label "
                         "kelas negara, wilayah/laut tetap teks "
                         "polos (vonis 2026-12-28 17:06)")
        elif isinstance(_bn, dict) and _bn.get("tanpa_lambang") is True:
            # plakat netral [Skipper 2026-12-30 "A"]: hanya pihak
            # yang lambangnya tidak ada di PARTIES
            _err = validasi_tanpa_lambang(_bn, _lab.get("teks"))
            if _err:
                fails.append(f"{k}: label negara {_lab.get('teks')!r} {_err}")
        elif _bn is not None and (not isinstance(_bn, dict)
                or not _bn.get("party") or not _bn.get("coa_id")
                or _bn.get("checklist_coa") is not True
                or _bn.get("sumber_coa") not in ("coa", "flag")
                or not isinstance(_bn.get("lebar_px"),
                                  (int, float))
                or _bn["lebar_px"] <= 0):
            fails.append(f"{k}: label negara {_lab.get('teks')!r} "
                         "banner_nama wajib {party, coa_id, "
                         "checklist_coa: true, sumber_coa: "
                         "coa|flag, lebar_px > 0} "
                         "(aturan banner-CoA 2026-12-28 16:44; "
                         "sumber_coa agar inventaris bahan "
                         "sumber jujur, vonis 2026-12-28 17:26 "
                         "\"Betulkan\")")
        elif _bn is not None and validasi_coa_party(
                _bn.get("party"), _bn.get("coa_id"),
                _bn.get("sumber_coa")):
            fails.append(f"{k}: label negara {_lab.get('teks')!r} "
                         "banner_nama " + validasi_coa_party(
                             _bn.get("party"), _bn.get("coa_id"),
                             _bn.get("sumber_coa"))
                         + " (B4/C1 review Sonnet raw1-5, "
                         "vonis Skipper 2026-12-28 18:42)")
        elif _kemampuan.negara_tanpa_plakat(_lab, b.get("zoom")):
            fails.append(f"{k}: label negara {_lab.get('teks')!r} "
                         "tanpa banner_nama di zoom kontinu; "
                         "country label world map zoom memakai "
                         "plakat banner-nama di positioning label "
                         "negara yang sama, bukan font teks polos "
                         "(vonis 2026-12-28 17:06)")

def _cek_labels_pin_jalan(k, geo, b, stage, fails, warns, held,
                          assets, sumber, mode_uji=False):
    """labels/pin/jalan bergeometri (inline atau dataset)."""
    furn = set(furniture_jenis(b))
    labels = geo.get("labels")
    if labels is None:
        _kurang(stage, fails, warns,
                f"{k}: labels[] geometri hilang ({sumber}): beat "
                "kontinu wajib labels ber-lonlat atau "
                "dataset_geometri_ref (adapter tidak mengarang "
                "label)")
        labels = []
    if not isinstance(labels, list):
        fails.append(f"{k}: labels must be a list ({sumber})")
        labels = []
    for lab in labels:
        if not isinstance(lab, dict):
            fails.append(f"{k}: labels entry must be an object")
            continue
        if lab.get("kelas") == "wilayah":
            fails.append(f"{k}: label {lab.get('teks')!r} kelas "
                         "'wilayah' invalid di renderer sekuens "
                         "(KeyError ramp); pakai 'negara'")
        elif lab.get("kelas") not in KELAS_LABEL:
            fails.append(f"{k}: label {lab.get('teks')!r} kelas "
                         f"{lab.get('kelas')!r} not in "
                         f"{sorted(KELAS_LABEL)}")
        if not (isinstance(lab.get("teks"), str)
                and lab["teks"].strip()):
            fails.append(f"{k}: label teks kosong ({sumber})")
        if not _lonlat_sah(lab.get("lonlat")):
            fails.append(f"{k}: label {lab.get('teks')!r} "
                         f"lonlat {lab.get('lonlat')!r} invalid; "
                         "wajib [lon,lat] data kota/wilayah, "
                         "bukan xy aproksimasi")
        off = lab.get("offset_xy")
        if off is not None and not (
                isinstance(off, (list, tuple)) and len(off) == 2
                and all(is_num(x) for x in off)):
            fails.append(f"{k}: label {lab.get('teks')!r} "
                         "offset_xy must be [dx,dy] numerik")
        if lab.get("set", "region") not in SET_LABEL:
            fails.append(f"{k}: label {lab.get('teks')!r} set "
                         f"{lab.get('set')!r} not in "
                         f"{sorted(SET_LABEL)}")
        for f in ("sudut", "sudut_tactical", "tinggi",
                  "tinggi_tactical"):
            if lab.get(f) is not None and not is_num(lab[f]):
                fails.append(f"{k}: label {lab.get('teks')!r} "
                             f"{f} must be numerik")
    fk = b.get("frame_km")
    if is_num(fk) and fk < FRAME_KM_KAYA \
            and len(labels) < LABEL_KAYA_MIN \
            and (b.get("zoom") or {}).get("jenis") not in ("war", "micro") \
            and not (b.get("data_blok") or {}).get("label_alam"):
        _kurang(stage, fails, warns,
                f"{k}: labels {len(labels)} < {LABEL_KAYA_MIN} "
                f"pada frame_km {fk} (<{FRAME_KM_KAYA}): "
                "kepadatan kaya-30s §1O FAIL sebelum render "
                "(label tergambar dicek renderer; deklarasi "
                "saja tidak cukup)")
    pin = geo.get("pin")
    if pin is None and "city-pin" in furn:
        _kurang(stage, fails, warns,
                f"{k}: pin[] geometri hilang ({sumber}) padahal "
                "furniture city-pin tampil; wajib pin "
                "{aset_ref,lonlat,tinggi}")
        pin = []
    if pin is not None and not isinstance(pin, list):
        fails.append(f"{k}: pin must be a list ({sumber})")
        pin = []
    for p in pin or []:
        if not isinstance(p, dict):
            fails.append(f"{k}: pin entry must be an object")
            continue
        if not (isinstance(p.get("aset_ref"), str)
                and p["aset_ref"].strip()):
            fails.append(f"{k}: pin aset_ref kosong ({sumber}); "
                         "id manifest 03, bukan nama prosa")
        else:
            _status_ref_held(k, "pin aset_ref", p["aset_ref"],
                             assets, stage, fails, warns, held,
                             held_test=False, mode_uji=mode_uji)
        if not _lonlat_sah(p.get("lonlat")):
            fails.append(f"{k}: pin lonlat {p.get('lonlat')!r} "
                         "invalid; wajib [lon,lat] (xy bukan "
                         "xy_panel, jebakan contoh v2)")
        if p.get("xy") is not None and p.get("lonlat") is None:
            fails.append(f"{k}: pin xy tanpa lonlat: posisi "
                         "renderer dihitung adapter dari lonlat "
                         "+ bbox panel, xy mentah ditolak")
        if not is_num(p.get("tinggi")) or p["tinggi"] <= 0:
            fails.append(f"{k}: pin tinggi {p.get('tinggi')!r} "
                         "wajib numerik > 0 px")
        if p.get("kelas", "kota-penting") not in (
                "kota-penting", "kota-cerita", "kota-tambahan"):
            fails.append(f"{k}: pin kelas {p.get('kelas')!r} "
                         "invalid (kota-penting|cerita|tambahan)")
        if p.get("set", "region") not in SET_LABEL:
            fails.append(f"{k}: pin set {p.get('set')!r} invalid")
    jalan = geo.get("jalan")
    if jalan is None and "road" in furn:
        _kurang(stage, fails, warns,
                f"{k}: jalan geometri hilang ({sumber}) padahal "
                "furniture road tampil; wajib jalan "
                "{aset_ref,bbox} supaya di-warp per frame, "
                "bukan ditempel statis")
    if jalan is not None:
        if not isinstance(jalan, dict):
            fails.append(f"{k}: jalan must be an object "
                         "{aset_ref,bbox} atau null")
        else:
            if not (isinstance(jalan.get("aset_ref"), str)
                    and jalan["aset_ref"].strip()):
                fails.append(f"{k}: jalan aset_ref kosong "
                             f"({sumber})")
            else:
                _status_ref_held(k, "jalan aset_ref",
                                 jalan["aset_ref"], assets, stage,
                                 fails, warns, held,
                                 held_test=False, mode_uji=mode_uji)
            fails.extend(f"{k}: {g}" for g in cek_bbox_plan(
                jalan.get("bbox"), (assets or {}).get(
                    str(jalan.get("aset_ref"))), "jalan",
                wajib=True))
            if not _bbox_sah(jalan.get("bbox")):
                fails.append(f"{k}: jalan bbox "
                             f"{jalan.get('bbox')!r} invalid; "
                             "wajib [lon0,lat0,lon1,lat1] "
                             "georeferensi aset")
            if jalan.get("set", "region") not in SET_LABEL:
                fails.append(f"{k}: jalan set "
                             f"{jalan.get('set')!r} invalid")

def check_geometri_renderer(k, b, stage, fails, warns, held,
                            assets=None, mode_uji=False):
    """Kontrak geometri plan->beat sekuens (paket 1 Lane B).

    Beat kontinu wajib panel[]/timing zoom/labels-pin-jalan
    (atau dataset_geometri_ref)/mask_ref/posisi pasukan/
    chip_tengah yang sah; kosong _kurang (FAIL render, WARN
    sheet), bentuk salah FAIL semua stage. War/micro: field
    yang dinyatakan tetap divalidasi, kelengkapan panel still
    ditolak adapter bila dipakai (di luar kontrak kontinu)."""
    if b.get("peran") != "peta":
        return
    z = b.get("zoom") if isinstance(b.get("zoom"), dict) else {}
    kontinu = z.get("jenis") == "kontinu"
    gerak = z.get("gerak")
    dur = b.get("durasi_detik")
    dur = float(dur) if is_num(dur) and dur > 0 else 0.0
    if b.get("label_renderer_contoh") is not None:
        warns.append(f"{k}: label_renderer_contoh contoh bentuk "
                     "renderer lama (kelas wilayah/xy mentah); "
                     "superseded kontrak labels/pin/jalan "
                     "ber-lonlat paket 1 Lane B")
    # --- panel[] ---
    panel = b.get("panel")
    if panel is None and kontinu:
        _kurang(stage, fails, warns,
                f"{k}: panel[] hilang pada beat kontinu: wajib "
                "panel langkah {base_ref,bbox,span_deg,"
                "frame_km,anchor_lonlat} (base_ref id manifest "
                "03; span dari bbox, bukan dari frame_km)")
        panel = []
    if panel is not None and not isinstance(panel, list):
        fails.append(f"{k}: panel must be a list")
        panel = []
    panel = panel or []
    for i, p in enumerate(panel):
        if not isinstance(p, dict):
            fails.append(f"{k}: panel[{i}] must be an object")
            continue
        ref = p.get("base_ref")
        if not (isinstance(ref, str) and ref.strip()):
            fails.append(f"{k}: panel[{i}] base_ref kosong; "
                         "wajib id manifest 03 (path base tidak "
                         "dikarang adapter)")
        else:
            _status_ref_held(k, f"panel[{i}] base_ref", ref,
                             assets, stage, fails, warns, held)
            entry = (assets or {}).get(ref)
            if isinstance(entry, dict):
                fails.extend(f"{k}: {g}" for g in cek_bbox_plan(
                    p.get("bbox"), entry, f"panel[{i}]"))
                if entry.get("jenis_base") == "komposit" and i == 0 \
                        and tahan_world_komposit(b):
                    held.append(
                        f"{k}: panel[0] base_ref {ref!r} komposit "
                        "world LOCKED beat tahan HELD (bukan panel "
                        "Mercator polos)")
                elif entry.get("jenis_base") == "komposit" and i == 0 \
                        and ref == leg_world_ne_sr_ref(b):
                    warns.append(
                        f"{k}: panel[0] base_ref {ref!r} komposit "
                        "terkunci leg world->menengah NE+SR grade "
                        "v4 §1O vonis 15 (deklarasi base_zoom_leg "
                        "persis); panel menengah/dekat berikutnya "
                        "wajib DEM polos, flash tidak ikut")
                elif entry.get("jenis_base") == "komposit":
                    # §1D sama dengan jenis_base beat:
                    # komposit HELD sheet, FAIL render.
                    (fails if stage == "render" else held).append(
                        f"{k}: panel[{i}] base_ref {ref!r} "
                        "jenis_base komposit di manifest: "
                        "komposit tidak masuk zoom kontinu "
                        "render (§1D)")
                hay = " ".join(str(entry.get(f) or "") for f in
                               ("id", "name", "path", "kind"))
                if "plain" in hay.lower():
                    fails.append(
                        f"{k}: panel[{i}] base_ref {ref!r} "
                        "plain tier: bukan permintaan Skipper, "
                        "status TEST, ditolak sebagai base "
                        "kontinu diam-diam")
        if not _bbox_sah(p.get("bbox")):
            fails.append(f"{k}: panel[{i}] bbox "
                         f"{p.get('bbox')!r} invalid; wajib "
                         "[lon0,lat0,lon1,lat1]")
        span = p.get("span_deg")
        if not is_num(span) or span <= 0:
            fails.append(f"{k}: panel[{i}] span_deg {span!r} "
                         "wajib numerik > 0 dari bbox")
        elif _bbox_sah(p.get("bbox")) and abs(
                span - (p["bbox"][2] - p["bbox"][0])) > 0.01:
            fails.append(f"{k}: panel[{i}] span_deg {span} != "
                         "lebar bbox "
                         f"{p['bbox'][2] - p['bbox'][0]}: span "
                         "dari bbox, bukan tebakan frame_km")
        if not is_num(p.get("frame_km")) or p["frame_km"] <= 0:
            fails.append(f"{k}: panel[{i}] frame_km "
                         f"{p.get('frame_km')!r} wajib numerik "
                         "km > 0 (nominal zoom beat)")
        # frame_km_panel (lebar geografis aset span x 93) beda
        # besaran dari frame_km nominal beat; bila dinyatakan
        # wajib cocok span x 93 (integrasi paket 1 2026-12-28).
        fkp = p.get("frame_km_panel")
        if fkp is not None and (not is_num(fkp) or not is_num(span)
                                or abs(fkp - span * 93) > 1.0):
            fails.append(f"{k}: panel[{i}] frame_km_panel "
                         f"{fkp!r} != span_deg x 93 "
                         f"({span * 93 if is_num(span) else '?'}); "
                         "frame_km_panel geografis aset, frame_km "
                         "nominal beat — jangan dicampur")
        # Proyeksi panel wajib eksplisit 'mercator' saja:
        # world DEM Mercator satu proyeksi terkunci
        # (vonis Skipper 2026-12-28 Gapapa), Robinson
        # superseded — panel robinson1920 FAIL apa pun
        # (2026-12-28 19:41); proyeksi tidak ditebak bbox.
        proy = p.get("proyeksi")
        if proy != "mercator":
            fails.append(f"{k}: panel[{i}] proyeksi {proy!r} "
                         "ditolak; wajib 'mercator' saja "
                         "(Robinson superseded); "
                         "proyeksi tidak ditebak dari bbox")
        anch = p.get("anchor_lonlat")
        if not _lonlat_sah(anch):
            fails.append(f"{k}: panel[{i}] anchor_lonlat "
                         f"{anch!r} invalid; wajib [lon,lat] "
                         "jangkar zoom (bukan nama pusat saja)")
        elif _bbox_sah(p.get("bbox")) and not (
                p["bbox"][0] <= anch[0] <= p["bbox"][2]
                and p["bbox"][1] <= anch[1] <= p["bbox"][3]):
            fails.append(f"{k}: panel[{i}] anchor_lonlat "
                         f"{anch} di luar bbox panel")
    if kontinu and panel:
        if gerak in ("zoom-in", "zoom-out", "pan") \
                and len(panel) < 2:
            fails.append(f"{k}: panel {len(panel)} untuk gerak "
                         f"{gerak}: grammar sekuens wajib >=2 "
                         "panel langkah")
        frames = [p.get("frame_km") for p in panel
                  if isinstance(p, dict)]
        if len(frames) == len(panel) and all(
                is_num(f) for f in frames):
            if is_num(z.get("dari_km")) and abs(
                    frames[0] - z["dari_km"]) > 0.001:
                fails.append(f"{k}: panel[0] frame_km "
                             f"{frames[0]} != zoom.dari_km "
                             f"{z['dari_km']}")
            if is_num(z.get("ke_km")) and abs(
                    frames[-1] - z["ke_km"]) > 0.001:
                fails.append(f"{k}: panel[-1] frame_km "
                             f"{frames[-1]} != zoom.ke_km "
                             f"{z['ke_km']} (= frame_km beat)")
            spans = [p.get("span_deg") for p in panel]
            if all(is_num(s) for s in spans):
                if gerak == "zoom-in" and not all(
                        a > c for a, c in zip(spans, spans[1:])):
                    fails.append(f"{k}: span panel {spans} tidak "
                                 "mengecil pada zoom-in")
                if gerak == "zoom-out" and not all(
                        a < c for a, c in zip(spans, spans[1:])):
                    fails.append(f"{k}: span panel {spans} tidak "
                                 "membesar pada zoom-out")
                # Tangga panel curam = tengah zoom blur
                # (Skipper 2026-12-28); lebar_px plan
                # opsional, hilang = 1920 di cek bersama.
                for _g in cek_rasio_upscale_zoom(panel):
                    fails.append(f"{k}: {_g}")
                # Smoothness + timing furniture 30s: plan
                # boleh tidak mendeklarasikan pemetaan
                # (adapter menulis log-utuh), deklarasi
                # lama ditolak (Skipper 2026-12-28 08:59).
                _pemetaan = b.get("pemetaan_span",
                                  PEMETAAN_SPAN_SAH)
                for _g in cek_kontinuitas_zoom(panel,
                                               _pemetaan) \
                        + cek_satu_proyeksi_zoom(panel) \
                        + cek_timing_furniture(panel,
                                               _pemetaan,
                                               (b.get("zoom") or {}).get("durasi_detik")):
                    fails.append(f"{k}: {_g}")
    # --- timing zoom; peta diam (keputusan Skipper 2026-12-29
    # 10:37 WIB) satu panel tanpa timing zoom ---
    if kontinu and gerak == "tahan":
        if isinstance(panel, list) and any(
                p != panel[0] for p in panel[1:]):
            fails.append(f"{k}: gerak=tahan dengan {len(panel)} "
                         "panel berbeda; peta diam memakai satu "
                         "panel")
    elif kontinu:
        mulai, zdur = z.get("mulai_detik"), z.get("durasi_detik")
        if not is_num(mulai) or not is_num(zdur):
            _kurang(stage, fails, warns,
                    f"{k}: zoom.mulai_detik/durasi_detik "
                    f"hilang ({mulai!r}/{zdur!r}): timing zoom "
                    "wajib dinyatakan plan, adapter tidak "
                    "mengarang")
        elif mulai < 0 or zdur <= 0 or (dur and mulai + zdur
                                        > dur + 1e-9):
            fails.append(f"{k}: zoom timing mulai {mulai} + "
                         f"durasi {zdur} di luar beat "
                         f"durasi_detik {dur}")
    # --- labels/pin/jalan atau dataset ---
    dataset_ref = b.get("dataset_geometri_ref")
    if dataset_ref is not None and not (
            isinstance(dataset_ref, str) and dataset_ref.strip()):
        fails.append(f"{k}: dataset_geometri_ref must be id "
                     "manifest 03 string")
        dataset_ref = None
    inline = any(b.get(f) is not None
                 for f in ("labels", "pin", "jalan"))
    if dataset_ref and inline:
        fails.append(f"{k}: dataset_geometri_ref + labels/pin/"
                     "jalan inline dobel sumber geometri; "
                     "pilih satu")
    elif dataset_ref:
        _status_ref_held(k, "dataset_geometri_ref", dataset_ref,
                         assets, stage, fails, warns, held,
                         held_test=False, mode_uji=mode_uji)
        entry = (assets or {}).get(dataset_ref)
        ds = entry.get("dataset") if isinstance(entry, dict) \
            else None
        if isinstance(ds, dict):
            if b.get("peran") == "peta":
                _cek_banner_nama(k, ds.get("labels"), b, fails)
            _cek_labels_pin_jalan(k, ds, b, stage, fails, warns,
                                  held, assets,
                                  f"dataset {dataset_ref}",
                                  mode_uji=mode_uji)
        elif assets is not None and dataset_ref in assets:
            msg = (f"{k}: dataset_geometri_ref {dataset_ref!r} "
                   "isi dataset di file aset; gate 04 tidak "
                   "membaca file dataset (NOT MEASURED di "
                   "sini, adapter memvalidasi saat resolusi)")
            (held if stage == "render" else warns).append(msg)
    elif kontinu or inline:
        _cek_labels_pin_jalan(k, b, b, stage, fails, warns, held,
                              assets, "inline", mode_uji=mode_uji)
    # --- mask_ref + tahun + kata pemicu wash ---
    mask = b.get("mask") if isinstance(b.get("mask"), list) else []
    mask_ref = b.get("mask_ref")
    if mask and mask_ref is None and kontinu:
        _kurang(stage, fails, warns,
                f"{k}: mask_ref[] hilang padahal mask {mask}: "
                "wajib {negara,ref,tahun,kata_pemicu_wash} per "
                "negara (file mask + tahun snapshot tidak "
                "dikarang adapter)")
        mask_ref = []
    if mask_ref is not None and not isinstance(mask_ref, list):
        fails.append(f"{k}: mask_ref must be a list")
        mask_ref = []
    canon_mask = {canonical_negara(n) or str(n).lower()
                  for n in mask}
    seen_mask = set()
    for mr in mask_ref or []:
        if not isinstance(mr, dict):
            fails.append(f"{k}: mask_ref entry must be an object")
            continue
        negara = mr.get("negara")
        canon = canonical_negara(str(negara or "")) \
            or str(negara or "").lower()
        if canon in seen_mask:
            fails.append(f"{k}: mask_ref negara {negara!r} "
                         "duplikat")
        seen_mask.add(canon)
        if canon_mask and canon not in canon_mask:
            fails.append(f"{k}: mask_ref negara {negara!r} "
                         f"tidak di mask[] {mask}")
        if not (isinstance(mr.get("ref"), str)
                and mr["ref"].strip()):
            fails.append(f"{k}: mask_ref {negara!r} ref kosong; "
                         "wajib id manifest 03")
        else:
            _status_ref_held(k, f"mask_ref {negara}", mr["ref"],
                             assets, stage, fails, warns, held)
            aset = (assets or {}).get(mr["ref"])
            if isinstance(aset, dict):
                nyata = bool(aset.get("perkiraan"))
                dinyatakan = any(
                    isinstance(w, dict) and w.get("perkiraan") is True
                    and canonical_negara(str(w.get("negara"))) == canon
                    for w in (b.get("deklarasi_warna") or {}).get("wash")
                    or [])
                if nyata != dinyatakan:
                    fails.append(
                        f"{k}: wash {negara!r} perkiraan={dinyatakan} tetapi "
                        f"mask-nya perkiraan={nyata}; luas perkiraan wajib "
                        "dinyatakan, dan hanya luas perkiraan yang boleh")
            fails.extend(_cek_geo_mask(k, negara, mr["ref"], assets))
        tahun = mr.get("tahun")
        if not isinstance(tahun, int) or isinstance(tahun, bool) \
                or not (0 < tahun < 2200):
            fails.append(f"{k}: mask_ref {negara!r} tahun "
                         f"{tahun!r} wajib int tahun snapshot "
                         "mask")
        kata = mr.get("kata_pemicu_wash")
        if not kata or not word_in(kata, b.get("vo")):
            fails.append(f"{k}: mask_ref {negara!r} "
                         f"kata_pemicu_wash {kata!r} bukan "
                         "kata/frasa di vo beat (disebut_vo_"
                         "detik dihitung adapter dari kata ini)")
        mpr = mr.get("mask_panel_ref")
        if mpr is not None:
            if not isinstance(mpr, list) or (
                    panel and len(mpr) != len(panel)):
                fails.append(f"{k}: mask_ref {negara!r} "
                             "mask_panel_ref wajib list "
                             "sepanjang panel[] (null = panel "
                             "tanpa mask)")
            else:
                for r in mpr:
                    if r is not None:
                        _status_ref_held(
                            k, f"mask_panel_ref {negara}", r,
                            assets, stage, fails, warns, held)
                        fails.extend(
                            _cek_geo_mask(k, negara, r, assets))
    if kontinu and mask and mask_ref:
        kurang = canon_mask - seen_mask
        if kurang:
            fails.append(f"{k}: mask {sorted(kurang)} tanpa "
                         "mask_ref (file+tahun+kata pemicu)")
    # --- posisi pasukan/banner ---
    for p in b["pasukan"] if isinstance(b.get("pasukan"), list) \
            else []:
        if not isinstance(p, dict):
            continue
        pos = p.get("posisi")
        if pos is None:
            _kurang(stage, fails, warns,
                    f"{k}: pasukan {p.get('pihak')!r} posisi "
                    "hilang: wajib posisi{lonlat,tinggi?} "
                    "(posisi banner tidak dikarang adapter)")
        elif not isinstance(pos, dict) or not _lonlat_sah(
                pos.get("lonlat")):
            fails.append(f"{k}: pasukan {p.get('pihak')!r} "
                         f"posisi {pos!r} invalid; wajib "
                         "{lonlat:[lon,lat],tinggi?}")
        elif pos.get("tinggi") is not None and (
                not is_num(pos["tinggi"]) or pos["tinggi"] <= 0):
            fails.append(f"{k}: pasukan {p.get('pihak')!r} "
                         "posisi.tinggi wajib numerik > 0")
        banner = p.get("banner") if isinstance(
            p.get("banner"), dict) else {}
        for f in ("layer1_ref", "layer2_ref"):
            if banner.get(f):
                if assets is not None and banner[f] not in assets \
                        and "/" in str(banner[f]):
                    # layer*_ref boleh path file result banner-
                    # label; statusnya tidak terukur dari
                    # manifest yang diberikan (set banner UJI
                    # belum dikunci, adapter final menolaknya).
                    warns.append(
                        f"{k}: banner {p.get('pihak')} {f} "
                        f"{banner[f]!r} path di luar manifest "
                        "aset: status NOT MEASURED di gate 04 "
                        "(banner UJI belum dikunci)")
                else:
                    _status_ref_held(
                        k, f"banner {p.get('pihak')} {f}",
                        banner[f], assets, stage, fails, warns,
                        held)
    # --- chip tengah beat ---
    chip = b.get("chip_tengah")
    if chip is not None:
        if not isinstance(chip, list):
            fails.append(f"{k}: chip_tengah must be a list")
        else:
            detiks = []
            for c in chip:
                if not isinstance(c, dict):
                    fails.append(f"{k}: chip_tengah entry must "
                                 "be an object")
                    continue
                d = c.get("detik")
                if not is_num(d) or d < 0 or (dur and d >= dur):
                    fails.append(f"{k}: chip_tengah detik {d!r} "
                                 f"di luar [0,{dur}) beat")
                else:
                    detiks.append(float(d))
                if not (isinstance(c.get("teks"), str)
                        and c["teks"].strip()):
                    fails.append(f"{k}: chip_tengah teks kosong")
                if not isinstance(c.get("tahun_berubah"), bool):
                    fails.append(f"{k}: chip_tengah "
                                 f"{c.get('teks')!r} "
                                 "tahun_berubah wajib bool "
                                 "(blip merah hanya saat berubah)")
            if detiks != sorted(detiks) or len(set(detiks)) \
                    != len(detiks):
                fails.append(f"{k}: chip_tengah detik {detiks} "
                             "wajib urut naik tanpa duplikat")

def check_frame_km_dan_landmark(k, b, stage, fails, warns):
    """Beat peta: frame_km km + landmark terrain tiap level zoom."""
    z = b.get("zoom") if isinstance(b.get("zoom"), dict) else {}
    fk = b.get("frame_km")
    if not is_num(fk) or fk <= 0:
        _kurang(stage, fails, warns,
                f"{k}: frame_km {fk!r} kosong/bukan numerik km: "
                "tiap beat peta wajib frame_km numerik satuan km "
                "(lebar frame akhir/ke; FAIL render)")
    for f in ("dari_km", "ke_km"):
        v = z.get(f)
        if not is_num(v) or v <= 0:
            _kurang(stage, fails, warns,
                    f"{k}: zoom.{f} {v!r} kosong/bukan numerik km: "
                    "dari/ke wajib satuan km (dari/ke rasio saja "
                    "tidak cukup; FAIL render)")
    if is_num(fk) and is_num(z.get("ke_km")) and fk != z["ke_km"]:
        fails.append(f"{k}: frame_km {fk} != zoom.ke_km "
                     f"{z['ke_km']} (frame_km = lebar frame akhir km)")
    if z.get("gerak") == "tahan" and is_num(z.get("dari_km")) \
            and is_num(z.get("ke_km")) and z["dari_km"] != z["ke_km"]:
        fails.append(f"{k}: gerak=tahan but zoom.dari_km "
                     f"{z['dari_km']} != ke_km {z['ke_km']}")
    if z.get("gerak") == "zoom-in" and is_num(z.get("dari_km")) \
            and is_num(z.get("ke_km")) and z["ke_km"] >= z["dari_km"]:
        fails.append(f"{k}: zoom-in but ke_km {z['ke_km']} >= "
                     f"dari_km {z['dari_km']} (zoom-in mengecilkan "
                     "lebar frame km)")
    if z.get("gerak") == "zoom-out" and is_num(z.get("dari_km")) \
            and is_num(z.get("ke_km")) and z["ke_km"] <= z["dari_km"]:
        fails.append(f"{k}: zoom-out but ke_km {z['ke_km']} <= "
                     f"dari_km {z['dari_km']} (zoom-out membesarkan "
                     "lebar frame km)")
    kan = b.get("kanvas") if isinstance(b.get("kanvas"), dict) else {}
    if kan:
        if not is_num(kan.get("frame_km")) or kan["frame_km"] <= 0:
            _kurang(stage, fails, warns,
                    f"{k}: kanvas.frame_km {kan.get('frame_km')!r} "
                    "kosong/bukan numerik km (FAIL render)")
        elif is_num(fk) and fk != kan["frame_km"]:
            fails.append(f"{k}: frame_km {fk} != kanvas.frame_km "
                         f"{kan['frame_km']} (satu beat satu lebar "
                         "frame km)")
    # Landmark terrain terdeklarasi tiap level zoom: >=1 entri
    # pegunungan/laut/sungai/danau/pantai bernama nyata di beat
    # peta ini (level zoom-nya sendiri), bukan hanya jangkar kota.
    lm = b.get("landmark_terrain")
    if not isinstance(lm, list) or not lm:
        _kurang(stage, fails, warns,
                f"{k}: landmark_terrain kosong: tiap beat peta/"
                "level zoom wajib >=1 landmark terrain "
                "terdeklarasi {jenis: pegunungan|laut|sungai|"
                "danau|pantai, nama, cara_baca} (FAIL render)")
        return
    furn = set(furniture_jenis(b))
    nama_terrain = set()
    for e in lm:
        if not isinstance(e, dict):
            fails.append(f"{k}: landmark_terrain entry {e!r} must "
                         "be {jenis, nama, cara_baca}")
            continue
        jenis, nama, cara = e.get("jenis"), e.get("nama"), e.get("cara_baca")
        if jenis not in LANDMARK_JENIS:
            fails.append(f"{k}: landmark_terrain.jenis {jenis!r} "
                         f"not in {sorted(LANDMARK_JENIS)}")
            continue
        if not (isinstance(nama, str) and nama.strip()
                and nama.strip().lower() not in ANCHOR_PLACEHOLDER
                and any(c.isalpha() for c in nama)):
            fails.append(f"{k}: landmark_terrain {jenis} nama "
                         f"{nama!r} bukan nama geografi nyata")
            continue
        nama_terrain.add(nama.strip().lower())
        if cara not in CARA_BACA:
            fails.append(f"{k}: landmark_terrain {jenis} {nama!r} "
                         f"cara_baca {cara!r} not in {sorted(CARA_BACA)}")
        elif cara == "berlabel" and jenis in LANDMARK_LABEL \
                and LANDMARK_LABEL[jenis] not in furn:
            label_teks = (b.get("label_baca") or {}).get("teks") \
                if isinstance(b.get("label_baca"), dict) else None
            teks = b.get("teks_layar") if isinstance(
                b.get("teks_layar"), list) else []
            if label_teks != nama and not any(
                    isinstance(t, str) and nama in t for t in teks):
                fails.append(f"{k}: landmark_terrain {jenis} "
                             f"{nama!r} cara_baca=berlabel but no "
                             f"{LANDMARK_LABEL[jenis]} declared")
    jl = b.get("jangkar_lokasi") if isinstance(
        b.get("jangkar_lokasi"), dict) else {}
    if jl.get("jenis") in LANDMARK_JENIS | {"garis-pantai"} \
            and isinstance(jl.get("nama"), str) \
            and jl["nama"].strip().lower() not in nama_terrain:
        fails.append(f"{k}: jangkar_lokasi terrain "
                     f"{jl['nama']!r} tidak ada di "
                     "landmark_terrain beat ini")

def check_environment_overlay(k, b, stage, fails, warns, infos):
    """Environment <=5% skema kanonik 04-08: checker menghitung
    dari environment_overlay{frame_px, bbox_terburuk[]} satu
    definisi bersama gate 08 (model_30s.
    persen_environment_overlay; tumpang-tindih bbox dihitung
    dobel). environment_persen angka jadi alias deprecated:
    WARN, tidak menggantikan overlay di 04, dan beda dari
    hasil ukur overlay FAIL."""
    persen_lama = b.get("environment_persen")
    if persen_lama is not None:
        warns.append(f"{k}: environment_persen {persen_lama!r} "
                     "deprecated; skema kanonik 04-08 "
                     "environment_overlay{frame_px, "
                     "bbox_terburuk[]} dihitung checker "
                     "(manifest-contract)")
    eo = b.get("environment_overlay")
    if not isinstance(eo, dict) or not eo:
        _kurang(stage, fails, warns,
                f"{k}: environment_overlay kosong: environment "
                "<=5% wajib terukur {frame_px:[W,H], "
                "bbox_terburuk:[{jenis,bbox_px:[x0,y0,x1,y1]}]} "
                "di frame terburuk (FAIL render)")
        return
    persen, pesan = persen_environment_overlay(eo)
    for p in pesan:
        fails.append(f"{k}: {p}")
    if persen is None:
        return
    fp = eo["frame_px"]
    infos.append(f"{k}: environment overlay frame terburuk "
                 f"{persen:.2f}% (frame {fp[0]}x{fp[1]}px, "
                 "maks 5%)")
    if is_num(persen_lama) and abs(persen_lama - persen) > 0.1:
        fails.append(f"{k}: environment_persen {persen_lama} "
                     f"(deprecated) beda dari environment_overlay "
                     f"terukur {persen:.2f}%; satu skema kanonik "
                     "environment_overlay")
    if persen > ENV_OVERLAY_MAKS_PERSEN:
        fails.append(f"{k}: environment overlay {persen:.2f}% "
                     "> 5% frame terburuk (pembilang jumlah luas "
                     "bbox overlay environment / luas frame)")

def check_deklarasi_warna(k, b, stage, fails, warns, tahun_terakhir):
    """Subtitle light + tahun merah hanya saat tahun berganti +
    pigmen wash jauh dari land/sea v4 (§1M).
    Returns tahun_layar beat ini (untuk beat berikutnya)."""
    furn = set(furniture_jenis(b))
    dw = b.get("deklarasi_warna") if isinstance(
        b.get("deklarasi_warna"), dict) else {}
    if b.get("peran") == "peta":
        # §1M [LOCKED Skipper 2026-12-27 15:55]: beat ber-wash/
        # mask wajib deklarasi_warna.wash per negara mask;
        # kosong/bukan rgb/ΔE<35 FAIL di semua stage (bukan
        # _kurang sheet-WARN: pigmen dekat land/sea adalah
        # pelanggaran aturan terkunci, bukan deklarasi belum
        # lengkap). Mask belum terdeklarasi: cakupan tidak
        # dinilai (mask gate HELD/FAIL sendiri), pigmen yang
        # terdeklarasi tetap diukur.
        mask = b.get("mask")
        negara_wash = mask if isinstance(mask, list) else []
        for pesan in cek_deklarasi_wash(
                dw.get("wash"), negara_wash,
                normalisasi=canonical_negara,
                frame_km=b.get("frame_km")):
            fails.append(f"{k}: {pesan}")
    if "subtitle" in furn:
        rgb = _rgb(dw.get("subtitle_fill"))
        if rgb is None:
            _kurang(stage, fails, warns,
                    f"{k}: deklarasi_warna.subtitle_fill "
                    f"{dw.get('subtitle_fill')!r} kosong/bukan "
                    "[r,g,b]: subtitle light wajib dideklarasikan "
                    "(FAIL render)")
        elif not _subtitle_light(rgb):
            fails.append(f"{k}: subtitle_fill {list(rgb)} bukan "
                         "light/subtle (fill hitam/gelap dilarang; "
                         "subtitle box light, Skipper 2026-12-27)")
    tahun = b.get("tahun_layar")
    if "tahun" in furn:
        if not isinstance(tahun, int) or isinstance(tahun, bool):
            _kurang(stage, fails, warns,
                    f"{k}: tahun_layar {tahun!r} kosong/bukan "
                    "int: furniture tahun wajib tahun_layar "
                    "(FAIL render)")
            return tahun_terakhir
        berubah = dw.get("tahun_berubah")
        want = tahun_terakhir is None or tahun != tahun_terakhir
        if not isinstance(berubah, bool):
            _kurang(stage, fails, warns,
                    f"{k}: deklarasi_warna.tahun_berubah "
                    f"{berubah!r} kosong/bukan bool (FAIL render)")
        elif berubah != want:
            fails.append(f"{k}: tahun_berubah {berubah} but "
                         f"tahun {tahun_terakhir} -> {tahun} "
                         f"({'berganti' if want else 'tetap'}); "
                         "tahun merah hanya saat tahun berganti")
        rgb = _rgb(dw.get("tahun_fill"))
        if want:
            if rgb is None:
                _kurang(stage, fails, warns,
                        f"{k}: deklarasi_warna.tahun_fill "
                        f"{dw.get('tahun_fill')!r} kosong/bukan "
                        "[r,g,b]: tahun berganti wajib pop-up "
                        "merah terdeklarasi (FAIL render)")
            elif not _merah(rgb):
                fails.append(f"{k}: tahun_fill {list(rgb)} bukan "
                             "merah: tahun berganti wajib pop-up "
                             "merah, bukan fill hitam/INK "
                             "(Skipper 2026-12-27)")
        elif rgb is not None and _merah(rgb):
            fails.append(f"{k}: tahun_fill {list(rgb)} merah "
                         "padahal tahun tidak berganti: tahun "
                         "merah hanya saat tahun berganti "
                         "(deklarasikan tahun_fill null)")
        return tahun
    if isinstance(b.get("furniture"), list) \
            and dw.get("tahun_fill") is not None:
        rgb = _rgb(dw.get("tahun_fill"))
        if rgb is not None and _merah(rgb):
            fails.append(f"{k}: tahun_fill merah terdeklarasi "
                         "tanpa furniture tahun: tahun merah "
                         "hanya pop-up saat tahun berganti")
    return tahun_terakhir

def check_deklarasi_layer(k, b, stage, fails, warns):
    """Urutan layer peta §1N: beat peta wajib deklarasi_layer
    kanonik; hilang = _kurang (FAIL render/WARN sheet),
    urutan salah/duplikat/asing FAIL semua stage."""
    if b.get("peran") != "peta":
        return
    if "deklarasi_layer" not in b:
        _kurang(stage, fails, warns,
                f"{k}: deklarasi_layer tidak dinyatakan; beat "
                "peta wajib urutan layer kanonik §1N "
                "(FAIL render)")
        return
    for pesan in cek_deklarasi_layer(b.get("deklarasi_layer")):
        fails.append(f"{k}: {pesan}")

def check_fakta_peta(k, b, m, stage, fails, warns, held, assets=None):
    """Kota pada zamannya, sungai bernama, jalan, dan nama alam di beat
    peta zoom kontinu (environment-rules "Cek fakta peta dan label
    alam", Skipper 2026-12-29). Salah fakta = FAIL; belum dicek = HELD
    (tidak lolos final). Prolog versi 2 (`data_blok.label_alam: true`,
    izin Skipper 2026-12-29 12:29 WIB) sama kerasnya; contoh prolog
    versi 1 tetap terbaca di sheet tetapi HELD di render."""
    z = b.get("zoom") if isinstance(b.get("zoom"), dict) else {}
    if b.get("peran") != "peta" or "kontinu" not in str(z.get("jenis")):
        return
    geo = b
    if b.get("dataset_geometri_ref"):
        geo = ((assets or {}).get(b["dataset_geometri_ref"])
               or {}).get("dataset") or {}
    salah, belum = fakta_peta.cek_beat(b, geo)
    if (rel_blok.blok_prolog(m.get("blok"))
            and not (b.get("data_blok") or {}).get("label_alam")):
        belum, salah = salah + belum, []   # versi 1: jangan dipakai final
    fails.extend(f"{k}: fakta peta: {g}" for g in salah)
    (held if stage == "render" and held is not None else warns).extend(
        f"{k}: fakta peta: {g}" for g in belum)


def check_layar_beku(k, b, stage, fails, warns):
    """Beat peta: tidak ada rentang tanpa gerak lebih lama dari
    LAYAR_BEKU_MAKS_DETIK. Detik kata dari letaknya di vo (perkiraan);
    ukuran pastinya dari frame jadi di renderer dan gate 08."""
    z = b.get("zoom") if isinstance(b.get("zoom"), dict) else {}
    if b.get("peran") != "peta" or "kontinu" not in str(z.get("jenis")):
        return
    vo = str(b.get("vo") or "")

    def detik(kata):
        i = vo.lower().find(str(kata or "\0").lower())
        return None if i < 0 else i / max(1, len(vo)) * b["durasi_detik"]
    lama = model_30s.jeda_beku_rencana(b, detik)
    if lama is not None and lama > model_30s.LAYAR_BEKU_MAKS_DETIK:
        (fails if stage == "render" else warns).append(
            f"{k}: peta diam {lama:g} detik (maks "
            f"{model_30s.LAYAR_BEKU_MAKS_DETIK:g}): perpanjang zoom "
            "sampai akhir narasi, atau nyalakan yang disebut narasi")


def check_model_30s_dan_subtitle(k, b, stage, fails, warns, assets=None,
                                 held=None):
    """Skema kanonik 04-08 (P0-5/P0-7), satu fungsi bersama
    gate 08 di model_30s.py. Beat peta zoom kontinu wajib
    model_acuan + deklarasi_model_30s lengkap (FAIL semua
    stage, sama dengan gate 08 — plan tidak lagi lolos 04
    lalu gagal 08); war/micro tanpa deklarasi 30s lolos.
    subtitle_kartu[] detik tetap satu pada satu waktu di
    semua peran. Field atas banner[] deprecated: WARN +
    deklarasi dua layernya tetap dicek."""
    if b.get("peran") == "peta":
        z = b.get("zoom") if isinstance(b.get("zoom"), dict) else {}
        for pesan in cek_model_30s_beat(
                z.get("jenis"), b.get("model_acuan"),
                b.get("deklarasi_model_30s"), b.get("frame_km")):
            fails.append(f"{k}: {pesan}")
        # Tanda cek_sonnet_1_9 tidak menentukan: beat zoom kontinu
        # tanpa tanda tetap dicek (R-42): HELD di render, WARN sheet.
        _tanda = bool(b.get("cek_sonnet_1_9"))
        if _tanda or "kontinu" in str(z.get("jenis")):
            _geo = b
            if b.get("dataset_geometri_ref"):
                _entry = (assets or {}).get(b["dataset_geometri_ref"]) or {}
                _geo = _entry.get("dataset") or {}
            for pesan in cek_sonnet_1_9(
                    labels=_geo.get("labels"), pins=_geo.get("pin"),
                    panel=b.get("panel"),
                    wash=(b.get("deklarasi_warna") or {}).get("wash"),
                    subtitle_kartu=b.get("subtitle_kartu"),
                    chip=b.get("chip_tengah"),
                    world_furniture=b.get("world_furniture"),
                    wajib_tanggal=bool(b.get("chip_tanggal_wajib")),
                    data_blok=b.get("data_blok")):
                (fails if _tanda else held if stage == "render"
                 and held is not None else warns
                 ).append(f"{k}: Sonnet 1-9: {pesan}")
        if b.get("banner"):
            warns.append(f"{k}: banner[] field atas deprecated; "
                         "skema kanonik 04-08 pasukan[].banner"
                         "{layer1_ref,layer2_ref,coa_centered,"
                         "margin_px} (manifest-contract)")
            for pesan in cek_banner_dua_layer(
                    banner_lama=b.get("banner"),
                    banner_tampil=True):
                fails.append(f"{k}: {pesan}")
    for kunci in ("subtitle_kartu", "subtitle", "subtitle_teks",
                  "teks_subtitle"):
        nilai = b.get(kunci)
        if isinstance(nilai, list) and nilai:
            for pesan in cek_kartu_subtitle(nilai):
                fails.append(f"{k}: {kunci}: {pesan}")


# Lima vonis terkunci Skipper 2026-12-28 07:03 WIB; nilai
# terpusat di model_30s (diimpor di atas), tidak disebar.
STATUS_KUNCI_SAH = {"mask": MASK_STATUS_KUNCI,
                    "banner": BANNER_STATUS_KUNCI}
KLAIM_TERKUNCI = {"terkunci", "locked", "lock"}

def _ep2_plus(m, fails):
    """Kontrak ini kontrak episode 2+; header tanpa episode
    dinilai ep2+, episode:1 hanya riwayat/legacy."""
    ep = m.get("episode")
    if ep is None:
        return True
    if not isinstance(ep, int) or isinstance(ep, bool) or ep < 1:
        fails.append(f"header: episode {ep!r} bukan int >= 1")
        return True
    return ep >= 2

def _cek_fps_jalur(awalan, d, ep2, stage, fails, warns, wajib):
    if not ep2:
        return
    if "fps" in d:
        if d["fps"] != FPS_KANONIK or isinstance(d["fps"], bool):
            fails.append(f"{awalan}: fps {d['fps']!r} bukan "
                         f"{FPS_KANONIK} terkunci episode 2+ "
                         "(Skipper 2026-12-28 07:03 WIB)")
    elif wajib:
        _kurang(stage, fails, warns,
                f"{awalan}: fps tidak dinyatakan; episode 2+ "
                "wajib fps terkunci (FAIL render)")
    if "jalur_renderer" in d:
        if d["jalur_renderer"] != JALUR_RENDERER_SAH_EP2:
            fails.append(f"{awalan}: jalur_renderer "
                         f"{d['jalur_renderer']!r} bukan "
                         f"{JALUR_RENDERER_SAH_EP2!r} jalur sah "
                         "episode 2+ (engine v1/block_engine "
                         "hanya riwayat/episode 1; Skipper "
                         "2026-12-28 07:03 WIB)")
    elif wajib:
        _kurang(stage, fails, warns,
                f"{awalan}: jalur_renderer tidak dinyatakan; "
                f"episode 2+ wajib {JALUR_RENDERER_SAH_EP2!r} "
                "(FAIL render)")

def _cek_subtitle_bakar(awalan, d, stage, fails, warns, wajib):
    if "subtitle_dibakar_di" in d:
        if d["subtitle_dibakar_di"] != SUBTITLE_DIBAKAR_DI:
            fails.append(f"{awalan}: subtitle_dibakar_di "
                         f"{d['subtitle_dibakar_di']!r} bukan "
                         f"{SUBTITLE_DIBAKAR_DI!r}: burn-in "
                         "subtitle pemiliknya assembly 07 "
                         "(Skipper 2026-12-28 07:03 WIB)")
    elif wajib:
        _kurang(stage, fails, warns,
                f"{awalan}: subtitle_dibakar_di tidak "
                f"dinyatakan; wajib {SUBTITLE_DIBAKAR_DI!r} "
                "(FAIL render)")
    if d.get("subtitle_terbakar") is True and d.get("mode_uji") is not True:
        fails.append(f"{awalan}: subtitle_terbakar true di "
                     "segmen 05 tanpa mode_uji true: segmen 05 "
                     "bersih, burn-in di assembly 07, terbakar "
                     "hanya pratinjau UJI (Skipper 2026-12-28 "
                     "07:03 WIB)")
    elif "subtitle_terbakar" in d and not isinstance(
            d["subtitle_terbakar"], bool):
        fails.append(f"{awalan}: subtitle_terbakar "
                     f"{d['subtitle_terbakar']!r} bukan bool")

def _cek_status_kunci(awalan, jenis, nilai, fails):
    sah = STATUS_KUNCI_SAH[jenis]
    if nilai is True or (isinstance(nilai, str)
                         and nilai.strip().lower() in KLAIM_TERKUNCI):
        fails.append(f"{awalan}: {jenis} diklaim terkunci "
                     f"({nilai!r}) padahal status_kunci sah "
                     f"{sah!r} belum dikunci (Skipper "
                     "2026-12-28 07:03 WIB)")
    elif nilai != sah:
        fails.append(f"{awalan}: status_kunci {jenis} "
                     f"{nilai!r} bukan {sah!r} (belum dikunci; "
                     "Skipper 2026-12-28 07:03 WIB)")

def check_lima_vonis_header(m, ep2, stage, fails, warns):
    _cek_fps_jalur("header", m, ep2, stage, fails, warns, wajib=True)
    _cek_subtitle_bakar("header", m, stage, fails, warns, wajib=True)
    sk = m.get("status_kunci")
    if sk is None:
        _kurang(stage, fails, warns,
                "header: status_kunci tidak dinyatakan; wajib "
                "{mask: TEST, banner: UJI} belum dikunci "
                "(FAIL render)")
    elif not isinstance(sk, dict):
        fails.append(f"header: status_kunci {sk!r} bukan objek "
                     "{mask, banner}")
    else:
        for jenis in STATUS_KUNCI_SAH:
            if jenis in sk:
                _cek_status_kunci("header", jenis, sk[jenis], fails)
            else:
                _kurang(stage, fails, warns,
                        f"header: status_kunci.{jenis} tidak "
                        f"dinyatakan; wajib "
                        f"{STATUS_KUNCI_SAH[jenis]!r} (FAIL render)")

def check_lima_vonis_beat(k, b, ep2, stage, fails, warns):
    _cek_fps_jalur(k, b, ep2, stage, fails, warns, wajib=False)
    _cek_subtitle_bakar(k, b, stage, fails, warns, wajib=False)
    sk = b.get("status_kunci")
    if isinstance(sk, dict):
        for jenis in STATUS_KUNCI_SAH:
            if jenis in sk:
                _cek_status_kunci(k, jenis, sk[jenis], fails)
    elif sk is not None:
        fails.append(f"{k}: status_kunci {sk!r} bukan objek "
                     "{mask, banner}")
    for jenis in STATUS_KUNCI_SAH:
        kunci = f"{jenis}_status_kunci"
        if kunci in b:
            _cek_status_kunci(k, jenis, b[kunci], fails)
    for p in b["pasukan"] if isinstance(b.get("pasukan"), list) else []:
        banner = p.get("banner") if isinstance(p, dict) else None
        if isinstance(banner, dict) and "status_kunci" in banner:
            _cek_status_kunci(k, "banner", banner["status_kunci"],
                              fails)
    # Wash hilang sejak wash penuh (vonis 4).
    dw = b.get("deklarasi_warna") if isinstance(
        b.get("deklarasi_warna"), dict) else {}
    for entri in dw["wash"] if isinstance(dw.get("wash"), list) else []:
        if not isinstance(entri, dict):
            continue
        negara = entri.get("negara", "?")
        penuh = entri.get("penuh_detik")
        hilang = entri.get("hilang_mulai_detik")
        if penuh is None and hilang is None:
            _kurang(stage, fails, warns,
                    f"{k}: wash {negara!r} penuh_detik/"
                    "hilang_mulai_detik tidak dinyatakan; wash "
                    "hilang dihitung sejak wash penuh (FAIL "
                    "render)")
        elif not is_num(penuh) or not is_num(hilang):
            fails.append(f"{k}: wash {negara!r} penuh_detik "
                         f"{penuh!r}/hilang_mulai_detik "
                         f"{hilang!r} wajib numerik berpasangan "
                         "(hilang sejak wash penuh)")
        elif hilang < penuh + WASH_HILANG_SETELAH_DETIK_MIN:
            fails.append(f"{k}: wash {negara!r} "
                         f"hilang_mulai_detik {hilang} < "
                         f"penuh_detik {penuh} + "
                         f"{WASH_HILANG_SETELAH_DETIK_MIN} detik "
                         "durasi tampil minimum (batas bawah "
                         "hilang_setelah_detik 2-5, "
                         "operasionalisasi checker): wash "
                         "hilang dihitung sejak wash penuh "
                         "(Skipper 2026-12-28 07:03 WIB)")

def check_rel_prolog(k, b, m, pertama, fails, panel_berikut=None):
    """Urutan prolog terkunci pada beat prolog pertama/
    peran rel; hilang/salah urutan FAIL semua stage.

    Pemicu: peran rel pada blok prolog / kode P-R /
    bagian prolog / beat pertama blok prolog, atau beat
    rel mana pun yang mendeklarasikan urutan_prolog/
    rel_prolog (deklarasi parsial tidak lolos diam-diam).
    Rel antarblok tanpa deklarasi prolog bukan beat ini."""
    if b.get("peran") != "rel":
        return
    blok = str(m.get("blok") or "").lower()
    prolog = ("prolog" in blok or b.get("kode") == "P-R"
              or b.get("bagian") == "prolog"
              or (pertama and "prolog" in blok))
    if not prolog and "urutan_prolog" not in b \
            and "rel_prolog" not in b:
        return
    rp = b.get("rel_prolog")
    if isinstance(rp, dict):
        for g in rel_blok.cek_collage_prolog(m, rp.get("timeline_ref")):
            fails.append(f"{k}: {g} (rel-timeline-rules, data episode)")
    if b.get("urutan_prolog") != list(URUTAN_PROLOG):
        fails.append(
            f"{k}: urutan_prolog {b.get('urutan_prolog')!r} "
            f"!= persis {list(URUTAN_PROLOG)} FAIL: urutan "
            "terkunci Rel Thumbnail -> Rel Timeline (tile "
            "prolog world map) -> match-zoom tile -> world "
            "non-wash tidak boleh hilang/tertukar (prolog "
            "mulai langsung world = cacat Skipper 2026-12-28)")
    rel = b.get("rel_prolog")
    if not isinstance(rel, dict):
        fails.append(
            f"{k}: rel_prolog{{thumbnail_ref,timeline_ref,"
            "world_ref,tile_prolog,tile_rect_collage,"
            "map_rect_collage,fase} hilang FAIL")
        return
    refs = {}
    for label in ("thumbnail_ref", "timeline_ref", "world_ref"):
        v = rel.get(label)
        if not _teks_sah(v):
            fails.append(f"{k}: rel_prolog.{label} {v!r} "
                         "kosong FAIL")
        refs[label] = v
    if rel.get("tile_prolog") != "world-map":
        fails.append(
            f"{k}: tile_prolog {rel.get('tile_prolog')!r} != "
            "'world-map' FAIL: tile prolog Rel Timeline = "
            "world map supaya match-zoom natural (Skipper "
            "2026-12-27 14:19), bukan still")
    for nama in ("tile_rect_collage", "map_rect_collage"):
        r = rel.get(nama)
        if not (isinstance(r, list) and len(r) == 4
                and all(is_num(x) for x in r)
                and 0 <= r[0] < r[2] and 0 <= r[1] < r[3]):
            fails.append(f"{k}: rel_prolog.{nama} {r!r} bukan "
                         "rect collage [x0,y0,x1,y1] sah FAIL")
    fase = rel.get("fase")
    if not (isinstance(fase, list)
            and [f.get("nama") if isinstance(f, dict) else None
                 for f in fase] == list(URUTAN_PROLOG)
            and all(is_num(f.get("durasi_detik"))
                    and f["durasi_detik"] > 0 for f in fase)):
        fails.append(
            f"{k}: rel_prolog.fase wajib urut persis "
            f"{list(URUTAN_PROLOG)} ber-durasi_detik > 0 "
            f"(dapat {fase!r}) FAIL")
    elif is_num(b.get("durasi_detik")) and abs(
            sum(f["durasi_detik"] for f in fase)
            - b["durasi_detik"]) > 1e-6:
        fails.append(
            f"{k}: jumlah durasi fase "
            f"{sum(f['durasi_detik'] for f in fase)} != "
            f"durasi_detik beat {b['durasi_detik']} FAIL")
    aset_ref = b.get("aset_ref")
    aset_ref = [aset_ref] if isinstance(aset_ref, str) \
        else aset_ref if isinstance(aset_ref, list) else []
    for label, v in refs.items():
        if _teks_sah(v) and v not in aset_ref:
            fails.append(f"{k}: aset_ref tidak memuat "
                         f"rel_prolog.{label} {v!r} FAIL: "
                         "aset_ref wajib ketiga ref")
    inv = b.get("inventaris_aset")
    inv = inv if isinstance(inv, dict) else {}
    for cat, label in (("rel-thumbnail", "thumbnail_ref"),
                       ("rel-timeline", "timeline_ref"),
                       ("environment", "world_ref")):
        e = inv.get(cat)
        e = e if isinstance(e, dict) else {}
        ref_inv = e.get("ref")
        ref_inv = [ref_inv] if isinstance(ref_inv, str) \
            else ref_inv if isinstance(ref_inv, list) else []
        if e.get("status") != "dipakai" \
                or refs.get(label) not in ref_inv:
            fails.append(
                f"{k}: inventaris_aset[{cat!r}] wajib dipakai "
                f"ber-ref persis {refs.get(label)!r} "
                f"(rel_prolog.{label}) FAIL")
    for _g in cek_rel_satu_proyeksi(rel, panel_berikut):
        fails.append(f"{k}: {_g} FAIL")
    env = inv.get("environment")
    if isinstance(env, dict) and env.get("wash_state") \
            not in (None, "non-wash"):
        fails.append(
            f"{k}: inventaris_aset['environment'].wash_state "
            f"{env.get('wash_state')!r} != 'non-wash' FAIL: "
            "world sesudah match-zoom non-wash")


def check_inventaris_aset(k, b, fails, stage="render", warns=None):
    """inventaris_aset: every raw-asset category, dipakai+ref or
    tidak-dipakai+alasan. Kosong/tanpa alasan = FAIL (Skipper
    2026-12-27). Returns {kategori: status} for cross-checks."""
    cats = kategori_raw_asset()
    if not cats:
        fails.append(f"{k}: inventaris_aset NOT MEASURED: no "
                     "03-raw-asset category folders found on disk")
        return {}
    inv = b.get("inventaris_aset")
    if not isinstance(inv, dict) or not inv:
        fails.append(
            f"{k}: inventaris_aset missing/empty: every beat wajib "
            f"inventaris raw asset keseluruhan ({len(cats)} kategori: "
            f"{', '.join(cats)}), dipakai+ref atau "
            "tidak-dipakai+alasan; kosong tanpa alasan = FAIL render "
            "(Skipper 2026-12-27)")
        return {}
    root = (pathlib.Path(__file__).resolve().parents[4]
            / "03-raw-asset")
    for cat in cats:
        if not (root / cat / "SKILL.md").is_file():
            fails.append(f"{k}: kategori raw-asset {cat!r} tanpa "
                         "SKILL.md: folder baru belum jadi skill, "
                         "inventaris tetap wajib dan foldernya "
                         "wajib dilengkapi (Opus P1-3)")
    status = {}
    for cat in cats:
        if cat not in inv:
            fails.append(f"{k}: inventaris_aset kategori {cat!r} "
                         "hilang: wajib dipakai+ref atau "
                         "tidak-dipakai+alasan, tidak boleh hilang "
                         "diam-diam (Skipper 2026-12-27)")
            continue
        e = inv[cat]
        if not isinstance(e, dict):
            fails.append(f"{k}: inventaris_aset[{cat!r}] must be "
                         "{status: dipakai|tidak-dipakai, ref|alasan}, "
                         f"got {type(e).__name__} {e!r}")
            continue
        st = e.get("status")
        if st not in ("dipakai", "tidak-dipakai"):
            fails.append(f"{k}: inventaris_aset[{cat!r}].status "
                         f"{st!r} invalid: dipakai|tidak-dipakai")
            continue
        status[cat] = st
        if st == "dipakai":
            refs = e.get("ref")
            ok = _teks_sah(refs) or (
                isinstance(refs, list) and refs
                and all(_teks_sah(r) for r in refs))
            if not ok:
                fails.append(f"{k}: inventaris_aset[{cat!r}] dipakai "
                             "tanpa ref spesifik (aset/ref wajib "
                             "disebut, bukan kosong; minimal 8 "
                             "huruf)")
            if cat == "footage-finder":
                # Footage-finder data saja (vonis Skipper
                # 2026-12-28 19:09): daftar calon + bukti
                # lisensi, tidak diterapkan langsung ke video;
                # still terpilih masuk lewat kategori still.
                fails.append(f"{k}: inventaris_aset['footage-finder'] "
                             "dipakai but footage-finder data saja "
                             "(daftar calon + bukti lisensi, tidak "
                             "diterapkan langsung ke video; still "
                             "terpilih lewat inventaris 'still' "
                             "dipakai+ref, footage-finder "
                             "tidak-dipakai alasan data saja; "
                             "vonis Skipper 2026-12-28 19:09)")
            if cat == "pin-api":
                fails.append(f"{k}: inventaris_aset['pin-api'] "
                             "dipakai but api dihapus semua termasuk "
                             "Baghdad (Skipper 2026-12-27) — "
                             "tidak-dipakai dengan alasan itu")
            # Skema field mesin (rumah: 03 asset-manifest-
            # contract): dipakai wajib trigger/ukuran/wash_state/
            # palet; beat peta juga zoom_frame_km == frame_km.
            for f in ("trigger", "palet"):
                if not _teks_sah(e.get(f)):
                    _kurang(stage, fails, warns if warns is not None else fails,
                            f"{k}: inventaris_aset[{cat!r}] dipakai "
                            f"tanpa {f}: field mesin wajib "
                            "(skema inventaris raw-asset, FAIL render; "
                            "teks minimal 8 huruf)")
            uk = e.get("ukuran")
            if not (_teks_sah(uk) or (isinstance(uk, list)
                    and len(uk) == 2 and all(is_num(x) and x > 0
                                             for x in uk))):
                _kurang(stage, fails, warns if warns is not None else fails,
                        f"{k}: inventaris_aset[{cat!r}] dipakai "
                        f"tanpa ukuran sah {uk!r} (teks atau "
                        "[w,h] px; FAIL render)")
            if e.get("wash_state") not in WASH_STATE:
                _kurang(stage, fails, warns if warns is not None else fails,
                        f"{k}: inventaris_aset[{cat!r}] "
                        f"wash_state {e.get('wash_state')!r} not "
                        f"in {sorted(WASH_STATE)} (FAIL render)")
            if b.get("peran") == "peta":
                zfk = e.get("zoom_frame_km")
                if not is_num(zfk) or zfk <= 0:
                    _kurang(stage, fails, warns if warns is not None else fails,
                            f"{k}: inventaris_aset[{cat!r}] "
                            f"zoom_frame_km {zfk!r} kosong/bukan "
                            "numerik km di beat peta (FAIL render)")
                elif is_num(b.get("frame_km")) and zfk != b["frame_km"]:
                    fails.append(f"{k}: inventaris_aset[{cat!r}] "
                                 f"zoom_frame_km {zfk} != beat "
                                 f"frame_km {b['frame_km']}")
            if cat == "environment" and b.get("peran") == "peta":
                if _teks_sah(e.get("palet")) and e["palet"] != "palet-v4":
                    fails.append(f"{k}: inventaris_aset['environment'] "
                                 f"palet {e['palet']!r} != palet-v4 "
                                 "(environment §1L terkunci; Rel "
                                 "dikecualikan, environment tidak)")
                mask = b.get("mask") if isinstance(b.get("mask"), list) else None
                if mask is not None and e.get("wash_state") in WASH_STATE:
                    want = "wash" if mask else "non-wash"
                    if e["wash_state"] != want:
                        fails.append(f"{k}: inventaris_aset['environment'] "
                                     f"wash_state {e['wash_state']!r} "
                                     f"!= {want!r} dari mask[] {mask} "
                                     "(wash hanya area event/negara VO)")
        else:
            if not _teks_sah(e.get("alasan")):
                fails.append(f"{k}: inventaris_aset[{cat!r}] "
                             "tidak-dipakai tanpa alasan: kosong "
                             "tanpa alasan = FAIL render "
                             "(Skipper 2026-12-27)")
    for cat in inv:
        if cat not in cats:
            fails.append(f"{k}: inventaris_aset kategori {cat!r} "
                         "tidak ada di 03-raw-asset (folder nyata: "
                         f"{', '.join(cats)}): kategori karangan/"
                         "basi FAIL")
    # Cross-checks: declared beat content may not contradict the
    # inventory (the inventory is a decision record, not a form
    # to fill blind). Only obvious, locked mappings are enforced.
    furn = set(furniture_jenis(b))
    simbol = {e.get("jenis") for e in b.get("simbol") or []
              if isinstance(e, dict)} if isinstance(
                  b.get("simbol"), list) else set()
    wajib = {}
    if b.get("peran") == "peta":
        wajib["environment"] = "peran peta"
    if b.get("peran") == "still":
        wajib["still"] = "peran still"
    if b.get("peran") == "data":
        wajib["data-sheets"] = "peran data"
    pasukan = b.get("pasukan") if isinstance(
        b.get("pasukan"), list) else []
    if any(not isinstance(x, dict) or x.get("wujud") in (None, "blok")
           for x in pasukan):
        wajib["troop"] = "pasukan[] wujud blok"
    if any(isinstance(x, dict) and x.get("wujud") == "kapal"
           for x in pasukan):
        wajib["ship"] = "pasukan wujud kapal"
    if isinstance(b.get("popup"), dict) and b["popup"].get("aset_ref"):
        wajib["still"] = "popup still"
    if "city-pin" in furn or simbol & {"pin-besar", "pin-sedang",
                                       "pin-kecil"}:
        wajib["city-pin"] = "city-pin furniture/simbol pin"
    if furn & {"shield", "shield-kota"} or "shield" in simbol:
        wajib["shield"] = "shield/shield-kota furniture/simbol"
    # Bahan sumber CoA/flag (vonis Skipper 2026-12-28 17:26
    # "Betulkan"): token shield di banner-nama/banner kain
    # turunan kategori coa (CK3) atau flag (EU4); kategori
    # sumbernya wajib dipakai, tidak boleh dinyatakan
    # tidak-dipakai padahal turunannya tampil.
    _sumber = []
    for _lab in b.get("labels") or []:
        _bn = _lab.get("banner_nama") if isinstance(_lab, dict) else None
        if isinstance(_bn, dict) and _bn.get("tanpa_lambang") is not True:
            _sumber.append(("banner_nama country label",
                            _bn.get("sumber_coa")))
    for _p in pasukan:
        _bn = _p.get("banner") if isinstance(_p, dict) else None
        if isinstance(_bn, dict) and _bn.get("checklist_coa") is True:
            _sumber.append(("banner kain pasukan",
                            _bn.get("sumber_coa")))
    for _asal, _src in _sumber:
        if _src in ("coa", "flag"):
            wajib[_src] = (f"{_asal} sumber_coa={_src} "
                           "(bahan sumber token shield)")
        else:
            fails.append(f"{k}: {_asal} tanpa sumber_coa "
                         "coa|flag: bahan sumber CoA/flag "
                         "tidak dinyatakan, inventaris tidak "
                         "bisa jujur FAIL (vonis 2026-12-28 "
                         "17:26)")
    if furn & {"shield", "shield-kota"} \
            and status.get("coa") == "tidak-dipakai" \
            and status.get("flag") == "tidak-dipakai":
        fails.append(f"{k}: shield furniture tampil tapi "
                     "inventaris coa dan flag dua-duanya "
                     "tidak-dipakai: token shield turunan "
                     "salah satu bahan sumber itu, kategori "
                     "sumbernya wajib dipakai FAIL (vonis "
                     "2026-12-28 17:26)")
    if furn & {"banner", "banner-nama", "label-pasukan"}:
        wajib["banner-label"] = "banner/banner-nama furniture"
    if "kapal" in furn or "kapal" in simbol:
        wajib["ship"] = "kapal furniture/simbol"
    if simbol & SIMBOL_KEPUNG:
        wajib["kepung"] = "simbol kepung"
    if simbol & SIMBOL_PANAH:
        wajib["panah-gerak"] = "simbol panah"
    if "contact" in furn or "contact" in simbol:
        wajib["panah-contact"] = "contact furniture/simbol"
    if furn & {"subtitle", "label-kota", "label-wilayah",
               "label-sungai", "label-laut", "label-danau",
               "label-pegunungan", "label-geografi", "label-ai",
               "tahun", "kartu-tanggal", "judul-act",
               "kartu-quote", "inset"}:
        wajib["typography"] = "label/subtitle/inset furniture"
    if "legend" in furn:
        # Legend pindah typography -> environment (vonis Skipper
        # 2026-12-28 18:31 "Pindahkan legend ke environment"):
        # beat ber-legend wajib inventaris environment dipakai+ref
        # aset legend, bukan typography.
        wajib["environment"] = ("legend furniture environment "
                                "(aset legend di environment, "
                                "pindah 2026-12-28 18:31)")
    for cat, why in sorted(wajib.items()):
        if status.get(cat) == "tidak-dipakai":
            fails.append(f"{k}: inventaris_aset[{cat!r}] "
                         f"tidak-dipakai contradicts beat content "
                         f"({why} declared): inventory must match "
                         "what the beat actually uses")
    if b.get("peran") == "rel" and status.get(
            "rel-timeline") == "tidak-dipakai" and status.get(
            "rel-thumbnail") == "tidak-dipakai":
        fails.append(f"{k}: peran rel but inventaris_aset "
                     "rel-timeline and rel-thumbnail both "
                     "tidak-dipakai: a rel beat uses one of them")
    # The 2026-12-27 prologue defect, gated structurally (review
    # Opus P1-1): on a continuous-zoom map beat the environment
    # entry carries sublayer {kota, label, jalan}, each
    # dipakai+ref or tidak-dipakai+alasan. A zoom beat that
    # simply never declares road can no longer pass silent —
    # jalan must be decided, and furniture road/label/city-pin
    # force the matching sublayer dipakai. Regex on free text
    # (which accepted "road/jalan belum") is gone.
    zoom = b.get("zoom") if isinstance(b.get("zoom"), dict) else {}
    if b.get("peran") == "peta" and zoom.get("jenis") == "kontinu":
        env = inv.get("environment") if isinstance(inv, dict) else None
        sub = env.get("sublayer") if isinstance(env, dict) else None
        if not isinstance(sub, dict) or not sub:
            fails.append(
                f"{k}: inventaris_aset['environment'].sublayer "
                "missing on kontinu map beat: kota/label/jalan "
                "wajib diputuskan satu-satu (dipakai+ref atau "
                "tidak-dipakai+alasan); kota/penamaan/jalan tidak "
                "boleh hilang diam-diam dari beat zoom "
                "(Skipper 2026-12-27, Opus P1-1)")
            sub = {}
        paksa = {}
        if "road" in furn:
            paksa["jalan"] = "furniture road (§1G)"
        if furn & {"label-kota", "label-wilayah", "label-sungai",
                   "label-laut", "label-danau", "label-pegunungan",
                   "label-geografi"}:
            paksa["label"] = "label furniture (§1H)"
        if "city-pin" in furn or simbol & {"pin-besar",
                                           "pin-sedang",
                                           "pin-kecil"}:
            paksa["kota"] = "city-pin furniture/simbol pin"
        for nama_sub in ("kota", "label", "jalan"):
            e = sub.get(nama_sub)
            if not isinstance(e, dict):
                fails.append(
                    f"{k}: sublayer {nama_sub!r} hilang di beat "
                    "zoom kontinu: wajib dipakai+ref atau "
                    "tidak-dipakai+alasan (Opus P1-1)")
                continue
            st = e.get("status")
            if st == "dipakai" and not _teks_sah(e.get("ref")):
                fails.append(f"{k}: sublayer {nama_sub!r} dipakai "
                             "tanpa ref spesifik")
            elif st == "tidak-dipakai" and not _teks_sah(
                    e.get("alasan")):
                fails.append(f"{k}: sublayer {nama_sub!r} "
                             "tidak-dipakai tanpa alasan: kosong "
                             "tanpa alasan = FAIL")
            elif st not in ("dipakai", "tidak-dipakai"):
                fails.append(f"{k}: sublayer {nama_sub!r}.status "
                             f"{st!r} invalid")
            if nama_sub in paksa and st == "tidak-dipakai":
                fails.append(
                    f"{k}: sublayer {nama_sub!r} tidak-dipakai "
                    f"contradicts {paksa[nama_sub]} declared")
        for nama_sub in sub:
            if nama_sub not in ("kota", "label", "jalan"):
                fails.append(f"{k}: sublayer {nama_sub!r} tidak "
                             "dikenal (kota|label|jalan)")
    return status


# --- [TEST Opus 2026-12-28 rek.4+7] hook/janji/aksi_cerita/payoff,
# jangkar_mata kosong, pemicu ambigu. Semua WARN, tidak menahan
# gate, bukan skor/rehook (ditolak repo), angka 15/30 dtk dan hold
# payoff 0,5-1,5 dtk usulan uji, BUKAN terkunci. Contoh benar/salah
# tiap field: creator/support/hook-janji-aksi-payoff-contoh.json.
WILAYAH_MATA = {"kiri-atas", "tengah-atas", "kanan-atas",
                "kiri-tengah", "tengah", "kanan-tengah",
                "kiri-bawah", "tengah-bawah", "kanan-bawah"}
# Kata yang pernah salah tangkap arti (Opus 2026-12-28 §3): bentrok
# semu dari kata generik. WARN saja; aturan terkunci tidak dilonggarkan.
PEMICU_AMBIGU = ("met", "broke", "opened the dikes", "crossed",
                 "marching", "pulled back", "ran for the river")


def _teks_isi(v):
    return isinstance(v, str) and bool(v.strip())


# {kode beat/baris: {"tanam": {id}, "bayar": {id}}} dari --plan-lain.
JANJI_PLAN_LAIN = {}


def muat_plan_lain(paths):
    """Isi JANJI_PLAN_LAIN dari shot plan blok lain."""
    JANJI_PLAN_LAIN.clear()
    for p in paths or []:
        with open(p, encoding="utf-8") as f:
            for b in json.load(f).get("beats") or []:
                payoff = b.get("payoff")
                payoff = payoff if isinstance(payoff, dict) else {}
                for kode in [b.get("kode"), *(b.get("baris") or [])]:
                    if isinstance(kode, str):
                        e = JANJI_PLAN_LAIN.setdefault(
                            kode, {"tanam": set(), "bayar": set()})
                        e["tanam"].add(b.get("tanam_janji"))
                        e["bayar"].add(payoff.get("janji_id"))


def _janji_blok_lain(jid, fld, kode):
    """Pesan bila janji lintas blok tidak terbukti, None bila cocok."""
    e = JANJI_PLAN_LAIN.get(kode)
    if e is None:
        blok = kode.rsplit("-", 1)[0]
        ada = any(k.rsplit("-", 1)[0] == blok for k in JANJI_PLAN_LAIN)
        return (f"janji {jid!r}.{fld} {kode!r} "
                + (f"tidak ada di plan {blok}: janji tak terbayar/"
                   "tertanam" if ada else
                   f"di blok lain: plan {blok} belum diberikan "
                   "(--plan-lain), belum dicek"))
    if jid not in e[fld]:
        return (f"janji {jid!r}.{fld} {kode!r} ada, tetapi beat itu tidak "
                f"menyatakan {fld} {jid!r}")
    return None


def still_berulang(beats):
    """Still yang masuk lebih dari satu kali dalam satu blok (Skipper
    2026-12-30). -> {nama berkas: [kode beat]}"""
    pakai = {}
    for b in beats:
        ref = b.get("aset_ref")
        ref = ref if isinstance(ref, list) else [ref]
        kartu = b.get("kartu") if isinstance(b.get("kartu"), dict) else {}
        for r in {str(x) for x in ref + [kartu.get("still_ref")] if x}:
            if "scene-still/" in r:
                pakai.setdefault(r.split("/")[-1], []).append(b.get("kode"))
    return {k: v for k, v in pakai.items() if len(v) > 1}


def check_hook_janji_aksi(m, beats, warns):
    """WARN [TEST] hook/janji top-level + aksi_cerita/payoff beat."""
    hook = m.get("hook")
    if not isinstance(hook, dict) or not hook:
        warns.append("hook kosong: manifest tanpa hook{beat_akhir, "
                     "siapa, mau_apa, penghalang, lapis} [TEST Opus "
                     "2026-12-28: warns, does not hold gate]")
    else:
        for fld in ("beat_akhir", "siapa", "mau_apa", "penghalang"):
            if not _teks_isi(hook.get(fld)):
                warns.append(f"hook.{fld} kosong [TEST Opus "
                             "2026-12-28: warns, does not hold gate]")
        lapis = hook.get("lapis")
        if not isinstance(lapis, dict) or not all(
                _teks_isi(lapis.get(x))
                for x in ("suara", "visual", "teks")):
            warns.append("hook.lapis harus {suara, visual, teks} "
                         "terisi [TEST Opus 2026-12-28: warns, does "
                         "not hold gate]")
        kode_beats = [b.get("kode") for b in beats]
        if _teks_isi(hook.get("beat_akhir")) \
                and hook["beat_akhir"] not in kode_beats:
            warns.append(f"hook.beat_akhir {hook['beat_akhir']!r} "
                         "bukan kode beat di manifest [TEST Opus "
                         "2026-12-28: warns, does not hold gate]")
        else:
            # premis selesai >30 dtk: usulan uji K9, bukan terkunci
            total = 0.0
            for b in beats:
                d = b.get("durasi_detik")
                total += d if is_num(d) and d > 0 else 0
                if b.get("kode") == hook.get("beat_akhir"):
                    break
            if total > 30:
                warns.append(f"hook premis selesai {total:.1f}s "
                             "(>30s usulan uji) [TEST Opus 2026-12-28: "
                             "warns, does not hold gate]")
    janji = m.get("janji")
    janji_ids = set()
    if janji is not None and not isinstance(janji, list):
        warns.append("janji harus list {id, tanam, bayar, "
                     "motif_visual, beda_saat_bayar} [TEST Opus "
                     "2026-12-28: warns, does not hold gate]")
        janji = []
    for j in janji or []:
        if not isinstance(j, dict):
            warns.append("janji entri bukan objek [TEST Opus "
                         "2026-12-28: warns, does not hold gate]")
            continue
        jid = j.get("id")
        if _teks_isi(jid):
            janji_ids.add(jid)
        for fld in ("id", "tanam", "bayar", "motif_visual",
                    "beda_saat_bayar"):
            if not _teks_isi(j.get(fld)):
                warns.append(f"janji {jid!r}.{fld} kosong: janji "
                             "tanpa bayar/motif tidak terbaca [TEST "
                             "Opus 2026-12-28: warns, does not hold "
                             "gate]")
    # Kode pembayar/penanam di blok ini wajib ada di plan ini; kode
    # blok lain dicek ke --plan-lain (R-48). Tetap peringatan
    # (keputusan Skipper 2026-12-29 10:51 WIB).
    kode_plan = {x for b in beats for x in
                 [b.get("kode"), *(b.get("baris") if isinstance(
                     b.get("baris"), list) else [])]
                 if isinstance(x, str)}
    blok_plan = {x.rsplit("-", 1)[0] for x in kode_plan if "-" in x}
    for j in janji or []:
        for fld in ("tanam", "bayar"):
            isi = j.get(fld) if isinstance(j, dict) else None
            if not _teks_isi(isi) or isi in kode_plan:
                continue
            if not re.fullmatch(r"[A-Za-z]+\d*-?\d+[a-z]?", isi):
                warns.append(f"janji {j.get('id')!r}.{fld} {isi!r} bukan "
                             "kode beat/baris: pembayarnya tidak bisa "
                             "dicek [TEST 2026-12-29: warns, does not "
                             "hold gate]")
            elif isi.rsplit("-", 1)[0] in blok_plan:
                warns.append(f"janji {j.get('id')!r}.{fld} {isi!r} tidak "
                             "ada di plan ini: janji tak terbayar/"
                             "tertanam [TEST 2026-12-29: warns, does "
                             "not hold gate]")
            else:
                pesan = _janji_blok_lain(j.get("id"), fld, isi)
                if pesan:
                    warns.append(pesan + " [TEST 2026-12-29: warns, "
                                 "does not hold gate]")
    janji_map = {j["id"]: j for j in janji or []
                 if isinstance(j, dict) and _teks_isi(j.get("id"))}
    for b in beats:
        k = b.get("kode", "?")
        baris = b.get("baris") if isinstance(b.get("baris"), list) else []
        di_beat = {x for x in [k, *baris] if isinstance(x, str)}
        payoff_ = b.get("payoff")
        tanam_ = b.get("tanam_janji")
        for nama, jid, fld in (
                ("payoff", payoff_.get("janji_id")
                 if isinstance(payoff_, dict) else None, "bayar"),
                ("tanam_janji", tanam_, "tanam")):
            j = janji_map.get(jid) if isinstance(jid, str) else None
            if j and _teks_isi(j.get(fld)) and j[fld] not in di_beat:
                warns.append(f"{k}: {nama} {jid!r} di beat yang salah: "
                             f"janji.{fld} = {j[fld]!r}, beat ini "
                             f"{sorted(di_beat)} [TEST 2026-12-29: "
                             "warns, does not hold gate]")
        aksi = b.get("aksi_cerita")
        if aksi is not None:
            if not isinstance(aksi, dict) or not all(
                    _teks_isi(aksi.get(x)) for x in
                    ("pelaku", "tindakan", "sasaran", "akibat")):
                warns.append(f"{k}: aksi_cerita harus {{pelaku, "
                             "tindakan, sasaran, akibat}} terisi "
                             "[TEST Opus 2026-12-28: warns, does not "
                             "hold gate]")
        payoff = b.get("payoff")
        if payoff is not None:
            if not isinstance(payoff, dict) \
                    or not _teks_isi(payoff.get("janji_id")):
                warns.append(f"{k}: payoff tanpa janji_id: bayar "
                             "tanpa tanam [TEST Opus 2026-12-28: "
                             "warns, does not hold gate]")
            elif payoff["janji_id"] not in janji_ids:
                warns.append(f"{k}: payoff.janji_id "
                             f"{payoff['janji_id']!r} tidak ada di "
                             "janji[] top-level: bayar tanpa tanam "
                             "[TEST Opus 2026-12-28: warns, does not "
                             "hold gate]")
            tahan = payoff.get("tahan_detik") \
                if isinstance(payoff, dict) else None
            if tahan is not None and not (is_num(tahan)
                                          and 0.5 <= tahan <= 1.5):
                warns.append(f"{k}: payoff.tahan_detik {tahan!r} di "
                             "luar 0,5-1,5s usulan uji [TEST Opus "
                             "2026-12-28: warns, does not hold gate]")
        # jangkar_mata kosong pada sambungan non-Rel (rek.4)
        if b.get("peran") != "rel":
            jm = b.get("jangkar_mata")
            if not isinstance(jm, dict) or not (
                    _teks_isi(jm.get("dari"))
                    and _teks_isi(jm.get("ke"))):
                warns.append(f"{k}: jangkar_mata kosong pada "
                             "sambungan non-Rel; isi {{dari, ke}} "
                             "wilayah layar [TEST Opus 2026-12-28: "
                             "warns, does not hold gate]")
            else:
                for fld in ("dari", "ke"):
                    if jm[fld] not in WILAYAH_MATA:
                        warns.append(
                            f"{k}: jangkar_mata.{fld} {jm[fld]!r} "
                            f"bukan sembilan wilayah layar "
                            f"{sorted(WILAYAH_MATA)} [TEST Opus "
                            "2026-12-28: warns, does not hold gate]")
        # pemicu ambigu + klaim kontak/panah tanpa aksi_cerita (rek.7)
        simbol_jenis = {s.get("jenis") for s in b.get("simbol") or []
                        if isinstance(s, dict)}
        klaim_aksi = bool(simbol_jenis & (
            {"contact"} | SIMBOL_PANAH)) or b.get("kontak") is True
        aksi_lengkap = isinstance(aksi, dict) and all(
            _teks_isi(aksi.get(x)) for x in
            ("pelaku", "tindakan", "sasaran", "akibat"))
        if klaim_aksi and not aksi_lengkap:
            for kata in PEMICU_AMBIGU:
                if word_in(kata, b.get("vo")):
                    warns.append(
                        f"{k}: PEMICU-AMBIGU kata {kata!r} di VO "
                        "dengan klaim contact/panah tanpa "
                        "aksi_cerita lengkap; kata pemicu hanya "
                        "menentukan waktu, siapa-melakukan-apa-"
                        "kepada-siapa wajib dinyatakan [TEST Opus "
                        "2026-12-28: warns, does not hold gate]")
                    break


def check_waktu_subtitle(b, vo_kata, stage, fails, warns, held):
    """Kartu subtitle muncul saat kata pertamanya diucapkan, diukur
    dari jeda rekaman (kata_ts 02), bukan dibagi menurut jumlah huruf."""
    k, kartu = b.get("kode", "?"), b.get("subtitle_kartu")
    baris = b.get("baris") if isinstance(b.get("baris"), list) else []
    if len(baris) != 1 or baris[0] not in vo_kata \
            or not isinstance(kartu, list) or not kartu:
        return
    kata = vo_kata[baris[0]]
    if not kata:
        (held if stage == "render" else warns).append(
            f"{k}: {baris[0]} belum punya waktu kata; jalankan "
            "vo_manifest.py --isi-kata-ts")
        return
    try:
        benar = _vo_manifest.waktu_kartu(kartu, kata,
                                         b.get("vo_mulai_detik"))
    except (ValueError, KeyError, TypeError) as e:
        fails.append(f"{k}: subtitle_kartu: {e}")
        return
    for c, (mulai, _akhir) in zip(kartu, benar):
        beda = c["mulai_detik"] - mulai
        if abs(beda) > _vo_manifest.SUBTITLE_SELISIH_MAKS:
            (fails if stage == "render" else warns).append(
                "%s: subtitle %r mulai %.2f, suaranya %.2f (selisih "
                "%.2f detik, batas %.2f); jalankan isi_field_shotplan.py "
                "--waktu-subtitle" % (
                    k, str(c["teks"])[:40], c["mulai_detik"], mulai,
                    abs(beda), _vo_manifest.SUBTITLE_SELISIH_MAKS))


def check(m, stage="render", script_bytes=None, vo_units=None, assets=None,
          vo_durasi=None, vo_kata=None):
    fails, warns, held, infos = [], [], [], []
    if not isinstance(m, dict):
        fails.append(f"manifest must be a JSON object, got {type(m).__name__}")
        return fails, warns, held, infos
    beats = m.get("beats")
    if beats is not None and not isinstance(beats, list):
        fails.append(f"beats must be a list, got {type(beats).__name__}")
        beats = []
    beats = beats or []
    beats = [b if isinstance(b, dict) else {"kode": f"beat-{i}",
             "_bukan_objek": type(b).__name__}
             for i, b in enumerate(beats)]
    if not m.get("naskah_sha256"):
        fails.append("header: naskah_sha256 missing")
    elif script_bytes is not None:
        if hashlib.sha256(script_bytes).hexdigest() != m["naskah_sha256"]:
            fails.append("header: naskah_sha256 != sha256(--script)")
    else:
        (held if stage=="render" else warns).append("NOT MEASURED: script sha256 (no --script)")
    if vo_units is None:
        (held if stage=="render" else warns).append("NOT MEASURED: vo text vs vo-manifest (no --vo-manifest)")
    if assets is None:
        (held if stage=="render" else warns).append("NOT MEASURED: aset_ref resolution (no --asset-manifest)")
    ep2 = _ep2_plus(m, fails)
    check_lima_vonis_header(m, ep2, stage, fails, warns)
    if not beats:
        fails.append("0 beats examined"); return fails, warns, held, infos
    wajib = m.get("baris_wajib")
    if wajib is not None and not isinstance(wajib, list):
        fails.append(f"baris_wajib must be a list, got {type(wajib).__name__}")
        wajib = []
    wajib = wajib or []
    if not wajib:
        fails.append("baris_wajib missing/empty: coverage check cannot be disabled")
    if "tahun_episode" in m:
        th = m["tahun_episode"]
        if not (isinstance(th, list) and len(th) == 2
                and all(type(x) is int for x in th)
                and th[0] <= th[1]):
            fails.append(f"header: tahun_episode {th!r} bukan "
                         "[awal, akhir] int")
    elif type(m.get("episode")) is int and m["episode"] >= 2 \
            and not m.get("episode_id"):
        warns.append("header: tahun_episode/episode_id kosong; nomor "
                     f"episode {m['episode']} saja tidak membuktikan "
                     "data Rel Timeline itu milik episode ini [TEST: "
                     "warns, does not hold gate]")
    # Pembuka blok Rel Timeline (vonis Skipper 2026-12-28 20:27);
    # blok prolog tetap diurus check_rel_prolog (model terkunci).
    blok = m.get("blok")
    bebas = False
    if "pengecualian_pembuka_rel" in m:
        galat = rel_blok.validasi_pengecualian(
            m["pengecualian_pembuka_rel"], blok)
        fails.extend(f"header: {g}" for g in galat)
        bebas = not galat
    if not bebas and beats[0].get("peran") != "rel":
        fails.append("first beat must be the opening rel beat")
    if not bebas and not rel_blok.blok_prolog(blok):
        b0 = beats[0]
        k0 = b0.get("kode", "?")
        for g in rel_blok.validasi_rel_blok(b0, m):
            fails.append(f"{k0}: {g} (pembuka blok Rel Timeline, "
                         "rel-timeline-rules)")
        for g in rel_blok.cek_fase_detik(
                (b0.get("rel_blok") or {}).get("fase")):
            (fails if stage == "render" else warns).append(f"{k0}: {g}")
        # JN diucapkan di atas pembuka (keputusan Skipper 2026-12-29
        # 10:37 WIB); blok pertama boleh jembatan masuk lain.
        kode_baris = b0.get("baris") \
            if isinstance(b0.get("baris"), list) else []
        if not any(str(c).startswith("JN") for c in kode_baris) \
                and rel_blok.nomor_blok(blok) != 1:
            warns.append(f"{k0}: pembuka blok tanpa baris JN; "
                         "ringkasan JN diucapkan di atas pembuka "
                         "(rel-transitions)")
        rel = b0.get("rel_blok")
        if isinstance(rel, dict):
            ar = b0.get("aset_ref")
            ar = [ar] if isinstance(ar, str) else \
                ar if isinstance(ar, list) else []
            inv = b0.get("inventaris_aset")
            inv = inv if isinstance(inv, dict) else {}
            ref_rel = rel_blok.ref_wajib(b0)
            for f in ref_rel:
                if rel.get(f) and rel[f] not in ar:
                    fails.append(f"{k0}: aset_ref tidak memuat "
                                 f"rel_blok.{f}")
            for cat, f in (("rel-timeline", "timeline_ref"),
                           ("environment", "world_ref")):
                if f not in ref_rel:
                    continue
                e = inv.get(cat)
                e = e if isinstance(e, dict) else {}
                r = e.get("ref")
                r = [r] if isinstance(r, str) else \
                    r if isinstance(r, list) else []
                if e.get("status") != "dipakai" or rel.get(f) not in r:
                    fails.append(f"{k0}: inventaris_aset[{cat!r}] "
                                 f"wajib dipakai ber-ref rel_blok.{f}")
            # manifest aset: nama file ter-resolve juga milik episode
            ep = rel_blok.episode_data.cari(m)[0]
            n = rel_blok.nomor_blok(blok, ep)
            if assets and ep is not None and n is not None:
                nama = {}
                for f in ("timeline_ref", "tile_ref"):
                    a_ = assets.get(rel.get(f)) \
                        if isinstance(rel.get(f), str) else None
                    if isinstance(a_, dict):
                        nama[f] = a_.get("path") or a_.get("name")
                for g in rel_blok.cek_nama_ref(
                        ep, n, nama.get("timeline_ref"),
                        nama.get("tile_ref")):
                    fails.append(f"{k0}: {g} (manifest aset)")
            e = inv.get("rel-thumbnail")
            if isinstance(e, dict) and e.get("status") == "dipakai":
                fails.append(f"{k0}: rel-thumbnail hanya judul "
                             "episode, tidak membuka blok "
                             "(rel-thumbnail-rules)")
    seen, covered, prev_frame, img_hash = set(), [], None, {}
    tahun_terakhir = None  # tahun merah hanya saat berganti
    banner_tetap, prev_scroll_border = {}, None  # lane A episode checks
    nm_mode = nm_fungsi = nm_cut_lag = 0
    gap_records = []  # (longest empty gap s, kode) per measured map beat
    for idx_beat, b in enumerate(beats):
        k = b.get("kode", "?")
        if b.get("_bukan_objek"):
            fails.append(f"{k}: beat must be an object, got {b['_bukan_objek']}")
        if k in seen: fails.append(f"{k}: duplicate kode")
        seen.add(k)
        quote = b.get("peran") == "data" \
            and data_pakai.jenis_data(b) == "quote"   # tanpa VO
        for f in ("kode", "peran") if quote else ("kode", "vo", "peran"):
            if not b.get(f): fails.append(f"{k}: mandatory field {f} missing/empty")
        if not isinstance(b.get("baris"), list) or (not b["baris"] and b.get("peran") != "rel" and not quote):
            fails.append(f"{k}: baris[] missing/empty (only rel beats and quote cards may be empty)")
        if b.get("peran") not in PERAN:
            fails.append(f"{k}: peran {b.get('peran')!r} invalid")
        elif _kemampuan.PERAN.get(b.get("peran")) == "tidak-tergambar":
            warns.append(f"{k}: PERAN-TAK-TERGAMBAR peran "
                         f"{b.get('peran')!r} unmapped di adapter "
                         "plan_ke_beat (kemampuan_renderer); beat ini "
                         "tidak masuk jalur renderer sah [TEST Opus "
                         "2026-12-28: warns, does not hold gate]")
        elif b.get("peran") == "still" \
                and _kemampuan.status_still(b.get("mode_still")) \
                != "tergambar":
            warns.append(f"{k}: STILL-TAK-TERGAMBAR mode_still "
                         f"{b.get('mode_still')!r} unmapped di adapter "
                         "(hanya fullscreen) [TEST: warns, does not "
                         "hold gate]")
        for f_ in _kemampuan.furniture_tak_tergambar(b):
            warns.append(f"{k}: FURNITURE-TAK-TERGAMBAR {f_!r} tidak "
                         "digambar renderer sah (kemampuan_renderer) "
                         "[TEST: warns, does not hold gate]")
        covered += b["baris"] if isinstance(b.get("baris"), list) else []
        if vo_units is not None:
            for code in b["baris"] if isinstance(b.get("baris"), list) else []:
                if code not in vo_units:
                    fails.append(f"{k}: baris {code} not in vo-manifest")
            joined = " ".join(vo_units[c] for c in
                              (b["baris"] if isinstance(b.get("baris"), list) else [])
                              if c in vo_units)
            sama = (str(b.get("vo") or "-") in joined
                    if b.get("vo_potongan") else b.get("vo") == joined)
            if (b.get("baris") and not joined) or (joined and not sama):
                fails.append(f"{k}: vo != vo-manifest teks_kanon for its baris")
            if vo_kata is not None:
                check_waktu_subtitle(b, vo_kata, stage, fails, warns,
                                     held)
            # Suara tidak boleh melewati gambar beat-nya.
            butuh = sum((vo_durasi or {}).get(c) or 0 for c in
                        (b["baris"] if isinstance(b.get("baris"), list) else []))
            # Baris yang dibagi beberapa beat (`vo_potongan`): suaranya
            # dibanding jumlah durasi semua beat pemakai baris itu.
            ada_dtk = b.get("durasi_detik")
            pakai = [x for x in beats
                     if set(x.get("baris") or []) & set(b.get("baris") or [])
                     and is_num(x.get("durasi_detik"))] \
                if isinstance(b.get("baris"), list) else []
            if is_num(ada_dtk) and len(pakai) > 1 \
                    and any(x.get("vo_potongan") for x in pakai):
                ada_dtk = sum(x["durasi_detik"] for x in pakai)
            if butuh and is_num(ada_dtk) and butuh > ada_dtk + 0.05:
                (fails if stage == "render" else warns).append(
                    f"{k}: suara {butuh:.2f} detik lebih panjang dari "
                    f"durasi_detik {b['durasi_detik']}; durasi beat "
                    "mengikuti vo-manifest")
        refs_valid = valid_refs(k, b.get("aset_ref"), fails)
        if not refs_valid and not b.get("aset_ref"):
            celah = b.get("celah_aset")
            if isinstance(celah, dict) and all(celah.get(x) for x in ("aset", "alasan", "keputusan_fallback")):
                held.append(f"{k}: recorded asset gap {celah['aset']} — DRAFT, not sheet/render ready")
            else:
                fails.append(f"{k}: no aset_ref and celah_aset not {{aset,alasan,keputusan_fallback}}")
        elif assets is not None:
            for ref in refs_valid:
                check_asset_status(k, ref, assets, stage, fails, warns, held, mode_uji=m.get("mode_uji") is True)
        if assets is not None:
            extra_refs = []
            pop0 = b.get("popup")
            if isinstance(pop0, dict) and pop0.get("aset_ref"):
                extra_refs += valid_refs(k, pop0["aset_ref"], fails,
                                         "popup.aset_ref")
            for im in b["gambar"] if isinstance(b.get("gambar"), list) else []:
                if isinstance(im, dict) and im.get("aset_ref"):
                    extra_refs += valid_refs(k, im["aset_ref"], fails,
                                             "gambar.aset_ref")
            for ref in extra_refs:
                check_asset_status(k, ref, assets, stage, fails, warns, held, mode_uji=m.get("mode_uji") is True)
        for ref in _ref_gambar_turunan(b):
            _cek_gambar_tertahan(k, ref, assets, stage, fails, warns, held,
                                 m.get("mode_uji") is True)
        check_inventaris_aset(k, b, fails, stage, warns)
        # Flag anakronistik beat periode 1251-1264 FAIL (vonis
        # Skipper 2026-12-28 18:42 "Perbaiki"; daftar tolak
        # eksplisit satu definisi flag/creator/scripts/
        # flag_periode.py, aturan flag-rules.md).
        for _pesan in cek_flag_anakronistik(b, m):
            fails.append(f"{k}: {_pesan}")
        _tak = flag_tak_terukur(b, m)
        if _tak:
            warns.append(f"{k}: {_tak}")
        # Daftar izin flag + tolak flag mentah di slot tampil
        # (flag-rules, vonis Skipper 2026-12-28 20:23), semua tahun.
        _cek_flag_beat(k, b, assets, fails)
        # Batas ukuran troop vs kastil war/micro (troop-rules,
        # vonis Skipper 2026-12-28 20:23).
        _cek_ukuran_troop_beat(k, b, fails, warns,
                               "prolog" in str(m.get("blok") or "").lower())
        _panel_berikut = next(
            (bb["panel"][0] for bb in beats[idx_beat + 1:]
             if isinstance(bb, dict)
             and isinstance(bb.get("panel"), list)
             and bb["panel"]
             and isinstance(bb["panel"][0], dict)), None)
        check_rel_prolog(k, b, m, idx_beat == 0, fails,
                         panel_berikut=_panel_berikut)
        fb = b.get("fallback")
        if not isinstance(fb, int) or isinstance(fb, bool) or fb != 0:
            fails.append(f"{k}: fallback must be integer 0, got {fb!r}")
        dur = b.get("durasi_detik")
        if isinstance(dur, bool) or not isinstance(dur, (int, float)) or not math.isfinite(dur) or dur <= 0:
            fails.append(f"{k}: durasi_detik wajib > 0")
            dur = 0
        imgs = b["gambar"] if isinstance(b.get("gambar"), list) else []
        if b.get("gambar") is not None and not isinstance(b.get("gambar"), list):
            fails.append(f"{k}: gambar must be a list, got {type(b['gambar']).__name__}")
        if len(imgs) > 1 and not b.get("potong_kata"):
            warns.append(f"{k}: multi-image unit without potong_kata [TEST: warns, does not hold gate]")
        if b.get("potong_kata") and not word_in(b["potong_kata"], b.get("vo")):
            warns.append(f"{k}: potong_kata not a word in vo [TEST: warns, does not hold gate]")
        for im in imgs:
            h = im.get("sha256") if isinstance(im, dict) else None
            if h and h in img_hash and not b.get("echo_of"):
                fails.append(f"{k}: duplicate image sha256 also in {img_hash[h]} without echo_of")
            if h: img_hash[h] = k
        # [TEST 2026-12-26 Opus A1/A5/A6] internal-beat contract per efek:
        # mulai (s from beat start), target, redup[] (dimmed, [] = none,
        # explicit), keadaan_akhir; mode derived from jenis, never typed.
        mulai_list = []  # hanya efek TERGAMBAR (kemampuan_renderer)
        mulai_semua = []  # semua efek ber-mulai sah, cek urutan saja
        if b.get("efek") is not None and not isinstance(b.get("efek"), list):
            fails.append(f"{k}: efek must be a list, got {type(b['efek']).__name__}")
        for e in b["efek"] if isinstance(b.get("efek"), list) else []:
            if not isinstance(e, dict):
                warns.append(f"{k}: efek entry not an object [TEST item 22: warns, does not hold gate]")
                continue
            if e.get("jenis") == "api-berdenyut":
                fails.append(f"{k}: efek api-berdenyut declared but "
                             "api dihapus semua termasuk Baghdad "
                             "(shot-rules Prolog, Skipper 2026-12-27) "
                             "— remove it")
            if not word_in(e.get("kata_pemicu", ""), b.get("vo")):
                warns.append(f"{k}: kata_pemicu {e.get('kata_pemicu')!r} not a word/phrase in vo [TEST: warns, does not hold gate]")
            if "[BELUM ADA DI ENGINE]" in str(e.get("jenis", "")):
                (fails if stage == "render" else warns).append(
                    f"{k}: uninstalled effect" + (" cannot enter render" if stage == "render" else " (sheet stage)"))
            mulai = e.get("mulai")
            if not is_num(mulai) or mulai < 0 or (dur and mulai >= dur):
                warns.append(f"{k}: efek {e.get('jenis')!r} mulai {mulai!r} missing/not in [0, durasi_detik) "
                             "[TEST item 22: warns, does not hold gate]")
            elif e.get("jenis") not in MODE_EFEK:
                warns.append(f"{k}: efek {e.get('jenis')!r} jenis unknown; it "
                             "does not fill the empty gap (item 22: only "
                             "known internal beats count)")
                mulai_semua.append(float(mulai))
            else:
                mulai_semua.append(float(mulai))
                if _kemampuan.mengisi_jeda_efek(e.get("jenis")):
                    mulai_list.append(float(mulai))
                elif not _kemampuan.efek_tergambar_di(b, e.get("jenis")):
                    # Opus 2026-12-28 rek.2: renderer sah tidak
                    # membaca efek[]; jangan lolos sebagai pengisi.
                    warns.append(
                        f"{k}: EFEK-TAK-TERGAMBAR efek "
                        f"{e.get('jenis')!r} tidak digambar renderer "
                        "sah (kemampuan_renderer) dan tidak dihitung "
                        "pengisi jeda kosong [TEST Opus 2026-12-28: "
                        "warns, does not hold gate]")
            if not (isinstance(e.get("target"), str) and e["target"].strip()):
                warns.append(f"{k}: efek {e.get('jenis')!r} target missing/empty [TEST item 22: warns, does not hold gate]")
            redup = e.get("redup")
            if not isinstance(redup, list) or not all(isinstance(x, str) and x.strip() for x in redup):
                warns.append(f"{k}: efek {e.get('jenis')!r} redup must be a list of names ([] = nothing dimmed) "
                             "[TEST item 22: warns, does not hold gate]")
            if not (isinstance(e.get("keadaan_akhir"), str) and e["keadaan_akhir"].strip()):
                warns.append(f"{k}: efek {e.get('jenis')!r} keadaan_akhir missing/empty [TEST item 22: warns, does not hold gate]")
            mode = MODE_EFEK.get(e.get("jenis"))
            if mode is None:
                nm_mode += 1
            elif e.get("mode_gerak") is not None and e["mode_gerak"] != mode:
                warns.append(f"{k}: efek {e.get('jenis')!r} mode_gerak {e['mode_gerak']!r} != derived {mode!r} "
                             "(mode is derived from jenis, never typed) [TEST item 22: warns, does not hold gate]")
        if mulai_semua != sorted(mulai_semua):
            warns.append(f"{k}: efek not ordered by mulai {mulai_semua} [TEST item 22: warns, does not hold gate]")
        # [TEST 2026-12-26 Opus A4] visual choice by sentence function
        if b.get("peran") != "rel":
            fungsi = b.get("fungsi_kalimat")
            if fungsi not in FUNGSI_VISUAL:
                nm_fungsi += 1
                warns.append(f"{k}: fungsi_kalimat {fungsi!r} missing/not in {sorted(FUNGSI_VISUAL)} "
                             "[TEST item 24: warns, does not hold gate]")
            else:
                peran_want, keluarga_want, popup_ok = FUNGSI_VISUAL[fungsi]
                keluarga = b.get("keluarga_data")
                if b.get("peran") == "data" and keluarga not in KELUARGA_DATA:
                    warns.append(f"{k}: keluarga_data {keluarga!r} missing/not in {sorted(KELUARGA_DATA)} "
                                 "[TEST item 24: warns, does not hold gate]")
                match = (b.get("peran") == peran_want
                         and (keluarga_want is None or keluarga == keluarga_want)) \
                    or (popup_ok and b.get("peran") == "peta" and bool(b.get("popup")))
                if not match:
                    want = peran_want + (f"/{keluarga_want}" if keluarga_want else "")
                    got = str(b.get("peran")) + (f"/{keluarga}" if keluarga else "")
                    if isinstance(b.get("alasan_visual"), str) and b["alasan_visual"].strip():
                        infos.append(f"{k}: fungsi_kalimat {fungsi} wants {want}, beat is {got}; "
                                     f"alasan_visual recorded [TEST item 24]")
                    else:
                        warns.append(f"{k}: fungsi_kalimat {fungsi} wants {want}, beat is {got}, "
                                     "no alasan_visual [TEST item 24: warns, does not hold gate]")
        tl = b.get("teks_layar")
        if tl is None: tl = []
        if not isinstance(tl, list) or not all(isinstance(x, str) for x in tl):
            warns.append(f"{k}: teks_layar must be list of strings [TEST: warns, does not hold gate]")
        else:
            for t in tl:
                if CODE_RE.search(t):
                    warns.append(f"{k}: production code/status in teks_layar: {t!r} [TEST: warns, does not hold gate]")
        if b.get("peran") == "peta":
            z = b.get("zoom")
            if z is not None and not isinstance(z, dict):
                fails.append(f"{k}: zoom must be an object, got {type(z).__name__}")
                z = {}
            z = z or {}
            if z.get("jenis") in ("region", "tactical"):
                fails.append(f"{k}: zoom.jenis {z['jenis']} superseded; use kontinu/war/micro")
            elif z.get("jenis") not in ZOOM_OK:
                fails.append(f"{k}: map beat without valid zoom.jenis")
            for f in ("dari", "ke", "gerak"):
                if z.get(f) in (None, ""): fails.append(f"{k}: zoom.{f} missing")
            if z.get("gerak") and z["gerak"] not in GERAK:
                fails.append(f"{k}: zoom.gerak {z['gerak']!r} invalid")
            # gerak=tahan: camera holds, no trigger word required
            # (2026-12-26 Opus A2); a declared one must still be in vo.
            if z.get("gerak") != "tahan" and not z.get("kata_pemicu"):
                fails.append(f"{k}: zoom.kata_pemicu missing (only gerak=tahan may omit it)")
            if z.get("kata_pemicu") and not word_in(z["kata_pemicu"], b.get("vo")):
                fails.append(f"{k}: zoom.kata_pemicu not a word/phrase in vo")
            if z.get("gerak") == "tahan" and z.get("dari") != z.get("ke"):
                fails.append(f"{k}: gerak=tahan but zoom dari={z.get('dari')!r} "
                             f"!= ke={z.get('ke')!r}; a hold does not move "
                             "(declare zoom-in/out/pan with kata_pemicu)")
            # [LOCKED environment §1B] named geographic anchor per map beat
            jl = b.get("jangkar_lokasi")
            if not isinstance(jl, dict) or not all(
                    isinstance(jl.get(f), str) and jl[f].strip()
                    for f in ("nama", "jenis", "cara_baca")):
                fails.append(f"{k}: jangkar_lokasi {{nama, jenis, cara_baca}} missing/empty "
                             "on map beat (environment §1B locked: zoom never stops unnamed)")
            else:
                if jl["jenis"] not in JANGKAR_JENIS:
                    fails.append(f"{k}: jangkar_lokasi.jenis {jl['jenis']!r} not in {sorted(JANGKAR_JENIS)} (environment §1B)")
                if jl["cara_baca"] not in CARA_BACA:
                    fails.append(f"{k}: jangkar_lokasi.cara_baca {jl['cara_baca']!r} not in {sorted(CARA_BACA)} (environment §1B)")
                elif jl["jenis"] in JANGKAR_BERLABEL and jl["cara_baca"] != "berlabel":
                    fails.append(f"{k}: jangkar_lokasi {jl['jenis']} is the label/inset itself; cara_baca must be berlabel (environment §1B)")
                nama = jl["nama"].strip()
                if (nama.lower() in ANCHOR_PLACEHOLDER or len(nama) < 2
                        or not any(c.isalpha() for c in nama)):
                    fails.append(f"{k}: jangkar_lokasi.nama {jl['nama']!r} is "
                                 "not a real geographic name (placeholder "
                                 "anchors fail §1B: zoom never stops unnamed)")
                furn_jenis = furniture_jenis(b)
                if jl["cara_baca"] == "berlabel" \
                        and jl["jenis"] in JANGKAR_LABEL:
                    label_kind = JANGKAR_LABEL[jl["jenis"]]
                    label_teks = (b.get("label_baca") or {}).get("teks") \
                        if isinstance(b.get("label_baca"), dict) else None
                    teks_layar = b.get("teks_layar") \
                        if isinstance(b.get("teks_layar"), list) else []
                    if (label_kind not in furn_jenis
                            and label_teks != nama
                            and not any(isinstance(t, str) and nama in t
                                        for t in teks_layar)):
                        fails.append(f"{k}: jangkar_lokasi {jl['jenis']} "
                                     f"{nama!r} cara_baca=berlabel but no "
                                     f"{label_kind} declared in "
                                     "furniture[] (label_baca/teks_layar "
                                     "naming it also counts); a labelled "
                                     "anchor without its label fails §1B")
                if jl["cara_baca"] == "berlabel" \
                        and jl["jenis"] == "garis-pantai":
                    label_teks = (b.get("label_baca") or {}).get("teks") \
                        if isinstance(b.get("label_baca"), dict) else None
                    teks_layar = b.get("teks_layar") \
                        if isinstance(b.get("teks_layar"), list) else []
                    if (label_teks != nama
                            and not any(isinstance(t, str) and nama in t
                                        for t in teks_layar)):
                        fails.append(f"{k}: jangkar_lokasi garis-pantai "
                                     f"{nama!r} cara_baca=berlabel but "
                                     "nothing names it (label_baca/"
                                     "teks_layar); a labelled anchor "
                                     "without its label fails §1B")
                if jl["jenis"] == "inset" and "inset" not in furn_jenis:
                    fails.append(f"{k}: jangkar_lokasi inset anchor but inset "
                                 "not declared in furniture[] as "
                                 "{jenis: inset, sifat: sementara} (§1B/§1A)")
            if not b.get("alasan_zoom"): warns.append(f"{k}: alasan_zoom missing [TEST: warns, does not hold gate]")
            if z.get("jenis") == "war" and b.get("frame_km") not in (350, 350.0):
                fails.append(f"{k}: war frame_km must be 350")
            if z.get("jenis") == "micro" and b.get("frame_km") not in (20, 20.0):
                fails.append(f"{k}: micro frame_km must be 20")
            check_frame_km_dan_landmark(k, b, stage, fails, warns)
            check_environment_overlay(k, b, stage, fails, warns, infos)
            check_furniture(k, b, fails, warns, held, stage)
            panel_refs = [p["base_ref"] for p in b["panel"]
                          if isinstance(p, dict)
                          and isinstance(p.get("base_ref"), str)] \
                if isinstance(b.get("panel"), list) else []
            check_mask_dan_base(k, b, assets, stage, fails, warns, held,
                                list(refs_valid) + panel_refs)
            check_geometri_renderer(k, b, stage, fails, warns, held,
                                    assets,
                                    mode_uji=m.get("mode_uji") is True)
            # [TEST item 22] longest empty gap (head/interior/tail).
            # Hanya titik TERGAMBAR mengisi jeda (kemampuan_renderer,
            # Opus 2026-12-28 + review Sonnet): efek[]/popup
            # tidak-tergambar dan pasukan wujud blok (held, belum
            # digambar renderer sah) tidak jadi titik.
            # pasukan[].mulai tidak dibaca adapter maupun renderer:
            # pasukan hadir sejak frame pertama, jadi bukan
            # informasi baru di detik itu (R-42, 2026-12-29).
            if dur:
                points = sorted(mulai_list) + (
                    gerak_pakai.titik_mulai(b) if gerak_pakai.punya(b)
                    else [])
                if any(isinstance(p_, dict) and is_num(p_.get("mulai"))
                       for p_ in b.get("pasukan") or []):
                    warns.append(f"{k}: PASUKAN-MULAI-TAK-DIBACA "
                                 "pasukan[].mulai tidak dibaca renderer "
                                 "sah dan tidak dihitung pengisi jeda "
                                 "kosong [TEST: warns, does not hold "
                                 "gate]")
                points.sort()
                gaps = [points[0] if points else dur]
                gaps += [y - x for x, y in zip(points, points[1:])]
                if points:
                    gaps.append(dur - points[-1])
                longest = max(gaps)
                gap_records.append((longest, k))
                if longest > 6 and not b.get("alasan_peta_lama"):
                    warns.append(f"{k}: jeda kosong terpanjang {longest:.2f}s (>6s) without alasan_peta_lama "
                                 "[TEST item 22 figure; empty-map principle locked]")
                elif longest > 3:
                    warns.append(f"{k}: jeda kosong terpanjang {longest:.2f}s (>3s) "
                                 "[TEST item 22 figure; empty-map principle locked]")
            frame = (b.get("pusat"), z.get("dari"), z.get("ke"))
            if not b.get("pusat"):
                warns.append(f"{k}: map beat without pusat; same-frame check degraded")
            elif frame == prev_frame:
                warns.append(f"{k}: same map frame two beats running")
            prev_frame = frame
            pop = b.get("popup")
            if pop:
                warns.append(f"{k}: POPUP-TAK-TERGAMBAR popup tidak "
                             "digambar renderer sah "
                             "(kemampuan_renderer) dan tidak dihitung "
                             "pengisi jeda kosong [TEST Opus "
                             "2026-12-28: warns, does not hold gate]")
                if not isinstance(pop, dict) or not pop.get("aset_ref") or not word_in(pop.get("kata_pemicu", ""), b.get("vo")):
                    warns.append(f"{k}: popup should be {{aset_ref, kata_pemicu in vo}} on a map beat [TEST: warns, does not hold gate]")
        else:
            prev_frame = None
            check_furniture(k, b, fails, warns, held, stage)
            if b.get("popup"):
                warns.append(f"{k}: popup only on map beats [TEST propagation: warns, does not hold gate]")
        if b.get("peran") == "still":
            st = b.get("still") if isinstance(b.get("still"), dict) else {}
            # still.status in the beat is a declaration, never evidence:
            # the asset-manifest status of aset_ref decides (checked above).
            if assets is not None and st.get("status"):
                declared = classify_status(st["status"])
                for _ref in refs_valid:
                    if _ref not in assets:
                        continue
                    _e = assets[_ref]
                    actual = classify_status(_e.get("status") if isinstance(_e, dict) else _e)
                    if declared != actual:
                        warns.append(f"{k}: beat-declared still.status {declared!r} ignored; asset manifest says {actual!r} for {_ref!r}")
            if b.get("fullscreen") and st.get("asal_popup") and not b.get("vonis_fullscreen"):
                warns.append(f"{k}: pop-up-origin asset fullscreen without vonis_fullscreen [TEST: warns, does not hold gate]")
        tahun_terakhir = check_deklarasi_warna(
            k, b, stage, fails, warns, tahun_terakhir)
        check_deklarasi_layer(k, b, stage, fails, warns)
        check_model_30s_dan_subtitle(k, b, stage, fails, warns, assets,
                                     held)
        check_fakta_peta(k, b, m, stage, fails, warns, held, assets)
        check_layar_beku(k, b, stage, fails, warns)
        check_lima_vonis_beat(k, b, ep2, stage, fails, warns)
        # Kartu tokoh / family-tree form vocabulary (data-sheets
        # §9/§10 locked forms; lane D2 contract entry).
        ktv = b.get("kartu_tokoh_variasi")
        if ktv is not None:
            if ktv not in KARTU_TOKOH_VARIASI:
                fails.append(f"{k}: kartu_tokoh_variasi {ktv!r} not in "
                             f"{sorted(KARTU_TOKOH_VARIASI)} (data-sheets "
                             "§9: panel-lengkung A / sketsa-sepia B)")
            elif not (b.get("peran") == "data"
                      and b.get("keluarga_data") == "tokoh") \
                    and not b.get("popup"):
                fails.append(f"{k}: kartu_tokoh_variasi on a beat that "
                             "is not data/tokoh (or a map pop-up); the "
                             "card is the Tokoh family (kartu tokoh, data-sheets §9)")
        elif b.get("peran") == "data" and b.get("keluarga_data") == "tokoh":
            warns.append(f"{k}: data/tokoh beat without "
                         "kartu_tokoh_variasi panel-lengkung|sketsa-sepia "
                         "(data-sheets §9 locked variations; form NOT "
                         "MEASURED) [TEST: warns, does not hold gate]")
        ftm = b.get("family_tree_model")
        if ftm is not None:
            if ftm not in FAMILY_TREE_MODEL:
                fails.append(f"{k}: family_tree_model {ftm!r} not in "
                             f"{sorted(FAMILY_TREE_MODEL)} (data-sheets "
                             "§10 five-layer base-parch model)")
            elif not (b.get("peran") == "data"
                      and b.get("keluarga_data") == "relasi"):
                fails.append(f"{k}: family_tree_model on a beat that "
                             "is not data/relasi (data-sheets §10)")
        elif b.get("peran") == "data" and b.get("keluarga_data") == "relasi":
            warns.append(f"{k}: data/relasi beat without "
                         "family_tree_model lima-layer-base-parch "
                         "(data-sheets §10; form NOT MEASURED) "
                         "[TEST: warns, does not hold gate]")
        if b.get("level") in ("region", "tactical"):
            fails.append(f"{k}: legacy level field {b['level']} superseded")
        if b.get("peran") != "peta" and isinstance(b.get("zoom"), dict) and b["zoom"].get("jenis") in ("region", "tactical"):
            fails.append(f"{k}: superseded zoom category on non-map beat")
        for e in b["efek"] if isinstance(b.get("efek"), list) else []:
            if not isinstance(e, dict):
                continue
            data = e.get("data")
            for v in (data.values() if isinstance(data, dict) else [data]):
                if isinstance(v, str) and CODE_RE.search(v):
                    warns.append(f"{k}: production code/status in efek.data: {v!r} [TEST: warns, does not hold gate]")
        if b.get("pasukan") is not None and not isinstance(b.get("pasukan"), list):
            fails.append(f"{k}: pasukan must be a list, got {type(b['pasukan']).__name__}")
        # Gerak peta war/micro (troop-rules "Gerak peta"): satu definisi
        # dengan adapter dan renderer. Waktu kata di sini perkiraan dari
        # kartu subtitle.
        _jadi = b
        if gerak_pakai.punya(b):
            _jadi, _g = gerak_pakai.siapkan(b)
            fails.extend(f"{k}: {g}" for g in _g)
            held.extend(f"{k}: {g}" for g in gerak_pakai.tertahan(b))
        for p in b["pasukan"] if isinstance(b.get("pasukan"), list) else []:
            if not isinstance(p, dict):
                fails.append(f"{k}: pasukan entry must be an object, got {type(p).__name__}")
                continue
            if p.get("mengepung") is True and p is b["pasukan"][0]:
                fails.extend(f"{k}: {g}" for g in troop_pakai.cek_kepung(_jadi))
            if p.get("gerak") is not True and p.get("kontak") is not True \
                    and p.get("mengepung") is not True:
                fails.append(f"{k}: troop party {p.get('pihak')!r} idle+no contact: do not draw/legend")
        for rec in check_lane_a(k, b, stage, fails, warns,
                                held, assets):
            # Banner-CoA-konsistensi [TERKUNCI Skipper 2026-12-28
            # 16:44 WIB] lintas-beat sepanjang episode.
            unit, negara = rec["unit"], rec["negara"]
            if unit is None:
                continue
            tetap = banner_tetap.setdefault(unit, rec)
            if tetap["tanda"] != rec["tanda"]:
                fails.append(f"{k}: unit {unit!r} ganti banner tengah episode {tetap['tanda']} -> {rec['tanda']}; unit dengan bannernya konsisten sepanjang episode (vonis Skipper 2026-12-28 16:44)")
            for lain_unit, lain in banner_tetap.items():
                if lain_unit == unit:
                    continue
                if lain["tanda"] == rec["tanda"]:
                    fails.append(f"{k}: unit {unit!r} dan {lain_unit!r} banner identik; banner harus berbeda antara unit satu dan lainnya (vonis 16:44)")
                if negara is not None and lain["negara"] == negara:
                    if lain["warna"] != rec["warna"]:
                        fails.append(f"{k}: unit {unit!r} dan {lain_unit!r} negara/vassal sama {negara!r} warna bendera beda {lain['warna']!r} vs {rec['warna']!r}; warna bendera sama (vonis 16:44)")
                    if lain["logo"] is not None and lain["logo"] == rec["logo"]:
                        fails.append(f"{k}: unit {unit!r} dan {lain_unit!r} negara/vassal sama {negara!r} logo sama {rec['logo']!r}; logo harus beda (vonis 16:44)")
        kartu = b.get("kartu") if isinstance(b.get("kartu"), dict) else {}
        if kartu.get("varian") == "scroll" and kartu.get("border"):
            if kartu["border"] == prev_scroll_border:
                fails.append(f"{k}: scroll border {kartu['border']!r} "
                             "same as previous scroll; border types "
                             "rotate, never the same two in a row "
                             "(data-sheets scroll locked)")
            prev_scroll_border = kartu["border"]
        if b.get("peran") == "rel":
            if b.get("peta_jenis") not in PERAN - {"rel"}:
                fails.append(f"{k}: rel beat without honest peta_jenis (peta|still|data)")
            if is_num(b.get("hening_detik")) and b["hening_detik"] > 0 and k not in (m.get("jn_hening") if isinstance(m.get("jn_hening"), list) else []):
                fails.append(f"{k}: hening_detik but kode not in jn_hening")
    # --- [TEST 2026-12-25] G-SHOT 15-18: WARN only, never hold gate ---
    nm_label = nm_tahan = nm_lag = nm_zoom_timing = nm_konten = nm_baru = 0
    for idx, b in enumerate(beats):
        k = b.get("kode", "?")
        # 15 join reasons + eye-flow anchor (rel joins are locked, exempt)
        if b.get("peran") != "rel":
            tm = b.get("transisi_masuk") if isinstance(b.get("transisi_masuk"), dict) else {}
            if _kemampuan.transisi_tak_tergambar(b):
                warns.append(f"{k}: TRANSISI-TAK-TERGAMBAR transisi_masuk "
                             f"{tm.get('jenis')!r} jadi potong langsung di "
                             "video (kemampuan_renderer) [TEST: warns, does "
                             "not hold gate]")
            if tm.get("alasan") not in ALASAN_SAMBUNGAN:
                warns.append(f"{k}: transisi_masuk.alasan {tm.get('alasan')!r} not in "
                             f"{sorted(ALASAN_SAMBUNGAN)} [TEST item 15: warns, does not hold gate]")
            jm = b.get("jangkar_mata") if isinstance(b.get("jangkar_mata"), dict) else {}
            dari, ke = str(jm.get("dari", "")), str(jm.get("ke", ""))
            if (("kiri" in dari and "kanan" in ke) or ("kanan" in dari and "kiri" in ke)) \
                    and tm.get("alasan") != "orientasi":
                warns.append(f"{k}: jangkar_mata jumps {dari}->{ke} without orientasi "
                             "[TEST item 15: warns, does not hold gate]")
        # 16 labels: spoken this/next beat, reading floor, no zoom while reading
        lb = b.get("label_baca") if isinstance(b.get("label_baca"), dict) else None
        if not lb:
            nm_label += 1
        if lb:
            teks = str(lb.get("teks", ""))
            nxt = beats[idx + 1].get("vo") if idx + 1 < len(beats) else ""
            if teks and not (word_in(teks, b.get("vo")) or word_in(teks, nxt)):
                warns.append(f"{k}: label_baca.teks {teks!r} not spoken this/next beat "
                             "[TEST item 16: warns, does not hold gate]")
            words = len(teks.split())
            floors = {"beegnyc": words / 3 + 1,
                      "agent-video-editor": max(1.5, words * 0.33 + 0.5)}
            rumus, lantai = lb.get("rumus"), lb.get("lantai_detik")
            if rumus not in RUMUS_BACA or not isinstance(lantai, (int, float)):
                warns.append(f"{k}: label_baca needs rumus in {sorted(RUMUS_BACA)} + lantai_detik "
                             f"(candidate floors beegnyc={floors['beegnyc']:.2f}s, "
                             f"agent-video-editor={floors['agent-video-editor']:.2f}s; never averaged) "
                             "[TEST item 16: warns, does not hold gate]")
            elif abs(lantai - floors[rumus]) > 0.05:
                warns.append(f"{k}: label_baca.lantai_detik {lantai} != {rumus} floor "
                             f"{floors[rumus]:.2f}s for {words} words "
                             "[TEST item 16: warns, does not hold gate]")
            tahan = lb.get("tahan_detik")
            if not isinstance(tahan, (int, float)):
                nm_tahan += 1
            if isinstance(tahan, (int, float)) and isinstance(lantai, (int, float)) and tahan < lantai:
                warns.append(f"{k}: label hold {tahan}s below reading floor {lantai}s "
                             "[TEST item 16: warns, does not hold gate]")
            if "baru" not in lb:
                nm_baru += 1
            if lb.get("baru") is True and b.get("peran") == "peta" \
                    and isinstance(b.get("zoom"), dict) and b["zoom"].get("gerak") in ("zoom-in", "zoom-out", "pan"):
                z_end = b["zoom"].get("selesai_detik")
                l_start = lb.get("mulai_detik")
                if isinstance(z_end, (int, float)) and isinstance(l_start, (int, float)):
                    if l_start < z_end:
                        warns.append(f"{k}: zoom move overlaps new label reading hold "
                                     f"(label starts {l_start}s < zoom ends {z_end}s) "
                                     "[TEST item 16: warns, does not hold gate]")
                else:
                    nm_zoom_timing += 1
        # 17 sync tolerance, one table per kind (2026-12-26 Opus A3):
        # cut [TEST] 0.3-0.8s after VO onset; efek/panel entry
        # [-0.5, +0.6]s of trigger word, content <=1s after entering;
        # still/data keyword lag <=1s [LOCKED still ST-37] FAILs beyond.
        # 05 sync-rules visual-onset target (0-300ms, max 1s) is a
        # different quantity, owned there, not re-measured here.
        cut_lag = b.get("lag_cut_detik")
        if b.get("peran") != "rel":
            if not is_num(cut_lag):
                nm_cut_lag += 1
            elif not 0.3 <= cut_lag <= 0.8:
                warns.append(f"{k}: lag_cut_detik={cut_lag}s outside [0.3, 0.8]s after VO onset "
                             "[TEST item 17 cut row: warns, does not hold gate]")
        beat_lag = b.get("lag_detik")
        if b.get("peran") in ("still", "data"):
            # ST-37 row is the one row for still/data beat lag: <=1s
            # passes, >1s FAILs, missing/non-numeric is NOT MEASURED
            # and HELDs at render (never an INFO pass). The efek/panel
            # [-0.5, +0.6] row does not also judge this beat lag, so a
            # 0.8s still lag passes ST-37 without a contradictory WARN.
            if not is_num(beat_lag):
                msg = (f"{k}: still/data lag_detik {beat_lag!r} missing/"
                       "non-numeric; ST-37 keyword lag NOT MEASURED "
                       "(still ST-37 locked: lag <=1s must be recorded)")
                (held if stage == "render" else warns).append(msg)
            elif beat_lag > 1:
                fails.append(f"{k}: still/data keyword lag {beat_lag}s > 1s (still ST-37 locked, ep2+ ERROR)")
            elif beat_lag < -0.5:
                # ST-37 locks only <=1s; -0.5 is the [TEST] efek row
                # (Opus F-3): HELD render / WARN sheet, not FAIL.
                msg = (f"{k}: still/data keyword lag {beat_lag}s < "
                       "-0.5s; enters before its keyword beyond the "
                       "[TEST] sync lower bound (ST-37 locks <=1s)")
                (held if stage == "render" else warns).append(msg)
            lags = []
        else:
            lags = [("lag_detik", b.get("lag_detik"))]
        for e in b["efek"] if isinstance(b.get("efek"), list) else []:
            if isinstance(e, dict):
                lags.append((f"efek {e.get('jenis')!r} lag_detik", e.get("lag_detik")))
                kl = e.get("konten_lag_detik")
                if not isinstance(kl, (int, float)):
                    nm_konten += 1
                if isinstance(kl, (int, float)) and kl > 1:
                    warns.append(f"{k}: efek {e.get('jenis')!r} content {kl}s after entering (>1s) "
                                 "[TEST item 17: warns, does not hold gate]")
        for name, lag in lags:
            if not isinstance(lag, (int, float)) or isinstance(lag, bool):
                nm_lag += 1
            if isinstance(lag, (int, float)) and not isinstance(lag, bool) and (lag < -0.5 or lag > 0.6):
                warns.append(f"{k}: {name}={lag}s outside [-0.5, +0.6]s of trigger word "
                             "[TEST item 17: warns, does not hold gate]")
    infos.append(f"items 16-17 coverage [TEST]: label_baca missing on {nm_label}/{len(beats)} beats, "
                 f"tahan_detik missing {nm_tahan} (of labelled beats), lag_detik missing {nm_lag} (beat+effect entries), konten_lag_detik missing {nm_konten}, label baru flag missing {nm_baru}, "
                 f"zoom/label timing NOT MEASURED on {nm_zoom_timing} beat(s) "
                 "(need zoom.selesai_detik + label_baca.mulai_detik); "
                 f"pertanyaan_peta {'present' if any(b.get('pertanyaan_peta') for b in beats) else 'NOT MEASURED (absent)'}, "
                 f"grammar_sambungan {'present' if m.get('grammar_sambungan') else 'NOT MEASURED (absent)'}")
    if gap_records:
        longest, lk = max(gap_records)
        infos.append(f"jeda kosong terpanjang [TEST item 22]: {longest:.2f}s on {lk} "
                     f"(measured on {len(gap_records)} map beat(s) from "
                     "TERGAMBAR points only (kemampuan_renderer): efek[] "
                     "dan popup tidak-tergambar tidak mengisi jeda; "
                     "timed acting troops do; "
                     "internal-beat spacing 1.5-3s is the [TEST] figure, reported not gated)")
    infos.append(f"items 22/24/17-cut coverage [TEST]: efek mode NOT MEASURED on {nm_mode} effect(s) "
                 f"(jenis outside derived-mode table), fungsi_kalimat missing/invalid on {nm_fungsi} beat(s), "
                 f"lag_cut_detik missing on {nm_cut_lag} non-rel beat(s)")
    # 18 pacing distribution: reported, never a score/target
    durs = [b["durasi_detik"] for b in beats
            if isinstance(b.get("durasi_detik"), (int, float))
            and not isinstance(b.get("durasi_detik"), bool) and b["durasi_detik"] > 0]
    if durs:
        seen_label, seen_actor, run, run_codes, best, best_codes = set(), set(), 0.0, [], 0.0, []
        for idx, b in enumerate(beats):
            dur = b.get("durasi_detik") if isinstance(b.get("durasi_detik"), (int, float)) else 0
            actors = {p.get("pihak") for p in (b["pasukan"] if isinstance(b.get("pasukan"), list) else []) if isinstance(p, dict) and (
                p.get("wujud") != "blok" or _kemampuan.TROOP_BLOK == "tergambar")}
            label = (b.get("label_baca") or {}).get("teks") if isinstance(b.get("label_baca"), dict) else None
            # Hanya yang tergambar jadi informasi baru (review Opus
            # S2): efek[]/popup tak-tergambar tidak memutus hitungan;
            # blok pasukan hanya saat pihaknya pertama muncul, karena
            # titiknya diam (R-11), kecuali yang ber-`langkah`.
            gambar = [p for p in (b["pasukan"] if isinstance(b.get("pasukan"), list) else [])
                      if isinstance(p, dict) and (
                          p.get("wujud") != "blok" or p.get("langkah"))]
            new_info = (idx == 0 or b.get("peran") != beats[idx - 1].get("peran")
                        or any(isinstance(e, dict) and word_in(e.get("kata_pemicu", ""), b.get("vo"))
                               and _kemampuan.mengisi_jeda_efek(e.get("jenis"))
                               for e in (b["efek"] if isinstance(b.get("efek"), list) else []))
                        or any(p.get("gerak") is True or p.get("kontak") is True for p in gambar)
                        or (b.get("popup") and _kemampuan.FIELD["popup"] == "tergambar")
                        or (label and label not in seen_label)
                        or bool(actors - seen_actor))
            if label: seen_label.add(label)
            seen_actor |= actors
            if new_info:
                # info may land at the very end of this beat, so the
                # gap ending here can reach run+dur (upper bound);
                # residual after it is at most dur, never 0
                if run + dur > best:
                    best, best_codes = run + dur, run_codes + [b.get("kode", "?")]
                run, run_codes = dur, [b.get("kode", "?")]
            else:
                run += dur; run_codes.append(b.get("kode", "?"))
            if run > best: best, best_codes = run, list(run_codes)
        infos.append(f"pacing [TEST item 18]: beats={len(durs)} median={statistics.median(durs):.2f}s "
                     f"longest_hold={max(durs):.2f}s longest_no_new_info_run_upper_bound={best:.2f}s {best_codes} "
                     "(film ASL ~4-5s [Cutting 2011, study, narrative film] labelled reference only; "
                     "no score, no target)")
        if best > 45:
            warns.append(f"pacing: {best:.2f}s without new information {best_codes} flagged for "
                         "Skipper's eye [TEST item 18, beegnyc 18 trial figure: warns, does not hold gate]")
        for i in range(len(beats) - 2):
            trio = beats[i:i + 3]
            td = [b.get("durasi_detik") for b in trio]
            if (len({b.get("peran") for b in trio}) == 1
                    and all(isinstance(d, (int, float)) and d > 0 for d in td)
                    and max(td) <= min(td) * 1.10):
                warns.append(f"pacing: 3 same-role near-equal beats {[b.get('kode') for b in trio]} "
                             f"{td}s monotony candidate [TEST item 18: warns, does not hold gate]")
    fails.extend(cek_tahun_naskah(beats, script_bytes))
    warns.extend(cek_tag_vo(beats))
    baris_wash = ringkas_wash_rencana(beats, fails, warns)
    if baris_wash:
        warns.insert(0, baris_wash)
    orphans = [c for c in wajib if c not in covered]
    if orphans: fails.append(f"orphan VO lines not covered: {orphans}")
    foreign = [c for c in covered if wajib and c not in wajib]
    if foreign: fails.append(f"covered lines not in baris_wajib: {foreign}")
    dup = sorted({c for c in covered if covered.count(c) > 1})
    if dup: warns.append(f"VO lines covered by >1 beat (declare merge/echo): {dup}")
    rel = m.get("rel_checklist") if isinstance(m.get("rel_checklist"), dict) else {}
    for item in ("background", "rel", "script", "still"):
        if rel.get(item) != "pass":
            fails.append(f"rel_checklist.{item} must be pass, got {rel.get(item)!r}")
    for i, b in enumerate(beats):
        if b.get("peran") == "rel" and i + 1 < len(beats) and b.get("peta_jenis") != beats[i+1].get("peran"):
            fails.append(f"{b.get('kode')}: peta_jenis {b.get('peta_jenis')!r} != next beat peran {beats[i+1].get('peran')!r}")
    dest_nonmap = any(b.get("peran") == "rel" and b.get("peta_jenis") in ("still", "data") for b in beats)
    acting = {p.get("pihak") for b in beats
              for p in (b["pasukan"] if isinstance(b.get("pasukan"), list) else [])
              if isinstance(p, dict)
              and (p.get("gerak") is True or p.get("kontak") is True)}
    for party in m["legend"] if isinstance(m.get("legend"), list) else []:
        if party not in acting:
            fails.append(f"legend party {party!r} never acts/makes contact")
    if rel.get("map") == "pass-kowalski-auto" and dest_nonmap:
        # Keputusan Kowalski auto 2027-01-01 atas perintah Skipper
        # langsung final: rel->still diterima, dicatat di plan
        # (kunci_kowalski_auto), bukan vonis mata Skipper.
        if not m.get("kunci_kowalski_auto"):
            fails.append("rel_checklist.map=pass-kowalski-auto without kunci_kowalski_auto record")
    elif rel.get("map") == "pass" and dest_nonmap:
        fails.append("rel_checklist.map=pass but a rel destination is still/data (item-5 conflict hidden)")
    elif rel.get("map") in ("fail", "pending") and rel.get("pending_skipper") is True and dest_nonmap:
        held.append("rel_checklist item 5 PENDING Skipper verdict — HELD, not decided here")
    elif rel.get("map") != "pass":
        fails.append(f"rel_checklist.map {rel.get('map')!r} without pending_skipper record")
    check_hook_janji_aksi(m, beats, warns)
    for nama, kode in still_berulang(beats).items():
        fails.append(f"still {nama} masuk {len(kode)} kali ({', '.join(kode)}): "
                     "satu still sekali per blok; gabungkan beat yang "
                     "berurutan atau pakai visual lain")
    return fails, warns, held, infos

def _sha256_file(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()

def _bukti_deps():
    """Semua modul repo yang dipakai gate (closure import, termasuk
    import di dalam fungsi) + data episode Rel Timeline. Kunci =
    path relatif skill/."""
    ini = pathlib.Path(__file__).resolve()
    akar = ini.parents[4]
    peta = {}
    for p in akar.rglob("*.py"):
        if "tests" not in p.parts:
            peta.setdefault(p.stem, []).append(p)
    hasil, antre = {}, [ini]
    while antre:
        f = antre.pop()
        pohon = ast.parse(f.read_text(encoding="utf-8"))
        for n in ast.walk(pohon):
            if isinstance(n, ast.Import):
                nama = [x.name for x in n.names]
            elif isinstance(n, ast.ImportFrom) and n.module:
                nama = [n.module]
            else:
                continue
            for m in nama:
                for q in peta.get(m.split(".")[0], []):
                    kunci = q.relative_to(akar).as_posix()
                    if q != ini and kunci not in hasil:
                        hasil[kunci] = q
                        antre.append(q)
    for q in sorted((akar / "03-raw-asset" / "rel-timeline"
                     / "creator" / "support" / "data-episode").glob("*.json")):
        hasil[q.relative_to(akar).as_posix()] = q
    return dict(sorted(hasil.items()))

def _cek_input_terikat(bukti, bukti_path, vo_manifest, asset_manifests):
    """Naskah, VO, dan manifest aset yang dicatat bukti wajib masih
    byte yang sama; input yang dipakai pemanggil wajib yang itu."""
    dasar = pathlib.Path(bukti_path).resolve().parent
    jalur = bukti.get("input_path") or {}
    sha_aset = bukti.get("asset_manifest_sha256") or []
    pasangan = [("naskah", jalur.get("script"), bukti.get("script_sha256")),
                ("vo-manifest", jalur.get("vo_manifest"),
                 bukti.get("vo_manifest_sha256"))]
    daftar = jalur.get("asset_manifest") or []
    if not sha_aset or len(daftar) != len(sha_aset):
        return "bukti tidak mengikat manifest aset"
    pasangan += [("manifest aset", p, h) for p, h in zip(daftar, sha_aset)]
    for label, p, h in pasangan:
        if not p or not h:
            return f"bukti tidak mengikat {label}"
        try:
            sekarang = _sha256_file(dasar / p)
        except OSError as e:
            return f"{label} terikat tidak terbaca: {e}"
        if sekarang != h:
            return f"{label} berubah sejak PASS ({p}); re-run the gate"
    try:
        if vo_manifest and _sha256_file(vo_manifest) \
                != bukti.get("vo_manifest_sha256"):
            return "vo-manifest yang dipakai bukan yang lolos gate"
        for p in asset_manifests or []:
            if _sha256_file(p) not in sha_aset:
                return f"manifest aset {p} bukan yang lolos gate"
    except OSError as e:
        return f"input tidak terbaca: {e}"
    return None

def _rel_dari(bukti_path, p):
    if not p:
        return None
    return os.path.relpath(os.path.abspath(p), os.path.dirname(
        os.path.abspath(bukti_path)))

def _blok_norm(v):
    s = str(v or "").strip().upper()
    digits = "".join(c for c in s if c.isdigit())
    return int(digits) if digits else s

def cek_bukti(manifest_path, bukti_path, blok=None,
              vo_manifest=None, asset_manifests=None):
    """Verify a hash-bound G-SHOT PASS proof. -> (ok, message).

    The proof binds the exact manifest bytes and the exact checker
    bytes that passed it at render stage; a proof for another
    manifest, a sheet-stage proof, or a proof issued by a different
    checker version does not authorize render (lane D2)."""
    try:
        bukti = json.loads(pathlib.Path(bukti_path).read_text(encoding="utf-8"))
    except Exception as e:
        return False, f"G-SHOT bukti unreadable: {e}"
    if not isinstance(bukti, dict) or bukti.get("gate") != "G-SHOT" \
            or bukti.get("hasil") != "PASS":
        return False, "G-SHOT bukti is not a PASS proof"
    if bukti.get("stage") != "render":
        return False, (f"G-SHOT bukti stage {bukti.get('stage')!r} is "
                       "not render; a sheet PASS does not authorize render")
    try:
        manifest_sha = _sha256_file(manifest_path)
    except Exception as e:
        return False, f"shot manifest unreadable: {e}"
    if bukti.get("manifest_sha256") != manifest_sha:
        return False, ("G-SHOT bukti manifest_sha256 does not match "
                       "this shot manifest; re-run the gate on the "
                       "manifest being rendered")
    if bukti.get("checker_sha256") != _sha256_file(__file__):
        return False, ("G-SHOT bukti was issued by a different "
                       "shotplan_check.py; re-run the gate")
    if bukti.get("kategori_raw_asset") != kategori_raw_asset():
        return False, ("G-SHOT bukti stale: daftar kategori "
                       "03-raw-asset berubah sejak PASS (folder "
                       "bertambah/berkurang); re-run the gate")
    deps = _bukti_deps()
    tercatat = bukti.get("deps_sha256") or {}
    for dep, path in deps.items():
        if tercatat.get(dep) != _sha256_file(path):
            return False, (f"G-SHOT bukti stale: {dep} changed since "
                           "the PASS; re-run the gate")
    lebih = sorted(set(tercatat) - set(deps))
    if lebih:
        return False, ("G-SHOT bukti stale: modul/data gate hilang "
                       f"sejak PASS {lebih}; re-run the gate")
    galat = _cek_input_terikat(bukti, bukti_path, vo_manifest,
                               asset_manifests)
    if galat:
        return False, f"G-SHOT bukti ditolak: {galat}"
    try:
        manifest = json.loads(pathlib.Path(manifest_path)
                              .read_text(encoding="utf-8"))
    except Exception:
        manifest = {}
    if bukti.get("blok") is not None and manifest.get("blok") is not None \
            and _blok_norm(bukti["blok"]) != _blok_norm(manifest["blok"]):
        return False, ("G-SHOT bukti blok does not match this "
                       "manifest's blok; re-run the gate")
    if blok is not None and _blok_norm(bukti.get("blok")) != _blok_norm(blok):
        return False, (f"G-SHOT bukti is for blok {bukti.get('blok')!r}, "
                       f"not blok {blok!r}; a PASS for another block "
                       "does not authorize this render")
    return True, (f"G-SHOT PASS bukti verified "
                  f"(manifest {manifest_sha[:12]}…, "
                  f"blok={bukti.get('blok')}, beats={bukti.get('beats')}, "
                  "manual items still open)")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--stage", choices=("sheet", "render"), default="render")
    ap.add_argument("--script"); ap.add_argument("--vo-manifest")
    ap.add_argument("--asset-manifest", action="append", default=[])
    ap.add_argument("--plan-lain", action="append", default=[],
                    help="shot plan blok lain, untuk janji antarblok")
    ap.add_argument("--tulis-bukti", default="",
                    help="on render-stage PASS, write hash-bound "
                         "G-SHOT proof JSON here")
    ap.add_argument("--cek-bukti", default="",
                    help="verify a hash-bound G-SHOT PASS proof for "
                         "--manifest and exit (render/preflight step)")
    ap.add_argument("--blok", default="",
                    help="with --cek-bukti: block being rendered; "
                         "bukti must be for this block")
    a = ap.parse_args()
    if a.cek_bukti:
        ok, msg = cek_bukti(a.manifest, a.cek_bukti,
                            blok=a.blok or None)
        print(("PASS " if ok else "FAIL ") + msg)
        return 0 if ok else 1
    try:
        m = json.load(open(a.manifest, encoding="utf-8"))
        script_bytes = open(a.script, "rb").read() if a.script else None
        muat_plan_lain(a.plan_lain)
    except Exception as e:
        print(f"FAIL unreadable manifest/script: {e}")
        return 1
    vo_units = vo_durasi = vo_kata = assets = None
    if a.vo_manifest:
        try:
            vm = json.load(open(a.vo_manifest, encoding="utf-8"))
        except Exception as e:
            print(f"FAIL unreadable vo-manifest: {e}")
            return 1
        if not isinstance(vm, dict):
            print(f"FAIL vo-manifest must be a JSON object, got {type(vm).__name__}")
            return 1
        # Stage-02 real shape: unit[].id_baris + teks_kanon
        # (vo_manifest.py). Legacy units/baris + kode/id read as fallback.
        units = vm.get("unit")
        if isinstance(units, list):
            vo_units = {u.get("id_baris"): u.get("teks_kanon") or "" for u in units if isinstance(u, dict)}
            vo_durasi = {
                u.get("id_baris"): u["durasi_dtk"]
                + (u.get("jeda_sesudah_rancang") or 0)
                for u in units if isinstance(u, dict)
                and is_num(u.get("durasi_dtk"))}
            vo_kata = {u.get("id_baris"): u.get("kata_ts")
                       for u in units if isinstance(u, dict)}
        else:
            units = vm.get("units") or vm.get("baris") or []
            vo_units = {u.get("kode") or u.get("id"): u.get("teks_kanon") or u.get("teks") or "" for u in units if isinstance(u, dict)}
    if a.asset_manifest:
        # Stage-03 real shape: plain list (asset-manifest-contract.md).
        # Repeat --asset-manifest to cite several library manifests;
        # a duplicate ref with a different status class is a FAIL,
        # never a silent overwrite.
        assets = {}
        for path in a.asset_manifest:
            try:
                am = json.load(open(path, encoding="utf-8"))
            except Exception as e:
                print(f"FAIL unreadable asset manifest {path}: {e}")
                return 1
            items, err = load_manifest(am)
            if err:
                print(f"FAIL asset manifest {path}: {err}")
                return 1
            for i in items:
                if not isinstance(i, dict):
                    continue
                for ref in entry_refs(i):
                    if (ref in assets and classify_status(
                            assets[ref].get("status")
                            if isinstance(assets[ref], dict) else assets[ref])
                            != classify_status(i.get("status"))):
                        print(f"FAIL asset ref {ref!r} has conflicting "
                              "status classes across manifests")
                        return 1
                    assets.setdefault(ref, i)  # whole entry: status + jenis_base
    try:
        fails, warns, held, infos = check(m, a.stage, script_bytes, vo_units, assets, vo_durasi, vo_kata)
    except Exception as e:  # wrong-typed input: readable FAIL, no traceback
        print(f"FAIL manifest shape not checkable: {type(e).__name__}: {e}")
        return 1
    beats = m.get("beats") if isinstance(m, dict) and isinstance(m.get("beats"), list) else []
    print(f"examined: beats={len(beats)} "
          f"assets={sum(1 for b in beats if isinstance(b, dict) and b.get('aset_ref'))} "
          f"transitions={sum(1 for b in beats if isinstance(b, dict) and b.get('peran')=='rel')}")
    for i in infos: print(f"INFO {i}")
    for w in warns: print(f"WARN {w}")
    for h in held: print(f"HELD {h}")
    for f in fails: print(f"FAIL {f}")
    if fails:
        print("G-SHOT automatic: FAIL")
        if a.tulis_bukti:
            print("G-SHOT bukti not written: gate did not PASS")
        return 1
    if held:
        print("G-SHOT automatic: HELD (pending verdict / asset gap; manual items open)")
        if a.tulis_bukti:
            print("G-SHOT bukti not written: gate is HELD, not PASS")
        return 2
    print("G-SHOT automatic: PASS (manual items still open)")
    if a.tulis_bukti:
        if a.stage != "render":
            print("G-SHOT bukti not written: proof is render-stage only")
            return 1
        bukti = {
            "gate": "G-SHOT", "hasil": "PASS", "stage": a.stage,
            "manifest_sha256": _sha256_file(a.manifest),
            "checker_sha256": _sha256_file(__file__),
            "script_sha256": _sha256_file(a.script) if a.script else None,
            "vo_manifest_sha256": (_sha256_file(a.vo_manifest)
                                   if a.vo_manifest else None),
            "asset_manifest_sha256": [_sha256_file(x)
                                      for x in a.asset_manifest],
            "input_path": {
                "script": _rel_dari(a.tulis_bukti, a.script),
                "vo_manifest": _rel_dari(a.tulis_bukti, a.vo_manifest),
                "asset_manifest": [_rel_dari(a.tulis_bukti, x)
                                   for x in a.asset_manifest]},
            "beats": len(beats),
            "blok": m.get("blok") if isinstance(m, dict) else None,
            "kategori_raw_asset": kategori_raw_asset(),
            "deps_sha256": {k2: _sha256_file(v2)
                            for k2, v2 in _bukti_deps().items()},
            "manual_items": "open",
        }
        pathlib.Path(a.tulis_bukti).write_text(
            json.dumps(bukti, indent=1) + "\n", encoding="utf-8")
        print(f"G-SHOT bukti written: {a.tulis_bukti} "
              f"(manifest {bukti['manifest_sha256'][:12]}…)")
    return 0

if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
