"""Gate model acuan prolog 30s manual (Skipper 2026-12-27 19:38
"Aku cocok dengan model 30s tadi. Yang full kurang").

Satu definisi deklarasi model 30s; dipakai gate 08. Kepadatan label diputuskan Skipper 2026-12-27 19:45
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
base zoom NE+SR) TIDAK dikunci di sini: pertanyaan terbuka
8-15 environment §1O menunggu vonis Skipper.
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
