"""Gate model acuan prolog 30s manual (Skipper 2026-12-27 19:38
"Aku cocok dengan model 30s tadi. Yang full kurang").

Satu definisi deklarasi model 30s; dipakai gate 04 dan 08
(cek_model_30s_beat, hanya zoom kontinu — war/micro bebas
deklarasi 30s, review Opus P0-5). Kepadatan label diputuskan Skipper 2026-12-27 19:45
"Seperti 30s": label kaya 12-24 zoom menengah/dekat
(terukur manual 23/24), bukan renggang 4-7 full; dunia
tetap renggang §1A — ditegakkan di sini.
Wash model diputuskan Skipper 2026-12-27 19:41 "Opsi C":
opsi C border+tint, dunia tint saja, reveal sesudah kamera
settle ala 30s — ditegakkan wash_warna.py §1M (field
reveal per entri wash), bukan modul ini. Wash colour per
pihak bebas, tetangga beda (§1M). Blend ujung zoom
diputuskan Skipper 2026-12-27 19:43 "Sesuai dengan yang
30s": blend 7 frame awal zoom + 8 frame akhir zoom (24fps)
adalah grammar, bukan cacat manual — ditegakkan di sini.
Base flash diputuskan Skipper 2026-12-27 19:43 "DEM dong":
base wajib DEM, NE+SR grade v4 ditolak walau terlabel UJI.
Timing subtitle diputuskan Skipper 2026-12-27 19:45 "Ikuti
30s": ganti kartu subtitle pada detik tetap yang dinyatakan
shot-plan ala 30s manual, bukan bobot panjang teks ala
prolog full — ditegakkan di sini.
Transisi label diputuskan Skipper 2026-12-27 19:46
"Transisi label muncul dll juga 30s itu ciamik": label/pin/
jalan muncul-hilang ramp alpha linear terhadap span derajat
frame (bukan pop, bukan fade waktu tetap), ambang per kelas
terukur dari script klip 30s — ditegakkan di sini.
Analisa deep 2026-12-27 19:48 "Analisa deep lagi yang 30s
itu yang bisa dijadikan aturan": grammar kamera/reveal/
match-zoom/chip/marker/sungai/tabrak-label/pin-ring/jalan/
ken-burns/SFX-offset/font-dinamis/set-morph terukur dari
script klip 30s (720 frame) — ditegakkan di sini. Yang
bertentangan keputusan lama (warp panel DEM, kompas code,
graticule/grain/vignette, plakat subtitle satu baris, chip
geometri, audio satu-pass/BGM tetap, marker titik code,
base zoom NE+SR) TIDAK dikunci di sini dari analisa saja:
pertanyaan 8-15 environment §1O SELESAI divonis Skipper
2026-12-27 19:53-20:03 (catatan vonisnya di paragraf
berikut), bukan lagi pertanyaan terbuka.
Vonis Skipper 2026-12-27 19:53 WIB pertanyaan 8-11:
8 "Ikuti 30s" warp panel DEM langkah grammar sah;
9 "Compass pakai generatif" kompas aset generatif alpha,
bukan code-drawn; 10 "Sesuaikan dengan 30s" graticule+
grain+vignette grammar; 11 "Boleh" plakat subtitle satu
baris ala 30s boleh (plakat terkunci 2 baris tetap boleh).
12 chip code diputuskan Skipper 2026-12-27 20:03 "C3c ini
ga pernah aku kunci. Hapus aja itu. Ganti yang code merah
blip putih tadi dari 30s itu": C3c dihapus dari repo
(aset/katalog/model/gate), chip tahun satu-satunya =
code model 30s merah blip teks putih-krem 0,6 dtk saat
tahun berganti, selain itu parchment tinta — ditegakkan
di sini. 13 "cuma buat uji, generate lagi ketika
full": audio satu-pass hanya UJI, bukan produksi.
14 "Pakai yang di lock aja agar konsisten": marker kota
pin city-pin terkunci sejak world, titik code dilarang.
15 "Gapapa seperti 30s asal tidak rusak dan rancu":
NE+SR sah khusus leg zoom world->menengah dengan syarat
§1O; flash/panel tetap DEM.
Bug mask Skipper 2026-12-27 19:59 "Oh. Tanpa bingkai":
coverage mask di luar panel wajib 0, kanvas warp tidak
berwarna, bingkai pucat persegi tengah zoom dilarang —
ditegakkan di sini. Catatan vonis 1-15 + bug ini satu
rumah kanonik environment §1O/§1M; shot-plan 04, renderer
05, audio 06, assembly 07, QC 08 hanya menunjuk ke sana
(Skipper 2026-12-27 19:59 "Catat ini sebagai catatan ke
shot plan, renderer, qc dll ya").
Bug mask divonis Skipper 2026-12-27 19:59 "Oh. Tanpa
bingkai": coverage luar panel warp wajib tepat 0, kanvas
warp transparan (warp_cakupan.py), bingkai pucat dilarang.
Lima vonis terkunci Skipper 2026-12-28 07:03 WIB "Kunci
kelimanya sesuai saranmu": (1) FPS 24 ep2+ (FPS_KANONIK di
modul ini, satu rumah; gate/renderer lain mengimpor, tidak
menyalin angka), (2) jalur renderer sah ep2+ =
render_frame_peta.py, engine v1 hanya riwayat/ep1,
(3) burn-in subtitle pemilik assembly 07, segmen 05 bersih
kecuali pratinjau UJI eksplisit (mode_uji), (4) wash hilang
dihitung sejak wash penuh (penuh_detik -> hilang_mulai_detik
>= penuh + durasi tampil minimum), (5) mask status TEST +
banner status UJI, keduanya belum dikunci sebagai aset;
yang terkunci adalah keputusannya, klaim terkunci FAIL.
Cek bersamanya cek_lima_vonis di modul ini (pola cek bersama
existing), dipanggil gate 04 dan 08.
"""
import pathlib
import numpy as np
import glob
import json
import os

WAJIB = {
 "pin_aset": "city-pin-terkunci",
 "pin_hierarki": True,
 "furniture_segar_per_frame": True,
 "warp": False,
 "border_frame": False,
 "wash_reveal": "sesudah-kamera-settle",
 "chip_merah_hanya_tahun_berubah": True,
 "chip_tahun_model": "code-30s-merah-blip-putih",
 "chip_tahun_geometri": "x96-y84-h60-r6-outline2-shadow4-5",
 "chip_tahun_font": "alegreyasans-bold-38",
 "chip_tahun_warna_blip": "fill-179-38-30-teks-255-243-214",
 "chip_tahun_warna_biasa": "fill-248-235-203-242-teks-tinta-62-44-28",
 "chip_c3c": False,
 "sfx_terikat_reveal": True,
 "encode_preset": "medium",
 "blend_awal_zoom_frame": 7,
 "blend_akhir_zoom_frame": 8,
 "subtitle_timing": "detik-tetap",
 "label_transisi": "ramp-alpha-linear-span-deg",
 "label_region_ramp_deg": "32-ke-25-fadeout-17.5-ke-13.5",
 "label_tactical_ramp_deg": "18.5-ke-14",
 "label_kota_penting_ramp_deg": "alpha1-sejak-world-360",
 "label_kota_cerita_ramp_deg": "32-ke-25-fadeout-17.5-ke-13.5",
 "label_kota_tambahan_ramp_deg": "30-ke-24-fadeout-17.5-ke-13.5",
 "label_alpha_min": 0.02,
 "label_prioritas_tabrakan": "negara-geo-laut-sungai-penting-cerita-tambahan",
 "kamera_ease": "cubic-in-out",
 "skala_zoom": "log-linear",
 "anchor_zoom": "lerp-anchor-kota",
 "proyeksi_morph": "robinson-ke-mercator-linear-e",
 "settle_awal_zoom_frame": 6,
 "settle_akhir_zoom_frame": 7,
 "match_zoom_durasi_detik": 3.2,
 "match_zoom_ease": "smoothstep",
 "tile_border_fade_skala": "2.5-ke-6",
 "wash_reveal_durasi_detik": 1.5,
 "wash_reveal_ease": "cubic-in-out",
 "chip_merah_pop_detik": 0.6,
 "marker_kota": "pin-city-pin-terkunci-sejak-world",
 "marker_titik_code": False,
 "audio_satu_pass": "hanya-uji-regenerate-full",
 "base_zoom_leg": "ne-sr-grade-v4-world-ke-menengah-syarat-1o",
 "sungai_masuk_e": "0.55-ke-1",
 "label_tabrakan_pad_px": 4,
 "label_kotak_tabrakan": "0.94w-x-0.58h",
 "pin_ring": "dia/2+3-outline2-alpha200",
 "jalan_dash_main": "17-11-w5-glow22-blur8",
 "jalan_dash_sekunder": "14-11-w4",
 "jalan_lengkung": "kuadratik-bend-0.09/-0.07-selang-seling",
 "still_kenburns_persen": 4,
 "still_kenburns_arah": "linear-centre-crop",
 "sfx_offset_event_detik": 0.05,
 "sfx_marker_setelah_wash_detik": 0.3,
 "font_dinamis": "base*(2000/frame_km)^0.18-clamp-0.72base-1.02max",
 "set_morph_span_deg": "19-ke-13.5",
 "kepadatan_label": "kaya-30s",
 "warp_panel_dem": "langkah-blend-cakupan-furniture-segar",
 "warp_kanvas": "transparan-coverage-nol",
 "kompas": "generatif-alpha",
 "graticule": "alpha0.30-fade-e0-ke-0.55",
 "grain_kertas": "screen-space-sigma2.2-seed-tetap",
 "vignette": "tepi-9persen-90px",
 "mask_coverage_luar_panel": 0,
 "bingkai_pucat": False,
}
# Layar tidak boleh membeku lebih lama dari ini, detik [TEST]. Asalnya
# tahanan terlama di prolog terkunci: peta dunia P-01 5 detik (4,625
# di bukti videonya). Diukur renderer dari frame jadi; subtitle tidak
# dihitung sebagai gerak.
LAYAR_BEKU_MAKS_DETIK = 5.0


def cek_layar_beku(detik, nama=""):
    """[pesan] dari `layar_beku_detik` deklarasi render."""
    if not isinstance(detik, (int, float)) or isinstance(detik, bool) \
            or detik <= LAYAR_BEKU_MAKS_DETIK:
        return []
    return ["%s: layar tidak berubah %.1f detik (maks %g): beri gerak, "
            "perpanjang zoom, atau pecah adegannya" % (
                nama, detik, LAYAR_BEKU_MAKS_DETIK)]


def jeda_beku_rencana(beat, detik_kata):
    """Rentang terlama tanpa gerak di beat peta zoom kontinu, dihitung
    dari plan: kamera, wash, jalur dan sungai menyala, kotak tahun.
    `detik_kata(kata)` -> detik kata itu diucapkan, atau None."""
    dur = beat.get("durasi_detik")
    z = beat.get("zoom") or {}
    if not isinstance(dur, (int, float)):
        return None
    gerak = [(0.0, 0.0), (float(dur), float(dur))]
    if z.get("gerak") != "tahan" and isinstance(
            z.get("durasi_detik"), (int, float)):
        a = float(z.get("mulai_detik") or 0)
        gerak.append((a, a + z["durasi_detik"]))
    for w in (beat.get("deklarasi_warna") or {}).get("wash") or []:
        p, h = w.get("penuh_detik"), w.get("hilang_mulai_detik")
        if isinstance(p, (int, float)):
            gerak.append((p - WAJIB["wash_reveal_durasi_detik"], p))
        if isinstance(h, (int, float)) and h < dur:
            gerak.append((h, h + 0.5))
    jalan = beat.get("jalan") if isinstance(
        beat.get("jalan"), dict) else {}
    for s in (jalan.get("sorot") or []) + (
            beat.get("sungai_sorot") or []):
        t = detik_kata(s.get("kata_pemicu"))
        if t is not None:
            gerak.append((t, t + float(s.get("durasi_detik", 1.5))))
    for s in beat.get("sungai_padam") or []:
        t = detik_kata(s.get("kata_pemicu"))
        if t is not None:
            gerak.append((t, t + 1.0))
    kp = beat.get("kartu_peta") or {}
    if kp:  # kartu di peta juga gerak
        for k_, lama_ in (("nama_detik", 0.6), ("kota_detik", 0.5), ("vo_selesai_detik", 0.45)):
            if isinstance(kp.get(k_), (int, float)):
                gerak.append((kp[k_] - 0.2, kp[k_] - 0.2 + lama_))
    beku, ujung = 0.0, 0.0
    for a, b in sorted(gerak):
        beku, ujung = max(beku, a - ujung), max(ujung, b)
    return round(beku, 2)


PLAKAT_SUBTITLE_BOLEH = ("satu-baris-30s", "terkunci-dua-baris")

# --- Skema kanonik 04-08 bersama (review Opus P0-5/P0-7,
# 2026-12-28): satu definisi di modul ini, dipanggil gate 04
# shotplan_check dan gate 08 gate_aturan — jangan salin.
# Rumah tertulisnya manifest-contract.md 04 ("Skema kanonik
# 04-08"). Angka ambang di bawah operasionalisasi checker,
# bukan angka Skipper.
#
# Ambang merah chip tahun §1O (P2: GA selisih>=50 lawan SC
# >=60 disatukan ke satu konstanta ini). Blip terkunci
# (179,38,30) dan event red (154,44,36) lolos; parchment
# (248,235,203) dan tinta gelap gagal.
AMBANG_MERAH_R_MIN = 120
AMBANG_MERAH_SELISIH_MIN = 50

# Jenis bbox overlay environment yang dihitung ke anggaran
# <=5% layar. Base map/wash/label/pasukan/banner/shield/
# subtitle/tahun bukan overlay environment.
ENV_OVERLAY_JENIS = frozenset({
    "inset", "legend", "kompas", "terrain-dressing",
    "environment-dressing", "furniture-environment"})
ENV_OVERLAY_MAKS_PERSEN = 5.0


def _angka(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def merah_rgb(rgb):
    """True bila rgb [r,g,b] merah terbaca (ambang bersama)."""
    if not (isinstance(rgb, (list, tuple)) and len(rgb) == 3
            and all(_angka(c) for c in rgb)):
        return False
    r, g, b = (float(c) for c in rgb)
    return (r >= AMBANG_MERAH_R_MIN
            and r - g >= AMBANG_MERAH_SELISIH_MIN
            and r - b >= AMBANG_MERAH_SELISIH_MIN)


def persen_environment_overlay(overlay):
    """(persen|None, [pesan]) dari deklarasi kanonik
    environment_overlay{frame_px:[W,H], bbox_terburuk:
    [{jenis, bbox_px:[x0,y0,x1,y1]}]}: jumlah luas bbox
    (tumpang-tindih dihitung dobel, konservatif) / luas
    frame * 100. [] = 0%. Definisi ukur satu-satunya untuk
    gate 04 dan 08; environment_persen angka jadi adalah
    alias deprecated (manifest-contract 04)."""
    if not isinstance(overlay, dict) or not overlay:
        return None, ["environment_overlay kosong: environment "
                      "<=5% wajib terukur {frame_px:[W,H], "
                      "bbox_terburuk:[{jenis,bbox_px:"
                      "[x0,y0,x1,y1]}]} di frame terburuk"]
    fp = overlay.get("frame_px")
    if not (isinstance(fp, (list, tuple)) and len(fp) == 2
            and all(_angka(x) and x > 0 for x in fp)):
        return None, [f"environment_overlay.frame_px {fp!r} "
                      "must be [W,H] numerik > 0"]
    bb = overlay.get("bbox_terburuk")
    if not isinstance(bb, list):
        return None, ["environment_overlay.bbox_terburuk must "
                      "be a list ([] = tanpa overlay, 0%)"]
    luas = 0.0
    pesan = []
    for e in bb:
        if not isinstance(e, dict) \
                or e.get("jenis") not in ENV_OVERLAY_JENIS:
            pesan.append(
                "environment_overlay bbox jenis "
                f"{(e.get('jenis') if isinstance(e, dict) else e)!r} "
                f"not in {sorted(ENV_OVERLAY_JENIS)} "
                "(subtitle/tahun/label/pasukan bukan overlay "
                "environment)")
            continue
        box = e.get("bbox_px")
        if not (isinstance(box, (list, tuple)) and len(box) == 4
                and all(_angka(x) for x in box)
                and 0 <= box[0] < box[2] <= fp[0]
                and 0 <= box[1] < box[3] <= fp[1]):
            pesan.append(
                f"environment_overlay {e['jenis']} bbox_px "
                f"{box!r} invalid di frame {list(fp)}")
            continue
        luas += (box[2] - box[0]) * (box[3] - box[1])
    return luas / (fp[0] * fp[1]) * 100.0, pesan


def cek_banner_dua_layer(pasukan=None, banner_lama=None,
                         banner_tampil=False):
    """Deklarasi banner dua layer skema kanonik 04-08:
    pasukan[].banner{layer1_ref, layer2_ref, coa_centered,
    margin_px}. banner_lama = field atas banner[].layer1/
    layer2, alias deprecated yang masih diterima gate 08
    (manifest-contract 04); banner_tampil True (furniture
    banner / wujud banner) tanpa deklarasi apa pun FAIL.
    Struktur dua layer saja yang dicek di sini; status set
    file banner UJI terkunci keputusannya [LOCKED Skipper
    2026-12-28 07:03 "Kunci kelimanya sesuai saranmu"],
    fungsi ini tidak mengunci asetnya."""
    pesan = []
    ada_deklarasi = False
    for p in pasukan if isinstance(pasukan, list) else []:
        if not isinstance(p, dict):
            continue
        banner = p.get("banner")
        if p.get("wujud") != "banner" \
                and not isinstance(banner, dict):
            continue
        ada_deklarasi = True
        pihak = p.get("pihak")
        if not isinstance(banner, dict) \
                or not banner.get("layer1_ref") \
                or not banner.get("layer2_ref"):
            pesan.append(
                f"pasukan {pihak!r} banner wajib layer1_ref+"
                "layer2_ref file terpisah (skema kanonik 04-08 "
                "pasukan[].banner; set banner status UJI, "
                "belum dikunci)")
        elif banner.get("coa_centered") is not True \
                or not _angka(banner.get("margin_px")) \
                or banner["margin_px"] < 8:
            pesan.append(
                f"pasukan {pihak!r} banner CoA wajib centered "
                "margin_px>=8 dari border bendera (skema "
                "kanonik 04-08)")
    if banner_lama:
        ada_deklarasi = True
        for e in banner_lama if isinstance(banner_lama, list) \
                else [banner_lama]:
            if not isinstance(e, dict) or not e.get("layer1") \
                    or not e.get("layer2"):
                pesan.append(
                    "banner[] (deprecated, skema kanonik "
                    "pasukan[].banner.layer1_ref/layer2_ref) "
                    "wajib layer1 base alpha + layer2 CoA aset "
                    "terpisah")
            elif e.get("coa_centered") is not True \
                    or not _angka(e.get("margin_px")) \
                    or e["margin_px"] < 8:
                pesan.append(
                    "banner[] (deprecated) CoA wajib centered "
                    "margin_px>=8 dari border bendera")
    if banner_tampil and not ada_deklarasi:
        pesan.append(
            "banner tampil tanpa deklarasi dua layer "
            "pasukan[].banner{layer1_ref,layer2_ref,"
            "coa_centered,margin_px} (skema kanonik 04-08; "
            "set banner status UJI, belum dikunci)")
    return pesan


def cek_kartu_subtitle(kartu):
    """Subtitle satu pada satu waktu (P0-7): daftar kartu
    detik tetap subtitle_kartu[] {teks, mulai_detik,
    selesai_detik} boleh banyak asal intervalnya tidak
    tumpang tindih — kartu berganti di dalam beat sah, dua
    tampil bersamaan dilarang. Entri string tanpa waktu
    hanya sah tunggal (daftar string >1 tidak bisa
    membuktikan satu-pada-satu-waktu). Burn-in subtitle
    pemilik assembly 07 [LOCKED Skipper 2026-12-28 07:03
    "Kunci kelimanya sesuai saranmu"], segmen 05 bersih
    kecuali pratinjau UJI; cek ini hanya jadwal tampilnya,
    pemilik burn-in dicek cek_lima_vonis."""
    if kartu is None:
        return []
    if not isinstance(kartu, (list, tuple)):
        return [f"subtitle_kartu {kartu!r} bukan daftar kartu "
                "{teks, mulai_detik, selesai_detik}"]
    if len(kartu) <= 1 and not any(
            isinstance(e, dict) for e in kartu):
        return []
    interval = []
    for e in kartu:
        if not isinstance(e, dict):
            return ["daftar subtitle >1 entri tanpa waktu "
                    "tidak membuktikan satu pada satu waktu; "
                    "nyatakan subtitle_kartu[] {teks, "
                    "mulai_detik, selesai_detik} detik tetap, "
                    "kartu berganti boleh, dua tampil "
                    "bersamaan dilarang"]
        mulai = e.get("mulai_detik", e.get("mulai"))
        selesai = e.get("selesai_detik", e.get("selesai"))
        if not (_angka(mulai) and _angka(selesai)
                and 0 <= mulai < selesai):
            return [f"kartu subtitle {e!r} wajib mulai_detik<"
                    "selesai_detik numerik >=0 (detik tetap "
                    "§1O)"]
        interval.append((float(mulai), float(selesai)))
    interval.sort()
    for (m1, s1), (m2, s2) in zip(interval, interval[1:]):
        if m2 < s1:
            return [f"kartu subtitle tumpang tindih "
                    f"{m1:g}-{s1:g} dtk dengan {m2:g}-{s2:g} "
                    "dtk: subtitle satu pada satu waktu, "
                    "daftar kartu detik tetap boleh berganti "
                    "tetapi tidak tampil bersamaan"]
    return []


# --- Lima vonis terkunci Skipper 2026-12-28 07:03 WIB
# "Kunci kelimanya sesuai saranmu" (environment §1O/§1M):
# satu definisi di modul ini, dipanggil gate 04 dan 08
# (cek_lima_vonis) dan diimpor renderer 05 — jangan salin
# angka/nilai ini ke gate/renderer lain.
FPS_KANONIK = 24                    # vonis 1: ep2+ wajib 24
JALUR_RENDERER_SAH_EP2 = "render_frame_peta.py"  # vonis 2
SUBTITLE_DIBAKAR_DI = "07-assembly"              # vonis 3
MASK_STATUS_KUNCI = "TEST"          # vonis 5: belum dikunci
BANNER_STATUS_KUNCI = "UJI"         # vonis 5: belum dikunci
try:  # durasi tampil minimum wash: rumahnya wash_warna §1M
    from wash_warna import (  # noqa: E402
        WASH_HILANG_SETELAH_DETIK_MIN as _WASH_TAMPIL_MIN)
except Exception:  # modul dimuat tanpa folder scripts di path
    _WASH_TAMPIL_MIN = 2.0
WASH_TAMPIL_PENUH_MIN_DETIK = _WASH_TAMPIL_MIN   # vonis 4

# --- Blend antar panel (cacat Skipper 2026-12-28 frame 4s
# bukti prolog: kotak inset panel span24 kanan atas): panel
# berikut DILARANG tampil sebagai inset sepanjang zoom.
# Blend coverage panel berikut hanya jendela 7 frame awal /
# 8 frame akhir zoom (model 30s, sama dengan deklarasi
# blend_awal/akhir_zoom_frame di WAJIB) dan/atau jendela
# 8 frame setara sebelum batas langkah panel internal
# (>2 panel); di luar jendela base = warp panel kini saja.
# Coverage blend wajib feathered (blur alpha) supaya tidak
# ada tepi kotak keras. Feather + ambang gradien di bawah
# angka checker (operasionalisasi QC), bukan angka Skipper:
# feather 24px pada lebar frame 1920 (diskala lebar frame),
# gradien coverage efektif per piksel maks 0,08 — coverage
# keras 0->1 bergradien 1,0 FAIL, feathered ~0,017 PASS.
# Renderer mencatat metriknya di info/deklarasi
# tepi_panel{maks_gradien_coverage,status} untuk gate 08.
BLEND_AWAL_ZOOM_FRAME = 7
BLEND_AKHIR_ZOOM_FRAME = 8
FEATHER_TEPI_PANEL_PX_1920 = 24.0
AMBANG_GRADIEN_COVERAGE_TEPI_PANEL = 0.08

# Komposit panel bertingkat (cacat Skipper 2026-12-28: frame
# abu-biru, bingkai/kotak detik 24-25, strip berpiksel
# detik 9): tepi panel hanya di-taper ke dalam rect. Angka
# checker, bukan angka Skipper.
TAPER_PANEL_MAKS_PX_1920 = 420.0
TAPER_PANEL_MIN_PX = 24.0
# Penghalusan gerigi tepi mask wash (sigma px pada 1920).
MASK_HALUS_SIGMA_PX_1920 = 3.0
# Lapisan garis sungai hanya garis: piksel ber-alpha di
# frame di atas fraksi ini = layer penuh (frame abu-biru).
SUNGAI_FRAKSI_PIKSEL_MAKS = 0.15
# Jalan vs pin: simpang proyeksi kota yang sama di layer
# jalan (bbox frame) dan layer pin (kamera) maks (px).
SIMPANG_JALAN_PIN_MAKS_PX = 4.0


def cek_lapisan_sungai(fraksi_piksel):
    """[FAIL] layer sungai menutup frame (bukan garis)."""
    if fraksi_piksel > SUNGAI_FRAKSI_PIKSEL_MAKS:
        return ["layer sungai menutup %.0f%% frame > %.0f%%: "
                "alpha garis hilang, frame abu-biru (cacat "
                "Skipper 2026-12-28 detik 23)"
                % (100 * fraksi_piksel,
                   100 * SUNGAI_FRAKSI_PIKSEL_MAKS)]
    return []


def cek_jalan_sejajar(simpang_px):
    """[FAIL] node jalan bergeser dari pin kota yang sama."""
    if simpang_px > SIMPANG_JALAN_PIN_MAKS_PX:
        return ["jalan vs pin simpang %.1fpx > %.0fpx: titik "
                "kota dobel saat zoom (cacat Skipper "
                "2026-12-28 detik 24)"
                % (simpang_px, SIMPANG_JALAN_PIN_MAKS_PX)]
    return []


def cek_tata_label(tata, settle=False):
    """[FAIL] tata nama-pin frame.

    tata: {tabrak_label_pin, tabrak_label_label,
    pin_tanpa_nama, nama_tanpa_pin, kota_disembunyikan}.
    Tabrakan dan pasangan putus FAIL di semua frame; kota
    penuh alpha di frame yang disembunyikan karena tak ada
    tempat FAIL hanya di frame settle.
    """
    out = []
    for kunci, pesan in (
            ("tabrak_label_pin", "nama menimpa pin/medali"),
            ("tabrak_label_label", "nama menimpa nama"),
            ("pin_tanpa_nama", "pin tanpa nama"),
            ("nama_tanpa_pin", "nama tanpa pin")):
        if tata.get(kunci):
            out.append("%s: %r (Skipper 2026-12-28)"
                       % (pesan, tata[kunci]))
    if settle and tata.get("wilayah_hilang"):
        out.append("label wilayah wajib tidak tergambar di frame "
                   "settle (di luar frame/kalah cap/tabrakan): %r "
                   "(2026-12-28)" % tata["wilayah_hilang"])
    if settle and tata.get("kota_disembunyikan"):
        out.append("kota hilang di frame settle, tak ada "
                   "tempat nama: %r" % tata["kota_disembunyikan"])
    return out


# --- Panel DEM palet v4 per lokasi (Lane A paket 1, 2026-12-28):
# konstanta terpusat di sini, jangan disebar ke script panel.
# Status panel UJI sampai vonis mata Skipper (keputusan tertunda
# rencana paket 1 #1); lebar 2560 usulan rencana, BUKAN vonis
# (keputusan tertunda #3: 2560 vs 1920/3840).
PANEL_DEM_STATUS = "UJI"
PANEL_DEM_LEBAR_UJI = 2560
PANEL_DEM_ASPEK_UJI = (16, 9)
PANEL_DEM_RESEP = "palet-v4"
PANEL_DEM_JENIS_BASE = "polos"
# Definisi frame_km disamakan integrasi paket 1 2026-12-28:
# frame_km beat/panel[] plan = NOMINAL zoom beat (dari_km/ke_km,
# panel[-1].frame_km == ke_km == frame_km beat; contoh span24 ->
# nominal 2000, span12 -> nominal 800). Lebar geografis panel
# aset adalah besaran lain: frame_km_panel = span_deg x 93,
# dicatat meta panel + MANIFEST sebagai frame_km_panel (span24
# -> 2232, span12 -> 1116), TIDAK menggantikan nominal beat dan
# tidak ada rumus sah nominal -> span (span dari bbox).
FRAME_KM_PER_SPAN_DEG = 93        # frame_km_panel = span_deg x 93
TILE_DENSITAS_MIN = 1.5           # densitas tile >= 1,5x densitas frame

# --- Ketajaman tengah zoom (vonis Skipper 2026-12-28 08:36
# "Tajamkan tengah zoom dulu sebelum push"): zoom world
# span360 langsung ke span24 = warp panel world membesar
# 15x, tengah zoom blur (varians Laplacian area tengah
# frame 10s bukti lama 42,5 vs 1715,9 di 12s). Perbaikan
# dari sumber: panel perantara DEM span120/64/40 + panel
# dipakai resolusi native (tidak di-resize turun ke frame
# sebelum warp). Angka di bawah angka checker, bukan
# angka Skipper: rasio langkah antar panel berurutan maks
# 3,2 dan rasio upscale efektif panel (span panel/span
# panel berikut x 1920/lebar native panel) maks 3,0 —
# langkah 360->24 lama rasio 15 FAIL, tangga
# 360->120->64->40->24 maks langkah 3,0/upscale 3,0 PASS.
# Panel world Mercator DEM murni sah (vonis Skipper
# 2026-12-28 09:32 "Gapapa" + 09:56 unduh tile DEM
# world): satu proyeksi leg world->subjek, yang berubah
# hanya labeling. Robinson superseded: panel
# robinson1920 ditolak apa pun — termasuk semua panel
# Robinson atau panel tunggal terdeklarasi rapi (vonis
# Skipper 2026-12-28 19:41 "Lah? Perbaiki dong" sesudah
# gate masih menerima robinson1920 terdeklarasi).
# SPAN_WORLD_ROBINSON_MIN kini hanya ambang panel world
# untuk wajib anchor, bukan kewajiban Robinson.
RASIO_LANGKAH_PANEL_MAKS = 3.2
RASIO_UPSCALE_EFEKTIF_MAKS = 3.0
SPAN_WORLD_ROBINSON_MIN = 180.0


def upscale_wilayah_maks(panel_rect, ukuran=(1920, 1080), sel=10):
    """Upscale efektif TERBURUK di wilayah frame.

    panel_rect: [(rect(x0,y0,x1,y1) koordinat frame, faktor
    upscale = piksel frame per piksel sumber, bobot 0..1)].
    Tiap titik grid memakai panel paling tajam yang menutupnya
    (bobot >= 0,5); titik di luar semua rect memakai panel
    dasar (rect pertama, yang tergambar di bawahnya). Celah
    tanpa piksel bukan cacat upscale dan tidak diukur di sini.
    cek_rasio_upscale_
    zoom hanya menilai tangga span dan menganggap panel berikut
    menutup seluruh frame: panel berpusat geser meninggalkan
    satu SISI frame memakai panel dunia (sisi kanan buram).
    """
    w, h = ukuran
    xs = (np.arange(w // sel) + 0.5) * sel
    ys = (np.arange(h // sel) + 0.5) * sel
    # hitungan array, hasil sama dengan perulangan per titik (dites);
    # dipanggil tiap frame, versi perulangan ~30 ms per panggil
    peta = np.full((len(ys), len(xs)), np.inf)
    for r, f, b in panel_rect:
        if b >= 0.5:
            area = np.ix_((ys >= r[1]) & (ys <= r[3]),
                          (xs >= r[0]) & (xs <= r[2]))
            peta[area] = np.minimum(peta[area], f)
    peta[np.isinf(peta)] = panel_rect[0][1]
    return max(0.0, float(peta.max()))


def cek_upscale_wilayah(faktor):
    """[FAIL] satu wilayah frame ter-upscale di atas ambang."""
    if faktor > RASIO_UPSCALE_EFEKTIF_MAKS + 0.01:
        return ["sebagian frame ter-upscale %.2fx > ambang checker "
                "%.1fx: sisi frame buram (panel halus tidak "
                "menutup frame; pusatkan panel pada frame kamera "
                "dari sumber, 2026-12-28)"
                % (faktor, RASIO_UPSCALE_EFEKTIF_MAKS)]
    return []


def cek_rasio_upscale_zoom(panel):
    """[pesan FAIL] tangga panel zoom terlalu curam.

    panel: [{span_deg, lebar_px?}] urut zoom-in (span
    menurun) atau zoom-out (menaik; dinilai terbalik).
    FAIL bila rasio langkah antar panel berurutan >
    RASIO_LANGKAH_PANEL_MAKS atau upscale efektif panel
    pada ujung langkahnya > RASIO_UPSCALE_EFEKTIF_MAKS:
    zoom menyeberang span jauh tanpa panel perantara =
    tengah zoom warp membesar blur (cacat Skipper
    2026-12-28). lebar_px hilang = dianggap 1920 (frame),
    bukan dikarang lebih tajam.
    """
    gagal = []
    spans = [p.get("span_deg") for p in panel or []]
    if len(spans) < 2 or not all(
            isinstance(s, (int, float)) and s > 0
            for s in spans):
        return gagal
    urut = list(panel)
    if spans[0] < spans[-1]:
        urut = urut[::-1]
        spans = spans[::-1]
    for i in range(len(urut) - 1):
        rasio = spans[i] / spans[i + 1]
        lebar = urut[i].get("lebar_px") or 1920
        efektif = rasio * 1920.0 / lebar
        if rasio > RASIO_LANGKAH_PANEL_MAKS + 0.01:
            gagal.append(
                "langkah panel %d span %.0f->%.0f rasio %.1fx "
                "> ambang checker %.1fx: zoom menyeberang "
                "span jauh tanpa panel perantara, tengah "
                "zoom warp membesar blur (cacat Skipper "
                "2026-12-28); tambah panel perantara DEM "
                "dari sumber" % (i, spans[i], spans[i + 1],
                                  rasio,
                                  RASIO_LANGKAH_PANEL_MAKS))
        elif efektif > RASIO_UPSCALE_EFEKTIF_MAKS + 0.01:
            gagal.append(
                "panel %d span %.0f lebar native %spx "
                "upscale efektif %.2fx > ambang checker "
                "%.1fx pada ujung langkah ke span %.0f: "
                "tengah zoom blur; panel lebih lebar dari "
                "sumber atau panel perantara"
                % (i, spans[i], lebar, efektif,
                   RASIO_UPSCALE_EFEKTIF_MAKS, spans[i + 1]))
    return gagal




# --- Smoothness zoom + timing furniture (Skipper 2026-12-28
# 08:59 "zoomnya kenapa tidak smooth ya? Apa gara-gara
# berganti peta?" + "line kota muncul dulu padahal zoom
# belum selesai"; model 30s block-result yang bagus):
# penyebab terukur BUKAN ganti peta semata: pemetaan lama
# memberi tiap langkah panel jatah e sama besar
# (pos=e*(n-1)) padahal rasio span langkah beda jauh
# (360->120 rasio 3, 120->64 rasio 1,875): kecepatan
# dln(span)/dt jatuh 40% dalam satu frame di batas panel
# span120 (klip 10,0 dtk: -1,485 -> -0,888/dtk) dan 16%
# di batas span64. Span yang jatuh cepat di awal juga
# membuat road/label ramp span penuh jauh sebelum settle
# (road penuh e=0,86, label negara penuh e~0,74) padahal
# model 30s span log-linear SATU easing utuh beat
# (skala log-linear antar span awal-akhir, analisa deep
# 2026-12-27): road baru muncul e=0,80, penuh e=0,91.
# Perbaikan: pemetaan span "log-utuh" — span(e) =
# span_awal*(span_akhir/span_awal)^e; panel hanya sumber
# detail di bawah kamera yang sama, posisi panel
# diturunkan dari span frame. Ramp furniture angka 30s
# persis di bawah (satu rumah; grammar mengimpor).
PEMETAAN_SPAN_SAH = "log-utuh"
PEMETAAN_SPAN_LAMA = "langkah-sama"
# Ambang checker (bukan angka Skipper): lompatan relatif
# kecepatan zoom/anchor antar frame maks 15% saat
# kecepatan berarti (>20% kecepatan maks beat).
LOMPATAN_KECEPATAN_ZOOM_MAKS = 0.15
# Kurva VISUAL klip 30s (Skipper 2026-12-28 11:08
# "transisi munculnya kota kota... font nama kotanya...
# seperti ini juga"): hanya pin+label kota-penting
# (Baghdad) sejak world; kota lain/road/label negara/
# sungai/geografi masuk bersama sangat akhir zoom
# span 32->25 penuh settle, kota-tambahan 30->24.
# Ramp lama (negara 52->37, cerita 56->39, penting
# 130->75) adalah deklarasi yang salah terhadap visual
# 30s: kota terbaca di tengah zoom, Baghdad fade-in
# tengah zoom. Disimpan hanya tes negatif gate.
RAMP_FURNITURE_30S = {
    "negara": (32.0, 25.0, 17.5, 13.5),
    "geografi": (32.0, 25.0, 17.5, 13.5),
    "pegunungan": (32.0, 25.0, 17.5, 13.5),
    "laut": (32.0, 25.0, 17.5, 13.5),
    "danau": (32.0, 25.0, 17.5, 13.5),
    "sungai": (32.0, 25.0, 17.5, 13.5),
    "kota-penting": (720.0, 360.0, None, None),
    "kota-cerita": (32.0, 25.0, 17.5, 13.5),
    "kota-tambahan": (30.0, 24.0, 17.5, 13.5),
    "jalan": (32.0, 25.0, 17.5, 13.5),
}
RAMP_FURNITURE_LAMA = {
    "negara": (52.0, 37.0, 17.5, 13.5),
    "geografi": (52.0, 37.0, 17.5, 13.5),
    "pegunungan": (52.0, 37.0, 17.5, 13.5),
    "laut": (52.0, 37.0, 17.5, 13.5),
    "danau": (52.0, 37.0, 17.5, 13.5),
    "sungai": (52.0, 37.0, 17.5, 13.5),
    "kota-penting": (130.0, 75.0, None, None),
    "kota-cerita": (56.0, 39.0, 17.5, 13.5),
    "kota-tambahan": (35.0, 27.0, 17.5, 13.5),
    "jalan": (42.0, 31.0, 17.5, 13.5),
}
RAMP_TACTICAL_30S = (18.5, 14.0, None, None)


def alpha_ramp_span(kelas, span_deg, set_label="bersama",
                    ramp=None):
    """Alpha furniture ramp span 30s (0..1, tanpa ALPHA_MIN).

    ramp: dict deklarasi kelas->tuple untuk dinilai gate
    terhadap kurva visual; None = kurva visual 30s.
    """
    def satu(ramp):
        dari, penuh, keluar, habis = ramp
        if span_deg >= dari:
            a = 0.0
        elif span_deg <= penuh:
            a = 1.0
        else:
            a = (dari - span_deg) / (dari - penuh)
        if keluar is not None and span_deg < keluar:
            a *= max(0.0, (span_deg - habis) / (keluar - habis)) \
                if span_deg > habis else 0.0
        return a
    if set_label == "tactical":
        return satu(RAMP_TACTICAL_30S)
    a = satu((ramp or RAMP_FURNITURE_30S)[kelas])
    if set_label == "bersama":
        a = max(a, satu(RAMP_TACTICAL_30S))
    return a


def span_pada_e(spans, e, pemetaan=PEMETAAN_SPAN_SAH):
    """Span frame pada posisi easing e menurut pemetaan.

    log-utuh: log-linear span awal->akhir satu easing utuh
    beat (model 30s). langkah-sama: pemetaan lama tiap
    langkah panel jatah e sama besar — hanya untuk tes
    negatif/gate menolak deklarasi lama.
    """
    import math as _math
    e = min(1.0, max(0.0, e))
    if pemetaan == PEMETAAN_SPAN_LAMA and len(spans) > 2:
        pos = e * (len(spans) - 1)
        i = min(int(pos), len(spans) - 2)
        f = pos - i
        return _math.exp(_math.log(spans[i]) + f * (
            _math.log(spans[i + 1]) - _math.log(spans[i])))
    return _math.exp(_math.log(spans[0]) + e * (
        _math.log(spans[-1]) - _math.log(spans[0])))


def _ease_cubic_30s(t):
    t = min(1.0, max(0.0, t))
    return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2


def cek_kontinuitas_zoom(panel, pemetaan=None):
    """[pesan FAIL] kecepatan zoom/anchor patah antar frame.

    panel: [{span_deg, anchor_xy?}]. pemetaan wajib
    "log-utuh" untuk zoom >2 panel; hilang/lama = FAIL
    (deklarasi klip sebelum perbaikan tidak lolos diam).
    Kecepatan dinilai per frame ternormalisasi durasi zoom
    (cubic-in-out model 30s): lompatan relatif |dln span|
    dan kecepatan anchor antar frame berurutan maks
    LOMPATAN_KECEPATAN_ZOOM_MAKS saat kecepatan >20% maks.
    """
    import math as _math
    spans = [p.get("span_deg") for p in panel or []]
    if len(spans) < 3 or not all(
            isinstance(s, (int, float)) and s > 0
            for s in spans):
        return []
    if pemetaan != PEMETAAN_SPAN_SAH:
        gagal = []
        if True:
            # ukur pemetaan lama untuk pesan berangka
            n = 240
            ln = [_math.log(span_pada_e(
                spans, _ease_cubic_30s(j / n),
                PEMETAAN_SPAN_LAMA)) for j in range(n + 1)]
            deret = [abs(ln[j + 1] - ln[j]) for j in range(n)]
            maks = max(deret)
            for j in range(n - 1):
                if deret[j] > 0.2 * maks and deret[j] > 0:
                    lompat = abs(deret[j + 1] / deret[j] - 1)
                    if lompat > LOMPATAN_KECEPATAN_ZOOM_MAKS:
                        gagal = ["kecepatan zoom dln(span) "
                                 "lompat %.0f%% antar frame "
                                 "di u=%.3f" % (lompat * 100,
                                                j / n)]
                        break
        ukur = ("; terukur pemetaan lama: " + gagal[0]
                if gagal else "")
        return ["pemetaan_span %r bukan %r: zoom >2 panel "
                "wajib span log-linear satu easing utuh beat "
                "(model 30s), bukan jatah e sama besar per "
                "langkah panel — kecepatan zoom patah di "
                "batas panel (cacat Skipper 2026-12-28 "
                "08:59)%s" % (pemetaan, PEMETAAN_SPAN_SAH,
                              ukur)]
    n = 240
    ln_span, anch = [], []
    a0 = (panel[0].get("anchor_xy") or [0, 0])
    a1 = (panel[-1].get("anchor_xy") or [0, 0])
    for j in range(n + 1):
        e = _ease_cubic_30s(j / n)
        ln_span.append(_math.log(span_pada_e(spans, e,
                                             pemetaan)))
        anch.append((a0[0] + (a1[0] - a0[0]) * e,
                     a0[1] + (a1[1] - a0[1]) * e))
    gagal = []
    for nama, deret in (
            ("zoom dln(span)",
             [abs(ln_span[j + 1] - ln_span[j])
              for j in range(n)]),
            ("anchor layar",
             [_math.hypot(anch[j + 1][0] - anch[j][0],
                          anch[j + 1][1] - anch[j][1])
              for j in range(n)])):
        maks = max(deret) if deret else 0.0
        if maks <= 1e-6:
            # diam (anchor tetap di tengah, atau span tetap saat
            # pan): sisanya derau pembulatan, bukan gerak patah
            continue
        for j in range(n - 1):
            if deret[j] > 0.2 * maks and deret[j] > 0:
                lompat = abs(deret[j + 1] / deret[j] - 1)
                if lompat > LOMPATAN_KECEPATAN_ZOOM_MAKS:
                    gagal.append(
                        "kecepatan %s lompat %.0f%% antar "
                        "frame di u=%.3f (ambang checker "
                        "%.0f%%): zoom tidak smooth, "
                        "pemetaan span wajib log-utuh satu "
                        "easing beat (cacat Skipper "
                        "2026-12-28 08:59)"
                        % (nama, lompat * 100, j / n,
                           LOMPATAN_KECEPATAN_ZOOM_MAKS * 100))
                    break
    return gagal


# Kurva acuan visual klip 30s block-result (cek frame
# 2026-12-28): zoom world->subjek span24 mulai 9,435s
# durasi 3,0s, span efektif awal 398,2 (skala Robinson
# Baghdad 4,82px/deg, bukan bbox 360), label negara/
# kota/road ramp span yang sama. Bukti paket1 zoom 6,0s:
# alpha per span sama, tapi label/font penuh 2x lebih
# lambat dalam waktu zoom — Skipper: "label dan font
# munculnya belakangan, aku ingin persis seperti itu".
DURASI_ZOOM_30S = 3.0
SPAN_AWAL_EFEKTIF_30S = 398.2
# Ambang checker (bukan angka Skipper): durasi zoom
# world->menengah menyimpang >20% dari 3,0s 30s, atau
# alpha furniture menyimpang >0,15 dari kurva 30s pada
# e yang sama = FAIL dua arah (awal maupun belakangan).
TOLERANSI_DURASI_ZOOM_30S = 0.20
TOLERANSI_ALPHA_FURNITURE_30S = 0.15


def cek_timing_furniture(panel, pemetaan=None,
                         durasi_zoom_detik=None,
                         ramp_deklarasi=None):
    """[pesan FAIL] timing furniture menyimpang kurva 30s.

    Dua arah: terlalu AWAL (pemetaan lama span jatuh
    cepat; deklarasi ramp lama kota-cerita alpha 0,52
    pada span 47 padahal visual 30s hanya Baghdad sampai
    span +-35) dan terlalu BELAKANGAN (durasi zoom 6,0s
    bukti paket1 vs 3,0s klip 30s; kota-penting/Baghdad
    ramp lama 130->75 fade-in tengah zoom padahal 30s
    alpha 1 sejak world). Acuan alpha: kurva visual
    RAMP_FURNITURE_30S pada span log-utuh 398,2->akhir.
    ramp_deklarasi: dict ramp yang dideklarasikan plan/
    renderer; None dinilai kurva visual itu sendiri
    (pemetaan/durasi saja), deklarasi lama wajib FAIL.
    """
    spans = [p.get("span_deg") for p in panel or []]
    if len(spans) < 2 or not all(
            isinstance(s, (int, float)) and s > 0
            for s in spans):
        return []
    if not (spans[0] >= 180 and spans[-1] <= 31):
        return []
    gagal = []
    if durasi_zoom_detik is not None and isinstance(
            durasi_zoom_detik, (int, float)):
        lo = DURASI_ZOOM_30S * (1 - TOLERANSI_DURASI_ZOOM_30S)
        hi = DURASI_ZOOM_30S * (1 + TOLERANSI_DURASI_ZOOM_30S)
        if durasi_zoom_detik > hi + 1e-6:
            gagal.append(
                "timing furniture belakangan: durasi zoom "
                "world->subjek %.1fs vs klip 30s %.1fs "
                "(ambang checker %.1f-%.1fs): label/font/"
                "road ramp span sama tapi penuh %.1fx lebih "
                "lambat dalam waktu zoom (cacat Skipper "
                "2026-12-28 label/font belakangan)"
                % (durasi_zoom_detik, DURASI_ZOOM_30S, lo, hi,
                   durasi_zoom_detik / DURASI_ZOOM_30S))
        elif durasi_zoom_detik < lo - 1e-6:
            gagal.append(
                "timing furniture terlalu awal: durasi zoom "
                "world->subjek %.1fs vs klip 30s %.1fs "
                "(ambang checker %.1f-%.1fs)"
                % (durasi_zoom_detik, DURASI_ZOOM_30S, lo, hi))
    for e in (0.0, 0.5, 0.75, 0.9):
        span = span_pada_e(
            spans, e,
            pemetaan if pemetaan == PEMETAAN_SPAN_LAMA
            else PEMETAAN_SPAN_SAH)
        span30 = span_pada_e(
            [SPAN_AWAL_EFEKTIF_30S, spans[-1]], e,
            PEMETAAN_SPAN_SAH)
        for kelas in ("jalan", "negara", "kota-penting",
                      "kota-cerita", "kota-tambahan"):
            a = alpha_ramp_span(kelas, span,
                                ramp=ramp_deklarasi)
            a30 = alpha_ramp_span(kelas, span30)
            if a - a30 > TOLERANSI_ALPHA_FURNITURE_30S:
                gagal.append(
                    "timing furniture %s terlalu awal alpha "
                    "%.2f pada e=%.2f (span %.0f) vs kurva "
                    "30s %.2f (span %.0f, toleransi checker "
                    "%.2f): line kota/road/label muncul "
                    "sebelum zoom selesai (cacat Skipper "
                    "2026-12-28)"
                    % (kelas, a, e, span, a30, span30,
                       TOLERANSI_ALPHA_FURNITURE_30S))
            elif a30 - a > TOLERANSI_ALPHA_FURNITURE_30S:
                gagal.append(
                    "timing furniture %s belakangan alpha "
                    "%.2f pada e=%.2f (span %.0f) vs kurva "
                    "30s %.2f (span %.0f, toleransi checker "
                    "%.2f): label/font muncul belakangan "
                    "dari klip 30s (cacat Skipper "
                    "2026-12-28)"
                    % (kelas, a, e, span, a30, span30,
                       TOLERANSI_ALPHA_FURNITURE_30S))
    if pemetaan != PEMETAAN_SPAN_SAH and not gagal:
        gagal.append(
            "pemetaan_span %r bukan %r: timing furniture "
            "ramp span 30s hanya sah dengan span log-utuh"
            % (pemetaan, PEMETAAN_SPAN_SAH))
    return gagal


def cek_satu_proyeksi_zoom(panel):
    """[FAIL] zoom kontinu panel beda proyeksi/resep.

    Preventif glip-glip (Skipper 2026-12-28 "peta glip
    glip", "yang berbeda harusnya di labelingnya", world
    DEM Mercator "Gapapa"): base satu sumber/resep palet
    v4 satu proyeksi Mercator sepanjang leg zoom; yang
    berubah mengikuti zoom hanya labeling. Panel beda
    proyeksi (Robinson->Mercator) atau beda resep
    terdeklarasi = FAIL. Panel robinson1920 apa pun
    FAIL — termasuk semua panel Robinson dan panel
    tunggal (Robinson superseded, vonis Skipper
    2026-12-28 19:41 "Lah? Perbaiki dong"); proyeksi
    terdeklarasi selain mercator tidak sah di jalur
    panel.
    """
    panel = panel or []
    proy = [p.get("proyeksi") for p in panel]
    gagal = []
    bukan_merc = [p for p in proy
                  if p is not None and p != "mercator"]
    if bukan_merc:
        gagal.append(
            "panel proyeksi %r ditolak: jalur panel hanya "
            "'mercator' (world DEM Mercator satu proyeksi "
            "terkunci, Robinson superseded; Skipper "
            "2026-12-28 19:41)" % (bukan_merc,))
    if len(set(proy)) > 1:
        gagal.append(
            "zoom kontinu beda proyeksi panel %r: base "
            "wajib satu proyeksi Mercator satu sumber/"
            "resep palet v4 sepanjang leg, yang berubah "
            "hanya labeling (glip-glip, Skipper "
            "2026-12-28)" % (proy,))
    resep = [p.get("resep") for p in panel
             if p.get("resep")]
    if len(set(resep)) > 1:
        gagal.append(
            "zoom kontinu beda resep panel %r: satu "
            "sumber/resep sepanjang leg (glip-glip, "
            "Skipper 2026-12-28)" % (resep,))
    return gagal


def cek_rel_satu_proyeksi(rel, panel_berikut=None):
    """[FAIL] seam proyeksi batas P-R -> zoom kontinu.

    Vonis Skipper 2026-12-28 10:37 "Samakan P-R ke
    Mercator dulu sebelum push": tile prolog Rel Timeline
    + world non-wash sesudah match-zoom = world DEM
    Mercator murni palet v4 yang SAMA dengan panel awal
    zoom kontinu berikutnya; Robinson lama superseded
    untuk P-R. rel: rel_prolog plan (world_ref,
    tile_world_ref, world_proyeksi, world_resep).
    panel_berikut: panel[0] beat zoom kontinu pertama
    sesudah P-R (base_ref/proyeksi/resep) bila ada.
    """
    rel = rel or {}
    gagal = []
    if rel.get("world_proyeksi") != "mercator":
        gagal.append(
            "rel_prolog.world_proyeksi %r != 'mercator': "
            "P-R wajib world DEM Mercator murni sama "
            "dengan zoom berikutnya, Robinson seam di "
            "batas P-R->zoom (Skipper 2026-12-28 10:37)"
            % (rel.get("world_proyeksi"),))
    if rel.get("world_resep") not in (None, "palet-v4"):
        gagal.append(
            "rel_prolog.world_resep %r != 'palet-v4': "
            "satu resep sepanjang leg" % (rel.get("world_resep"),))
    if rel.get("tile_world_ref") != rel.get("world_ref") \
            or not rel.get("world_ref"):
        gagal.append(
            "rel_prolog.tile_world_ref %r != world_ref "
            "%r: tile prolog Rel Timeline wajib aset world "
            "DEM Mercator yang sama dengan world sesudah "
            "match-zoom (Skipper 2026-12-28 10:37)"
            % (rel.get("tile_world_ref"), rel.get("world_ref")))
    if panel_berikut and not (
            isinstance(panel_berikut.get("span_deg"),
                       (int, float))
            and panel_berikut["span_deg"] < 180):
        if panel_berikut.get("proyeksi") != "mercator":
            gagal.append(
                "panel awal zoom sesudah P-R proyeksi %r "
                "!= 'mercator': seam proyeksi batas "
                "P-R->zoom (Skipper 2026-12-28 10:37)"
                % (panel_berikut.get("proyeksi"),))
        if panel_berikut.get("base_ref") \
                and rel.get("world_ref") \
                and not str(panel_berikut["base_ref"]) \
                    .startswith("fixture/") \
                and not str(rel["world_ref"]) \
                    .startswith("fixture/") \
                and panel_berikut.get("base_ref") \
                != rel.get("world_ref"):
            gagal.append(
                "panel awal zoom sesudah P-R base_ref %r "
                "!= rel_prolog.world_ref %r: world P-R "
                "wajib aset DEM Mercator yang sama dengan "
                "panel awal zoom, bukan world lain "
                "(Skipper 2026-12-28 10:37)"
                % (panel_berikut.get("base_ref"),
                   rel.get("world_ref")))
    return gagal


def cek_flicker_spike(deret_diff, ambang_rasio=1.15):
    """[FAIL] spike diff antar frame (glip-glip).

    deret_diff: mean abs diff piksel antar frame
    berurutan zoom. Spike = diff > ambang_rasio x median
    tetangga +-3 frame dan diff berarti (>2,0). Ambang
    checker; klip lama spike 1,24-1,29 di batas panel,
    klip 30s maks 1,05 di tengah zoom.
    """
    import statistics as _st
    gagal = []
    d = list(deret_diff or [])
    for i in range(3, len(d) - 3):
        tetangga = d[i - 3:i] + d[i + 1:i + 4]
        med = _st.median(tetangga)
        if med > 0 and d[i] > 2.0 and d[i] / med > ambang_rasio:
            gagal.append(
                "flicker/glip-glip frame %d diff %.2f "
                "rasio %.2f vs median tetangga %.2f "
                "(ambang checker %.2f)"
                % (i, d[i], d[i] / med, med, ambang_rasio))
    return gagal


def frame_km_panel_dari_span(span_deg):
    """Lebar geografis panel aset (bukan frame_km nominal beat)."""
    return span_deg * FRAME_KM_PER_SPAN_DEG


# --- Konstanta Lane B/C dipindah integrasi paket 1 2026-12-28
# (TODO model_30s di plan_ke_beat/shotplan_check/assemble_ep2/
# jembatan_cue_sfx): satu rumah di sini, konsumen mengimpor.
LABEL_KAYA_MIN = 12            # kaya-30s zoom menengah/dekat
FRAME_KM_KAYA = 8000           # frame_km nominal < ini kaya wajib
KELAS_LABEL = {"negara", "geografi", "pegunungan", "laut",
               "danau", "sungai", "kota-penting", "kota-cerita",
               "kota-tambahan", "jalan"}
SET_LABEL = {"region", "tactical", "bersama"}
UKURAN_FRAME = (1920, 1080)    # frame ep2+ 1080p
# Assembly ep2+ (Lane C): nilai existing repo sambil keputusan
# tertunda Skipper (AAC 192k vs 320k + crf master), bukan kunci
# baru; preset medium + LUFS/TP assembly-rules terkunci.
ASSEMBLY_CRF_EXISTING = 17
ASSEMBLY_AAC_BITRATE_EXISTING = "320k"
ASSEMBLY_PRESET = "medium"
ASSEMBLY_TARGET_LUFS = -16.0
ASSEMBLY_TP_PRE_ENCODE = -1.5
ASSEMBLY_LIMITER = 0.84
ASSEMBLY_SFX_RETRY_MAX = 3
ASSEMBLY_SAMPLE_RATE = 48000
# Jembatan cue_sfx 05->06 (Lane C).
SFX_GAIN_BAND_DB = (-18.0, -14.0)
SFX_GAIN_DEFAULT_DB = -16.0
SFX_MERGE_FRAME = 3            # cue identik <3 frame @24 digabung
STATUS_BLOKIR_FINAL = {"TEST", "UJI"}  # blokir FINAL, UJI berlabel boleh [usulan, tertunda]


def _entri_status(nilai):
    """Nilai status dari dict/list/None -> daftar status."""
    if nilai is None:
        return []
    if isinstance(nilai, dict):
        return [nilai.get("status_kunci")]
    if isinstance(nilai, (list, tuple)):
        return [e.get("status_kunci") if isinstance(e, dict)
                else e for e in nilai]
    return [nilai]


def cek_lima_vonis(deklarasi, episode=2, mask_tampil=False,
                   banner_tampil=False):
    """Cek bersama lima vonis terkunci 2026-12-28 07:03.

    deklarasi: dict field kontrak bersama {fps,
    jalur_renderer, subtitle_dibakar_di, subtitle_terbakar,
    mode_uji, wash:[{negara, penuh_detik,
    hilang_mulai_detik}], mask:{status_kunci} |
    mask_status_kunci, banner:{status_kunci} |
    banner_status_kunci}. episode<2 (riwayat/ep1, engine v1)
    bebas vonis fps/jalur; vonis subtitle/wash/status tetap
    dinilai bila fieldnya dinyatakan. mask_tampil/
    banner_tampil True = aset itu tampil di beat/segmen,
    statusnya wajib dinyatakan. Kembalikan [pesan FAIL]."""
    d = deklarasi if isinstance(deklarasi, dict) else {}
    pesan = []
    ep2 = _angka(episode) and episode >= 2
    if ep2:
        if d.get("fps") != FPS_KANONIK:
            pesan.append(
                f"fps {d.get('fps')!r} bukan {FPS_KANONIK}: "
                "FPS ep2+ terkunci 24 [LOCKED Skipper "
                "2026-12-28 07:03 'Kunci kelimanya sesuai "
                "saranmu', environment §1O]")
        if d.get("jalur_renderer") != JALUR_RENDERER_SAH_EP2:
            pesan.append(
                f"jalur_renderer {d.get('jalur_renderer')!r} "
                f"bukan {JALUR_RENDERER_SAH_EP2!r}: jalur "
                "renderer sah ep2+ render_frame_peta.py, "
                "engine v1 hanya riwayat/ep1 [LOCKED Skipper "
                "2026-12-28 07:03, environment §1O]")
    if d.get("subtitle_dibakar_di") != SUBTITLE_DIBAKAR_DI:
        pesan.append(
            f"subtitle_dibakar_di "
            f"{d.get('subtitle_dibakar_di')!r} bukan "
            f"{SUBTITLE_DIBAKAR_DI!r}: burn-in subtitle "
            "pemilik assembly 07 [LOCKED Skipper 2026-12-28 "
            "07:03, environment §1O]")
    if d.get("subtitle_terbakar") is True \
            and d.get("mode_uji") is not True:
        pesan.append(
            "subtitle_terbakar true di segmen 05 tanpa "
            "mode_uji true: segmen 05 bersih, subtitle "
            "dibakar di 07-assembly, hanya pratinjau UJI "
            "eksplisit yang membakar [LOCKED Skipper "
            "2026-12-28 07:03, environment §1O]")
    elif d.get("subtitle_terbakar") not in (True, False):
        pesan.append(
            f"subtitle_terbakar {d.get('subtitle_terbakar')!r} "
            "wajib false di segmen 05 (true hanya pratinjau "
            "mode_uji) [LOCKED Skipper 2026-12-28 07:03]")
    wash = d.get("wash", d.get("wash_timing"))
    if wash is not None:
        if not isinstance(wash, (list, tuple)):
            pesan.append("wash timing bukan daftar "
                         "[{negara, penuh_detik, "
                         "hilang_mulai_detik}] (vonis 4)")
        else:
            for e in wash:
                if not isinstance(e, dict):
                    pesan.append(f"wash timing entri {e!r} "
                                 "bukan objek (vonis 4)")
                    continue
                penuh = e.get("penuh_detik")
                hilang = e.get("hilang_mulai_detik")
                if not (_angka(penuh) and _angka(hilang)):
                    pesan.append(
                        f"wash {e.get('negara')!r} wajib "
                        "penuh_detik + hilang_mulai_detik "
                        "numerik: wash hilang dihitung sejak "
                        "wash penuh [LOCKED Skipper 2026-12-28 "
                        "07:03, environment §1M]")
                elif hilang < penuh + WASH_TAMPIL_PENUH_MIN_DETIK:
                    pesan.append(
                        f"wash {e.get('negara')!r} "
                        f"hilang_mulai_detik {hilang:g} < "
                        f"penuh_detik {penuh:g} + durasi "
                        f"tampil minimum "
                        f"{WASH_TAMPIL_PENUH_MIN_DETIK:g} dtk: "
                        "wash hilang dihitung sejak wash "
                        "penuh, bukan sejak mulai muncul "
                        "[LOCKED Skipper 2026-12-28 07:03, "
                        "environment §1M]")
    for nama, wajib_status, tampil in (
            ("mask", MASK_STATUS_KUNCI, mask_tampil),
            ("banner", BANNER_STATUS_KUNCI, banner_tampil)):
        nilai = d.get(nama, d.get(nama + "_status_kunci"))
        status = _entri_status(nilai)
        if tampil and not status:
            pesan.append(
                f"{nama} tampil tanpa status_kunci: wajib "
                f"{wajib_status!r}, belum dikunci [LOCKED "
                "Skipper 2026-12-28 07:03 'Kunci kelimanya "
                "sesuai saranmu', environment §1O]")
        for s in status:
            if s != wajib_status:
                pesan.append(
                    f"{nama} status_kunci {s!r} bukan "
                    f"{wajib_status!r}: {nama} belum dikunci, "
                    "klaim terkunci FAIL [LOCKED Skipper "
                    "2026-12-28 07:03, environment §1O]")
    return pesan


def cek_model_30s_beat(zoom_jenis, model_acuan, deklarasi,
                       frame_km=None):
    """Gate model 30s satu beat, dipakai gate 04 dan 08
    (P0-5/P0-7). Hanya zoom kontinu yang kena: war/micro
    tanpa deklarasi model 30s lolos (road dilarang §1G dan
    base generatif di sana, deklarasi 30s hanya bisa palsu).
    "world" adalah ujung zoom kontinu, bukan kategori frame
    sendiri, jadi ikut kontinu. Zoom kontinu tanpa
    model_acuan/deklarasi lengkap FAIL."""
    jenis = str(zoom_jenis or "").strip().lower()
    if jenis in ("war", "micro"):
        return []
    if jenis == "world":
        jenis = "kontinu"
    if jenis != "kontinu":
        return [f"zoom.jenis {zoom_jenis!r} bukan "
                "kontinu|war|micro; gate model 30s hanya "
                "menilai zoom kontinu (war/micro bebas "
                "deklarasi 30s)"]
    pesan = []
    if str(model_acuan or "").strip() != "prolog-30s-manual":
        pesan.append("model_acuan wajib prolog-30s-manual "
                     "di beat zoom kontinu (environment §1O)")
    # frame_km bukan numerik digagalkan gate frame_km sendiri;
    # di sini jangan sampai meledak membandingkan string.
    pesan += cek_deklarasi_model_30s(
        deklarasi, frame_km if _angka(frame_km) else None)
    return pesan
def cek_deklarasi_model_30s(deklarasi, frame_km=None):
    if not isinstance(deklarasi, dict) or not deklarasi:
        return ["deklarasi_model_30s hilang; beat model acuan 30s wajib deklarasi lengkap (environment §1O)"]
    out=[]
    for k,v in WAJIB.items():
        if deklarasi.get(k)!=v:
            out.append(f"deklarasi_model_30s.{k}={deklarasi.get(k)!r}, wajib {v!r} (model 30s manual, §1O)")
    # jalan §1G: tampil di zoom menengah/dekat, kosong di dunia
    if frame_km is not None:
        jalan=deklarasi.get("jalan_tampil")
        if frame_km<8000 and jalan is not True \
                and not alasan_tanpa_jalan(deklarasi):
            out.append("jalan_tampil wajib true di zoom menengah/dekat (model 30s: road dashed tampil, §1G/§1O)")
        if frame_km>=8000 and jalan not in (False,None):
            out.append("jalan_tampil di level dunia wajib false/kosong (§1N sungai-jalan world road kosong)")
    if frame_km is not None and frame_km<8000:
        n=deklarasi.get("jumlah_label")
        if not isinstance(n,int) or not LABEL_KAYA_MIN<=n<=24:
            out.append(f"jumlah_label={n!r}, wajib {LABEL_KAYA_MIN}-24 di zoom menengah/dekat (minimum 12, user 2026-12-31; label kaya, Skipper 2026-12-27 19:45 'Seperti 30s', §1O)")
    for k,lo,hi in (("hold_nonwash_sebelum_reveal_detik",0.4,0.5),
                    ("hold_wash_sesudah_reveal_detik",0.4,0.6)):
        v=deklarasi.get(k)
        if not isinstance(v,(int,float)) or not lo<=v<=hi:
            out.append(f"{k}={v!r}, wajib {lo}-{hi} detik (hold model 30s: non-wash 0,445 / wash 0,5; rentang checker, §1O)")
    if deklarasi.get("plakat_subtitle") not in PLAKAT_SUBTITLE_BOLEH:
        out.append(f"plakat_subtitle={deklarasi.get('plakat_subtitle')!r}, wajib salah satu {PLAKAT_SUBTITLE_BOLEH} (satu baris ala 30s boleh, Skipper 2026-12-27 19:53 'Boleh', §1O pertanyaan 11)")
    if deklarasi.get("base_sumber") != "dem":
        out.append("base_sumber wajib 'dem' (base flash wajib DEM, NE+SR grade v4 ditolak walau terlabel UJI; Skipper 2026-12-27 19:43 'DEM dong', §1O)")
    return out


# --- Daftar Sonnet 1-9 (Skipper 2026-12-28 11:31 "Perbaiki
# mengikuti daftar Sonnet urut nomor 1"; laporan
# 20261228-sonnet-cek-beda-transisi-kota.md). Satu rumah
# angka/cek bersama gate 04, adapter/renderer 05, gate 08.
# Angka px = perkiraan mata Sonnet pada 1920x1080, dipakai
# sebagai target checker, bukan vonis baru Skipper.
# Nama/daftar/koordinat blok TIDAK di engine (preventif
# U/P/L, vonis Skipper 2026-12-28 15:17 "Oke terapkan"):
# subjek kota, kota regional/lokal, label wilayah wajib +
# koordinatnya, sungai wajib, chip tanggal, prioritas label
# tinggal di beat["data_blok"] (data blok, lingkup L).
# Uji blok asing membuktikan daftar lama di engine membuat
# gate "meminta Baghdad" (13 FAIL, nol cacat sungguhan).

# Model prolog TERKUNCI vonis Skipper 2026-12-28 15:13 WIB
# persis: "Kunci ini. Perbaiki reponya juga jika ada", atas
# bukti highlighter kota besar sha256 di bawah (checklist
# pra-tampil 28/28 PASS, gate 08 nol temuan). Terkunci =
# model/grammar prolog ini; aset UJI/TEST di dalamnya (panel
# DEM, mask, road, collage) TIDAK ikut terkunci. Aleppo dan
# Jerusalem sekunder tanpa highlighter apa adanya, menunggu
# vonis terpisah. Tepi lunak 8,83-8,96 dtk tercatat; unduh
# 608 tile z5 TIDAK dilakukan tanpa vonis.
MODEL_PROLOG_TERKUNCI = {
    "vonis": "Kunci ini. Perbaiki reponya juga jika ada",
    "tanggal_wib": "2026-12-28 15:13",
    "bukti_sha256": "18b48f32e45ddee4610bf5346fe9c1a34693f4cec610da8933f7f617c89ae7cd",
    "checklist": "28/28 PASS", "gate08_temuan": 0,
    "kota_highlighter": ("Baghdad", "Damascus", "Basra",
        "Isfahan", "Angora", "Iconium", "Antioch", "Mosul"),
    "sekunder_tanpa_highlighter_menunggu_vonis": (
        "Aleppo", "Jerusalem"),
    "sisa_tercatat": "tepi lunak 8,83-8,96 dtk; 608 tile "
                     "z5 tidak diunduh tanpa vonis"}
# Versi 2: grammar, gaya, warna, huruf, dan transisi versi 1 tidak
# berubah; yang berubah hanya data peta dan tiga tambahan berizin.
# Versi 1 di atas tetap bukti acuan gaya sampai versi 2 divonis.
MODEL_PROLOG_VERSI_2 = {
    "izin": ("2026-12-29 12:29 WIB: boleh betulkan, kamu review juga "
             "kalau ada yang lain perlu dan bisa ditambahkan",
             "2026-12-29 12:31 WIB: Tambahkan ketiganya"),
    "status": "UJI, menunggu vonis mata Skipper",
    "dasar_sha256": MODEL_PROLOG_TERKUNCI["bukti_sha256"],
    "berubah": ("kota, sungai, dan jalan dari data fakta peta",
                "label alam dan Suriah Ayyubid",
                "pengepungan Baghdad di P04 (denah kota, tanpa panah)",
                "judul P01 mengikuti VO",
                "Kairo, Damascus, dan Mekkah di zoom menengah"),
    "bbox_panel_menengah_span": 72}
# Koordinat label wilayah model terkunci kini di
# data_blok.label_wilayah_koordinat beat prolog (data
# produksi shot-manifest), bukan konstanta engine.


def cek_label_wilayah_koordinat(labels, koordinat=None):
    """Label wilayah wajib di koordinat data_blok-nya;
    koordinat lama di luar frame settle = FAIL. Tanpa
    koordinat di data blok, tidak ada yang dipaksakan."""
    out = []
    for lab in labels or []:
        nama = _nama_item(lab)
        wajib = (koordinat or {}).get(nama)
        if wajib is None or lab.get("lonlat") is None:
            continue
        if tuple(lab["lonlat"]) != tuple(wajib):
            out.append(
                f"label wilayah {nama!r} lonlat "
                f"{lab['lonlat']!r} wajib {list(wajib)!r} "
                "(koordinat data_blok beat ini)")
    return out
# Label wajib harus TERGAMBAR (bukan hanya dideklarasi) di
# frame settle regional (span >= angka checker ini); di zoom
# lebih dekat label region memang fade/keluar frame.
SONNET_WILAYAH_SPAN_MIN = 20.0
SONNET_PIN_TINGGI = {"subjek": 58, "penting": 30, "lokal": 28,
                     "sekunder": 22, "subjek_world": 14}
SONNET_LABEL_PIN_GAP_PX = 8
# Kartu subtitle: bentuk plakat §1O vonis 11, DIPERBESAR vonis
# Skipper 2026-12-28 13:27 WIB "subtitle bagian bawah lebih
# besar sedikit": em 24 -> 28 px (+16,7%), tinggi 48 -> 56,
# radius 10 -> 12, lebar teks+52 -> +60, dasar y1029 tetap.
SONNET_SUBTITLE_GEOMETRI = {
    "font_px": 28, "h": 56, "r": 12, "lebar_tambah": 60,
    "y": 973, "outline_w": 2, "shadow_offset": (4, 5)}
# libass Fontsize = tinggi sel (winAscent+winDescent), bukan
# em: Alegreya (1123+345)/1000 -> 28 px em = Fontsize 41.
ASS_FONTSIZE_ALEGREYA_28PX = 41
# Format "subtitles.card" assembly 07 (kartu satu kesatuan).
SONNET_SUBTITLE_KARTU = {
    "font_file": "Alegreya.ttf", "font_px": 28, "height_px": 56,
    "line_gap_px": 6, "radius_px": 12, "pad_total_px": 60,
    "bottom_px": 51, "outline_px": 2, "shadow_offset_px": [4, 5]}
# Highlighter nama kota besar (vonis Skipper 2026-12-28 13:27
# WIB "border kota besar lebih baik diberi highlighter seperti
# tahun itu"): bahasa visual chip tahun keadaan diam (bukan
# blip merah): parchment, garis (138,106,59), r6, bayangan 4/5.
SOROT_KOTA = {
    "fill": (248, 235, 203, 242), "outline": (138, 106, 59, 255),
    "bayangan": (62, 44, 28, 80), "shadow_offset": (4, 5),
    "r": 6, "outline_w": 2, "pad_x": 8, "pad_y": 3}
SONNET_ATRIBUSI = ("Map data: Cliopatria (Seshat Global "
                   "History Databank), CC BY 4.0")
SONNET_WORLD_FURNITURE_WAJIB = (
    "label-samudra", "graticule", "kompas", "atribusi")
# Wash: opsi C terkunci (tint 0,20) tetap; yang disamakan
# dari 30s hanya masuk sesudah settle + border tebal lembut
# + bertahan selama zoom dalam batas hilang 2-5 dtk sejak
# penuh (vonis 4). Bertahan 13->23 dtk persis 30s
# bertabrakan vonis 4; konflik dicatat, tidak dilanggar diam.
SONNET_WASH_BORDER_R_PX = 6


def _nama_item(it):
    return str(it.get("teks") or it.get("nama") or "").strip()


def cek_pasangan_label_pin(labels, pins):
    """Sonnet 1+3+7: kota satu label satu pin, sisi+gelombang
    sama, lonlat sama; pin tanpa nama / nama tanpa pin FAIL."""
    out, kota, pin_kota = [], {}, {}
    for lab in labels or []:
        if str(lab.get("kelas", "")).startswith("kota-"):
            nama = _nama_item(lab)
            if nama in kota:
                out.append(f"label kota {nama!r} dobel; satu "
                           "kota satu nama (Sonnet 1)")
            kota[nama] = lab
            if lab.get("sisi_label") not in ("kiri", "kanan"):
                out.append(f"label kota {nama!r} sisi_label "
                           f"{lab.get('sisi_label')!r} wajib "
                           "kiri|kanan menempel samping pin, "
                           "sejajar tengah (Sonnet 1)")
            if lab.get("gelombang") not in ("regional", "lokal"):
                out.append(f"label kota {nama!r} gelombang "
                           f"{lab.get('gelombang')!r} wajib "
                           "regional|lokal (Sonnet 3)")
    for pin in pins or []:
        nama = _nama_item(pin)
        if not nama:
            out.append("pin kota tanpa nama/teks; pin tak "
                       "bernama dilarang (Sonnet 1)")
            continue
        if nama in pin_kota:
            out.append(f"pin kota {nama!r} dobel; satu kota "
                       "satu pin (Sonnet 1)")
        pin_kota[nama] = pin
    for nama, lab in kota.items():
        pin = pin_kota.get(nama)
        if pin is None:
            out.append(f"kota {nama!r} berlabel tanpa pin "
                       "pasangan (Sonnet 1)")
            continue
        if list(lab.get("lonlat") or []) != list(
                pin.get("lonlat") or []):
            out.append(f"kota {nama!r} lonlat label "
                       f"{lab.get('lonlat')!r} != pin "
                       f"{pin.get('lonlat')!r} (Sonnet 1)")
        if lab.get("gelombang") != pin.get("gelombang"):
            out.append(f"kota {nama!r} gelombang label "
                       f"{lab.get('gelombang')!r} != pin "
                       f"{pin.get('gelombang')!r}; muncul/"
                       "hilang wajib bersama (Sonnet 1+3)")
        if lab.get("kelas") != pin.get("kelas"):
            out.append(f"kota {nama!r} kelas label "
                       f"{lab.get('kelas')!r} != pin "
                       f"{pin.get('kelas')!r} (Sonnet 7)")
    for nama in pin_kota:
        if nama not in kota:
            out.append(f"pin {nama!r} tanpa label pasangan "
                       "(Sonnet 1)")
    return out


def cek_gelombang_kota(labels, data_blok=None):
    """Sonnet 3: gelombang kota persis daftar data_blok."""
    d = data_blok or {}
    out, per = [], {}
    for lab in labels or []:
        if str(lab.get("kelas", "")).startswith("kota-"):
            per[_nama_item(lab)] = lab.get("gelombang")
    for nama in d.get("kota_regional") or ():
        if nama in per and per[nama] != "regional":
            out.append(f"kota regional data_blok {nama!r} "
                       f"gelombang {per[nama]!r} wajib "
                       "regional zoom pertama (Sonnet 3)")
    for nama in d.get("kota_lokal") or ():
        if nama in per and per[nama] != "lokal":
            out.append(f"kota lokal data_blok {nama!r} "
                       f"gelombang {per[nama]!r} wajib lokal "
                       "zoom kedua, bukan tumpahan regional "
                       "(Sonnet 3)")
    return out


def cek_label_wilayah_wajib(labels, wajib=None):
    """Sonnet 4: label negara/wilayah 30s tidak boleh hilang."""
    ada = {_nama_item(l) for l in labels or []}
    return [f"label wilayah wajib data_blok {n!r} hilang "
            "(Sonnet 4)" for n in (wajib or ()) if n not in ada]


def cek_sungai_tampil(panel, labels=None, sungai_wajib=()):
    """Sonnet 2: tiap panel wajib sungai_ref + label sungai
    data_blok; tulisan tanpa garis sungai FAIL."""
    out = []
    for i, p in enumerate(panel or []):
        if not (p.get("sungai_ref") or p.get("sungai")):
            out.append(f"panel[{i}] tanpa sungai_ref: garis "
                       "sungai wajib layer sungai-jalan, "
                       "bukan hanya tulisan (Sonnet 2)")
    if labels is not None:
        teks = {_nama_item(l) for l in labels}
        for n in sungai_wajib or ():
            if f"{n} R." not in teks:
                out.append(f"label sungai {n} R. hilang "
                           "(Sonnet 2)")
    return out


def cek_wash_temporal(wash):
    """Sonnet 5 dalam kunci opsi C + vonis 4."""
    out = []
    for w in wash or []:
        if w.get("tint") not in (None, 0.20):
            out.append(f"wash {w.get('negara')!r} tint "
                       f"{w.get('tint')!r} != 0,20 opsi C "
                       "terkunci; pekat 30s tidak mengalahkan "
                       "opsi C (konflik Sonnet 5)")
        penuh, hilang = w.get("penuh_detik"), w.get(
            "hilang_mulai_detik")
        if _angka(penuh) and _angka(hilang):
            if not 2.0 <= hilang - penuh <= 5.0:
                out.append(f"wash {w.get('negara')!r} tampil "
                           f"penuh {hilang - penuh:g} dtk di "
                           "luar 2-5 sejak penuh (vonis 4; "
                           "bertahan persis 30s konflik)")
    return out


def cek_artefak_sambungan(metrik):
    """Sonnet 6: metrik per detik wajib ada dan lulus;
    tanpa metrik = NOT MEASURED FAIL, bukan lolos diam."""
    if not metrik:
        return ["artefak sambungan NOT MEASURED: metrik "
                "tepi/gradien per detik wajib (Sonnet 6)"]
    out = []
    for m in metrik:
        if isinstance(m, dict) and m.get("status") == "FAIL":
            out.append(f"artefak sambungan detik "
                       f"{m.get('detik')!r} FAIL gradien "
                       f"{m.get('maks_gradien_coverage')!r} "
                       "(Sonnet 6)")
    return out


def peran_pin(nama, gelombang, kelas, subjek=None):
    """Tier visual: kota subjek data_blok medali; regional
    sekunder (kota-tambahan) cokelat kecil; kota lokal
    merah; regional penting merah. Subjek dari data blok,
    bukan nama kota di engine."""
    if subjek and nama == subjek:
        return "subjek"
    if gelombang == "lokal":
        return "lokal"
    if kelas == "kota-tambahan":
        return "sekunder"
    return "penting"


def kota_disorot(nama, gelombang, kelas, subjek=None, sorot=None):
    """Kota besar ber-highlighter: subjek data_blok +
    regional penting gelombang pertama; sekunder dan
    lokal tidak. sorot (bool, dari adapter di luar prolog): subjek
    dan kota yang disebut narasi saja (environment-rules "Cek fakta
    peta", 2026-12-29)."""
    if isinstance(sorot, bool):
        return sorot and str(kelas).startswith("kota-")
    return str(kelas).startswith("kota-") and peran_pin(
        nama, gelombang, kelas, subjek) in ("subjek", "penting")


def cek_sorot_kota(labels, tergambar, disorot, subjek=None):
    """Vonis 13:27: nama kota tergambar ber-highlighter persis
    bila kota besar. labels = daftar label beat; tergambar /
    disorot = nama kota di satu frame."""
    if disorot is None:
        return ["highlighter kota NOT MEASURED (label_sorot "
                "tidak dideklarasikan)"]
    info = {_nama_item(l): l for l in labels or []
            if str(l.get("kelas", "")).startswith("kota-")}
    out = []
    for nama in tergambar or []:
        lab = info.get(nama, {})
        wajib = kota_disorot(nama, lab.get("gelombang"),
                             lab.get("kelas"), subjek, lab.get("sorot"))
        if wajib and nama not in disorot:
            out.append(f"kota besar {nama!r} tanpa highlighter")
        if not wajib and nama in disorot:
            out.append(f"kota kecil/sekunder {nama!r} diberi "
                       "highlighter")
    out += [f"highlighter tanpa nama tergambar {n!r}"
            for n in disorot if n not in (tergambar or [])]
    return out


def cek_format_subtitle(font_size):
    """Ukuran subtitle burn-in ep2+ (vonis 13:27)."""
    if str(font_size) != str(ASS_FONTSIZE_ALEGREYA_28PX):
        return [f"subtitle Fontsize {font_size!r} wajib "
                f"{ASS_FONTSIZE_ALEGREYA_28PX} (Alegreya 28 px, "
                "vonis Skipper 2026-12-28 13:27)"]
    return []


def cek_pin_hierarki(pins, subjek=None):
    """Sonnet 7: tier aset terkunci besar/sedang/kecil +
    tinggi target; marker code tidak dikarang di sini."""
    out = []
    for pin in pins or []:
        nama, ref = _nama_item(pin), str(
            pin.get("aset_ref") or pin.get("aset") or "")
        tier = ("besar" if "besar" in ref else
                "sedang" if "sedang" in ref else
                "kecil" if "kecil" in ref else None)
        if tier is None:
            out.append(f"pin {nama!r} aset {ref!r} bukan tier "
                       "city-pin terkunci besar|sedang|kecil "
                       "(Sonnet 7)")
            continue
        peran = peran_pin(nama, pin.get("gelombang"),
                          pin.get("kelas"), subjek)
        wajib = {"subjek": "besar", "penting": "sedang",
                 "lokal": "sedang", "sekunder": "kecil"}[peran]
        if tier != wajib:
            out.append(f"pin {nama!r} tier {tier} wajib "
                       f"{wajib} ({peran}) hierarki merah/"
                       "cokelat 30s (Sonnet 7)")
        target = SONNET_PIN_TINGGI[peran]
        tinggi = pin.get("tinggi")
        if not _angka(tinggi) or abs(tinggi - target) > 4:
            out.append(f"pin {nama!r} tinggi {tinggi!r} "
                       f"target {target}px 30s (Sonnet 7)")
    return out


def cek_subtitle_chip_30s(subtitle_kartu, chip,
                          geometri=None, wajib_tanggal=False,
                          chip_tanggal=None):
    """Sonnet 8: kartu krem besar + chip tanggal 30s."""
    out = []
    g = geometri or SONNET_SUBTITLE_GEOMETRI
    if g.get("font_px") != 28 or g.get("h") != 56 \
            or not g.get("shadow_offset") or not g.get("outline_w"):
        out.append(f"geometri subtitle {g!r} bukan kartu 30s "
                   "berbingkai berbayang Alegreya 28 px h56 "
                   "(Sonnet 8, vonis 2026-12-28 13:27)")
    for k in subtitle_kartu or []:
        teks = str(k.get("teks") or "")
        if teks.lower().startswith("zoom toward"):
            out.append(f"subtitle {teks!r} terbaca instruksi "
                       "adegan, bukan VO terkunci (Sonnet 8)")
    if wajib_tanggal and not chip_tanggal:
        out.append("chip tanggal wajib tetapi "
                   "data_blok.chip_tanggal hilang; tanggal "
                   "blok tinggal di data blok (Sonnet 8)")
    elif wajib_tanggal and not any(
            str(c.get("teks")) == chip_tanggal
            and c.get("tahun_berubah") is False
            for c in chip or []):
        out.append(f"chip tanggal {chip_tanggal!r} "
                   "tahun_berubah=false hilang; tahun sama, "
                   "blip merah dilarang (Sonnet 8)")
    return out


def cek_world_furniture(deklarasi, wajib=None):
    """Sonnet 9: samudra/graticule/kompas/atribusi wajib."""
    d = deklarasi if isinstance(deklarasi, dict) else {}
    out = []
    for kunci in wajib or SONNET_WORLD_FURNITURE_WAJIB:
        if not d.get(kunci):
            out.append(f"world furniture {kunci!r} hilang "
                       "(Sonnet 9)")
    # bentuk yang dibaca perender (A14, 2026-12-30): rencana yang lolos
    # gate tidak boleh crash saat render
    if (d.get("kompas") and not isinstance(d["kompas"], (str, pathlib.Path))
            and not d.get("kompas_ref")):
        out.append("world furniture 'kompas' tanpa 'kompas_ref' (berkas "
                   "kompas): perender membaca berkas, bukan true")
    ls = d.get("label_samudra")
    if ls and not (isinstance(ls, list) and all(
            isinstance(x, (list, tuple)) and len(x) == 3 for x in ls)):
        out.append("world furniture 'label_samudra' harus daftar "
                   "[teks, lon, lat]")
    if d.get("atribusi") and "Cliopatria" not in str(
            d["atribusi"]):
        out.append("atribusi world tanpa Cliopatria CC BY "
                   "4.0 (Sonnet 9, lisensi)")
    return out



# Di bawah span ini graticule, nama samudra, dan kompas sudah hilang
# (grammar_temporal_30s._layer_world_furniture).
SPAN_WORLD_FURNITURE_HILANG = 40.0


def world_furniture_wajib(panel, wash=None):
    """Unsur world_furniture yang wajib di beat ini. Peta yang tidak
    pernah selebar dunia tidak punya samudra/graticule/kompas;
    atribusi Cliopatria tetap wajib selama wash tampil (CC BY).
    Panel tanpa bbox/span = dianggap world, bukan dilewati."""
    lebar = []
    for p in panel or []:
        b = p.get("bbox") if isinstance(p, dict) else None
        lebar.append(
            b[2] - b[0] if isinstance(b, (list, tuple)) and len(b) == 4
            else (p.get("span_deg") if isinstance(p, dict) else None)
            or 360.0)
    if not lebar or max(lebar) > SPAN_WORLD_FURNITURE_HILANG + 0.5:
        return tuple(SONNET_WORLD_FURNITURE_WAJIB)
    return ("atribusi",) if wash else ()


def _wilayah_dikenal():
    """Nama wilayah yang punya data sendiri: kunci daftar kota
    resmi (result/kota) + slug aset jalan (result/road)."""
    akar = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "..", "..", "result")
    nama = {"baghdad"}
    for p in glob.glob(os.path.join(akar, "kota", "*.json")):
        try:
            with open(p, encoding="utf-8") as f:
                d = json.load(f)
        except (OSError, ValueError):
            continue
        for lv in ("region", "tactical"):
            if isinstance(d, dict) and isinstance(d.get(lv), dict):
                nama |= {str(k).lower() for k in d[lv]}
    for p in glob.glob(os.path.join(akar, "road", "*-road-*.png")):
        bagian = os.path.basename(p).split("-")
        if len(bagian) > 1:
            nama.add(bagian[1].lower())
    return nama - {"umum"}


def alasan_tanpa_jalan(data):
    """Alasan tertulis `jalan_tidak_ada`, atau None. Hanya untuk
    wilayah yang belum punya aset jalan (keputusan Skipper 2026-12-29
    10:51 WIB "Setuju semua": boleh dirender tanpa jalan, tercatat di
    plan)."""
    a = (data or {}).get("jalan_tidak_ada")
    return a.strip() if isinstance(a, str) and len(a.strip()) >= 10 \
        else None


def _aset_jalan(wilayah):
    """Nama aset jalan wilayah ini di result/road."""
    akar = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "..", "..", "result", "road")
    return sorted(os.path.basename(p) for p in glob.glob(
        os.path.join(akar, "*-%s-*-road-*.png" % wilayah)))


def cek_data_wilayah(data_blok=None):
    """Jalan + daftar kota data per wilayah (Skipper
    2026-12-28 18:21): aturan tampil tetap (jalan ikut
    zoom, hierarki kota penting/cerita/tambahan), isi
    berubah per wilayah. data_blok wajib wilayah +
    sumber_jalan + sumber_daftar_kota milik wilayah itu;
    beat wilayah lain memakai data Baghdad FAIL."""
    d = data_blok or {}
    out = []
    wilayah = str(d.get("wilayah") or "").strip().lower()
    if not wilayah:
        out.append("data_blok.wilayah hilang: jalan/daftar "
                   "kota wajib data per wilayah")
        return out
    for kunci in ("sumber_jalan", "sumber_daftar_kota"):
        nilai = d.get(kunci)
        refs = nilai if isinstance(nilai, list) else [nilai]
        refs = [str(r) for r in refs if r]
        if kunci == "sumber_jalan" and d.get("jalan_tidak_ada") \
                is not None:
            ada = _aset_jalan(wilayah)
            if not alasan_tanpa_jalan(d):
                out.append("data_blok.jalan_tidak_ada wajib alasan "
                           "tertulis, bukan penanda kosong")
            if ada or refs:
                out.append(
                    f"data_blok.jalan_tidak_ada pada wilayah {wilayah} "
                    f"yang punya data jalan ({', '.join(refs or ada)}); "
                    "pakai datanya")
            continue
        if not refs:
            out.append(f"data_blok.{kunci} hilang: data "
                       f"wilayah {wilayah} wajib dinyatakan")
        for r in refs:
            # Jalan raster khas wilayah: wajib slug wilayah.
            # Daftar kota: dataset umum semua wilayah sah,
            # daftar khas wilayah lain (wilayah mana pun yang
            # punya data di repo, bukan hanya baghdad) FAIL.
            sah = (wilayah in r.lower() or
                   (kunci == "sumber_daftar_kota" and
                    "umum" in r.lower() and
                    not any(w in r.lower()
                            for w in _wilayah_dikenal())))
            if not sah:
                out.append(
                    f"data_blok.{kunci} {r!r} bukan data "
                    f"wilayah {wilayah}: beat wilayah lain "
                    "tidak boleh memakai data jalan/daftar "
                    "kota wilayah lain (mis. Baghdad)")
    return out

def cek_sonnet_1_9(labels=None, pins=None, panel=None,
                   wash=None, subtitle_kartu=None, chip=None,
                   world_furniture=None, artefak=None,
                   wajib_wilayah=None, wajib_tanggal=False,
                   data_blok=None):
    """Agregat daftar Sonnet 1-9 satu pintu gate/adapter.

    Nama/daftar/koordinat dari data_blok beat (lingkup L);
    tanpa data_blok = FAIL tertutup, engine tidak lagi
    memaksakan isi prolog Baghdad ke blok lain."""
    d = data_blok or {}
    out = []
    if not data_blok:
        out.append("data_blok hilang: subjek/daftar kota/"
                   "label wilayah/sungai/chip wajib di data "
                   "blok, bukan engine (preventif U/P/L)")
    out += cek_data_wilayah(d)                           # 0
    out += cek_pasangan_label_pin(labels, pins)          # 1
    out += cek_sungai_tampil(panel, labels,
                             d.get("sungai_wajib"))      # 2
    out += cek_gelombang_kota(labels, d)                 # 3
    out += cek_label_wilayah_wajib(
        labels, wajib_wilayah or d.get("label_wilayah_wajib"))  # 4
    out += cek_label_wilayah_koordinat(
        labels, d.get("label_wilayah_koordinat"))        # 4b
    out += cek_wash_temporal(wash)                       # 5
    if artefak is not None:
        out += cek_artefak_sambungan(artefak)            # 6
    out += cek_pin_hierarki(pins, d.get("subjek_kota"))  # 7
    out += cek_subtitle_chip_30s(
        subtitle_kartu, chip, wajib_tanggal=wajib_tanggal,
        chip_tanggal=d.get("chip_tanggal"))              # 8
    wajib9 = world_furniture_wajib(panel, wash)
    if wajib9:
        out += cek_world_furniture(world_furniture, wajib9)  # 9
    return out
