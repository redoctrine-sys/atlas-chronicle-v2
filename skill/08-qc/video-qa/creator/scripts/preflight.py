#!/usr/bin/env python3
"""preflight.py - gate teks/data TANPA render (P0, 2026-12-18; namespace episode 2026-12-21).

Membaca configs/blokNN.json + data-shot + shot_plan.json + cliopatria.geojson. Tidak merender,
tidak menulis ke engine. Temuan ERROR = exit 2; --strict menaikkan warn jadi exit 2.
Namespace: ep1 = engine-block/{configs,data} (legacy, apa adanya). ep2 default =
engines/atlas-chronicle-1258/engine-block/{configs,data}; episode lain WAJIB
--episode-dir <folder episode> (configs/data di <dir>/engine-block/ atau <dir>/)
atau --configs-dir/--data-dir eksplisit. ep2+ tidak pernah membaca config/
snapshot/data ep1 diam-diam.

Gate:
  shield_kind     shield bukan negara/ibu kota DAN VO tanpa kata pasukan (aturan Skipper: sah bila negara ATAU pasukan)
  shield_pos      shield negara bukan di ibu kota / shield pasukan jauh dari posisi pasukan (Skipper)
  fullscreen      selingan: antarblok/statis 3-4 dtk (statis shot >=12 dtk tanpa gerak), war aksi_cerita <=3 dtk sesudah kontak; total >37/episode (kuota ep1, diagnosis ep2+); fullscreen_kandidat = info shot statis >=12 dtk
  shield_ok       info: jenis tiap shield (negara | pasukan | override)
  shield_non_war  info: shield pasukan di peta non-war
  still_file      panel=still / selingan fullscreen terdaftar tetapi file still tidak ketemu = ERROR
                  (exit 2; panel kosong krem di contact sheet 2026-12-19)
  legend          baris legenda: teks data-sheet/duplikat/baris berlebih = ERROR (exit 2, gate keras
                  2026-12-19, terbukti 0 false-positive di 21 blok); baris basi simbol tak digambar = warn
                  (disaring engine sebelum tampil, 14 baris)
  label_near      polity digambar hanya lewat toleransi +-near_year_tol (belum/tidak berlaku di tahun shot):
                  label disembunyikan engine (style.near_year_tol_label=0); wash tetap digambar
  label_deny      label polity/kota ada di daftar deny (data/label-deny-list.json); status verifikasi dicatat
  wash_near       wash digambar hanya via toleransi (kepemilikan salah di tahun shot) -> butuh keputusan/data Muse
  snapshot_pin    snapshot_year terkunci beda jauh dari chip tahun shot (kilas balik)
  peristiwa_kota  warn ep2+: titik peristiwa bernama kota penting >5 km dari kota itu (Skipper 20:09-20:11 Baghdad dua titik; renderer menempel cincin ke kastil, data tetap diperingatkan)
  level_superseded ERROR ep2+: level region/tactical DIHAPUS sebagai kategori frame (Skipper 2026-12-25 zoom kontinu Vox); shot ep2+ memakai kontinu/war350/micro20, deklarasi region/tactical (termasuk zoom region2000/tactical1000 lama) = ERROR superseded, bukan dituntut lagi
  banner_region   ERROR ep2+
  gerak           ERROR ep2+: data war.gerak (movement, Skipper 2026-12-23 21:35) tidak sah: pihak tanpa sektor/pos_frac, rute tanpa sumber atau tanda schematic, arah masuk Hulagu/Baiju/Kitbuqa terbalik, waktu terbalik/di luar durasi/kata tidak ada di VO, pecah tanpa kontak
  panah_micro     ERROR ep2+: panah micro TERKUNCI gradasi A alpha Skipper 2026-12-22 13:50 "Kunci" (ekor transparan -> kepala pekat, rout terbalik); blok micro ber-arrow wajib deklarasi arrow_tipe (serang|flank|mundur|rout|tembakan) + arrow_style=gradasi-alpha-A
  unit_micro      ERROR ep2+: unit micro TERKUNCI Skipper 2026-12-22 13:45 (blok titik memanjang atas-bawah tegak 0, satu logo unit pojok kanan atas infanteri tanpa, leader shield emblem power di posisi logo unit, TANPA banner, kiri vs kanan map rotate utara menyesuaikan); blok micro ber-banner / leader >1 per pihak / leader+logo_unit bersamaan / gaya logo unit bukan outline / gaya shield leader bukan solid = ERROR (vonis final logo outline Skipper 13:49 'Oke kunci'; panah micro gradasi A terkunci 13:50, gate panah_micro)
  zoom_micro      ERROR ep2+: micro terkunci 20 km (Skipper 2026-12-23 10:33 "Micro ganti 20 km" + 10:34 blok pasukan kecilkan 30%, menggantikan 10 km 2026-12-22 20:32; deklarasi micro 10 lama = ERROR); config war_micro_terkunci zoom_micro_km wajib 20 + blok_pasukan_micro_skala wajib 0.7 (blok 54x132 -> 37,8x92,4 px/1920, logo unit skala 0,85 agar terbaca); di luar toleransi 5% wajib alasan_zoom tertulis
  sungai_micro    ERROR ep2+: sungai micro TERKUNCI gaya Cannae lebar pale blue-grey berlapis tepi arsir KHUSUS micro (Skipper 2026-12-22 16:05 B); config landscape.sungai_micro wajib cannae-* bila war_micro menguncinya, deklarasi sungai_style/sungai_micro shot micro bukan cannae = ERROR; level lain tidak kena gate ini
  base_micro      ERROR ep2+: base micro TERKUNCI map generatif terrain/landscape gaya Cannae sepia (Skipper 2026-12-22 20:25 'Oke kunci. Sekarang aturan untuk micro map adalah map generatif dengan style begitu'); acuan geografi base map kita/map lain/source lain di titik+saat kejadian, representatif tidak presisi, terrain penentu event dijaga, rumput hatch halus, pohon massa wash lembut bukan arsir; moving object code bulat kecil warna wash (bukan massa wash/solid); config landscape.base_micro wajib generatif-* bila war_micro menguncinya, deklarasi base_micro_style/moving_objects shot micro menyimpang = ERROR; khusus micro, level lain tidak kena gate ini
  base_war        ERROR ep2+: base war 350 TERKUNCI map generatif terrain/landscape gaya micro Cannae sepia (Skipper 2026-12-22 20:32 'Oke kunci untuk war map ini'); acuan base map kita/map lain/source lain di titik+saat kejadian, representatif, terrain penentu event dijaga, rumput hatch, pohon wash lembut bukan arsir; moving object code bulat kecil warna wash; inset/legend kondisional war saja sebentar lalu fade, kompas DILARANG di war (world saja §1A); config landscape.base_war wajib generatif-* bila war_micro menguncinya, deklarasi base_war_style/moving_objects/furniture_war shot war menyimpang = ERROR; khusus war
  subtitle_plakat ERROR ep2+: subtitle A TERKUNCI plakat perkamen (Skipper 2026-12-22 21:17 'a ini bagus', font 24px 21:35, box A total lebar +30% 515x71 21:43), dasar y=1029 tanpa timeline (dihapus 21:19, dinaikkan 3 px 22:02); config style.subtitle_terkunci wajib model A + Alegreya 24px/1080p + lebar_box_faktor 1.30 + dasar_y_1080p 1029 + maks 2 baris/42 kar, deklarasi subtitle_style menyimpang = ERROR; B klasik krem outline/C tinta halo tidak dipilih
  frame_furniture ERROR ep2+: border/inset/legend/timeline TERKUNCI geometri (Skipper 2026-12-22 21:26 inset 272) + furniture per zoom §1A [LOCKED 2026-12-26]: inset/legend KONDOSIONAL war/micro saja sebentar sesudah cut lalu fade (bukan permanen, bukan di world/kontinu), kompas world saja lalu fade, scale bar dicabut; config style.frame_furniture_terkunci wajib model geometri itu tanpa sifat permanen, deklarasi frame_style/timeline_bar menyimpang = ERROR
  palet_v4        ERROR ep2+: base map palet v4 §1L [LOCKED Skipper 2026-12-27 15:03] satu resep world+semua zoom kontinu sea hangat (204,195,169); config/shot region_parchment/world_parchment/regrading lama, resep opsi-b, sea biru (172,199,217) = ERROR superseded, bukan dituntut lagi; config v4 tanpa kunci lama itu SAH
  shield_river_floral ERROR ep2+: shield negara terverifikasi/polos + river curve + border legend+inset plakat sama seperti box subtitle radius8 garis ganda sepia (inset region=world 22:24) tanpa floral + kota penting city-pin besar ring emas TERKUNCI (Skipper 2026-12-26, castle disc tanpa ring superseded; floral dibatalkan 22:07); charge hanya terverifikasi entitas+tanggal sumber tercatat, ragu=polos, salib bukan default, sabit bukan Muslim generik, legend tanpa entri Shield, river Chaikin bukan poligon tajam, ring emas city-pin kota penting wajib; config style.shield_river_plakat_terkunci wajib model shield-terverifikasi-polos-river-curve-legend-plakat-subtitle-ring-emas-city-pin (model lama ...-tanpa-ring superseded 2026-12-26, ditolak) + border_pattern plakat-subtitle-radius8-garis-ganda-sepia + inset_border_pattern plakat-subtitle-radius8-garis-ganda-sepia, deklarasi shield_style/river_style/legend_shield/event_ring/legend_border/inset_border menyimpang = ERROR
  label_sea_presisi ERROR ep2+: letak font SEA PRESISI (Skipper 2026-12-22 22:12; river DIBATALKAN 22:24 "Revert untuk river. Untuk sea simpan" -- label sungai kembali anchor tengah busur lama); laut footprint teks+ombak wajib di air bila mask darat ada dan jauh dari pantai, anchor/sumbu data-shot digeser secukupnya, seluruh footprint di area aman border; ukuran font tidak berubah; config style.label_sea_presisi_terkunci wajib model presisi-footprint-di-air-river-anchor-tengah-busur, deklarasi river_label_style selain anchor-tengah-busur / sea_label_style selain presisi-footprint-di-air = ERROR
  judul_atas_region ERROR ep2+: judul atas region TERKUNCI (Skipper 2026-12-22 22:41, diubah 22:49 tambah tahun + 23:02 border divider acanthus referensi atas seperti semula bawah hanya garis di CENTER atas, diubah 23:29-23:30 scale lebih kecil 10% dan diletakkan mengikuti border agar tidak bertumbukan dengan border peta); format Act {babak}. {arc}: {blok} ({tahun}), prolog/epilog Prologue: {blok} ({tahun}) / Epilogue: {blok} ({tahun}), tahun dari data tanggal jujur, skala 0,90 menyeluruh font31 tinggi92 padding81/1080p y62 di bawah tepi dalam border floral atas (~y56) center x960 tepi kanan maks x1528, border divider acanthus simetris sepia-emas di atas seperti semula + bawah hanya garis lurus tanpa border samping/panel persegi, aset sekali generate rakit code, zona judul keep-out label; config style.judul_atas_region_terkunci wajib model act-arc-blok-tahun-divider-acanthus-atas-ditinggikan-garis-bawah-center-skala90-bawah-border skala 0.9 y_1080p 62, deklarasi judul_atas tanpa tahun/teks menyimpang/model skala lama y8 = ERROR
  zoom_kontinu ERROR ep2+: zoom kontinu Vox (Skipper 2026-12-25, region/tactical dihapus) + war 350/micro 20 TERKUNCI; config style.zoom_kontinu_terkunci wajib model zoom-kontinu-war350-micro20 zoom_km war350/micro20; config lama lima_level_terkunci region2000/tactical1000 = ERROR superseded
  regrading_war_micro ERROR ep2+: deklarasi regrading lama (grade per level region/tactical, target coklat 242,215,167) superseded oleh palet v4 §1L; tidak dituntut, deklarasi lama = ERROR
  sea_region ERROR ep2+: sea palet v4 TERKUNCI (Skipper 2026-12-27 15:03 WIB, environment §1L): satu resep world+semua zoom kontinu, sea hangat (204,195,169), inti sungai (194,184,157), ramp darat 6 stop; sea biru lama (172,199,217 opsi B/region-tactical), sea D cream, §1K TEST semuanya SUPERSEDED dan map lamanya dihapus dari repo; masking selection ~land di render_base sebelum garis pantai/label tetap (fill paksa frame jadi DILARANG); config style.sea_palet_v4_terkunci wajib model sea-palet-v4-hangat-terkunci-1L warna sea [204,195,169] semua zoom kontinu/world tanpa level region/tactical, deklarasi sea biru/model lama = ERROR
  castle_micro ERROR ep2+: castle/building micro = DENAH datar tampak atas TERKUNCI bentuk (Skipper 2026-12-22 23:33 'Micro denah castle', meneruskan 20:38 building seperti denah); footprint dinding keliling+menara persegi+gerbang+blok atap/footprint bangunan+jalan+jembatan datar, BUKAN kastel piktorial 3D/menara berdiri; berlaku di zoom micro berapa pun, kunci zoom micro 20 km (Skipper 2026-12-23 10:33 "Micro ganti 20 km" + 10:34 blok pasukan kecilkan 30%); config style.castle_micro_terkunci wajib model denah-datar-tampak-atas-footprint-dinding-menara-persegi-gerbang-blok-atap-jalan zoom_micro_km 20, deklarasi castle_style/building_style micro menyimpang/piktorial = ERROR
  font_legend_inset ERROR ep2+: font legend + inset SAMA Alegreya seperti subtitle, size disesuaikan (Skipper 2026-12-22 22:53); subtitle Regular 24, legend judul Bold 19 label Medium 18, tab inset Bold 15; config style.font_legend_inset_terkunci wajib model alegreya-sama-subtitle-size-disesuaikan, deklarasi legend_font/inset_font bukan Alegreya = ERROR
  camp_region     ERROR ep2+: camp/event kecil hanya war/micro, bukan di zoom kontinu (city-pin besar ring emas kota penting tetap); banner cloth world-theatre/zoom kontinu saja, troop+shield war/micro (environment §1A terkunci 2026-12-26); shield pasukan di micro diperingatkan gate banner_region
  asal_aset       ERROR bila --asal-aset-manifest diberikan: manifest asal-aset frame/bukti ke Skipper divalidasi cek_asal_aset.py (environment §1J; status hanya terkunci/uji cocok MANIFEST, tanpa api) — checker bukan lagi yatim (review Opus 2026-12-27 P1-4)
  gshot_bukti     ERROR ep2+ --final: bukti PASS G-SHOT terikat hash manifest+checker wajib (--gshot-manifest + --gshot-bukti, diverifikasi shotplan_check --cek-bukti); pasangan eksplisit diverifikasi di mode apa pun (lane D2 2026-12-26)
  rail_span       rail.title tidak mencakup tahun shot blok (engine memperbaiki otomatis; hanya info)
  cut_scene_uji   WARN saja (aturan UJI cut/scene vonis Skipper 2026-12-23 11:48 'Ikuti saran opus', bukan kunci final, bukan FAIL keras selama ASR belum jalan): beat_jarak_still_panel >5 dtk/bingkai (hold intim beralasan maks 7), shot_panjang_beat shot >9 dtk <3 beat, beat_pertama >1,5 dtk, panel_mati T3/P3/A3 dinyatakan (panel dihapus Skipper 2026-12-28 18:08, digantikan scroll sepia/kartu tokoh), panel_durasi_min chip 1,5/still 2,5 dtk (durasi min scroll/kartu belum divonis, tidak dikarang), panel_lintas_zoom (melintasi cut bersih boleh), transisi_tactical_war bukan cut-bersih, caption_kilas_balik hilang, peta_diam_peringatan >3 dtk, peta_diam_tanpa_alasan >6 dtk tanpa alasan_peta_diam (batas lama 8 dtk dicabut; timpaan config yang lebih longgar dari 3/6 diabaikan); angka cermin blok aturan_uji_cut_scene config episode, timpa via style.aturan_uji_cut_scene config blok
  prolog          blok 0 = kode P01..P13 (sub-beat P01a dst): baris P tanpa configs/blok00.json = ERROR; data beat dari data_shot config bila berisi beats, lalu <assets>/data-shot/prolog.json, lalu <episode>/data-shot/prolog.json; temuan prolog dilaporkan di bagian sendiri
  beat*           WARN saja (kontrak beat 2026-12-24): beat, beat_peran_peta, beat_inset (P01b boleh tanpa inset), beat_transisi, beat_peta_sama (peta sama dua beat berturut, aturan uji 2026-12-24 12:01), beat_still_tanpa_zoom_lokasi (still penanda tempat tanpa zoom-in lokasi sebelumnya, aturan uji 2026-12-24 12:05), beat_data_sheet_kecil (data sheet detail banyak dipaksa panel kecil, aturan uji 2026-12-24 12:10), beat_kamera_ganda / beat_kamera_lompat / beat_base_zoom / beat_inset_kecil (ATURAN UJI PROLOG 2026-12-24), beat_api (api menyala di beat mana pun = ERROR/FAIL, bukan WARN: api dihapus semua termasuk Baghdad [LOCKED Skipper 2026-12-27]) + gate aturan 2026-12-27 ERROR: crossfade/dissolve FAIL, zoom kontinu frame_km (bukan region->tactical), wash hanya negara VO/area event (non-wash sah), pigmen wash ΔE>=35 dari land/sea v4 + deklarasi_warna.wash wajib (environment §1M [LOCKED 2026-12-27 15:55], gate wash_warna), label power/city/river boleh tampil, inventaris_aset per beat semua kategori, tile prolog world map, environment <=5%, subtitle light, tahun merah saat berganti, landmark/jangkar lokasi, kompas world saja, inset/legend kondisional war/micro, palet v4 sea hangat (204,195,169) tolak sea biru/opsi B, empat gate prolog cacat [LOCKED Skipper 2026-12-27 16:31]: wash_bentuk poligon polity Cliopatria (elips/skematik/lingkaran FAIL), furniture_tunggal chip/subtitle tepat 1, sfx_terpasang, transisi_timing_vo zoom/match-zoom menyatu jendela VO (gate_aturan.py, skema video-qa-rules.md), beat_b1 (pertanyaan dengan dijawab_rencana "Blok N" + alasan_terbuka = info), beat_aset; shot blok bernomor tanpa beats berbentuk kontrak = jalur lama
  qc_pixel        log gate piksel per blok (mapstyle.pixel_qc.nama_log_qc: qc-pixel-blokNN.json, prolog qc-pixel-prolog.json): --final wajib log ada untuk tiap blok yang diperiksa (<assets>/..., atau satu file --qc-pixel <path> yang menang), temuan tingkat error = ERROR, warn = warn, log mode longgar/tanpa penanda ketat (elemen wajib tidak dinyatakan) = ERROR --final; tanpa --final log hanya dibaca bila --qc-pixel diberikan eksplisit (preflight biasa berjalan sebelum render)

Gate keras ep2+ (2026-12-21, sesudah rakit final ep1; ep1 legacy = warn/info
kecuali gate yang sudah keras di ep1): selingan (war aksi_cerita <=3 dtk
sesudah kontak diizinkan; antarblok/statis 3-4 dtk), shield_kind/shield_pos
ERROR, landscape war wajib ada, still war wajib aksi_cerita enum, jeda still
>90 dtk wajib alasan_jeda_still, skema shot plan (episode/babak/blok per shot,
still enum, teks_selingan pembuka blok), label periode anakronis di teks shot
ERROR, subtitle cue >2 baris ERROR. Celah ditutup 2026-12-21 (review Code):
exception gate ep2+ = ERROR (ep1 warn tercatat), blok tanpa config ERROR,
plan kosong ERROR, offset_global_dtk hilang ERROR, selingan pembuka blok
wajib (shot pertama tiap blok still.jenis=selingan + teks_selingan summary+transisi jeda napas, jeda_napas_dtk kosong = warn, terkunci 3 dtk Skipper memilih A klip uji 2 JN4 2026-12-22 menyimpang tanpa alasan_jeda_napas = ERROR; pembeda
jeda napas Skipper 2026-12-21 14:41: quote+judul_babak tampil di selingan antar-babak/antar-blok, tanpa quote/judul_babak = warn
jeda_napas, quote segala bentuk kutip wajib sumber_quote/teks_selingan_sumber), jeda still >45 dtk warn /
>90 dtk wajib alasan_jeda_still; hibrida still/keymap: >90 dtk tanpa peta
(visual_utama=still berurutan) = warn diagnosis tanpa_peta, bukan FAIL;
prinsip inti Skipper 14:45 peta kosong tanpa action tidak boleh lama
(definisi action Skipper 14:49: tanpa pindah lokasi dan tanpa
aktivitas map animation dll = jam peta diam berjalan):
rentang visual_utama=peta tanpa aksi_cerita/aksi_peta dan tanpa still
>3 dtk = warn peta_diam, >6 dtk wajib alasan_peta_diam atau ganti
visual (vonis Skipper 14:47 "Jangan 8s lebih singkat" condong 3 dtk,
disetujui Kowalski; diagnosis/warn bukan FAIL). Panel kata kunci VO: field panel_* sumber
tunggal = data-shot (hanya di shot_plan = ERROR ep2+, engine tidak
membacanya); panel_kata_kunci wajib kata utuh di teks VO + panel_start_dtk +
panel_kata_kunci_dtk (detik kata kunci disebut di dalam shot) dengan
|panel_start_dtk - panel_kata_kunci_dtk| <= 1, selain itu ERROR; belum
diikat sama sekali = warn. kontak_selesai_dtk (data-shot) = detik kontak
war selesai; selingan war tidak boleh mulai sebelumnya. Episode ditebak
dari shot_plan.proyek (1204=ep1) atau --episode N eksplisit.

Jalur renderer sah ep2+ (2026-12-29): --plan plan.json
--segmen-dir seg/ [--beat beat.json] [--gshot-bukti b.json]
membaca plan 04 + deklarasi render, menjalankan qc_frame pada
frame awal/tengah/akhir beat peta. Exit 0 lulus, 2 FAIL, 3 ada
TIDAK DIUKUR (bukan PASS). Mode --assets di bawah tetap untuk
engine v1.

Pakai:
  python tools/preflight.py --assets <ep_assets> [--blocks 1,2,..] [--strict]
         [--episode N] [--episode-dir <folder episode>] [--configs-dir D] [--data-dir D]
         [--overrides <json>] [--deny <json>] [--json out.json] [--md out.md]
         [--final] [--qc-pixel <log.json>]
"""
import argparse, json, os, re, sys
import math as _math

HERE = os.path.dirname(os.path.abspath(__file__))
ENG = os.path.normpath(os.path.join(HERE, '..'))

FS_MIN_S = 12.0   # shot statis minimal untuk selingan (Skipper 18.14)
FS_MAX = 37      # jumlah selingan per episode (Skipper 18.14; kuota ep1, diagnosis ep2+)
FS_COUNT = [0]
EPISODE = [1]    # diisi main() dari --episode / shot_plan.proyek
AKSI_CERITA = {'tembok-jebol', 'kota-jatuh', 'pemimpin-tewas-tertangkap',
               'pasukan-kabur', 'perjanjian-menyerah'}
ALASAN_JEDA = {'war-gerak-rutin', 'napas-sengaja'}
STILL_ENUM = {'panel', 'selingan', 'tidak-ada'}
STILL_TIMES = []  # (offset_global_dtk, kode) kemunculan still panel/selingan
CONFIGS_DIR = [os.path.join(ENG, 'configs')]  # namespace episode; diisi main()
DATA_DIR = [os.path.join(ENG, 'data')]
QUOTE_CHARS = set('\u0022\u201c\u201d\u0027\u2018\u2019\u00ab\u00bb')  # segala bentuk kutip


def sev_ep2():
    """severity gate baru: ERROR ep2+, warn ep1 legacy (ep1 apa adanya)."""
    return 'error' if EPISODE[0] >= 2 else 'warn'
CITY_KM = 40   # toleransi shield negara dari kota/ibu kota (km)
ARMY_KM = 30   # toleransi shield pasukan dari blok pasukan (km)
ARMY_RE = re.compile(
    r"\b(army|armies|troops?|soldiers?|horsemen|cavalry|infantry|knights|fleets?|warriors|garrisons?|"
    r"host of|forces(?!\s+(him|her|them|it|us|you|me)\b)|pasukan)\b", re.I)
WAR_VERB_RE = re.compile(
    r"\b(attack(?:s|ed|ing)?|invad(?:e|es|ed|ing)|invasion|besieg(?:e|es|ed|ing)|siege[sd]?|storm(?:s|ed|ing)?|"
    r"march(?:es|ed|ing)?|conquer(?:s|ed|ing)?|captur(?:e|es|ed|ing)|sack(?:s|ed|ing)?|raid(?:s|ed|ing)?|"
    r"fought|fight(?:s|ing)?|battle[sd]?|defeat(?:s|ed|ing)?|war|crush(?:es|ed|ing)?|"
    r"seiz(?:e|es|ed|ing)|assault(?:s|ed|ing)?|retreat(?:s|ed|ing)?|"
    r"menyerang|serang(?:an)?|mengepung|kepung|menaklukkan|perang|bertempur|merebut)\b", re.I)
sys.path.insert(0, ENG)
sys.path.insert(0, HERE)
try:
    from mapstyle.visual_gate import legend_violations as _legend_violations
    from mapstyle.pixel_qc import baca_log_qc as _baca_log_qc_pixel
    from mapstyle.pixel_qc import (NAMA_LOG_LAMA,
                                   blok_dari_kode as _blok_dari_kode,
                                   nama_log_qc)
    from mapstyle.cut_scene_uji import cek_cut_scene_uji as _cek_cut_scene_uji
except ImportError:
    # Layout repo v2: modul QC bersebelahan di folder ini;
    # cut_scene_uji milik 05-effects dibaca dari rumahnya.
    from visual_gate import legend_violations as _legend_violations
    from pixel_qc import baca_log_qc as _baca_log_qc_pixel
    from pixel_qc import (NAMA_LOG_LAMA, blok_dari_kode as _blok_dari_kode,
                          nama_log_qc)
    _cut_dir = os.path.normpath(os.path.join(
        HERE, '..', '..', '..', '..', '05-video-creator', 'effects',
        'creator', 'scripts'))
    if os.path.isdir(_cut_dir):
        sys.path.insert(0, _cut_dir)
    from cut_scene_uji import cek_cut_scene_uji as _cek_cut_scene_uji
from gate_aturan import cek_beat_aturan as _cek_beat_aturan
sys.path.append(os.path.normpath(os.path.join(  # rumah paket mapstyle (impor malas)
    HERE, '..', '..', '..', '..', '05-video-creator', 'scene', 'creator', 'scripts')))


def _temuan_qc_pixel(path, final, blok=None):
    """Temuan gate piksel dari satu log QC sebagai dict allf
    preflight. Log hilang/rusak/tanpa frame: ERROR bila final, warn
    bila tidak. Temuan tingkat error = ERROR, warn = warn. blok
    (diturunkan preflight) = frame blok lain di log itu ditolak."""
    out = []

    def add(sev, msg):
        out.append(dict(block=blok or 0, shot='*', gate='qc_pixel',
                        severity=sev, msg=msg))
        if blok == 0:
            out[-1]['bagian'] = 'prolog'
    frames, masalah = _baca_log_qc_pixel(path)
    for m in masalah:
        lama = os.path.join(os.path.dirname(path), NAMA_LOG_LAMA)
        if blok is not None and not os.path.exists(path) \
                and os.path.basename(path) != NAMA_LOG_LAMA \
                and os.path.exists(lama):
            m += (' (ada %s bernama lama: tidak dipakai untuk blok ini; '
                  'penulis log harus memakai nama per blok)' % NAMA_LOG_LAMA)
        add('error' if final else 'warn', m)
    if blok is not None:
        asing = sorted({str(fr.get('frame')) for fr in frames
                        if _blok_dari_kode(fr.get('frame')) not in (None, blok)})
        if asing:
            add('error' if final else 'warn',
                'log %s memuat frame blok lain %s (diperiksa blok %d)'
                % (path, asing[:5], blok))
    if not frames and not masalah:
        add('error' if final else 'warn',
            'log QC piksel tanpa frame: %s' % path)
    for fr in frames:
        nama = fr.get('frame') or '?'
        for t in fr.get('temuan') or []:
            add('warn' if t.get('tingkat') == 'warn' else 'error',
                '%s: %s %s' % (nama, t.get('kode'), t.get('pesan')))
        cak = fr.get('cakupan') or {}
        if not cak.get('label_rects') and not cak.get('sungai'):
            add('warn', '%s: cakupan piksel saja (tanpa label_rects/'
                        'sungai renderer); overlap label + sungai putus '
                        'belum diperiksa' % nama)
        if cak.get('ketat') is not True:
            add('error' if final else 'warn',
                '%s: log gate piksel ditulis mode longgar/tanpa '
                'penanda ketat; elemen wajib yang tidak dinyatakan '
                'belum terbukti (lulus palsu ditolak --final)' % nama)
    return out


def _shot_level(s, cfg):
    # Zoom kontinu (Skipper 2026-12-25): region/tactical are deleted
    # frame categories. A declared legacy level is returned as-is so
    # the level_superseded gate can ERROR it by name. Declared
    # zoom.jenis / frame_km (shot-plan contract) win next: war is
    # the locked 350 km frame, micro 20 km. Undeclared derives from
    # camera width with the war frame as the threshold — the old
    # 150 km threshold read a war-350 shot as kontinu and it escaped
    # the war checks (Opus gate review 2026-12-26, lane D2).
    if s.get('level'):
        return s['level']
    _zoom = s.get('zoom') if isinstance(s.get('zoom'), dict) else {}
    if _zoom.get('jenis') in ('kontinu', 'war', 'micro'):
        return _zoom['jenis']
    if s.get('frame_km') in (350, 350.0):
        return 'war'
    if s.get('frame_km') in (20, 20.0):
        return 'micro'
    import math
    r = {**dict(war_max_km=350), **cfg.get('style', {}).get('level_rule', {})}
    w = s['cam'][2] * 111.32 * math.cos(math.radians(s['cam'][1]))
    # 5% tolerance like the micro width gate (Opus F-6): 350.1 km
    # is still the locked war frame, not kontinu.
    return 'war' if w <= r['war_max_km'] * 1.05 else 'kontinu'


# ---- gate beat (kontrak beat 2026-12-24), WARN saja ------------------
RE_PROLOG = re.compile(r'^P\d{1,2}[a-z]?$')
BEAT_VISUAL = ('world', 'still', 'data_sheet', 'pohon')
BEAT_TRANSISI = ('cut', 'cut-ke-gerak', 'zoom-0.8')  # crossfade/dissolve FAIL gate_aturan
# Api dihapus semua termasuk Baghdad [LOCKED Skipper 2026-12-27]:
# tidak ada pengecualian beat; aturan lama V3 satu titik menyala
# (P01a redup/P12 semua menyala) dicabut (review Opus ulang P0-2).
# tabel beat final: P01b (beat pertanyaan pembuka) tanpa inset.
INSET_KECUALI = ('P01b',)
ASET_SAH = ('terkunci', 'terverifikasi', 'verified')


def _blok_baris(r):
    """Nomor blok satu baris plan: B<N>- -> N, kode P -> 0 (prolog),
    selain itu field blok (boleh None)."""
    kode = str(r.get('kode', ''))
    m = re.match(r'B(\d+)-', kode)
    if m:
        return int(m.group(1))
    if RE_PROLOG.match(kode):
        return 0
    return r.get('blok')


def _beat_kontrak(shot):
    """True bila shot punya beats berbentuk kontrak (bukan beats detik
    cut_scene_uji)."""
    b = shot.get('beats')
    return isinstance(b, list) and any(
        isinstance(x, dict) and ('visual' in x or isinstance(x.get('kata'), list))
        for x in b)


def _visual_beat(b):
    v = b.get('visual')
    if isinstance(v, dict):
        v = v.get('jenis')
    return str(v or '').strip().replace('-', '_')


def _daftar(v):
    if v is None or v is False or v == '':
        return []
    return list(v) if isinstance(v, (list, tuple)) else [v]


def _nyala(b):
    """Id api menyala beat, bentuk kontrak (api.nyala) atau L4 (api_nyala)."""
    api = b.get('api') if isinstance(b.get('api'), dict) else {}
    return _daftar(b.get('api_nyala') or api.get('nyala'))


def _cek_kamera_prolog(b, pb, tanpa):
    """[(gate, pesan)] kamera world ber-bingkai (ATURAN UJI PROLOG
    2026-12-24, WARN): satu gerak per beat, gerak menyambung bila tanpa
    transisi, zoom memakai base zoom. Tidak ada ambang angka."""
    kam = b.get('kamera') if isinstance(b.get('kamera'), dict) else {}
    out, bid = [], b.get('id')
    gerak = str(kam.get('gerak') or '').lower().replace('zoom in', 'zoom-in')
    gerak = gerak.replace('zoom out', 'zoom-out')
    if 'zoom-in' in gerak and 'zoom-out' in gerak:
        out.append(('beat_kamera_ganda', '%s: dua gerak zoom berlawanan dalam '
                    'satu beat; satu gerak kamera per transisi' % bid))
    ke, dari = kam.get('bingkai_ke'), kam.get('bingkai_dari')
    lalu = ((pb or {}).get('kamera') or {}).get('bingkai_ke')
    awal = dari or ke
    if tanpa and lalu and awal and list(lalu) != list(awal):
        out.append(('beat_kamera_lompat', '%s: transisi "tanpa" tetapi bingkai '
                    'awal %s bukan bingkai akhir beat sebelumnya %s'
                    % (bid, awal, lalu)))
    if any(x and x[2] > 1 for x in (ke, dari, kam.get('bingkai_contoh'))) \
            and not kam.get('base'):
        out.append(('beat_base_zoom', '%s: zoom tanpa kamera.base (base zoom '
                    '3840); potongan base 1920 tampak lunak' % bid))
    return out


def cek_beat(shots, pertanyaan=None, basis=1, prolog=True):
    """Gate beat: list temuan {shot, gate, severity='warn', msg}.
    Menerima kontrak (visual str, api.nyala, b1, transisi, status_aset)
    dan bentuk data L4 (visual.jenis, api_nyala, transisi_masuk,
    aset.status, pertanyaan dibuka_di/dijawab_di). basis = nomor kata
    pertama (kontrak 1, data L4 0)."""
    out = []

    def add(kode, gate, msg, severity='warn'):
        out.append(dict(shot=kode, gate=gate, severity=severity, msg=msg))

    semua, ids = [], set()
    for s in shots:
        kode = str(s.get('kode') or '?')
        if not str(s.get('vo_ref') or '').strip():
            add(kode, 'beat', '%s: vo_ref hilang' % kode)
        if not str(s.get('vo_sha') or '').strip():
            add(kode, 'beat', '%s: vo_sha hilang' % kode)
        beats = s.get('beats')
        if not isinstance(beats, list) or not beats:
            add(kode, 'beat', '%s: beats kosong/hilang' % kode)
            continue
        n = s.get('n_kata')
        if not isinstance(n, int) or isinstance(n, bool) or n <= 0:
            add(kode, 'beat', '%s: n_kata %r tidak valid' % (kode, n))
            n = None
        rentang = []
        for i, b in enumerate(beats):
            if not isinstance(b, dict):
                add(kode, 'beat', '%s: beat ke-%d bukan objek' % (kode, i + 1))
                continue
            bid = str(b.get('id') or '')
            if not bid:
                bid = '%s#%d' % (kode, i + 1)
                add(kode, 'beat', '%s: beat tanpa id' % bid)
            elif bid in ids:
                add(kode, 'beat', '%s: id beat duplikat' % bid)
            ids.add(bid)
            semua.append((kode, bid, s, b))
            k = b.get('kata')
            if (not isinstance(k, list) or len(k) != 2
                    or not all(isinstance(x, int) and not isinstance(x, bool)
                               for x in k)):
                add(kode, 'beat', '%s: kata %r bukan [awal, akhir]' % (bid, k))
            elif k[0] > k[1]:
                add(kode, 'beat', '%s: kata awal %d > akhir %d' % (bid, k[0], k[1]))
            elif k[0] < basis or (n and k[1] > basis + n - 1):
                add(kode, 'beat', '%s: kata %r di luar %d..%s'
                    % (bid, k, basis, basis + n - 1 if n else '?'))
            else:
                rentang.append((k[0], k[1], bid))
        if n:
            harap = basis
            for a, z, bid in sorted(rentang):
                if a > harap:
                    add(kode, 'beat', '%s: celah kata %d-%d tidak tercakup'
                        % (bid, harap, a - 1))
                elif a < harap:
                    add(kode, 'beat', '%s: tumpang tindih di kata %d' % (bid, a))
                harap = max(harap, z + 1)
            if harap <= basis + n - 1:
                add(kode, 'beat', '%s: celah kata %d-%d tidak tercakup'
                    % (kode, harap, basis + n - 1))

    sebelum = None
    sebelum_beat = None
    tanda_sebelum = None
    for kode, bid, s, b in semua:
        vis = _visual_beat(b)
        if vis not in BEAT_VISUAL:
            add(kode, 'beat', '%s: visual %r di luar %s'
                % (bid, b.get('visual'), list(BEAT_VISUAL)))
        pukulan = bool(b.get('pukulan'))
        inset = bool(b.get('inset'))
        # peran peta
        peran = str(b.get('peran_peta') or '').strip()
        if vis == 'world':
            if not (peran or str(s.get('peran_peta') or '').strip()):
                add(kode, 'beat_peran_peta', '%s: visual world tanpa peran_peta' % bid)
        elif vis in ('still', 'data_sheet', 'pohon') and re.search(
                r'fullscreen|utama', peran, re.I):
            add(kode, 'beat_peran_peta',
                '%s: visual %s tetapi peran_peta %r seolah peta utama' % (bid, vis, peran))
        # inset: sejak catatan Skipper 2026-12-24 12:05 inset hanya
        # data sheet; still fullscreen bersih, penanda tempatnya
        # zoom-in lokasi pada beat sebelumnya (aturan uji).
        kecuali = pukulan or bool(b.get('quote')) or bid in INSET_KECUALI
        if vis == 'data_sheet' and not inset and not kecuali:
            add(kode, 'beat_inset',
                '%s: data_sheet tanpa inset (inset anchor di data sheet)' % bid)
        if vis == 'still' and inset:
            add(kode, 'beat_inset',
                '%s: inset di atas still (kurang oke 12:04; still bersih, '
                'inset hanya data sheet, aturan uji 12:05)' % bid)
        if inset and (pukulan or vis == 'pohon' or b.get('quote')):
            add(kode, 'beat_inset',
                '%s: inset tampil di beat pukulan/pohon/quote (harus hilang)' % bid)
        # transisi
        tr = b.get('transisi') or b.get('transisi_masuk') or {}
        if not isinstance(tr, dict):
            tr = {'jenis': tr}
        jenis = str(tr.get('jenis') or '').strip().replace('0,8', '0.8')
        alasan = str(tr.get('alasan') or '').strip()
        berganti = sebelum is not None and vis != sebelum
        if not jenis:
            if berganti:
                add(kode, 'beat_transisi', '%s: visual berganti %s -> %s tanpa transisi'
                    % (bid, sebelum, vis))
        elif jenis == 'awal' and sebelum is None:
            pass        # beat pertama: tidak ada pendahulu
        elif jenis == 'tanpa':
            if berganti:
                add(kode, 'beat_transisi', '%s: visual berganti %s -> %s tetapi transisi "tanpa"'
                    % (bid, sebelum, vis))
        elif jenis not in BEAT_TRANSISI:
            add(kode, 'beat_transisi', '%s: jenis transisi %r di luar %s'
                % (bid, jenis, list(BEAT_TRANSISI)))
        elif jenis in ('crossfade', 'dissolve', 'fade-through'):
            pass  # ERROR beat_transisi dari gate_aturan di bawah
        elif jenis == 'zoom-0.8':
            pass  # wajib dari_km/ke_km frame_km: gate_aturan
        # aturan uji Skipper 2026-12-24 12:05: still fullscreen
        # penanda tempat wajib didahului zoom-in ke lokasinya.
        if vis == 'still':
            pin = (b.get('inset') or {}).get('pin') \
                if isinstance(b.get('inset'), dict) else None
            tempat = set(_nyala(b))
            if pin:
                tempat.add(pin)
            if b.get('penanda_tempat'):
                tempat |= set(_daftar(b.get('penanda_tempat'))) or {'?'}
            tempat.discard('semua')
            if tempat:
                pb = sebelum_beat or {}
                gerak = str((pb.get('kamera') or {}).get('gerak') or '')
                zoom = (pb.get('isi_bergantian') == 'zoom-in'
                        or 'zoom-in' in gerak or 'zoom in' in gerak)
                ptempat = set(_nyala(pb))
                if not zoom or (ptempat and not tempat & ptempat):
                    add(kode, 'beat_still_tanpa_zoom_lokasi',
                        '%s: still penanda tempat %s tanpa zoom-in lokasi '
                        'pada beat sebelumnya (aturan uji 2026-12-24 12:05)'
                        % (bid, sorted(tempat)))
        if vis == 'world':
            for g_, m_ in _cek_kamera_prolog(
                    b, sebelum_beat if sebelum == 'world' else None,
                    jenis == 'tanpa'):
                add(kode, g_, m_)
        # aturan uji Skipper 2026-12-24 12:10: data sheet boleh
        # fullscreen, acuan jumlah informasi; detail banyak jangan
        # dipaksa panel kecil. Ambang 4 butir = usulan uji.
        if vis == 'data_sheet':
            ds = b.get('data_sheet') if isinstance(b.get('data_sheet'), dict) else {}
            detail = str(b.get('detail') or b.get('jumlah_informasi')
                         or ds.get('detail') or ds.get('jumlah_informasi') or '').lower()
            butir = b.get('butir') or b.get('klaim') or ds.get('butir') or ds.get('klaim')
            n_butir = len(butir) if isinstance(butir, (list, tuple)) else 0
            tampilan = str(b.get('tampilan') or ds.get('tampilan') or '').lower()
            ins_ = b.get('inset') if isinstance(b.get('inset'), dict) else {}
            if tampilan == 'fullscreen' and ins_ and not ins_.get('bingkai'):
                add(kode, 'beat_inset_kecil',
                    '%s: inset data sheet fullscreen memuat seluruh dunia '
                    '(tak terbaca di ponsel, v4); potong ke wilayahnya lewat '
                    'inset.bingkai + inset.ukuran (aturan uji prolog)' % bid)
            if (detail == 'banyak' or n_butir >= 4) and tampilan in ('panel', 'kecil', 'panel-kecil'):
                add(kode, 'beat_data_sheet_kecil',
                    '%s: data sheet detail banyak (%s) dipaksa panel kecil; '
                    'fullscreen ikut jumlah informasi (aturan uji 2026-12-24 12:10)'
                    % (bid, detail or ('%d butir' % n_butir)))
        sebelum = vis
        sebelum_beat = b
        # aturan uji Skipper 2026-12-24 12:01: peta tidak sama dua beat berturut
        tanda = (vis, b.get('isi_bergantian'),
                 (b.get('kamera') or {}).get('gerak'),
                 tuple(_daftar(b.get('api_nyala')))) if vis == 'world' else None
        if tanda and tanda == tanda_sebelum:
            add(kode, 'beat_peta_sama',
                '%s: peta sama dua beat berturut (isi/kamera identik); '
                'ganti isi bergantian still/zoom/wash' % bid)
        tanda_sebelum = tanda
        # Aturan terkunci 2026-12-27 = ERROR, bukan WARN:
        # api/crossfade FAIL, zoom kontinu frame_km, wash hanya
        # negara VO/event (non-wash sah), pigmen wash ΔE>=35
        # dari land/sea v4 §1M, inventaris per beat,
        # tile prolog world map, environment <=5%, subtitle
        # light, tahun merah saat berganti, landmark, kompas
        # world saja, inset/legend kondisional war/micro,
        # palet v4 sea hangat tolak sea biru/opsi B.
        for _gate, _msg in _cek_beat_aturan(
                b, s, plan={'episode': EPISODE[0]}):
            add(kode, _gate, _msg, 'error')
        # aset
        if vis in ('still', 'data_sheet'):
            aset = b.get('aset')
            d = aset if isinstance(aset, dict) else {}
            berkas = aset if isinstance(aset, str) else (d.get('berkas') or d.get('file'))
            status = str(b.get('status_aset') or d.get('status') or '').strip().lower()
            if not berkas:
                add(kode, 'beat_aset', '%s: aset %s kosong (status %r)' % (bid, vis, status or None))
            elif status not in ASET_SAH:
                add(kode, 'beat_aset', '%s: aset %s belum terverifikasi (status %r)'
                    % (bid, berkas, status or None))

    # buku janji B1
    tanya = {}
    # pertanyaan yang memang dibayar di blok lain: wajib menyebut bloknya
    rencana = {q.get('id'): (q['dijawab_rencana'], q['alasan_terbuka'])
               for q in pertanyaan or []
               if re.fullmatch(r'Blok \d+', str(q.get('dijawab_rencana') or ''))
               and str(q.get('alasan_terbuka') or '').strip()}
    for q in pertanyaan or []:
        for kunci, peran in (('dibuka_di', 'buka'), ('dijawab_di', 'jawab')):
            di = q.get(kunci)
            if di is None:
                continue
            if di not in ids:
                add('*', 'beat_b1', '%s: %s %r bukan id beat' % (q.get('id'), kunci, di))
                continue
            tanya.setdefault(di, {}).setdefault(peran, []).append(q.get('id'))
    terbuka = []        # (kunci|True, kode, beat)
    for kode, bid, s, b in semua:
        b1 = b.get('b1') if isinstance(b.get('b1'), dict) else {}
        buka = _daftar(b1.get('buka')) + tanya.get(bid, {}).get('buka', [])
        jawab = _daftar(b1.get('jawab')) + tanya.get(bid, {}).get('jawab', [])
        kaitan = bool(buka or jawab)
        for j in jawab:
            idx = next((i for i, x in enumerate(terbuka)
                        if j is True or x[0] is True or x[0] == j), None)
            if idx is not None:
                terbuka.pop(idx)
            elif j in buka:
                buka.remove(j)      # dibuka dan dijawab di beat sama
            else:
                add(kode, 'beat_b1', '%s: jawab %r tanpa buka sebelumnya' % (bid, j))
        terbuka += [(x, kode, bid) for x in buka]
        if b.get('pukulan') and not kaitan:
            add(kode, 'beat_b1', '%s: pukulan tanpa kaitan janji (b1 buka/jawab kosong)' % bid)
    for x, kode, bid in terbuka:
        if x in rencana:
            add(kode, 'beat_b1', '%s: %s sengaja terbuka, dijawab %s (%s)'
                % (bid, x, *rencana[x]), 'info')
            continue
        add(kode, 'beat_b1', '%s: janji %r dibuka tanpa jawab sampai akhir' % (bid, x))
    return out


def _cfg_path(n):
    return os.path.join(CONFIGS_DIR[0], 'blok%02d.json' % n)


def _episode_dir():
    d = os.path.dirname(os.path.abspath(DATA_DIR[0]))
    return os.path.dirname(d) if os.path.basename(d) == 'engine-block' else d


def run_prolog(assets, deny, over, plan):
    """Blok 0: gate config/engine (bila configs/blok00.json ada) + gate
    beat. Semua temuan ditandai bagian='prolog'."""
    out = []

    def add(shot, gate, sev, msg):
        out.append(dict(block=0, shot=shot, gate=gate, severity=sev, msg=msg))

    cfg = jload(_cfg_path(0)) if os.path.exists(_cfg_path(0)) else None
    rel = ((cfg or {}).get('inputs') or {}).get('data_shot')
    engine, doc, sumber = None, None, None
    if rel and os.path.exists(os.path.join(assets, rel)):
        d = jload(os.path.join(assets, rel))
        if d.get('shots') and any(s.get('cam') for s in d['shots']):
            engine = d
        if any(_beat_kontrak(s) for s in (d.get('shots') or d.get('baris') or [])):
            doc, sumber = d, os.path.join(assets, rel)
    if doc is None:
        for p in (os.path.join(assets, 'data-shot', 'prolog.json'),
                  os.path.join(_episode_dir(), 'data-shot', 'prolog.json')):
            if os.path.exists(p):
                doc, sumber = jload(p), p
                break
    if cfg is not None:
        out += run_block(assets, 0, deny, over, plan,
                         ds=None if engine else {'shots': []})
        if engine is None:
            add('*', 'prolog_data', 'warn',
                'data-shot engine prolog (cam/level per shot) belum ada: gate '
                'per shot render (label/level/zoom/still) belum diperiksa')
    rows = [r for r in plan.get('baris') or [] if RE_PROLOG.match(str(r.get('kode', '')))]
    if doc is None:
        add('*', 'prolog_data', 'error',
            'data beat prolog tidak ada (data_shot config, assets/data-shot/'
            'prolog.json, <episode>/data-shot/prolog.json): prolog tidak boleh '
            'lolos diam-diam')
        return [dict(f, bagian='prolog') for f in out]
    add('*', 'prolog_data', 'info', 'data beat prolog dibaca dari %s' % sumber)
    shots = list(doc.get('baris') or doc.get('shots') or [])
    punya = {str(s.get('kode')) for s in shots}
    punya |= {str(b.get('id')) for s in shots for b in (s.get('beats') or [])
              if isinstance(b, dict)}
    for r in rows:
        k = r['kode']
        if k not in punya and k.rstrip('abcdefghijklmnopqrstuvwxyz') not in punya:
            add(k, 'beat', 'warn', '%s: beats kosong/hilang (baris plan tanpa data beat)' % k)
    l4 = 'nomor_blok' in doc or any(
        'api_nyala' in b or 'transisi_masuk' in b
        for s in shots for b in (s.get('beats') or []) if isinstance(b, dict))
    for t in cek_beat(shots, doc.get('pertanyaan'), basis=0 if l4 else 1):
        add(t['shot'], t['gate'], t['severity'], t['msg'])
    # Label api lama dicabut: api menyala sudah ERROR beat_api di
    # cek_beat tanpa syarat label (api dihapus semua 2026-12-27).
    return [dict(f, bagian='prolog') for f in out]


def jload(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


_CLIO = {}


def load_clio(assets, cfg):
    p = os.path.join(assets, cfg['inputs']['cliopatria'])
    if p in _CLIO:
        return _CLIO[p]
    d = jload(p)
    pol = []
    for ft in d['features']:
        pr = ft['properties']
        if pr.get('Type') != 'POLITY' or pr['Name'].startswith('('):
            continue
        g = ft['geometry']
        polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        xs = [c[0] for poly in polys for c in poly[0]]
        ys = [c[1] for poly in polys for c in poly[0]]
        pol.append((pr['Name'], pr['FromYear'], pr['ToYear'], (min(xs), min(ys), max(xs), max(ys))))
    _CLIO[p] = pol
    return pol


def shot_years(rows, kode, pin):
    """replika block_engine.shot_year: pin, lalu tahun_layar terdekat sebelumnya, lalu sesudahnya, lalu 1200"""
    if pin:
        return pin
    idx = next(i for i, r in enumerate(rows) if r['kode'] == kode)
    for j in range(idx, -1, -1):
        m = re.search(r'\d{4}', rows[j].get('tahun_layar', '') or '')
        if m:
            return int(m.group(0))
    for j in range(idx + 1, len(rows)):
        m = re.search(r'\d{4}', rows[j].get('tahun_layar', '') or '')
        if m:
            return int(m.group(0))
    return 1200


def view_box(cam):
    lon, lat, w = cam
    import math
    h = w * math.cos(math.radians(lat)) * (623.0 / 1120.0)
    return (lon - w / 2 * 1.1, lat - h / 2 * 1.1, lon + w / 2 * 1.1, lat + h / 2 * 1.1)


def intersects(a, b):
    return not (a[2] < b[0] or b[2] < a[0] or a[3] < b[1] or b[3] < a[1])


_KINDS = None


def named_action(name, text):
    """True bila nama tokoh muncul di kalimat VO yang sama dengan kata pasukan/kata kerja perang (Skipper: tokoh tanpa aksi tidak sah)."""
    toks = [t for t in re.split(r"[^\w']+", name.lower()) if len(t) >= 4 and t not in ('khan', 'king', 'emperor', 'sultan', 'count', 'lord', 'of')] or [name.lower()]
    for sent in re.split(r'(?<=[.!?])\s+', text):
        if (ARMY_RE.search(sent) or WAR_VERB_RE.search(sent)) and any(t in sent.lower() for t in toks):
            return True
    return False


def classify_shield(name, text):
    """negara (nama negara/rakyat, data/shield-kinds.json) | pasukan (nama pasukan, atau nama tokoh dalam kalimat VO beraksi perang/pasukan) | tokoh-tak-sah"""
    global _KINDS
    if _KINDS is None:
        _p = os.path.join(DATA_DIR[0], 'shield-kinds.json')
        _KINDS = jload(_p) if os.path.exists(_p) else {'negara': {}, 'pasukan_nama': []}
    if name in _KINDS['negara']:
        return 'negara'
    if name in _KINDS['pasukan_nama'] or named_action(name, text):
        return 'pasukan'
    return 'tokoh-tak-sah'


_LOST = None


def _lost_all_shields():
    global _LOST
    if _LOST is None:
        p_ = os.path.join(DATA_DIR[0], 'shield-removed.json')
        _LOST = {x['shot'] for x in jload(p_)['shots'] if not x['tersisa']} if os.path.exists(p_) else set()
    return _LOST


def run_block(assets, n, deny, over, plan, ds=None):
    cfg = jload(_cfg_path(n))
    if ds is None:
        ds = jload(os.path.join(assets, cfg['inputs']['data_shot']))
    short = cfg['style'].get('short', {})
    tol = cfg['style'].get('near_year_tol', 5)
    tol_label = cfg['style'].get('near_year_tol_label', 0)
    pin = cfg['block'].get('snapshot_year')
    rows = [r for r in plan['baris']
            if (r['kode'].startswith('B%d-' % n) if n
                else RE_PROLOG.match(r['kode']))]
    plan_still = {r['kode']: (r.get('still') or {}).get('file') for r in rows}
    textof = {r['kode']: r.get('teks', '') for r in rows}
    out = []

    def add(kode, gate, sev, msg):
        out.append(dict(block=n, shot=kode, gate=gate, severity=sev, msg=msg))

    # aturan UJI cut/scene (vonis Skipper 2026-12-23 11:48): WARN
    # saja, bukan FAIL keras selama ASR belum jalan. Shot data-shot
    # digabung baris plan (durasi VO + teks); data-shot menang.
    if EPISODE[0] >= 2:
        _rows_by_kode = {r['kode']: r for r in rows}
        _shots_uji = []
        for _s in ds['shots']:
            _gabung = dict(_rows_by_kode.get(_s['kode']) or {})
            _gabung.update(_s)
            if not _gabung.get('teks'):
                _gabung['teks'] = textof.get(_s['kode'], '')
            _shots_uji.append(_gabung)
        # peta diam 3/6 dtk: timpaan config yang melonggarkan diabaikan
        _aturan = dict((cfg.get('style', {}) or {}).get('aturan_uji_cut_scene') or {})
        for _kunci, _maks in (('peta_diam_warn_dtk', 3.0),
                              ('peta_diam_alasan_dtk', 6.0)):
            if _aturan.get(_kunci) is not None and float(_aturan[_kunci]) > _maks:
                add('blok%02d' % n, 'peta_diam', 'warn',
                    'timpaan %s=%s lebih longgar dari %g dtk diabaikan'
                    % (_kunci, _aturan.pop(_kunci), _maks))
        for _t in _cek_cut_scene_uji(_shots_uji, _aturan or None):
            add(_t['shot'], _t['gate'], 'warn', _t['msg'])
        _shots_beat = [_s for _s in ds['shots'] if _beat_kontrak(_s)]
        if n and _shots_beat:
            for _t in cek_beat(_shots_beat, prolog=False):
                add(_t['shot'], _t['gate'], _t['severity'], _t['msg'])
    try:
        clio = load_clio(assets, cfg)
    except OSError as _e:
        # aset cliopatria hilang: ERROR tercatat, gate lain (termasuk
        # warn cut_scene_uji di atas) tetap jalan, tidak dibuang
        # bersama exception run_block.
        clio = []
        add('blok%02d' % n, 'preflight_error', 'error',
            'cliopatria tidak bisa dibaca (%r); gate label/wash '
            'near-year tidak diperiksa blok ini' % (_e,))
    cities = {c[0] for c in cfg['style'].get('cities', [])}
    citypos = [(c[0], c[1], c[2]) for c in cfg['style'].get('cities', [])]

    # subtitle A TERKUNCI plakat perkamen (Skipper 2026-12-22 21:17
    # "a ini bagus"): config tiap blok ep2+ wajib menguncinya, supaya
    # menghapus config tidak meloloskan gaya B/C/band lama diam-diam.
    if EPISODE[0] >= 2:
        _sub = cfg.get('style', {}).get('subtitle_terkunci') or {}
        _sub_ok = (
            _sub.get('on') is True
            and _sub.get('model') in ('A-plakat-perkamen-bawah-tengah', 'A-plakat-perkamen-di-atas-timeline-scroll')
            and _sub.get('font') == 'Alegreya'
            and _sub.get('font_px_1080p') == 24
            and _sub.get('lebar_box_faktor') == 1.3
            and _sub.get('dasar_y_1080p') == 1029
            and _sub.get('maks_baris') == 2
            and _sub.get('maks_karakter_per_baris') == 42
            and not any(str(_sub.get(_k) or '').lower() in
                        ('hitam', 'black') or
                        (isinstance(_sub.get(_k), (list, tuple))
                         and len(_sub.get(_k)) == 3
                         and sum(_sub.get(_k)) / 3.0 < 100)
                        for _k in ('fill', 'box_color', 'plaque_color',
                                   'subtitle_fill')))
        if not _sub_ok:
            add('blok%02d' % n, 'subtitle_plakat', 'error',
                'style.subtitle_terkunci %r: wajib A-plakat-perkamen-bawah-tengah light/subtle (fill hitam dilarang, shot-rules prolog 2026-12-27) (alias lama timeline-scroll diterima transisi), Alegreya 24px/1080p, lebar_box_faktor 1.30 (A total +30%%, box acuan 515x71), dasar_y_1080p 1029 (naik 3px 22:02), maks 2 baris/42 kar (TERKUNCI Skipper 2026-12-22 21:17 a ini bagus, font 24 21:35 menggantikan 40px, box A 21:43; B tiap sisi +30%% tidak dipilih; B klasik krem outline/C tinta halo tidak dipilih)' % (_sub,))

    # frame furniture TERKUNCI (Skipper 2026-12-22 21:26 "Oke lock"):
    # border A sobekan plat buku, inset 272, legend sama inset, tanpa timeline.
    if EPISODE[0] >= 2:
        _ff = cfg.get('style', {}).get('frame_furniture_terkunci') or {}
        _ins = _ff.get('inset') or {}
        if not (_ff.get('on') is True
                and _ff.get('model') == 'sobekan-plat-buku-A-inset272-legend-sama-tanpa-timeline'
                and _ins.get('lebar_px_1080p') == 272 and _ins.get('tinggi_px_1080p') == 154
                and str(_ff.get('sifat_inset_legend') or 'kondisional-war-micro-fade')
                    .lower() not in ('permanen', 'permanent')
                and str(_ff.get('timeline_bar', '')).startswith('tidak ada')):
            add('blok%02d' % n, 'frame_furniture', 'error',
                'style.frame_furniture_terkunci %r: wajib sobekan-plat-buku-A-inset272-legend-sama-tanpa-timeline, inset 272x154, timeline tidak ada, inset/legend kondisional war/micro saja lalu fade bukan permanen (geometri TERKUNCI 2026-12-22, furniture per zoom §1A 2026-12-26)' % (_ff,))

    # Palet base v4 §1L [LOCKED Skipper 2026-12-27 15:03]:
    # world/region parchment + regrading per level lama
    # SUPERSEDED, tidak dituntut lagi (config v4 tanpa kunci lama
    # itu sah); deklarasi lama / resep opsi-b / sea biru di
    # style mana pun = ERROR. Satu resep sea hangat
    # (204,195,169) world + semua zoom kontinu.
    if EPISODE[0] >= 2:
        _style = cfg.get('style', {}) or {}
        for _kunci_lama in ('world_parchment_terkunci',
                            'region_parchment_terkunci',
                            'regrading_war_micro_terkunci'):
            if _style.get(_kunci_lama):
                add('blok%02d' % n, 'palet_v4', 'error',
                    'style.%s %r superseded oleh palet v4 §1L '
                    '(sea hangat 204,195,169 satu resep semua '
                    'zoom); hapus kunci parchment/regrading lama, '
                    'jangan tuntut lagi' % (_kunci_lama,
                                            _style.get(_kunci_lama)))
        _resep_cfg = _style.get('resep_base') or _style.get('base_resep')
        if _resep_cfg and str(_resep_cfg).strip().lower() != 'palet-v4':
            add('blok%02d' % n, 'palet_v4', 'error',
                'style.resep_base %r ditolak; wajib palet-v4 §1L, '
                'opsi-b/sea biru superseded' % (_resep_cfg,))
        def _pindai_opsi_b(obj, jalur='style'):
            if isinstance(obj, dict):
                for _k, _v in obj.items():
                    yield from _pindai_opsi_b(_v, jalur + '.' + str(_k))
            elif isinstance(obj, (list, tuple)):
                if list(obj) == [172, 199, 217]:
                    yield jalur, obj
                else:
                    for _i, _v in enumerate(obj):
                        yield from _pindai_opsi_b(_v, '%s[%d]' % (jalur, _i))
            elif isinstance(obj, str) and re.search(
                    r'opsi[-_ ]?b\b|option[-_ ]?b\b|sea[-_ ]biru',
                    obj, re.I):
                yield jalur, obj
        for _jalur, _nilai in _pindai_opsi_b(_style):
            add('blok%02d' % n, 'palet_v4', 'error',
                '%s %r: sea biru/opsi B superseded oleh palet v4 '
                '§1L sea hangat (204,195,169); map lama dihapus '
                'dari repo' % (_jalur, _nilai))

    # shield/river/legend plakat subtitle + city-pin ring emas TERKUNCI 2026-12-26 (floral dibatalkan 22:07).
    if EPISODE[0] >= 2:
        _sr = (cfg.get('style', {}).get('shield_river_plakat_terkunci') or cfg.get('style', {}).get('shield_river_floral_terkunci')) or {}
        if not (_sr.get('on') is True
                and _sr.get('model') == 'shield-terverifikasi-polos-river-curve-legend-plakat-subtitle-ring-emas-city-pin'
                and _sr.get('border_pattern') == 'plakat-subtitle-radius8-garis-ganda-sepia'
                and _sr.get('inset_border_pattern') == 'plakat-subtitle-radius8-garis-ganda-sepia'):
            add('blok%02d' % n, 'shield_river_floral', 'error',
                'style.shield_river_plakat_terkunci %r: wajib shield-terverifikasi-polos-river-curve-legend-plakat-subtitle-ring-emas-city-pin (model lama tanpa-ring superseded 2026-12-26: city-pin besar ring emas) + border_pattern plakat-subtitle-radius8-garis-ganda-sepia + inset_border_pattern plakat-subtitle-radius8-garis-ganda-sepia (TERKUNCI Skipper 2026-12-22 21:52, floral dibatalkan 22:07, legend sama box subtitle 22:08/22:10, inset sama legend/subtitle 22:24)' % (_sr,))

    # font SEA presisi, river revert (Skipper 2026-12-22 22:24).
    if EPISODE[0] >= 2:
        _lp = cfg.get('style', {}).get('label_sea_presisi_terkunci') or {}
        if not (_lp.get('on') is True
                and _lp.get('model') == 'presisi-footprint-di-air-river-anchor-tengah-busur'):
            add('blok%02d' % n, 'label_sea_presisi', 'error',
                'style.label_sea_presisi_terkunci %r: wajib presisi-footprint-di-air-river-anchor-tengah-busur (TERKUNCI Skipper 2026-12-22 22:12 sea presisi, 22:24 river revert anchor tengah busur lama; laut footprint teks+ombak di air, area aman border, ukuran font tetap)' % (_lp,))


    # Inset/legend kondisional war/micro (§1A): config inset
    # tidak dituntut di zoom kontinu/world; bila dinyatakan,
    # geometri/border plakat dicek dan sifat permanen ditolak.
    if EPISODE[0] >= 2:
        _ri = (cfg.get('style', {}).get('inset_terkunci')
               or cfg.get('style', {}).get('inset_world_terkunci')
               or cfg.get('style', {}).get('region_inset_world_terkunci'))
        if _ri and not (
                _ri.get('on') is True
                and _ri.get('parent') in (None, 'world')
                and _ri.get('legend_lebar_px_1080p') in (None, 272)
                and _ri.get('legend_tinggi_px_1080p') in (None, 112)
                and str(_ri.get('sifat') or 'kondisional').lower()
                    not in ('permanen', 'permanent')
                and _ri.get('border_pattern') in (
                    None, 'plakat-subtitle-radius8-garis-ganda-sepia')):
            add('blok%02d' % n, 'furniture_zoom', 'error',
                'style.inset_terkunci %r: inset/legend kondisional '
                'war/micro saja sebentar lalu fade (§1A), parent '
                'world, legend 272x112 border plakat subtitle; '
                'inset region permanen superseded' % (_ri,))

    # judul atas region babak+arc+nama blok+tahun, border divider acanthus
    # referensi di center (Skipper 22:41, diubah 22:49-22:53).
    if EPISODE[0] >= 2:
        _ja = (cfg.get('style', {}).get('judul_atas_terkunci')
               or cfg.get('style', {}).get('judul_atas_region_terkunci')) or {}
        if not (_ja.get('on') is True
                and _ja.get('model') == 'act-arc-blok-tahun-divider-acanthus-atas-ditinggikan-garis-bawah-center-skala90-bawah-border'
                and _ja.get('format_nama') == 'Act {babak}. {arc}: {blok} ({tahun})'
                and _ja.get('format_prolog_epilog') == 'Prologue: {blok} ({tahun}) / Epilogue: {blok} ({tahun})'
                and _ja.get('skala') == 0.9
                and _ja.get('y_1080p') == 62
                and _ja.get('tinggi_1080p') == 108
                and _ja.get('tinggi_px_1080p') == 108
                and _ja.get('ornamen_tinggi_1080p') == 58
                and _ja.get('tampil_awal_dtk_uji') == 3.0
                and _ja.get('fade_dtk_uji') == 0.5
                and 'tahun_pojok' in _ja):
            add('blok%02d' % n, 'judul_atas_region', 'error',
                'style.judul_atas_region_terkunci %r: wajib act-arc-blok-tahun-divider-acanthus-atas-ditinggikan-garis-bawah-center-skala90-bawah-border format Act {babak}. {arc}: {blok} ({tahun}) prolog/epilog Prologue: {blok} ({tahun}) / Epilogue: {blok} ({tahun}) skala 0.9 y_1080p 62 (TERKUNCI Skipper 2026-12-22 22:41, diubah 22:49 tambah tahun + 23:02 border divider acanthus referensi center atas, diubah 23:06 bawah hanya garis atas seperti semula, diubah 23:29-23:30 scale lebih kecil 10%% di bawah border floral agar tidak bertumbukan, contoh Act 2. Baghdad: The Fall of Baghdad (1258); model skala lama y8 ditolak; judul hanya tampil awal blok lalu fade menyisakan tahun pojok kiri atas, Skipper 2026-12-23 21:06, tampil_awal_dtk_uji 3.0 + fade_dtk_uji 0.5 = UJI belum kunci bukan vonis Skipper)' % (_ja,))
        _dek_ja = ds.get('judul_atas')
        if _dek_ja is not None:
            _teks_wajib = None
            if isinstance(_dek_ja, dict):
                try:
                    if _dek_ja.get('jenis') in ('Prologue', 'Epilogue'):
                        _teks_wajib = '%s: %s (%d)' % (
                            _dek_ja.get('jenis'),
                            str(_dek_ja.get('blok') or '').strip(),
                            int(_dek_ja.get('tahun')))
                    else:
                        _teks_wajib = 'Act %d. %s: %s (%d)' % (
                            int(_dek_ja.get('babak')),
                            str(_dek_ja.get('arc') or '').strip(),
                            str(_dek_ja.get('blok') or '').strip(),
                            int(_dek_ja.get('tahun')))
                except Exception:
                    _teks_wajib = None
            if (not _teks_wajib
                    or (_dek_ja.get('jenis') not in ('Prologue', 'Epilogue')
                        and not str(_dek_ja.get('arc') or '').strip())
                    or not str(_dek_ja.get('blok') or '').strip()
                    or _dek_ja.get('teks') != _teks_wajib):
                add('blok%02d' % n, 'judul_atas_region', 'error',
                    'judul_atas %r: wajib {babak, arc, blok, tahun, teks} teks persis Act {babak}. {arc}: {blok} ({tahun}) atau {jenis: Prologue|Epilogue, blok, tahun, teks} teks persis Prologue: {blok} ({tahun}) / Epilogue: {blok} ({tahun}) (TERKUNCI Skipper 2026-12-22 22:41, tahun 22:49, prolog/epilog dicatat 23:29-23:30)' % (_dek_ja,))
        # zoom kontinu + war350/micro20 (Skipper 2026-12-25 region/
        # tactical dihapus; micro 20 Skipper 2026-12-23 10:33).
        # Legacy lima_level config is superseded, never demanded.
        _ll = cfg.get('style', {}).get('lima_level_terkunci')
        if _ll:
            add('blok%02d' % n, 'zoom_kontinu', 'error',
                'style.lima_level_terkunci %r superseded: region2000/tactical1000 dihapus (zoom kontinu Skipper 2026-12-25); pakai style.zoom_kontinu_terkunci model zoom-kontinu-war350-micro20' % (_ll,))
        _zk = cfg.get('style', {}).get('zoom_kontinu_terkunci') or {}
        if not (_zk.get('on') is True
                and _zk.get('model') == 'zoom-kontinu-war350-micro20'
                and (_zk.get('zoom_km') or {}) == {'war': 350, 'micro': 20}):
            add('blok%02d' % n, 'zoom_kontinu', 'error',
                'style.zoom_kontinu_terkunci %r: wajib zoom-kontinu-war350-micro20 zoom war350/micro20 (zoom kontinu Skipper 2026-12-25; war 350/micro 20 terkunci; micro10 lama ditolak)' % (_zk,))
        # sea palet v4 satu resep semua zoom [LOCKED Skipper
        # 2026-12-27 15:03, environment §1L]; sea biru lama ditolak.
        # Nama field warna_sea_kontinu/world/region (warisan)
        # diterima asal nilainya sea hangat v4; level
        # region/tactical ditolak sebagai kategori.
        _sr = (cfg.get('style', {}).get('sea_palet_v4_terkunci')
               or cfg.get('style', {}).get('sea_zoom_kontinu_terkunci')
               or cfg.get('style', {}).get('sea_region_terkunci')) or {}
        _warna_sea = [_sr.get(_k) for _k in
                      ('warna_sea', 'warna_sea_kontinu',
                       'warna_sea_world', 'warna_sea_region',
                       'target_sea_world', 'target_sea')
                      if _sr.get(_k) is not None]
        _level_sea = _sr.get('level') or _sr.get('level_world') or []
        if not (_sr.get('on') is True
                and _sr.get('model') == 'sea-palet-v4-hangat-terkunci-1L'
                and _warna_sea
                and all(list(_w) == [204, 195, 169] for _w in _warna_sea)
                and _sr.get('opacity_wash') in (None, 0.98)
                and not ({'region', 'tactical'} & set(_level_sea))
                and _sr.get('inset_world_kebiruan') in (False, None)
                and _sr.get('inset_region_kebiruan') in (False, None)
                and _sr.get('world_border_oval') in (
                    None, 'tidak-ada-laut-menyatu-satu-sampai-tepi-frame')):
            add('blok%02d' % n, 'sea_region', 'error',
                'style.sea_palet_v4_terkunci %r: wajib model '
                'sea-palet-v4-hangat-terkunci-1L warna sea '
                '[204,195,169] di semua zoom kontinu/world, tanpa '
                'level region/tactical, tidak kebiruan (TERKUNCI '
                'Skipper 2026-12-27 15:03 environment §1L palet '
                'v4; sea biru 172,199,217/opsi B/sea D superseded)'
                % (_sr,))
        # castle micro denah datar (Skipper 23:33), zoom micro 20 (2026-12-23 10:33)
        _cm = cfg.get('style', {}).get('castle_micro_terkunci') or {}
        if not (_cm.get('on') is True
                and _cm.get('model') == 'denah-datar-tampak-atas-footprint-dinding-menara-persegi-gerbang-blok-atap-jalan'
                and _cm.get('zoom_micro_km') == 20):
            add('blok%02d' % n, 'castle_micro', 'error',
                'style.castle_micro_terkunci %r: wajib denah-datar-tampak-atas-footprint-dinding-menara-persegi-gerbang-blok-atap-jalan zoom_micro_km 20 (TERKUNCI bentuk Skipper 2026-12-22 23:33 Micro denah castle; zoom micro 20 Skipper 2026-12-23 10:33 "Micro ganti 20 km" + 10:34 blok pasukan kecilkan 30%%, zoom 10 lama ditolak)' % (_cm,))
        # micro 20 km + blok pasukan skala 0,70 (Skipper 2026-12-23
        # 10:33/10:34): deklarasi lama zoom 10 / skala bukan 0,70 ERROR
        _wm_cfg = cfg.get('style', {}).get('war_micro_terkunci') or {}
        if not (_wm_cfg.get('zoom_micro_km') == 20
                and _wm_cfg.get('blok_pasukan_micro_skala') == 0.7):
            add('blok%02d' % n, 'zoom_micro', 'error',
                'style.war_micro_terkunci zoom_micro_km=%r blok_pasukan_micro_skala=%r: wajib 20 + 0.7 (TERKUNCI Skipper 2026-12-23 10:33 "Micro ganti 20 km" + 10:34 blok pasukan kecilkan 30%%; micro 10 km lama ditolak, blok pasukan micro 30%% lebih kecil 54x132 -> 37,8x92,4 px/1920 logo skala 0,85)'
                % (_wm_cfg.get('zoom_micro_km'),
                   _wm_cfg.get('blok_pasukan_micro_skala')))
        # font legend+inset sama Alegreya seperti subtitle (22:53)
        _fl = cfg.get('style', {}).get('font_legend_inset_terkunci') or {}
        if not (_fl.get('on') is True
                and _fl.get('model') == 'alegreya-sama-subtitle-size-disesuaikan'
                and _fl.get('font_family') == 'Alegreya'):
            add('blok%02d' % n, 'font_legend_inset', 'error',
                'style.font_legend_inset_terkunci %r: wajib alegreya-sama-subtitle-size-disesuaikan font_family Alegreya (TERKUNCI Skipper 2026-12-22 22:53 font legend+inset samakan subtitle sizenya sesuaikan: legend Bold19/Medium18, tab inset Bold15, subtitle Regular24)' % (_fl,))

    for _si, s in enumerate(ds['shots']):
        k = s['kode']
        txt = textof.get(k, '')
        yr = int(float(s['year_dec'])) if s.get('year_dec') else (shot_years(rows, k, pin) if rows else (pin or 1200))
        lvl = s.get('level') or 'kontinu'
        sh = s.get('shields') or []
        # shield: sah bila mewakili NEGARA/ibu kota ATAU PASUKAN (kata pasukan di kalimat VO)
        if sh:
            ov = over.get('shield_ok', {}).get(k)
            army = bool(ARMY_RE.search(txt) or WAR_VERB_RE.search(txt))   # kata pasukan ATAU kata kerja serang/perang (Skipper: 'Philip menyerang John')
            kinds = [classify_shield(x[0], txt) for x in sh]
            import math
            def dkm(a, b, c, d):
                return math.hypot((a - c) * 111.32 * math.cos(math.radians((b + d) / 2)), (b - d) * 110.57)
            wb = [(b_.get('lon'), b_.get('lat')) for b_ in ((s.get('war') or {}).get('blocks') or []) if b_.get('lon') is not None]
            pinpos = {str(p_[0]).lower(): (p_[1], p_[2]) for p_ in (s.get('pins') or [])}
            for x, kd in zip(sh, kinds):
                if kd == 'negara':   # aturan Skipper: shield negara hanya di ibu kota
                    cap = (_KINDS or {}).get('negara', {}).get(x[0])   # ibu kota dari data/shield-kinds.json
                    near = (dkm(x[1], x[2], cap[0], cap[1]), cap[2]) if cap else (1e9, 'tanpa ibu kota pasti')
                    pp = pinpos.get(str(x[0]).lower())
                    ok_pos = near[0] <= CITY_KM or (pp and dkm(x[1], x[2], pp[0], pp[1]) <= CITY_KM)
                    if not ok_pos and not over.get('shield_pos_ok', {}).get(k):
                        add(k, 'shield_pos', 'error', 'shield negara "%s" tidak di ibu kota/kota (ibu kota: %s, %.0f km, batas %d km)' % (x[0], near[1], near[0], CITY_KM))
                elif kd == 'pasukan' and wb:   # shield pasukan mengikuti posisi pasukan
                    d_ = min(dkm(x[1], x[2], lo, la) for lo, la in wb)
                    lim_ = min(ARMY_KM, 0.12 * s['cam'][2] * 111.32 * math.cos(math.radians(s['cam'][1])))   # <=12% lebar bingkai (zoom war lebar ~40 km)
                    if d_ > lim_ and not over.get('shield_pos_ok', {}).get(k):
                        add(k, 'shield_pos', 'error', 'shield pasukan "%s" %.1f km dari blok pasukan terdekat (batas %.1f km)' % (x[0], d_, lim_))
                elif kd == 'pasukan':
                    add(k, 'shield_pos', 'info', 'shield pasukan "%s": posisi pasukan tidak ada di data (bukan shot war), tidak bisa dicek' % x[0])
                if kd == 'tokoh-tak-sah' and not ov:
                    add(k, 'shield_kind', 'error', 'shield tokoh "%s" tidak sah (bukan negara, VO tanpa pasukan/aksi perang): "%s"' % (x[0], txt[:90]))
                else:
                    add(k, 'shield_ok', 'info', 'shield "%s" = %s%s' % (x[0], kd, ' (override)' if ov and kd == 'tokoh-tak-sah' else ''))
            if s.get('level') != 'war' and not over.get('shield_nonwar_ok', {}).get(k) and 'pasukan' in kinds:
                add(k, 'shield_non_war', 'info', 'shield pasukan di peta %s: %s' % (lvl, ', '.join(x[0] for x in sh)))
        # selingan fullscreen (Skipper 2026-12-18 18.14): transisi antarblok (start 0) atau statis >= 12 dtk; 3-4 dtk; maks 37 per episode
        r_ = next((r for r in rows if r['kode'] == k), None)
        if EPISODE[0] >= 2:
            _dek_sub = s.get('subtitle_style') or (r_ or {}).get('subtitle_style')
            if _dek_sub and ('hitam' in str(_dek_sub).lower()
                             or 'black' in str(_dek_sub).lower()):
                add(k, 'subtitle_light', 'error',
                    'subtitle_style %r fill hitam dilarang; box '
                    'subtitle light/subtle (shot-rules prolog '
                    '2026-12-27)' % (_dek_sub,))
            elif _dek_sub and _dek_sub not in ('A-plakat-perkamen-bawah-tengah', 'A-plakat-perkamen-di-atas-timeline-scroll', 'A-plakat-perkamen-light'):
                add(k, 'subtitle_plakat', 'error',
                    'subtitle_style %r: wajib A-plakat-perkamen-bawah-tengah (TERKUNCI Skipper 2026-12-22 21:17; B/C tidak dipilih)' % (_dek_sub,))
            _dek_ff = s.get('frame_style') or (r_ or {}).get('frame_style')
            if _dek_ff and _dek_ff != 'sobekan-plat-buku-A-inset272-legend-sama-tanpa-timeline':
                add(k, 'frame_furniture', 'error',
                    'frame_style %r: wajib sobekan-plat-buku-A-inset272-legend-sama-tanpa-timeline (TERKUNCI Skipper 2026-12-22 21:26)' % (_dek_ff,))
            if s.get('timeline_bar') or (r_ or {}).get('timeline_bar'):
                add(k, 'frame_furniture', 'error',
                    'timeline_bar digambar: timeline bar dihapus TERKUNCI Skipper 2026-12-22 21:19/21:26')
            for _fld, _wajib in (('shield_style', 'terverifikasi-polos'),
                                 ('river_style', 'curve-chaikin'),
                                 ('legend_shield', 'tidak ada'),
                                 ('event_ring', 'emas'),  # city-pin besar ring emas LOCKED 2026-12-26; castle disc tanpa ring superseded
                                 ('legend_border', 'plakat-subtitle-radius8-garis-ganda-sepia'),
                                 ('inset_border', 'plakat-subtitle-radius8-garis-ganda-sepia')):
                _dek = s.get(_fld) or (r_ or {}).get(_fld)
                if _dek and not str(_dek).startswith(_wajib):
                    add(k, 'shield_river_floral', 'error',
                        '%s %r: wajib %s (TERKUNCI Skipper 2026-12-22 21:52, floral dibatalkan 22:07, legend sama box subtitle 22:08/22:10, inset sama 22:24)' % (_fld, _dek, _wajib))
            for _fld, _wajib in (('river_label_style', 'anchor-tengah-busur'),
                                 ('sea_label_style', 'presisi-footprint-di-air')):
                _dek = s.get(_fld) or (r_ or {}).get(_fld)
                if _dek and not str(_dek).startswith(_wajib):
                    add(k, 'label_sea_presisi', 'error',
                        '%s %r: wajib %s (TERKUNCI Skipper 2026-12-22 22:12 sea, 22:24 river revert)' % (_fld, _dek, _wajib))
            _dek_ri = s.get('region_inset') or (r_ or {}).get('region_inset')
            _dek_rl = s.get('region_legend_lebar_px') or (r_ or {}).get('region_legend_lebar_px')
            if _dek_rl and int(_dek_rl) != 272:
                add(k, 'furniture_zoom', 'error',
                    'legend_lebar_px %r: wajib 272 persis inset (TERKUNCI koreksi Skipper 2026-12-22 22:34 bukan sampingnya, 304 dibatalkan)' % (_dek_rl,))
            _dek_rt = s.get('region_legend_tinggi_px') or (r_ or {}).get('region_legend_tinggi_px')
            if _dek_rt and int(_dek_rt) != 112:
                add(k, 'furniture_zoom', 'error',
                    'legend_tinggi_px %r: wajib 112 ke bawah (TERKUNCI koreksi Skipper 2026-12-22 22:34, tinggi lama 100 digantikan)' % (_dek_rt,))
            if _dek_ri and _shot_level(s, cfg) not in ('war', 'micro'):
                add(k, 'furniture_zoom', 'error',
                    'region_inset %r di zoom kontinu/world: inset '
                    'kondisional war/micro saja sebentar lalu fade '
                    '(§1A), inset region permanen superseded'
                    % (_dek_ri,))
            _dek_judul = s.get('judul_atas') or (r_ or {}).get('judul_atas')
            if _dek_judul is not None:
                _tw = None
                if isinstance(_dek_judul, dict):
                    try:
                        if _dek_judul.get('jenis') in ('Prologue', 'Epilogue'):
                            _tw = '%s: %s (%d)' % (
                                _dek_judul.get('jenis'),
                                str(_dek_judul.get('blok') or '').strip(),
                                int(_dek_judul.get('tahun')))
                        else:
                            _tw = 'Act %d. %s: %s (%d)' % (
                                int(_dek_judul.get('babak')),
                                str(_dek_judul.get('arc') or '').strip(),
                                str(_dek_judul.get('blok') or '').strip(),
                                int(_dek_judul.get('tahun')))
                    except Exception:
                        _tw = None
                if (not _tw
                        or (_dek_judul.get('jenis') not in ('Prologue', 'Epilogue')
                            and not str(_dek_judul.get('arc') or '').strip())
                        or not str(_dek_judul.get('blok') or '').strip()
                        or _dek_judul.get('teks') != _tw):
                    add(k, 'judul_atas_region', 'error',
                        'judul_atas %r: wajib teks persis Act {babak}. {arc}: {blok} ({tahun}) atau Prologue: {blok} ({tahun}) / Epilogue: {blok} ({tahun}) (TERKUNCI Skipper 2026-12-22 22:41, tahun 22:49, prolog/epilog dicatat 23:29-23:30)' % (_dek_judul,))
            for _fk in ('legend_font', 'inset_font'):
                _fv = s.get(_fk) or (r_ or {}).get(_fk)
                if _fv and str(_fv).strip().lower() != 'alegreya':
                    add(k, 'font_legend_inset', 'error',
                        '%s %r: wajib Alegreya sama seperti subtitle (TERKUNCI Skipper 2026-12-22 22:53, size disesuaikan)' % (_fk, _fv))
            # Deklarasi base lama superseded palet v4 §1L:
            # region/world parchment, regrading per level,
            # touchup opsi D, sea biru/opsi B ditolak; deklarasi
            # palet-v4 / sea hangat (204,195,169) sah.
            for _fld_lama in ('region_style', 'world_style',
                              'map_grade_style', 'touchup_land_sea',
                              'touchup_world_style'):
                _dek_lama = s.get(_fld_lama) or (r_ or {}).get(_fld_lama)
                if _dek_lama and str(_dek_lama).strip().lower() not in (
                        'palet-v4', 'sea-palet-v4-hangat-terkunci-1l',
                        'tidak-ada'):
                    add(k, 'palet_v4', 'error',
                        '%s %r superseded oleh palet v4 §1L sea '
                        'hangat (204,195,169) satu resep semua '
                        'zoom; parchment/regrading/touchup lama '
                        'tidak dituntut lagi' % (_fld_lama, _dek_lama))
            _dek_resep = s.get('resep_base') or (r_ or {}).get('resep_base')
            if _dek_resep and str(_dek_resep).strip().lower() != 'palet-v4':
                add(k, 'palet_v4', 'error',
                    'resep_base %r ditolak; wajib palet-v4 §1L, '
                    'opsi-b/sea biru superseded' % (_dek_resep,))
            _dek_cok = s.get('coklat_rgb') or (r_ or {}).get('coklat_rgb')
            if _dek_cok:
                # target palet v4: sea hangat §1L; land ramp v4
                # tengah (238,208,157). Target lama 242,215,167
                # untuk sea/land region-tactical superseded.
                _range_cok = {'sea': [204, 195, 169],
                              'sea_world': [204, 195, 169],
                              'sea_kontinu': [204, 195, 169],
                              'land': [238, 208, 157],
                              'land_kontinu': [238, 208, 157],
                              'land_world': [238, 208, 157],
                              'land_war': [242, 215, 167],
                              'land_micro': [245, 218, 170]}
                for _bagian, _rgb in _dek_cok.items():
                    _t = _range_cok.get(_bagian)
                    _tol = (8, 8, 10) if _bagian.startswith('sea') \
                        else (35, 35, 45)
                    if not _t or not _rgb or len(_rgb) != 3 or not all(
                            _t[i] - _tol[i] <= _rgb[i]
                            <= _t[i] + _tol[i] for i in range(3)):
                        add(k, 'palet_v4', 'error',
                            'coklat_rgb %s %r di luar palet v4 §1L '
                            'target %r toleransi %r (sea hangat '
                            '204,195,169; target lama region/'
                            'tactical superseded)'
                            % (_bagian, _rgb, _t, _tol))
            for _fld_sr in ('sea_style', 'sea_kontinu_style',
                            'sea_region_style', 'sea_tactical_style'):
                _dek_sr = s.get(_fld_sr) or (r_ or {}).get(_fld_sr)
                if _dek_sr and _dek_sr not in (
                        'sea-palet-v4-hangat-terkunci-1L',
                        'sea-wash-masking-selection-land-mask-base'):
                    add(k, 'sea_region', 'error',
                        '%s %r: wajib sea palet v4 hangat '
                        '(204,195,169) §1L masking selection ~land; '
                        'sea biru/opsi B/fill paksa ditolak'
                        % (_fld_sr, _dek_sr))
            for _fld_ov in ('world_border_oval', 'border_oval',
                            'globe_border'):
                _dek_ov = s.get(_fld_ov) or (r_ or {}).get(_fld_ov)
                if _dek_ov and _dek_ov != 'tidak-ada-laut-menyatu-satu-sampai-tepi-frame':
                    add(k, 'sea_region', 'error',
                        '%s %r: world TANPA border oval, warna laut menyatu satu sampai tepi frame (TERKUNCI Skipper 2026-12-23 06:02; border oval globe Robinson ditolak)' % (_fld_ov, _dek_ov))
            # kompas world saja; legend/inset kondisional war/micro
            _lvl_shot = _shot_level(s, cfg)
            _kompas = s.get('kompas') or (r_ or {}).get('kompas') \
                or s.get('compass') or (r_ or {}).get('compass')
            if _kompas and _lvl_shot != 'world' and not s.get('world'):
                add(k, 'furniture_zoom', 'error',
                    'kompas di level %s: kompas world saja lalu '
                    'fade saat zoom mendekat (§1A)' % _lvl_shot)
            if _lvl_shot not in ('war', 'micro') and (
                    s.get('legend') or (r_ or {}).get('legend')):
                add(k, 'furniture_zoom', 'error',
                    'legend di level %s: legend kondisional '
                    'war/micro saja sebentar lalu fade, world/'
                    'kontinu tanpa legend (§1A)' % _lvl_shot)
        dur_ = ((r_ or {}).get('vo') or {}).get('durasi_dtk') or 0
        fd_ = float(s.get('fullscreen_dur') or 0); f0_ = float(s.get('fullscreen_start') or 0)
        static_ = not (s.get('war') or s.get('route') or s.get('routes') or s.get('world'))
        war_ = _shot_level(s, cfg) == 'war' or bool(s.get('war'))
        aksi_ = s.get('aksi_cerita') or (r_ or {}).get('aksi_cerita')
        if war_ and (fd_ or s.get('panel') == 'still') and EPISODE[0] >= 2:
            if aksi_ not in AKSI_CERITA:
                add(k, 'aksi_cerita', 'error',
                    'still war tanpa aksi_cerita sah %s (dapat %r); gerak rutin tanpa still'
                    % (sorted(AKSI_CERITA), aksi_))
        if war_:
            ls_ = cfg.get('style', {}).get('landscape')
            if s.get('no_landscape') or (isinstance(ls_, dict) and ls_.get('off')) or ls_ is False:
                add(k, 'landscape', sev_ep2(), 'shot war tanpa landscape (landscape selalu ada di war map)')
        # encirclement pengepungan (vonis Skipper 2026-12-21 14:08-14:09: blok
        # pengepung Konstantinopel "tidak encircled"): shot siege ep2+ wajib
        # deklarasi war.encirclement {ring: tertutup|celah, alasan_celah};
        # klaim tertutup dibuktikan sebaran bearing blok penyerang mengelilingi
        # site (celah bearing terbesar <=180 derajat), bukan dipercaya begitu saja.
        if EPISODE[0] >= 2 and (s.get('siege') or (s.get('war') or {}).get('site')):
            enc_ = (s.get('war') or {}).get('encirclement') or {}
            ring_ = enc_.get('ring')
            if ring_ not in ('tertutup', 'celah'):
                add(k, 'encirclement', 'error',
                    'shot pengepungan tanpa war.encirclement.ring tertutup|celah: blok pengepung wajib membentuk ring terbaca mengelilingi sasaran, atau celah disengaja beralasan cerita (alasan_celah)')
            elif ring_ == 'celah' and not str(enc_.get('alasan_celah') or '').strip():
                add(k, 'encirclement', 'error',
                    'encirclement celah tanpa alasan_celah tertulis (mis. sisi laut dijaga armada); celah tanpa alasan = tidak encircled')
            elif ring_ == 'tertutup':
                site_ = (s.get('war') or {}).get('site') or {}
                brg_ = sorted(_math.degrees(_math.atan2((b['lon'] - site_['lon']) * 0.85, b['lat'] - site_['lat'])) % 360
                              for b in (s.get('war') or {}).get('blocks', [])
                              if b.get('kind') != 'garrison' and 'lon' in b and 'lat' in b and site_)
                if len(brg_) < 3:
                    add(k, 'encirclement', 'error',
                        'ring tertutup diklaim tetapi blok penyerang hanya %d: ring mengelilingi sasaran butuh blok di >=3 sektor' % len(brg_))
                else:
                    gaps_ = [((brg_[(i + 1) % len(brg_)] - brg_[i]) % 360) for i in range(len(brg_))]
                    if max(gaps_) > 180:
                        add(k, 'encirclement', 'error',
                            'ring tertutup diklaim tetapi celah bearing terbesar %.0f derajat (>180): blok hanya di satu sisi sasaran, tidak encircled' % max(gaps_))
        # peristiwa kota penting sama (Skipper 2026-12-21 20:09
        # Baghdad dua titik, 20:11 "Oke oerbaiki"): pin bernama kota
        # penting wajib di koordinat kota itu; >5 km = warn, renderer
        # menempel cincin peristiwa ke kastil tanpa titik kedua.
        if EPISODE[0] >= 2 and s.get('pins'):
            sys.path.insert(0, ENG); sys.path.insert(0, os.path.join(ENG, 'mapstyle'))
            from mapstyle.label_hierarki import peristiwa_kota_penting as _pkp
            _cp = cfg.get('style', {}).get('city_priority', {})
            _penting = _cp.get('penting', _cp.get('rank', []))
            for _pn, _plo, _pla, *_rest in s.get('pins', []):
                _hit = _pkp(_pn, _plo, _pla, cfg.get('style', {}).get('cities', []), _penting)
                if _hit and _hit['jarak_km'] > 5:
                    add(k, 'peristiwa_kota', 'warn',
                        'titik peristiwa "%s" %.0f km dari kota penting %s (>5 km): peristiwa kota sama ditempel cincin ke kastil pada koordinat kota, bukan titik kedua; perbaiki koordinat pin data-shot'
                        % (_pn, _hit['jarak_km'], _hit['kota']))
        # Inset war/micro selaras environment §1A [LOCKED Skipper
        # 2026-12-26 13:46, newer than the 2026-12-21 inset-wajib
        # rule]: inset+legend are conditional only — shown briefly
        # for re-orientation after the clean cut into war/micro,
        # then they fade; a permanent inset/legend fails review.
        # Absence is therefore NOT an error (lane D2); a declared
        # inset must sit kanan atas and declare sementara/fade.
        if EPISODE[0] >= 2 and (_shot_level(s, cfg) in ('war', 'micro')
                                or s.get('war')):
            _inset = s.get('inset_keymap')
            if _inset is None:
                _inset = (r_ or {}).get('inset_keymap')
            if _inset and 'permanen' in str(_inset).lower() and not any(
                    w in str(_inset).lower() for w in
                    ('bukan permanen', 'tidak permanen', 'non-permanen',
                     'sementara', 'fade')):
                add(k, 'inset_keymap', 'error',
                    'inset war/micro permanen %r: environment §1A terkunci 2026-12-26 inset kondisional sebentar sesudah cut war/micro lalu fade, bukan permanen' % (_inset,))
            elif _inset and _shot_level(s, cfg) in ('war', 'micro') and 'kanan atas' not in str(_inset).lower():
                add(k, 'inset_keymap', 'error',
                    'inset war/micro wajib pojok kanan atas (Skipper 2026-12-21 21:44), deklarasi sekarang: %r' % (_inset,))
            elif _inset and not any(w in str(_inset).lower() for w in
                                    ('sementara', 'fade', 'sebentar')):
                add(k, 'inset_keymap', 'error',
                    'inset war/micro %r tanpa deklarasi sementara/fade: environment §1A inset kondisional sebentar sesudah cut lalu fade, bukan permanen (nyatakan sifatnya)' % (_inset,))
        # Level region/tactical superseded (zoom kontinu Skipper
        # 2026-12-25): declared legacy level ERRORs by name; the old
        # region2000/tactical1000 camera demand is gone. Micro 20 km
        # width check stays.
        if EPISODE[0] >= 2 and _shot_level(s, cfg) in ('region', 'tactical'):
            add(k, 'level_superseded', 'error',
                'level %s superseded: region/tactical dihapus sebagai kategori frame (zoom kontinu Skipper 2026-12-25); pakai kontinu/war350/micro20' % _shot_level(s, cfg))
        _wm = cfg.get('style', {}).get('war_micro_terkunci') or {}
        _zoom_km = _wm.get('zoom_micro_km') if isinstance(_wm, dict) else None
        if EPISODE[0] >= 2 and _zoom_km and _shot_level(s, cfg) == 'micro':
            _lebar_km = s['cam'][2] * 111.32 * _math.cos(_math.radians(s['cam'][1]))
            _alasan_zoom = s.get('alasan_zoom') or (r_ or {}).get('alasan_zoom')
            if abs(_lebar_km - float(_zoom_km)) > 0.05 * float(_zoom_km) and not str(_alasan_zoom or '').strip():
                add(k, 'zoom_micro', 'error',
                    'micro lebar kamera %.0f km, terkunci %.0f km (toleransi 5%%): samakan cam ke %.0f km pada lintang pusat atau isi alasan_zoom tertulis'
                    % (_lebar_km, float(_zoom_km), float(_zoom_km)))
        # Banner world-theatre/zoom kontinu saja; troop+shield
        # war/micro (environment §1A terkunci 2026-12-26).
        if EPISODE[0] >= 2 and _shot_level(s, cfg) == 'micro' and s.get('shields'):   # micro tanpa banner TERKUNCI 2026-12-22 13:45; shield leader micro hanya di blok leader, bukan field shields
            _kinds_r = [classify_shield(x[0], txt) for x in s['shields']]
            if 'pasukan' in _kinds_r:
                add(k, 'banner_region', 'error',
                    'banner/shield pasukan di %s: banner world-theatre/zoom kontinu saja, troop+shield war/micro (environment §1A 2026-12-26); micro tanpa banner terkunci 13:45, leader = shield emblem power di blok leader; hapus shield pasukan dari data-shot level ini' % _shot_level(s, cfg))
        # unit micro TERKUNCI (Skipper 2026-12-22 13:45 "Oke nice. Lock unit"):
        # blok titik memanjang atas-bawah tegak 0, kerapatan sama, satu logo
        # unit pojok kanan atas (infanteri tanpa), leader shield emblem power
        # di posisi logo unit menggantikan logo unit, tanpa banner, view
        # kiri vs kanan map rotate utara menyesuaikan.
        if EPISODE[0] >= 2 and _shot_level(s, cfg) == 'micro':
            _blocks_m = ((s.get('war') or {}).get('blocks') or [])
            _leader_per_side = {}
            for _b in _blocks_m:
                if _b.get('banner'):
                    add(k, 'unit_micro', 'error',
                        'blok micro ber-banner: micro TANPA banner (unit terkunci Skipper 13:45); leader memakai shield emblem power di posisi logo unit pojok kanan atas')
                if _b.get('leader') and (_b.get('logo_unit') or _b.get('unit_logo')):
                    add(k, 'unit_micro', 'error',
                        'blok leader micro sekaligus logo_unit: shield emblem power MENGGANTIKAN logo unit di blok leader (satu logo per blok, unit terkunci 13:45)')
                _gaya_logo = _b.get('logo_unit_style') or _b.get('gaya_logo_unit')
                if _gaya_logo and str(_gaya_logo).lower() != 'outline':
                    add(k, 'unit_micro', 'error',
                        'gaya logo unit micro %r: logo jenis unit wajib OUTLINE garis saja (vonis final Skipper 13:49 Oke kunci); hanya shield leader yang solid' % (_gaya_logo,))
                _gaya_shield = _b.get('leader_shield_style') or _b.get('gaya_shield_leader')
                if _b.get('leader') and _gaya_shield and str(_gaya_shield).lower() not in ('solid', 'bukan-outline'):
                    add(k, 'unit_micro', 'error',
                        'gaya shield leader micro %r: shield emblem power wajib SOLID bukan outline (vonis final Skipper 13:49 Oke kunci)' % (_gaya_shield,))
                if _b.get('leader'):
                    _leader_per_side[_b.get('side')] = _leader_per_side.get(_b.get('side'), 0) + 1
            for _side, _n in _leader_per_side.items():
                if _n > 1:
                    add(k, 'unit_micro', 'error',
                        'leader micro pihak %r ada %d: satu leader block per pihak/komandan bernama (unit terkunci 13:45)' % (_side, _n))
        # gerak pasukan war/micro (movement Skipper 2026-12-23 21:35):
        # data war.gerak divalidasi fungsi yang sama dengan engine; blok
        # tetap tegak lurus kamera dan aset terkunci, hanya posisi bergerak.
        if EPISODE[0] >= 2 and (s.get('war') or {}).get('gerak'):
            if _shot_level(s, cfg) not in ('war', 'micro'):
                add(k, 'gerak', 'error', 'war.gerak hanya untuk level war/micro')
            else:
                from mapstyle.rigging import periksa as _periksa_gerak
                _vo_g = (r_ or {}).get('vo') or {}
                for _g in _periksa_gerak(s['war'], (r_ or {}).get('teks', ''),
                                         _vo_g.get('durasi_dtk') or 0, _vo_g.get('kata_ts'),
                                         level=_shot_level(s, cfg)):
                    add(k, 'gerak', 'error', _g)
        # panah micro TERKUNCI gradasi A alpha (Skipper 2026-12-22 13:50
        # "Kunci" atas sheet panah gradasi, rekomendasi A): ekor transparan
        # -> kepala pekat; 5 tipe serang/flank/mundur/rout/tembakan memakai
        # gradasi itu (rout terbalik). Deklarasi wajib di blok ber-arrow.
        if EPISODE[0] >= 2 and _shot_level(s, cfg) == 'micro':
            for _b in ((s.get('war') or {}).get('blocks') or []):
                if not _b.get('arrow'):
                    continue
                _ar = _b.get('arrow')
                _tipe = _b.get('arrow_tipe') or _b.get('panah_tipe')
                _gaya = _b.get('arrow_style') or _b.get('panah_gaya')
                if isinstance(_ar, dict):
                    _tipe = _tipe or _ar.get('tipe') or _ar.get('type')
                    _gaya = _gaya or _ar.get('gaya') or _ar.get('style')
                elif isinstance(_ar, str):
                    _tipe = _tipe or _ar
                if _tipe not in ('serang', 'flank', 'mundur', 'rout', 'tembakan'):
                    add(k, 'panah_micro', 'error',
                        'arrow_tipe panah micro %r: wajib salah satu serang|flank|mundur|rout|tembakan (5 tipe terkunci gradasi A Skipper 13:50)' % (_tipe,))
                if _gaya != 'gradasi-alpha-A':
                    add(k, 'panah_micro', 'error',
                        'arrow_style panah micro %r: wajib gradasi-alpha-A, ekor transparan -> kepala pekat (TERKUNCI Skipper 13:50 Kunci; B warna/C taper tidak dipilih)' % (_gaya,))
        # sungai micro TERKUNCI gaya Cannae KHUSUS micro (Skipper
        # 2026-12-22 16:05 memilih B zoom 30): lebar pale blue-grey
        # berlapis tepi arsir; region/tactical/war/world tidak berubah.
        if EPISODE[0] >= 2 and _shot_level(s, cfg) == 'micro' and _wm.get('sungai_micro_terkunci'):
            _ls_sungai = (cfg.get('style', {}).get('landscape') or {}).get('sungai_micro')
            if not str(_ls_sungai or '').startswith('cannae'):
                add(k, 'sungai_micro', 'error',
                    'landscape.sungai_micro %r: wajib cannae-* sungai lebar pale blue-grey tepi arsir KHUSUS micro (TERKUNCI Skipper 2026-12-22 16:05 B)' % (_ls_sungai,))
            _dek_sungai = s.get('sungai_style') or s.get('sungai_micro') or (r_ or {}).get('sungai_style')
            if _dek_sungai and not str(_dek_sungai).startswith('cannae'):
                add(k, 'sungai_micro', 'error',
                    'deklarasi sungai micro %r: wajib gaya Cannae khusus micro (TERKUNCI Skipper 2026-12-22 16:05 B)' % (_dek_sungai,))
        # base micro TERKUNCI map generatif (Skipper 2026-12-22 20:25
        # 'Oke kunci. Sekarang aturan untuk micro map adalah map
        # generatif dengan style begitu'): generatif hanya terrain/
        # landscape base kosong gaya Cannae sepia beracuan base map
        # kita/map lain/source lain di titik+saat kejadian,
        # representatif tidak presisi, terrain penentu event dijaga,
        # rumput hatch halus, pohon massa wash lembut bukan arsir;
        # moving object code, blok bulat kecil warna wash (20:22).
        if EPISODE[0] >= 2 and _shot_level(s, cfg) == 'micro' and _wm.get('base_micro_terkunci'):
            _ls_base = (cfg.get('style', {}).get('landscape') or {}).get('base_micro')
            if not str(_ls_base or '').startswith('generatif-'):
                add(k, 'base_micro', 'error',
                    'landscape.base_micro %r: wajib generatif-* base terrain/landscape gaya Cannae sepia khusus micro (TERKUNCI Skipper 2026-12-22 20:25)' % (_ls_base,))
            _dek_base = s.get('base_micro_style') or s.get('base_style') or (r_ or {}).get('base_micro_style')
            if _dek_base and not str(_dek_base).startswith('generatif-'):
                add(k, 'base_micro', 'error',
                    'deklarasi base micro %r: wajib generatif-* terrain/landscape gaya Cannae sepia, moving object code (TERKUNCI Skipper 2026-12-22 20:25)' % (_dek_base,))
            _dek_moving = s.get('moving_objects') or (r_ or {}).get('moving_objects')
            if _dek_moving and _dek_moving != 'code-bulat-kecil-warna-wash':
                add(k, 'base_micro', 'error',
                    'moving_objects micro %r: wajib code-bulat-kecil-warna-wash di atas base generatif, bukan massa wash/solid/generatif (Skipper 20:22, TERKUNCI 20:25)' % (_dek_moving,))
        # castle micro denah datar (Skipper 23:33): deklarasi menyimpang/piktorial ERROR
        if EPISODE[0] >= 2 and _shot_level(s, cfg) == 'micro':
            _dek_castle = s.get('castle_style') or s.get('building_style') or (r_ or {}).get('castle_style')
            if _dek_castle and _dek_castle != 'denah-datar-tampak-atas-footprint-dinding-menara-persegi-gerbang-blok-atap-jalan':
                add(k, 'castle_micro', 'error',
                    'castle_style micro %r: wajib denah-datar-tampak-atas-footprint-dinding-menara-persegi-gerbang-blok-atap-jalan denah datar tampak atas, bukan kastel piktorial 3D/menara berdiri (TERKUNCI Skipper 2026-12-22 23:33)' % (_dek_castle,))
        # label kota micro dekat kota (Skipper 2026-12-23 11:00
        # 'keterangan nama kota baghdadnya terlalu jauh'): label
        # event/kota micro wajib anchor_frac tepi kota dan pusat
        # label <=0,075 frame dari anchor (rect-ke-anchor <=72px
        # dicek pixel_qc LABEL_KOTA_TERLALU_JAUH).
        if EPISODE[0] >= 2 and _shot_level(s, cfg) == 'micro':
            for _l in ((s.get('war') or {}).get('map_labels') or []):
                if _l.get('kind', 'kota') not in ('event', 'kota'):
                    continue
                _af = _l.get('anchor_frac')
                if not _af:
                    add(k, 'label_kota_micro', 'error',
                        'label kota micro %r tanpa anchor_frac tepi kota: wajib anchor agar jarak label-kota terukur (Skipper 2026-12-23 11:00)' % (_l.get('text'),))
                    continue
                _dx = float(_l.get('x_frac', 0)) - float(_af[0])
                _dy = float(_l.get('y_frac', 0)) - float(_af[1])
                if (_dx * _dx + _dy * _dy) ** 0.5 > 0.075:
                    add(k, 'label_kota_micro', 'error',
                        'label kota micro %r di (%.3f,%.3f) terlalu jauh dari anchor kota (%.3f,%.3f): pusat label maks 0,075 frame, rect-ke-anchor maks 72px/1920 (Skipper 2026-12-23 11:00)' % (_l.get('text'), _l.get('x_frac'), _l.get('y_frac'), _af[0], _af[1]))
        # blok garnisun micro bukan di tengah kota (Skipper
        # 2026-12-23 11:19 'hitam hitam seperti blok pasukan di
        # tengah kota'): sektor 'dalam kota' wajib rapat dinding
        # (>=0,09 frame dari site_px_frac), warna biru terbaca
        # (45,105,185) bukan nyaris hitam (biru lama 72,102,140 masih
        # terbaca titik hitam di war, Skipper 2026-12-24 07:07); pengepung di luar dinding.
        if EPISODE[0] >= 2 and _shot_level(s, cfg) == 'micro':
            _war_m = s.get('war') or {}
            _site_f = _war_m.get('site_px_frac') or (0.5, 0.5)
            for _sek in ((_war_m.get('encirclement') or {}).get('sektor') or []):
                if 'dalam' not in str(_sek.get('arah', '')).lower():
                    continue
                for _pf in (_sek.get('pos_frac') or []):
                    _d = ((float(_pf[0]) - float(_site_f[0])) ** 2 +
                          (float(_pf[1]) - float(_site_f[1])) ** 2) ** 0.5
                    if _d < 0.09:
                        add(k, 'blok_tengah_kota_micro', 'error',
                            'blok garnisun micro %r di (%.3f,%.3f) terlalu tengah kota (jarak %.3f frame dari site, min 0,09 rapat dinding): pasukan bertahan di dinding, pengepung di luar dinding, bukan blok hitam di tengah kota (Skipper 2026-12-23 11:19)' % (_sek.get('pihak'), _pf[0], _pf[1], _d))
        # warna titik pasukan war/micro tidak hitam (Skipper
        # 2026-12-24 07:07 'Di map war. Kok masih ada titik titik
        # pasukan berwarna hitam?'): warna data sektor/blok yang
        # akromatik gelap = ERROR; Mongol/Abbasid memakai kanonik
        # micro_dot (merah 168,52,42 / biru 45,105,185), warna data
        # pihak lain diangkat micro_dot.warna_titik_terbaca.
        if EPISODE[0] >= 2 and _shot_level(s, cfg) in ('war', 'micro'):
            _war_w = s.get('war') or {}
            _warna_data = [(_sek.get('pihak'), _sek.get('warna'))
                           for _sek in ((_war_w.get('encirclement') or {}).get('sektor') or [])]
            _warna_data += [(_b.get('side') or _b.get('nama'), _b.get('color'))
                            for _b in (_war_w.get('blocks') or [])]
            for _pihak_w, _col_w in _warna_data:
                if not _col_w:
                    continue
                _c = [float(v) for v in list(_col_w)[:3]]
                if max(_c) - min(_c) < 40 and sum(_c) / 3 < 110:
                    add(k, 'warna_titik_pasukan', 'error',
                        'warna titik pasukan %r %r nyaris hitam: titik war/micro wajib terbaca warna pihaknya (Mongol merah 168,52,42, Abbasid biru 45,105,185), bukan hitam (Skipper 2026-12-24 07:07)' % (_pihak_w, _col_w))
        # pasukan hanya tampil bila beraksi (Skipper 2026-12-24
        # 07:23-07:24: 'Disini kok ga ada kontak?... pasukan mongol
        # kan ada vassalnya juga kan?' + 'Kalau pasukan abbasid
        # tidak keluar. Maka ya tidak perlu ada pasukan disitu.'):
        # garnisun diam DAN tidak melakukan kontak (tanpa gerak/
        # kontak/pecah) = ERROR; garnisun yang melakukan kontak
        # (sortie/bertahan di tembok/keluar menyerah) tampil;
        # legend memuat pihak yang bloknya tidak tampil = ERROR;
        # kontingen vassal wajib warna sendiri + label asal + gerak
        # masuk bersama pengepung.
        if EPISODE[0] >= 2 and _shot_level(s, cfg) in ('war', 'micro'):
            _war_a = s.get('war') or {}
            _sek_a = ((_war_a.get('encirclement') or {}).get('sektor') or [])
            _gerak_a = _war_a.get('gerak') or {}
            _beraksi = ({g.get('pihak') for g in _gerak_a.get('grup') or []}
                        | {g.get('pihak') for g in _gerak_a.get('pecah') or []}
                        | set((_gerak_a.get('kontak') or {}).get('pihak') or []))
            for _sek in _sek_a:
                _p = str(_sek.get('pihak', ''))
                if _sek.get('tanpa_aksi'):
                    continue
                if ('garnisun' in _p.lower()
                        or 'dalam kota' in str(_sek.get('arah', '')).lower()) \
                        and _p not in _beraksi:
                    add(k, 'pasukan_beraksi', 'error',
                        'garnisun diam dan tidak melakukan kontak %r digambar di war/micro: hapus bloknya; garnisun hanya tampil bila melakukan kontak (sortie/bertahan di tembok saat kontak/keluar menyerah) (Skipper 2026-12-24 07:39)' % _p)
                if 'contingent' in _p.lower():
                    if not _sek.get('warna') or not _sek.get('label_asal'):
                        add(k, 'pasukan_beraksi', 'error',
                            'kontingen vassal %r wajib warna pihak sendiri + label_asal terbaca, bukan merah Mongol sama (Skipper 2026-12-24 07:23)' % _p)
                    if _p not in _beraksi:
                        add(k, 'pasukan_beraksi', 'error',
                            'kontingen vassal %r wajib masuk bergerak bersama pengepung (gerak.grup), bukan blok diam (Skipper 2026-12-24 07:23)' % _p)
            _leg = (s.get('legend_ep2') or {}).get('entries') or []
            _pihak_tampil = ' '.join(str(x.get('pihak', '')).lower()
                                     for x in _sek_a
                                     if not x.get('tanpa_aksi'))
            for _kind_l, _lab_l in _leg:
                if str(_kind_l).lower() in ('abbasid', 'georgian', 'armenian') \
                        and str(_kind_l).lower() not in _pihak_tampil:
                    add(k, 'pasukan_beraksi', 'error',
                        'legend %r tampil padahal blok pihaknya tidak ada di frame ini: legend hanya pihak yang tampil (Skipper 2026-12-24 07:24)' % _lab_l)
        # banjir/air war-micro bukan lingkaran geometris (Skipper
        # 2026-12-24 08:02: lingkaran biru B4-09 terbaca geometri,
        # bukan air membanjiri kamp): wajib wash tak beraturan dari
        # sumber tanggul/kanal ke kamp, poligon >=8 titik simpangan
        # radius >=0,12; pusat+radius ditolak.
        if EPISODE[0] >= 2 and _shot_level(s, cfg) in ('war', 'micro'):
            _bj_a = ((s.get('war') or {}).get('gerak') or {}).get('banjir')
            if _bj_a:
                _pol_a = _bj_a.get('poligon_frac') or []
                _salah_a = None
                if _bj_a.get('pusat_frac') or _bj_a.get('radius_frac'):
                    _salah_a = 'pusat_frac/radius_frac (lingkaran/oval)'
                elif _bj_a.get('bentuk') != 'wash-tak-beraturan' \
                        or not _bj_a.get('sumber_frac') \
                        or not _bj_a.get('kamp_frac') or len(_pol_a) < 8:
                    _salah_a = 'tanpa bentuk wash-tak-beraturan/sumber_frac/kamp_frac/poligon_frac>=8'
                else:
                    _cx_a = sum(float(q[0]) for q in _pol_a) / len(_pol_a)
                    _cy_a = sum(float(q[1]) for q in _pol_a) / len(_pol_a)
                    _r_a = [((float(q[0]) - _cx_a) ** 2 +
                             ((float(q[1]) - _cy_a) * 1080 / 1920) ** 2) ** .5
                            for q in _pol_a]
                    _mr_a = sum(_r_a) / len(_r_a)
                    _sd_a = (sum((v - _mr_a) ** 2 for v in _r_a)
                             / len(_r_a)) ** .5
                    if not _mr_a or _sd_a / _mr_a < 0.12:
                        _salah_a = 'poligon terlalu teratur (simpangan radius %.2f)' % (_sd_a / _mr_a if _mr_a else 0)
                if _salah_a:
                    add(k, 'banjir_bentuk', 'error',
                        'banjir %s: air war/micro wajib wash tak beraturan mengikuti terrain/kanal dari tanggul jebol menutupi kamp, tepi gradasi; lingkaran/oval geometris dilarang (Skipper 2026-12-24 08:02)' % _salah_a)
        # base war TERKUNCI generatif style micro (Skipper 2026-12-22
        # 20:32 'Oke kunci untuk war map ini'): generatif hanya
        # terrain/landscape base kosong, moving object code bulat
        # kecil warna wash, kompas+inset parchment bukan putih,
        # inset war = tactical map asli (20:30-20:32).
        if EPISODE[0] >= 2 and _shot_level(s, cfg) == 'war' and _wm.get('base_war_terkunci'):
            _ls_war = (cfg.get('style', {}).get('landscape') or {}).get('base_war')
            if not str(_ls_war or '').startswith('generatif-'):
                add(k, 'base_war', 'error',
                    'landscape.base_war %r: wajib generatif-* base terrain/landscape gaya micro Cannae sepia khusus war 350 (TERKUNCI Skipper 2026-12-22 20:32)' % (_ls_war,))
            _dek_war = s.get('base_war_style') or (r_ or {}).get('base_war_style')
            if _dek_war and not str(_dek_war).startswith('generatif-'):
                add(k, 'base_war', 'error',
                    'deklarasi base war %r: wajib generatif-* terrain/landscape gaya micro, moving object code (TERKUNCI Skipper 2026-12-22 20:32)' % (_dek_war,))
            _dek_moving_war = s.get('moving_objects') or (r_ or {}).get('moving_objects')
            if _dek_moving_war and _dek_moving_war != 'code-bulat-kecil-warna-wash':
                add(k, 'base_war', 'error',
                    'moving_objects war %r: wajib code-bulat-kecil-warna-wash di atas base generatif (TERKUNCI Skipper 2026-12-22 20:32)' % (_dek_moving_war,))
            _dek_furn = s.get('furniture_war') or (r_ or {}).get('furniture_war')
            if _dek_furn and 'kompas' in str(_dek_furn).lower():
                add(k, 'furniture_zoom', 'error',
                    'furniture_war %r memuat kompas di war: kompas '
                    'world saja lalu fade (§1A), bukan wajib di war'
                    % (_dek_furn,))
            elif _dek_furn and ('putih' in str(_dek_furn) and 'bukan-putih' not in str(_dek_furn) or 'skematik' in str(_dek_furn)):
                add(k, 'base_war', 'error',
                    'furniture_war %r: inset kondisional war parchment sepia bukan putih, parent zoom kontinu asli bukan skematik' % (_dek_furn,))
        # camp/event kecil hanya war/micro (Skipper 21:37-21:55;
        # region/tactical dihapus 2026-12-25, gate ini dulu hanya
        # jalan di level region yang sudah tidak ada = mati, lane
        # D2): pin zoom kontinu bukan kota penting/kota resmi =
        # camp/event kecil di tempat yang salah.
        if EPISODE[0] >= 2 and _shot_level(s, cfg) == 'kontinu' and s.get('pins'):
            _cp2 = cfg.get('style', {}).get('city_priority', {})
            _kota_ok = {str(x).lower() for x in (_cp2.get('penting', _cp2.get('rank', [])) or [])}
            _kota_ok |= {str(c[0]).lower() for c in cfg.get('style', {}).get('cities', []) if c}
            for _pn, *_rest in s.get('pins', []):
                _base = str(_pn).rsplit(' ', 1)[0].lower() if str(_pn).rsplit(' ', 1)[-1].isdigit() else str(_pn).lower()
                if _base not in _kota_ok:
                    add(k, 'camp_region', 'error',
                        'camp/event kecil "%s" di zoom kontinu: hanya war/micro; kontinu hanya city-pin ring emas kota penting (environment §1A)' % (_pn,))
        if s.get('panel') == 'still' and EPISODE[0] >= 2:
            # sumber tunggal panel_* = data-shot; hanya di plan = engine mengabaikan -> ERROR
            _plan_only = [f for f in ('panel_kata_kunci', 'panel_start_dtk', 'panel_kata_kunci_dtk')
                          if (r_ or {}).get(f) is not None and s.get(f) is None]
            if _plan_only:
                add(k, 'panel_kata_kunci', 'error',
                    'field %s hanya ada di shot_plan, tidak di data-shot (sumber tunggal panel_* = data-shot; engine tidak membaca plan)' % ','.join(_plan_only))
            kw_ = s.get('panel_kata_kunci')
            ps_ = s.get('panel_start_dtk')
            pk_ = s.get('panel_kata_kunci_dtk')
            if not kw_ and ps_ is None and not _plan_only:
                add(k, 'panel_kata_kunci', 'warn',
                    'panel belum terikat kata kunci VO (isi panel_kata_kunci + panel_start_dtk + panel_kata_kunci_dtk di data-shot; panel tiba saat disebut, jeda <=1 dtk)')
            elif kw_:
                # kata utuh, bukan substring (Rum tidak lolos di forum)
                _kw_re = r'(?<!\w)' + r'\s+'.join(re.escape(w) for w in str(kw_).split()) + r'(?!\w)'
                if not re.search(_kw_re, txt, re.I):
                    add(k, 'panel_kata_kunci', 'error',
                        'panel_kata_kunci %r tidak ada sebagai kata utuh di teks VO shot ini' % kw_)
                if ps_ is None or pk_ is None:
                    add(k, 'panel_kata_kunci', 'error',
                        'panel_kata_kunci ada tetapi panel_start_dtk/panel_kata_kunci_dtk hilang di data-shot (jeda <=1 dtk tidak bisa dibuktikan)')
                elif abs(float(ps_) - float(pk_)) > 1.0 + 1e-6:
                    add(k, 'panel_kata_kunci', 'error',
                        'panel_start_dtk %.2f berjeda %.2f dtk dari panel_kata_kunci_dtk %.2f (>1 dtk)'
                        % (float(ps_), abs(float(ps_) - float(pk_)), float(pk_)))
            elif ps_ is not None:
                add(k, 'panel_kata_kunci', 'error',
                    'panel_start_dtk ada tanpa panel_kata_kunci di data-shot')
        if fd_ or s.get('panel') == 'still':
            _off = (r_ or {}).get('offset_global_dtk')
            if _off is not None:  # hilang ep2+ = ERROR di skema plan; jangan or 0 (jeda tak terdeteksi)
                STILL_TIMES.append((float(_off), k,
                                    s.get('alasan_jeda_still') or (r_ or {}).get('alasan_jeda_still')))
        if fd_:
            FS_COUNT[0] += 1
            war_fs_ = war_ and aksi_ in AKSI_CERITA
            if war_fs_:
                if fd_ > 3.0 + 1e-6: add(k, 'fullscreen', 'error', 'selingan war aksi cerita %.1f dtk > maks 3 dtk' % fd_)
                kontak_ = s.get('kontak_selesai_dtk')
                if kontak_ is not None and f0_ < float(kontak_) - 1e-6:
                    add(k, 'fullscreen', 'error', 'selingan war mulai %.1f sebelum kontak selesai %.1f' % (f0_, kontak_))
            elif not (3.0 - 1e-6 <= fd_ <= 4.0 + 1e-6):
                add(k, 'fullscreen', 'error', 'selingan %.1f dtk di luar 3-4 dtk' % fd_)
            if f0_ + fd_ > dur_ + 0.05: add(k, 'fullscreen', 'error', 'selingan %.1f+%.1f melewati durasi shot %.1f' % (f0_, fd_, dur_))
            if f0_ > 0.05 and not war_fs_ and dur_ < FS_MIN_S: add(k, 'fullscreen', 'error', 'selingan statis di shot %.1f dtk < %g dtk' % (dur_, FS_MIN_S))
            if f0_ > 0.05 and not static_ and not war_fs_: add(k, 'fullscreen', 'error', 'selingan statis di shot dengan gerak (war/route/world); war hanya via aksi_cerita <=3 dtk')
        elif static_ and dur_ >= FS_MIN_S and k in _lost_all_shields():
            add(k, 'fullscreen_kandidat', 'info', 'shot statis %.1f dtk, shield tokoh dicabut semua: kandidat selingan' % dur_)
        # still_file: still terdaftar wajib ada filenya (fullscreen_still / still/<kode>.* / plan / still_from)
        if s.get('panel') == 'still' or float(s.get('fullscreen_dur') or 0):
            import glob as _g
            fs = s.get('fullscreen_still')
            src_ = s.get('still_from') or k
            hit = (fs and os.path.exists(os.path.join(assets, fs))) or \
                _g.glob(os.path.join(assets, cfg['inputs'].get('still_dir', 'still'), src_ + '.*')) or \
                _g.glob(os.path.join(assets, 'still-blok*', src_ + '.*')) or \
                _g.glob(os.path.join(ENG, 'still-blok*', src_ + '.*')) or \
                (plan_still.get(k) and os.path.exists(os.path.join(assets, plan_still[k])))
            if not hit:
                add(k, 'still_file', 'error', 'still terdaftar (panel=%s fullscreen_dur=%s) tetapi file tidak ketemu (fullscreen_still=%s plan=%s still_from=%s)'
                    % (s.get('panel'), s.get('fullscreen_dur'), fs, plan_still.get(k), s.get('still_from')))
        # legend: gate keras semua kategori (sama persis dengan engine; baris basi = FAIL sejak data dibersihkan 2026-12-19)
        for sev, why in _legend_violations(s, cfg.get('legend', {}).get('max_rows', 3), _shot_level(s, cfg)):
            add(k, 'legend', 'error' if sev == 'fail' else 'warn', why)
        # label_near / label_deny (hanya polity yang menyentuh bbox pandang)
        if s.get('cam'):
            vb = view_box(s['cam'])
            have = {nm for nm, a, b, _ in clio if a <= yr <= b}
            seen = set()
            for nm, a, b, bb in clio:
                if short.get(nm, 'x') is None or nm in seen or not intersects(bb, vb):
                    continue
                ex = a <= yr <= b
                near = (not ex) and nm not in have and a - tol <= yr <= b + tol
                if near:
                    seen.add(nm)
                    gap = (a - yr) if yr < a else (yr - b)
                    hid = 'label disembunyikan' if not tol_label else 'label TETAP tampil'
                    add(k, 'wash_near', 'info',
                        '%s: wash digambar lewat toleransi +-%d th padahal tidak berlaku di %d (Cliopatria %d-%d); butuh near_year_tol=0 atau polity_override from/to (Muse)' % (nm, tol, yr, a, b))
                    add(k, 'label_near', 'warn' if tol_label else 'info',
                        '%s hanya via toleransi (Cliopatria %d-%d, shot %d, selisih %d th): %s; wash tetap digambar' % (
                            nm, a, b, yr, gap, hid))
            for d in deny:
                nm = d['match']
                if d['kind'] == 'polity':
                    hit = [x for x in clio if x[0] == nm and x[1] <= yr <= x[2] and intersects(x[3], vb)]
                    present = bool(hit)
                else:
                    present = nm in cities
                bad = (d.get('not_before') and yr < d['not_before']) or (d.get('not_after') and yr > d['not_after'])
                if present and bad:
                    add(k, 'label_deny', 'info' if d['status'] == 'terverifikasi' else 'warn', '%s (%s) tahun %d: %s [status: %s]%s' % (
                        nm, d['kind'], yr, d['note'], d['status'], ' -> label disembunyikan engine' if d['status'] == 'terverifikasi' else ''))
        # label periode anakronis di teks shot (caption/label/rail): deny-list = ERROR,
        # bukan catatan. Label polity yang disembunyikan engine tetap info di label_deny.
        teks_shot_ = ' '.join(str(s.get(f) or '') for f in ('caption', 'label', 'rail_title'))
        for d in deny:
            if d.get('not_before') and yr < d['not_before'] and \
                    re.search(r'\b' + re.escape(d['match']) + r'\b', teks_shot_, re.I):
                add(k, 'label_periode', 'error' if d['status'] == 'terverifikasi' else 'warn',
                    'label anakronis "%s" di teks shot tahun %d (baru sah >=%d): %s'
                    % (d['match'], yr, d['not_before'], d['note']))
            if d.get('not_after') and yr > d['not_after'] and \
                    re.search(r'\b' + re.escape(d['match']) + r'\b', teks_shot_, re.I):
                add(k, 'label_periode', 'error' if d['status'] == 'terverifikasi' else 'warn',
                    'label anakronis "%s" di teks shot tahun %d (berakhir %d): %s'
                    % (d['match'], yr, d['not_after'], d['note']))
        # subtitle: cue maks 2 baris x 42 kar (replikasi cues_for engine; baris ke-3
        # dibuang diam-diam oleh engine = cacat). ep1 legacy warn, ep2+ ERROR.
        if txt:
            import textwrap as _tw
            parts_, cur_ = [], ''
            for w_ in txt.split():
                if len(cur_) + len(w_) + 1 > 78 and cur_:
                    parts_.append(cur_); cur_ = w_
                else:
                    cur_ = (cur_ + ' ' + w_).strip()
            if cur_:
                parts_.append(cur_)
            for p_ in parts_:
                if len(_tw.wrap(p_, 42)) > 2:
                    add(k, 'subtitle', sev_ep2(),
                        'cue subtitle >2 baris/42 kar (baris ke-3 dibuang engine): "%s"' % p_[:80])
        # snapshot_pin: chip tahun shot jauh dari tahun peta efektif (kilas balik/kilas maju).
        # year_dec per shot menang atas snapshot blok (B11-03: layar c.1187-1189, snapshot 1205
        # membuat Thrakia Latin + Nicaea terpisah padahal masih Bizantium — review Opus 2026-12-20).
        # Tanpa year_dec: warn; caption kilas balik eksplisit ("years before") tanpa year_dec: ERROR.
        # Chip rentang "1195→1203"/"1198→1208": tahun peta cukup cocok dengan salah satu ujung
        # (B3-02 kilas balik 1195; B16-01 adegan kini 1208, 1198 hanya sebutan "ten years before"
        # — QA akhir 2026-12-21, perintah Skipper perbaiki dua ERROR ini).
        if pin:
            r_ = next((r for r in rows if r['kode'] == k), None)
            yrs_ = [int(y) for y in re.findall(r'\d{4}', (r_ or {}).get('tahun_layar', '') or '')]
            flash_ = bool(re.search(r'years before|kilas balik', (s.get('caption') or '') + ' ' + txt, re.I))
            if (flash_ and len(yrs_) > 1 and max(yrs_) - min(yrs_) > tol and not s.get('year_dec')
                    and not over.get('snapshot_pin_ok', {}).get(k)):
                # chip rentang lebar + kilas balik eksplisit: ambigu ujung mana yang digambar
                # snapshot blok (B3-02 1195→1203 snapshot 1203; B16-01 1198→1208 snapshot 1209)
                # — wajib year_dec eksplisit, atau override beralasan di preflight-overrides.json.
                add(k, 'snapshot_pin', 'error',
                    'chip rentang %s + kilas balik eksplisit tanpa year_dec (snapshot blok %d) — isi year_dec per shot'
                    % ('→'.join(str(y) for y in yrs_), pin))
            elif yrs_ and min(abs(y - yr) for y in yrs_) > tol:
                flash = bool(re.search(r'years before|kilas balik', (s.get('caption') or '') + ' ' + txt, re.I))
                add(k, 'snapshot_pin', 'error' if flash and not s.get('year_dec') else 'warn',
                    'chip tahun %s tetapi wash/label memakai tahun peta %d%s — isi year_dec per shot' % (
                        '→'.join(str(y) for y in yrs_), yr, ' (snapshot blok %d)' % pin if not s.get('year_dec') else ''))
    rt = (cfg.get('rail', {}).get('title') or '')
    ym = re.findall(r'\d{4}', rt)
    if ym and rows:
        ys = [shot_years(rows, r['kode'], pin) for r in rows]
        if min(ys) < int(ym[0]) or max(ys) > int(ym[-1]):
            out.append(dict(block=n, shot='*', gate='rail_span', severity='info',
                            msg='rail.title "%s" tidak mencakup tahun shot %d-%d (engine menyesuaikan otomatis)' % (rt, min(ys), max(ys))))
    return out


def _namespace(a):
    """Tentukan CONFIGS_DIR/DATA_DIR per episode. ep1 legacy apa adanya;
    ep2 default scaffold 1258; episode lain wajib --episode-dir/--configs-dir."""
    if a.configs_dir or a.data_dir or a.episode_dir:
        base = a.episode_dir
        if base:
            eng = os.path.join(base, 'engine-block')
            CONFIGS_DIR[0] = a.configs_dir or (os.path.join(eng, 'configs')
                             if os.path.isdir(os.path.join(eng, 'configs'))
                             else os.path.join(base, 'configs'))
            DATA_DIR[0] = a.data_dir or (os.path.join(eng, 'data')
                          if os.path.isdir(os.path.join(eng, 'data'))
                          else os.path.join(base, 'data'))
        else:
            if a.configs_dir: CONFIGS_DIR[0] = a.configs_dir
            if a.data_dir: DATA_DIR[0] = a.data_dir
    elif EPISODE[0] == 2:
        ep2 = os.path.normpath(os.path.join(ENG, '..', '..', 'atlas-chronicle-1258', 'engine-block'))
        CONFIGS_DIR[0] = os.path.join(ep2, 'configs')
        DATA_DIR[0] = os.path.join(ep2, 'data')
    elif EPISODE[0] >= 3:
        print('preflight: episode %d tanpa --episode-dir/--configs-dir; '
              'namespace ep1 tidak boleh dipakai diam-diam' % EPISODE[0])
        sys.exit(2)
    # ep1: CONFIGS_DIR/DATA_DIR default engine-block ep1


# ---- jalur ep2+: plan 04 + deklarasi render 05 [2026-12-29] ------
# Review Opus T2/T3: jalur renderer sah tidak menghasilkan
# configs/blokNN.json atau shot_plan.json engine v1. Mode --plan
# membaca plan 04 + <kode>.deklarasi.json + <kode>.mp4|png.
# Yang tidak bisa diukur = TIDAK DIUKUR (exit 3), bukan PASS.
PIKSEL_TAK_TERUKUR = ('_TIDAK_TERPERIKSA',)


def _frame_segmen(path, tmp):
    """[(label, path png, indeks frame)] awal/tengah/akhir segmen;
    indeks None untuk segmen .png."""
    import subprocess
    if path.endswith('.png'):
        return [('frame', path, None)]
    r = subprocess.run(
        ['ffprobe', '-v', 'error', '-count_frames', '-select_streams',
         'v:0', '-show_entries', 'stream=nb_read_frames', '-of',
         'csv=p=0', path], capture_output=True, text=True, encoding="utf-8")
    n = int(r.stdout.strip() or 0) if r.returncode == 0 else 0
    out = []
    for label, i in (('awal', 0), ('tengah', n // 2), ('akhir', n - 1)):
        f = os.path.join(tmp, '%s-%s.png' % (
            os.path.splitext(os.path.basename(path))[0], label))
        subprocess.run(
            ['ffmpeg', '-v', 'error', '-y', '-i', path, '-vf',
             'select=eq(n\\,%d)' % i, '-frames:v', '1', f],
            capture_output=True)
        if n > 0 and os.path.isfile(f):
            out.append((label, f, i))
    return out


def _metadata_frame(dek, i):
    """Deklarasi piksel renderer untuk frame ke-i segmen: entri
    info_perubahan terakhir yang t-nya <= t frame. {} bila tidak ada."""
    md = {}
    if i is None:
        return md
    for t, info in dek.get('info_perubahan') or []:
        if t > round(i / (info.get('fps') or 24), 3):
            break
        md = info.get('metadata_piksel') or {}
    return md


def preflight_plan(plan_path, segmen_dir, beat_paths=(),
                   gshot_bukti='', catatan=None):
    """-> (fail, tak_diukur): list baris temuan. catatan (list) diisi
    baris informasi: TIDAK BERLAKU dan deklarasi yang tidak diperiksa."""
    import subprocess
    import tempfile
    try:
        from mapstyle.pixel_qc import qc_frame
    except ImportError:
        from pixel_qc import qc_frame
    sys.path.insert(0, os.path.normpath(os.path.join(
        HERE, '..', '..', 'review-qc', 'scripts')))
    from gate_beat_gabungan import periksa, tak_diukur, tidak_diperiksa
    from gate_aturan import flag_tak_terukur
    fail, tak = [], []
    catatan = [] if catatan is None else catatan
    plan = jload(plan_path)
    beats = plan.get('beats') or []
    if not beats:
        fail.append('plan_kosong: %s tanpa beats[]' % plan_path)
    adapter = {}
    for p in beat_paths:
        isi = jload(p)
        for b in isi['beats'] if 'beats' in isi else [isi]:
            adapter[b.get('kode')] = b
    if gshot_bukti:
        cek = os.path.normpath(os.path.join(
            HERE, '..', '..', '..', '..', '04-shot-plan',
            'story-and-shots', 'review-qc', 'scripts',
            'shotplan_check.py'))
        r = subprocess.run(
            [sys.executable, "-X", "utf8", cek, '--manifest', plan_path,
             '--cek-bukti', gshot_bukti], capture_output=True, text=True, encoding="utf-8")
        if r.returncode != 0:
            fail.append('gshot_bukti: %s' % r.stdout.strip()[-300:])
    else:
        tak.append('gshot_bukti: tanpa --gshot-bukti')
    m = re.search(r'\d+', str(plan.get('blok') or ''))
    blok = int(m.group(0)) if m else 0
    with tempfile.TemporaryDirectory() as tmp:
        for beat in beats:
            k = beat.get('kode', '?')
            dpath = os.path.join(segmen_dir, '%s.deklarasi.json' % k)
            seg = next((q for q in (
                os.path.join(segmen_dir, k + e)
                for e in ('.mp4', '.png')) if os.path.isfile(q)), None)
            dek = jload(dpath) if os.path.isfile(dpath) else None
            if dek is None or seg is None:
                tak.append('%s: tanpa deklarasi render/segmen di %s'
                           % (k, segmen_dir))
                continue
            tua = flag_tak_terukur(beat, plan)
            if tua:
                tak.append('%s: %s' % (k, tua))
            if k in adapter:
                fail += ['%s %s' % g for g in periksa(
                    beat, adapter[k], dek, plan)]
                tulisan = tidak_diperiksa(beat, adapter[k])
                if tulisan:
                    catatan.append('DEKLARASI, TIDAK DIPERIKSA %s: %s'
                                   % (k, ', '.join(tulisan)))
            else:
                tak.append('%s: tanpa beat adapter (--beat): gate aturan '
                           'tidak dijalankan' % k)
            alasan = tak_diukur(beat, dek, adapter.get(k))
            if alasan:
                tak.append('%s: %s' % (k, alasan))
            frames = _frame_segmen(seg, tmp)
            if not frames:
                tak.append('%s: frame segmen tidak terbaca' % k)
            if beat.get('peran') != 'peta':
                catatan.append('TIDAK BERLAKU %s: peran %r: gate piksel '
                           'hanya untuk frame peta; hanya ukuran frame '
                           'diperiksa'
                           % (k, beat.get('peran')))
            level = str(beat.get('zoom_jenis') or '')
            level = level if level in ('war', 'micro') else 'kontinu'
            for label, f, i in frames:
                if beat.get('peran') != 'peta':
                    from PIL import Image
                    with Image.open(f) as im:
                        if im.size != (1920, 1080):
                            fail.append('%s@%s UKURAN_FRAME: %s'
                                        % (k, label, im.size))
                    continue
                # label wajib bawaan (Baghdad) hanya milik episode 2
                wajib = beat.get('label_wajib')
                if wajib is None and plan.get('episode', 2) != 2:
                    wajib = []
                # Parameter eksplisit, bukan metadata=: qc_frame menilai
                # dict metadata juga sebagai deklarasi beat (gate aturan),
                # yang di sini sudah dijalankan periksa() di atas.
                md = _metadata_frame(dek, i)
                if md.get('tahun_berganti'):
                    tak.append('%s@%s: tahun berganti, warna merah tahun '
                               'tidak diukur' % (k, label))
                for t in qc_frame(f, level=level, blok=blok, label_wajib=wajib,
                                  **{n: md.get(n) for n in (
                                      'furniture', 'elemen', 'label_rects',
                                      'banner_rects', 'sungai')},
                                  frame_id='%s@%s' % (k, label),
                                  log_path=os.path.join(
                                      segmen_dir, nama_log_qc(blok))):
                    baris = '%s@%s %s: %s' % (k, label, t['kode'], t['pesan'])
                    if t['kode'].endswith(PIKSEL_TAK_TERUKUR):
                        tak.append(baris)
                    elif t['kode'] == 'SUDUT_TIDAK_PUTIH':
                        # border putih = furniture engine v1; renderer
                        # sah tidak menggambarnya: menunggu vonis
                        tak.append(baris + ' [border putih ep2+ menunggu '
                                   'vonis Skipper]')
                    elif t['tingkat'] == 'error':
                        fail.append(baris)
    return fail, list(dict.fromkeys(tak))


def main_plan(argv):
    ap = argparse.ArgumentParser(prog='preflight.py --plan')
    ap.add_argument('--plan', required=True)
    ap.add_argument('--segmen-dir', required=True,
                    help='folder <kode>.mp4|png + <kode>.deklarasi.json')
    ap.add_argument('--beat', action='append', default=[],
                    help='keluaran adapter plan_ke_beat.py')
    ap.add_argument('--gshot-bukti', default='')
    a = ap.parse_args(argv)
    catatan = []
    fail, tak = preflight_plan(a.plan, a.segmen_dir, a.beat, a.gshot_bukti,
                               catatan)
    for x in catatan:
        print(x)
    for x in fail:
        print('FAIL', x)
    for x in tak:
        print('TIDAK DIUKUR', x)
    print('preflight ep2+: %d FAIL, %d TIDAK DIUKUR' % (len(fail), len(tak)))
    return 2 if fail else (3 if tak else 0)


def main():
    if any(x == '--plan' or x.startswith('--plan=') for x in sys.argv[1:]):
        sys.exit(main_plan(sys.argv[1:]))
    ap = argparse.ArgumentParser()
    ap.add_argument('--assets', required=True)
    ap.add_argument('--blocks', default='')
    ap.add_argument('--strict', action='store_true')
    ap.add_argument('--episode', type=int, default=0, help='0 = tebak dari shot_plan.proyek (1204=ep1, selain itu ep2+)')
    ap.add_argument('--episode-dir', default='', help='folder episode (configs/data di <dir>/engine-block/ atau <dir>/); wajib ep3+')
    ap.add_argument('--configs-dir', default='')
    ap.add_argument('--data-dir', default='')
    ap.add_argument('--overrides', default='', help='default: <data-dir>/preflight-overrides.json bila ada')
    ap.add_argument('--deny', default='', help='default: <data-dir>/label-deny-list.json bila ada')
    ap.add_argument('--json', default='')
    ap.add_argument('--md', default='')
    ap.add_argument('--final', action='store_true',
                    help='gate final sesudah render: wajib log QC piksel '
                         'per blok (<assets>/qc-pixel-blokNN.json, prolog '
                         'qc-pixel-prolog.json)')
    ap.add_argument('--qc-pixel', default='',
                    help='path log QC piksel; tanpa --final hanya dibaca '
                         'bila flag ini diberikan')
    ap.add_argument('--gshot-manifest', default='',
                    help='shot manifest blok yang dirender (pasangan '
                         '--gshot-bukti)')
    ap.add_argument('--gshot-bukti', default='',
                    help='bukti PASS G-SHOT terikat hash dari '
                         'shotplan_check --tulis-bukti; wajib ep2+ '
                         'pada --final')
    ap.add_argument('--gshot-blok', default='',
                    help='blok yang bukti G-SHOT-nya diverifikasi')
    ap.add_argument('--asal-aset-manifest', default='',
                    help='manifest asal-aset frame/bukti ke Skipper '
                         '(environment §1J); divalidasi '
                         'cek_asal_aset.py, FAIL = ERROR asal_aset')
    a = ap.parse_args()
    plan = jload(os.path.join(a.assets, 'shot_plan.json'))
    proyek = str(plan.get('proyek', ''))
    # yang tidak dikenali dianggap episode 3+: wajib menunjuk datanya sendiri
    EPISODE[0] = a.episode or (1 if re.search(r'1204|Constantinople|1198', proyek)
                               else 2 if re.search(r'1258|1251|Baghdad', proyek, re.I) else 3)
    _namespace(a)
    _over_p = a.overrides or os.path.join(DATA_DIR[0], 'preflight-overrides.json')
    _deny_p = a.deny or os.path.join(DATA_DIR[0], 'label-deny-list.json')
    over = jload(_over_p) if os.path.exists(_over_p) else {}
    deny = jload(_deny_p)['entries'] if os.path.exists(_deny_p) else []
    baris = plan.get('baris') or []
    if a.blocks:
        blocks = [int(x) for x in a.blocks.split(',') if x]
    elif EPISODE[0] >= 2:
        # blok dari plan sendiri (termasuk >21); plan kosong ditangani gate di bawah
        blocks = sorted({int(m.group(1)) for r in baris
                         for m in [re.match(r'B(\d+)-', r.get('kode', ''))] if m}
                        | {b['blok_nomor'] for b in plan.get('blok', [])
                           if b.get('blok_nomor') is not None}
                        | {0 for r in baris
                           if RE_PROLOG.match(str(r.get('kode', '')))})
    else:
        blocks = list(range(1, 22))
    allf = []
    if not baris:
        allf.append(dict(block=0, shot='*', gate='plan_kosong', severity=sev_ep2(),
                         msg='shot_plan.baris kosong/hilang (plan kosong tidak boleh lolos diam-diam)'))
    ada_baris_p = any(RE_PROLOG.match(str(r.get('kode', ''))) for r in baris)
    if EPISODE[0] >= 2 and ada_baris_p and 0 not in blocks:
        if os.path.exists(_cfg_path(0)):
            allf.append(dict(block=0, shot='*', gate='prolog_dilewati',
                             severity='warn', bagian='prolog',
                             msg='plan memuat baris P tetapi --blocks tanpa 0: prolog tidak diperiksa'))
        else:
            allf.append(dict(block=0, shot='*', gate='config_hilang',
                             severity='error', bagian='prolog',
                             msg='baris prolog (kode P) tanpa config prolog blok00.json di %s' % CONFIGS_DIR[0]))
    for n in blocks:
        prolog_ = EPISODE[0] >= 2 and n == 0
        tanda_ = {'bagian': 'prolog'} if prolog_ else {}
        if not os.path.exists(_cfg_path(n)):
            allf.append(dict(block=n, shot='*', gate='config_hilang', severity=sev_ep2(),
                             msg='config blok%02d.json tidak ada di %s (blok tanpa config tidak dilewati diam-diam)'
                             % (n, CONFIGS_DIR[0]), **tanda_))
            if not prolog_:
                continue        # prolog: gate beat tetap jalan
        try:
            if prolog_:
                allf += run_prolog(a.assets, deny, over, plan)
            else:
                allf += run_block(a.assets, n, deny, over, plan)
        except Exception as e:  # satu blok rusak tidak menghentikan yang lain, tapi tidak ditelan
            allf.append(dict(block=n, shot='*', gate='preflight_error', severity=sev_ep2(),
                             msg='gate blok %d gagal jalan (exception, bukan lolos): %r' % (n, e), **tanda_))
    if FS_COUNT[0] > FS_MAX:
        allf.append(dict(block=0, shot='*', gate='fullscreen',
                         severity='error' if EPISODE[0] == 1 else 'warn',
                         msg='fullscreen %d shot > batas %d per episode (kuota ep1; ep2+ diagnosis)' % (FS_COUNT[0], FS_MAX)))
    # skema shot plan ep2+ (pohon episode->babak->blok->shot->baris VO) +
    # selingan pembuka blok wajib + teks_selingan. ep1 legacy tidak dinilai skema.
    if EPISODE[0] >= 2:
        blok_babak = {b.get('blok_nomor'): b.get('babak') for b in plan.get('blok', [])}
        seen_blok = set()
        for r in baris:
            k = r.get('kode', '?')
            bn = _blok_baris(r)
            def sadd(gate, msg, k=k, bn=bn or 0):
                allf.append(dict(block=bn, shot=k, gate=gate, severity='error', msg=msg))
            if not r.get('episode'):
                sadd('shotplan_skema', 'shot tanpa field episode eksplisit')
            if not (r.get('babak') or blok_babak.get(bn)):
                sadd('shotplan_skema', 'shot tidak tertelusur ke babak (field babak per shot/blok kosong)')
            if bn is None:
                sadd('shotplan_skema', 'shot tidak tertelusur ke blok')
            if r.get('offset_global_dtk') is None:
                sadd('shotplan_skema', 'offset_global_dtk hilang (jeda still tidak terdeteksi)')
            st = r.get('still') or {}
            jenis = st.get('jenis') or r.get('still_jenis')
            if jenis not in STILL_ENUM:
                sadd('shotplan_skema', 'still.jenis %r bukan enum %s' % (jenis, sorted(STILL_ENUM)))
            if jenis in ('panel', 'selingan') and st.get('file') and \
                    not os.path.exists(os.path.join(a.assets, st['file'])):
                sadd('still_file', 'still terdaftar di shot_plan tetapi file tidak ada: %s' % st['file'])
            if bn is not None and bn not in seen_blok:
                seen_blok.add(bn)
                # selingan pembuka blok WAJIB ada (termasuk blok pertama tiap babak)
                if jenis != 'selingan':
                    sadd('teks_selingan',
                         'shot pertama blok %d still.jenis=%r, wajib selingan pembuka blok + teks_selingan' % (bn, jenis))
                if not (r.get('teks_selingan') or '').strip():
                    sadd('teks_selingan', 'selingan pembuka blok tanpa teks_selingan (nama peristiwa+tahun atau quote terverifikasi+atribusi)')
                ts = r.get('teks_selingan') or ''
                jn = r.get('jeda_napas_dtk')
                if not isinstance(jn, (int, float)) or jn <= 0:
                    allf.append(dict(block=bn, shot=k, gate='jeda_napas', severity='warn',
                                     msg='batas blok %d tanpa jeda napas (jeda_napas_dtk kosong/nol): selingan pembuka wajib jeda napas ep2+: baris ringkasan VO di naskah + hening terkunci 3 dtk' % bn))
                elif abs(float(jn) - 3.0) > 0.05 and not (r.get('alasan_jeda_napas') or '').strip():
                    # hening jeda napas TERKUNCI 3 dtk (Skipper memilih A
                    # klip uji 2 JN4 2026-12-22 13:28 WIB, B 5 dtk ditolak;
                    # takaran visual tanpa VO/BGM, konfirmasi saat VO/BGM ada)
                    sadd('jeda_napas',
                         'jeda_napas_dtk %s menyimpang dari kunci 3 dtk tanpa alasan_jeda_napas tertulis (Skipper memilih A klip uji 2 JN4 2026-12-22)' % jn)
                # pembeda jeda napas (Skipper 2026-12-21 14:41): quote + judul babak
                _quote = (r.get('quote') or '').strip()
                _sumber = r.get('sumber_quote') or r.get('teks_selingan_sumber')
                if not (r.get('judul_babak') or '').strip():
                    allf.append(dict(block=bn, shot=k, gate='jeda_napas', severity='warn',
                                     msg='selingan jeda napas blok %d tanpa judul_babak: quote+judul babak adalah pembeda fullscreen antar-babak/antar-blok ep2+' % bn))
                if not _quote and not (r.get('alasan_tanpa_quote') or '').strip():
                    allf.append(dict(block=bn, shot=k, gate='jeda_napas', severity='warn',
                                     msg='selingan jeda napas blok %d tanpa quote (dan tanpa alasan_tanpa_quote tercatat): quote terverifikasi adalah pembeda fullscreen antar-babak/antar-blok ep2+' % bn))
                if (_quote or any(c in ts for c in QUOTE_CHARS)) and not _sumber:
                    sadd('teks_selingan', 'quote selingan jeda napas (field quote / segala bentuk kutip di teks_selingan) tanpa sumber_quote/teks_selingan_sumber (quote tidak boleh dikarang)')
            elif jenis == 'selingan' and ((r.get('quote') or '').strip() or (r.get('judul_babak') or '').strip()):
                # fullscreen lain (war aksi/statis) tidak memakai quote+judul babak
                allf.append(dict(block=bn or 0, shot=k, gate='jeda_napas', severity='warn',
                                 msg='selingan fullscreen non-pembuka %s memakai quote/judul_babak: pembeda itu khusus jeda napas antar-babak/antar-blok' % k))
        for b in plan.get('blok', []):
            bn = b.get('blok_nomor')
            if bn is not None and bn not in seen_blok:
                allf.append(dict(block=bn, shot='*', gate='teks_selingan', severity='error',
                                 msg='blok %d ada di plan.blok tetapi tanpa baris/shot pembuka (selingan pembuka wajib)' % bn))
                if bn == 0:
                    allf[-1]['bagian'] = 'prolog'
    # hibrida still/keymap (Skipper setuju dicoba 2026-12-21 14:40):
    # >90 dtk tanpa peta = peringatan diagnosis tanpa_peta (bukan FAIL),
    # dari rentang visual_utama=still berurutan di shot plan ep2+.
    if EPISODE[0] >= 2:
        _rows = sorted((r for r in baris if r.get('offset_global_dtk') is not None),
                       key=lambda r: float(r['offset_global_dtk']))
        _run_start = None; _run_kode = None
        for r in _rows + [None]:
            _still = r is not None and r.get('visual_utama') == 'still'
            if _still and _run_start is None:
                _run_start = float(r['offset_global_dtk']); _run_kode = r.get('kode', '?')
            if not _still and _run_start is not None:
                _end = float(r['offset_global_dtk']) if r is not None else _run_start
                if _end - _run_start > 90:
                    allf.append(dict(block=0, shot=_run_kode, gate='tanpa_peta', severity='warn',
                                     msg='%.0f dtk tanpa peta sejak %s (>90 dtk): batas identitas hibrida still/keymap, diagnosis bukan FAIL; segmen orang biasa intim boleh dengan alasan tercatat'
                                     % (_end - _run_start, _run_kode)))
                _run_start = None
    # prinsip inti Skipper 2026-12-21 14:45: peta kosong tanpa action
    # tidak boleh lama. Definisi action Skipper 14:49: tidak ada pindah
    # lokasi (pan/zoom/pindah arc bermakna), tidak ada aktivitas map
    # animation (pasukan/rute/panah bergerak, wilayah berubah warna,
    # pin/tag muncul, kontak) dll = jam peta diam berjalan.
    # Rentang visual_utama=peta berurutan tanpa
    # aksi_cerita/aksi_peta dan tanpa still panel/selingan = peta diam;
    # >3 dtk warn peta_diam, >6 dtk wajib alasan_peta_diam tertulis
    # atau ganti visual (vonis Skipper 14:47 condong 3 dtk, disetujui
    # Kowalski; diagnosis/warn bukan FAIL;
    # alasan tercatat = info).
    if EPISODE[0] >= 2:
        _rows = sorted((r for r in baris if r.get('offset_global_dtk') is not None),
                       key=lambda r: float(r['offset_global_dtk']))
        def _peta_diam(r):
            if r is None or r.get('visual_utama') != 'peta':
                return False
            if r.get('aksi_cerita') or (r.get('aksi_peta') or '').strip():
                return False
            _jenis = (r.get('still') or {}).get('jenis') or r.get('still_jenis')
            return _jenis not in ('panel', 'selingan')
        _run = []
        for r in _rows + [None]:
            if _peta_diam(r):
                _run.append(r)
                continue
            if _run:
                _start = float(_run[0]['offset_global_dtk'])
                _last = _run[-1]
                _end = float(r['offset_global_dtk']) if r is not None else \
                    float(_last['offset_global_dtk']) + \
                    float((_last.get('vo') or {}).get('durasi_dtk') or 0)
                _dur = _end - _start
                _alasan = next(((x.get('alasan_peta_diam') or '').strip()
                                for x in _run
                                if (x.get('alasan_peta_diam') or '').strip()), '')
                if _dur > 6 and _alasan:
                    allf.append(dict(block=0, shot=_run[0].get('kode', '?'),
                                     gate='peta_diam', severity='info',
                                     msg='peta diam %.0f dtk sejak %s, alasan %s'
                                     % (_dur, _run[0].get('kode', '?'), _alasan)))
                elif _dur > 6:
                    allf.append(dict(block=0, shot=_run[0].get('kode', '?'),
                                     gate='peta_diam', severity='warn',
                                     msg='peta kosong tanpa action %.0f dtk sejak %s (>6 dtk): wajib alasan_peta_diam tertulis atau ganti visual (still manusia/tempat / aksi peta bermakna); prinsip Skipper 14:45, definisi action Skipper 14:49 (tanpa pindah lokasi / aktivitas map animation), ambang 3 dtk vonis Skipper 14:47'
                                     % (_dur, _run[0].get('kode', '?'))))
                elif _dur > 3:
                    allf.append(dict(block=0, shot=_run[0].get('kode', '?'),
                                     gate='peta_diam', severity='warn',
                                     msg='peta kosong tanpa action %.0f dtk sejak %s (>3 dtk): beri aksi bermakna atau alihkan ke still; prinsip Skipper 14:45, definisi action Skipper 14:49 (tanpa pindah lokasi / aktivitas map animation), ambang 3 dtk vonis Skipper 14:47'
                                     % (_dur, _run[0].get('kode', '?'))))
                _run = []
    # jeda still: >45 dtk warn, >90 dtk wajib alasan (ep2 ERROR bila kosong)
    times = sorted(STILL_TIMES)
    for (t0, k0, _a0), (t1, k1, a1) in zip(times, times[1:]):
        gap = t1 - t0
        if gap > 90:
            if a1 in ALASAN_JEDA:
                allf.append(dict(block=0, shot=k1, gate='jeda_still', severity='info',
                                 msg='jeda still %.0f dtk sesudah %s, alasan %s' % (gap, k0, a1)))
            else:
                allf.append(dict(block=0, shot=k1, gate='jeda_still', severity=sev_ep2(),
                                 msg='jeda still %.0f dtk sesudah %s tanpa alasan_jeda_still sah %s'
                                 % (gap, k0, sorted(ALASAN_JEDA))))
        elif gap > 45:
            allf.append(dict(block=0, shot=k1, gate='jeda_still', severity='warn',
                             msg='jeda still %.0f dtk sesudah %s (>45 dtk)' % (gap, k0)))
    # gate piksel: --final membaca log per blok yang diperiksa (wajib
    # ada); --qc-pixel eksplisit menang; tanpa --final hanya yang
    # eksplisit (pre-render belum ada log)
    if a.qc_pixel:
        allf += _temuan_qc_pixel(a.qc_pixel, a.final)
    elif a.final:
        # ep1 legacy / tanpa daftar blok: satu log bernama lama
        for n in (blocks if EPISODE[0] >= 2 and blocks else [None]):
            allf += _temuan_qc_pixel(
                os.path.join(a.assets, nama_log_qc(n)), True, blok=n)
    # G-SHOT bukti terikat hash (lane D2): pasangan eksplisit selalu
    # diverifikasi lewat shotplan_check --cek-bukti; --final ep2+
    # tanpa pasangan = ERROR (render tanpa PASS pra-render yang
    # terikat manifest ini tidak lolos gate final).
    if bool(a.gshot_manifest) != bool(a.gshot_bukti):
        allf.append(dict(block=0, shot='*', gate='gshot_bukti',
                         severity='error',
                         msg='--gshot-manifest dan --gshot-bukti wajib berpasangan'))
    elif a.gshot_manifest:
        import subprocess as _sp
        _cek = os.path.normpath(os.path.join(
            HERE, '..', '..', '..', '..', '04-shot-plan',
            'story-and-shots', 'review-qc', 'scripts',
            'shotplan_check.py'))
        _cmd = [sys.executable, "-X", "utf8", '-I', _cek, '--manifest',
                a.gshot_manifest, '--cek-bukti', a.gshot_bukti]
        if a.gshot_blok:
            _cmd += ['--blok', a.gshot_blok]
        elif len(blocks) == 1:
            _cmd += ['--blok', str(blocks[0])]
        elif len(blocks) > 1:
            allf.append(dict(block=0, shot='*', gate='gshot_bukti',
                             severity='error',
                             msg='satu bukti G-SHOT untuk %d blok: bukti terikat per blok, jalankan preflight per blok dengan --gshot-blok' % len(blocks)))
        _r = _sp.run(_cmd, capture_output=True, text=True, encoding="utf-8")
        if _r.returncode != 0:
            allf.append(dict(block=0, shot='*', gate='gshot_bukti',
                             severity='error',
                             msg='bukti G-SHOT tidak sah: %s'
                                 % ((_r.stdout + _r.stderr).strip(),)))
    elif a.final and EPISODE[0] >= 2:
        allf.append(dict(block=0, shot='*', gate='gshot_bukti',
                         severity='error',
                         msg='--final ep2+ tanpa --gshot-manifest/--gshot-bukti: bukti PASS G-SHOT terikat hash manifest wajib sebelum render (shotplan_check --tulis-bukti)'))
    # Asal-aset gate (environment §1J, review Opus 2026-12-27 P1-4):
    # frame/bukti ke Skipper yang manifest asal-asetnya diberikan ke
    # preflight divalidasi checker-nya di sini; FAIL = ERROR.
    if a.asal_aset_manifest:
        import subprocess as _sp
        _cek_asal = os.path.normpath(os.path.join(
            HERE, '..', '..', '..', '..', '03-raw-asset',
            'environment', 'review-qc', 'scripts',
            'cek_asal_aset.py'))
        _r = _sp.run([sys.executable, "-X", "utf8", '-I', _cek_asal,
                      a.asal_aset_manifest],
                     capture_output=True, text=True, encoding="utf-8")
        if _r.returncode != 0:
            allf.append(dict(block=0, shot='*', gate='asal_aset',
                             severity='error',
                             msg='manifest asal-aset tidak sah: %s'
                                 % ((_r.stdout + _r.stderr).strip(),)))
    for f in allf:
        if RE_PROLOG.match(str(f['shot'])):
            f['bagian'] = 'prolog'
    utama = [f for f in allf if f.get('bagian') != 'prolog']
    prolog = [f for f in allf if f.get('bagian') == 'prolog']

    def _ringkas(temuan):
        by = {}
        for f in temuan:
            by.setdefault(f['gate'], {}).setdefault(f['severity'], 0)
            by[f['gate']][f['severity']] += 1
        return by

    by = _ringkas(utama)
    print('preflight: %d temuan (fullscreen: %d)' % (len(allf), FS_COUNT[0]))
    for g, v in sorted(by.items()):
        print('  %-16s %s' % (g, v))
    if prolog:
        print('prolog (blok 0): %d temuan' % len(prolog))
        for g, v in sorted(_ringkas(prolog).items()):
            print('  %-16s %s' % (g, v))
    if a.json:
        with open(a.json, 'w', encoding='utf-8') as f:
            json.dump(allf, f, ensure_ascii=False, indent=1)
    if a.md:
        L = ['# Preflight P0 (tanpa render)', '', 'Ringkasan: ' + json.dumps(by, ensure_ascii=False), '']

        def _bagian(temuan):
            for g in sorted(_ringkas(temuan)):
                L.append('## ' + g)
                cur = None
                for f in temuan:
                    if f['gate'] != g:
                        continue
                    if f['block'] != cur:
                        cur = f['block']
                        L.append('\n### B%02d' % cur)
                    L.append('- %s [%s] %s' % (f['shot'], f['severity'], f['msg']))
                L.append('')

        _bagian(utama)
        if prolog:
            L += ['# Prolog (blok 0)', '',
                  'Ringkasan prolog: ' + json.dumps(_ringkas(prolog), ensure_ascii=False), '']
            _bagian(prolog)
        with open(a.md, 'w', encoding='utf-8') as f:
            f.write('\n'.join(L))
    warns = sum(1 for f in allf if f['severity'] == 'warn')
    errors = sum(1 for f in allf if f['severity'] == 'error')
    if errors:
        print('preflight: %d ERROR (gate keras)' % errors)
        sys.exit(2)
    if a.strict and warns:
        sys.exit(2)


if __name__ == '__main__':
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
