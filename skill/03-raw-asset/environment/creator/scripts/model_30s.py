"""Gate model acuan prolog 30s manual (Skipper 2026-12-27 19:38
"Aku cocok dengan model 30s tadi. Yang full kurang").

Satu definisi deklarasi model 30s; dipakai gate 04 dan 08
(cek_model_30s_beat, hanya zoom kontinu — war/micro bebas
deklarasi 30s, review Opus P0-5). Kepadatan label diputuskan Skipper 2026-12-27 19:45
"Seperti 30s": label kaya 23-24 zoom menengah/dekat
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
 "label_region_ramp_deg": "52-ke-37-fadeout-17.5-ke-13.5",
 "label_tactical_ramp_deg": "18.5-ke-14",
 "label_kota_penting_ramp_deg": "130-ke-75",
 "label_kota_cerita_ramp_deg": "56-ke-39",
 "label_kota_tambahan_ramp_deg": "35-ke-27-fadeout-17.5-ke-13.5",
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
        if frame_km<8000 and jalan is not True:
            out.append("jalan_tampil wajib true di zoom menengah/dekat (model 30s: road dashed tampil, §1G/§1O)")
        if frame_km>=8000 and jalan not in (False,None):
            out.append("jalan_tampil di level dunia wajib false/kosong (§1N sungai-jalan world road kosong)")
    if frame_km is not None and frame_km<8000:
        n=deklarasi.get("jumlah_label")
        if not isinstance(n,int) or not 23<=n<=24:
            out.append(f"jumlah_label={n!r}, wajib 23-24 di zoom menengah/dekat (label kaya ala 30s, bukan renggang 4-7 full; Skipper 2026-12-27 19:45 'Seperti 30s', §1O)")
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
