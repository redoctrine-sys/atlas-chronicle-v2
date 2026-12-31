#!/usr/bin/env python3
"""Wash politik vs warna land/sea palet v4 — satu definisi bersama.

Aturan kanonik: environment-rules.md §1M [LOCKED Skipper
2026-12-27 15:55 WIB] "Label power, city, river boleh tampil.
Kan highlightnya di wash itu. Aku ingin buat aturan wash yaitu
jangan mendekati warna land dan sea".

Wash politik adalah highlight wilayah; pigmen wash tidak boleh
mendekati warna land/sea palet v4 (§1L). Ambang terukur di
modul ini: jarak warna CIE76 ΔE (Lab D65) pigmen wash terhadap
SETIAP stop ramp darat v4, sea, dan inti sungai wajib >= 35.
Ambang 35 adalah operasionalisasi checker, BUKAN angka Skipper;
yang diukur pigmen deklarasi, bukan hasil blend fill 0,20 di
atas darat. Abbasid biru (45,105,185) DILARANG sebagai wash
[LOCKED 2026-12-27 17:18] walau ΔE-nya jauh; shield/troop
bukan wash.

Modul ini satu-satunya rumah konstanta/ambang itu: gate
04-shot-plan (shotplan_check.py) dan 08-qc (gate_aturan.py)
mengimpor dari sini, jangan menyalin angka ke gate lain.
"""
import math

# Ramp darat palet v4 §1L (6 stop Opus), sea, inti sungai.
RAMP_DARAT_V4 = ((176, 136, 78), (194, 156, 95), (214, 180, 120),
                 (238, 208, 157), (247, 223, 175), (252, 229, 182))
SEA_V4 = (204, 195, 169)
INTI_SUNGAI_V4 = (194, 184, 157)
# (nama, rgb) semua warna acuan yang tidak boleh didekati wash.
ACUAN_LAND_SEA_V4 = tuple(
    [("ramp darat v4 %s" % (list(rgb),), rgb) for rgb in RAMP_DARAT_V4]
    + [("sea v4 %s" % (list(SEA_V4),), SEA_V4),
       ("inti sungai v4 %s" % (list(INTI_SUNGAI_V4),), INTI_SUNGAI_V4)])
# Operasionalisasi checker (bukan angka Skipper): ΔE CIE76 minimum.
WASH_DELTA_E_MIN = 35.0
WASH_ABBASID_BIRU_SUPERSEDED = (45, 105, 185)  # dilarang 17:18
WASH_CONTOH_VERMILION = (196, 64, 38)
# Opsi C terkunci Skipper 2026-12-27 18:24 WIB, menggantikan
# motif D fill gradasi+parch (font tenggelam di fill).
WASH_MODEL_TERKUNCI = "opsi-c"
WASH_TINT_TERKUNCI = 0.20
# luas perkiraan tanpa border: tint lebih pekat supaya tetap terbaca
# (user 2026-12-31: wash perkiraan terlalu samar)
WASH_TINT_PERKIRAAN = 0.42
WASH_BORDER_TERKUNCI = "tebal-tinta-warna-area"
WASH_GARIS_TEMU_TERKUNCI = "satu-border-bersama-tinta-gelap-netral"
# [LOCKED Skipper 2026-12-27 18:41] level dunia tint saja,
# border mengganggu; border opsi C hanya zoom lebih dekat.
# Ambang 8000 km = WORLD_FRAME_KM_MIN gate 08 yang sudah ada
# (operasionalisasi checker, bukan angka Skipper).
WASH_FRAME_KM_DUNIA_MIN = 8000
WASH_BORDER_DUNIA = "tanpa-border-tint-saja"
WASH_GARIS_TEMU_DUNIA = "tanpa-border-tint-saja"
# [LOCKED Skipper 2026-12-27 19:41 "Opsi C"] model opsi C
# dengan rasa reveal model 30s: wash baru reveal sesudah
# kamera settle (hold non-wash dulu), bukan tampil sejak
# keyframe zoom pertama. Motif D manual tidak menang.
WASH_REVEAL_TERKUNCI = "sesudah-kamera-settle"
# [LOCKED Skipper 2026-12-27 19:43, vonis pertanyaan 2]
# Warna wash per pihak BEBAS, tidak ada daftar pigmen wajib
# per pihak; satu-satunya syarat antar-pihak: yang
# bersebelahan tidak boleh warna sama/mirip. Tetap jauh
# land/sea + bukan biru laut di atas. Ambang mirip ΔE>=20
# antar pigmen wash satu beat = operasionalisasi checker,
# bukan angka Skipper.
WASH_DELTA_E_TETANGGA_MIN = 20.0
# [LOCKED Skipper 2026-12-27 19:45, vonis pertanyaan 7]
# Area wash flash = area yang disebutkan VO, bergantian
# mengikuti sebutan VO, lalu hilang beberapa detik
# setelahnya; tidak semua area di-wash menetap sepanjang
# beat/blok. Rentang 2-5 detik = operasionalisasi checker
# untuk "beberapa detik", bukan angka Skipper.
# [LOCKED Skipper 2026-12-28 07:03 "Kunci kelimanya sesuai
# saranmu", vonis 4] hilang_setelah_detik dihitung sejak
# wash PENUH (penuh_detik), bukan sejak mulai muncul/
# disebut VO: hilang_mulai_detik = penuh_detik +
# hilang_setelah_detik, wajib >= penuh + 2 dtk tampil.
WASH_GILIRAN_TERKUNCI = "bergantian-sesuai-vo"
WASH_HILANG_SETELAH_DETIK_MIN = 2.0
WASH_HILANG_SETELAH_DETIK_MAKS = 5.0


def wash_level_dunia(frame_km):
    return (isinstance(frame_km, (int, float))
            and not isinstance(frame_km, bool)
            and frame_km >= WASH_FRAME_KM_DUNIA_MIN)


def border_untuk_frame_km(frame_km):
    return (WASH_BORDER_DUNIA if wash_level_dunia(frame_km)
            else WASH_BORDER_TERKUNCI)


def garis_temu_untuk_frame_km(frame_km):
    return (WASH_GARIS_TEMU_DUNIA if wash_level_dunia(frame_km)
            else WASH_GARIS_TEMU_TERKUNCI)


def _lab(rgb):
    """sRGB 0-255 -> CIE Lab D65."""
    def lin(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(c) for c in rgb)
    x = (r * 0.4124 + g * 0.3576 + b * 0.1805) / 0.95047
    y = r * 0.2126 + g * 0.7152 + b * 0.0722
    z = (r * 0.0193 + g * 0.1192 + b * 0.9505) / 1.08883

    def f(t):
        return t ** (1.0 / 3.0) if t > 0.008856 else 7.787 * t + 16.0 / 116.0
    fx, fy, fz = f(x), f(y), f(z)
    return (116.0 * fy - 16.0, 500.0 * (fx - fy), 200.0 * (fy - fz))


def delta_e_cie76(rgb_a, rgb_b):
    """Jarak warna CIE76 ΔE antara dua RGB sRGB."""
    return math.dist(_lab(rgb_a), _lab(rgb_b))


def wash_delta_e_min(rgb):
    """(ΔE minimum, nama acuan terdekat) pigmen wash vs land/sea v4."""
    hasil = [(delta_e_cie76(rgb, acuan), nama)
             for nama, acuan in ACUAN_LAND_SEA_V4]
    return min(hasil)


def rgb_sah(v):
    """[r,g,b] bilangan bulat 0-255 -> tuple, selain itu None."""
    if (isinstance(v, (list, tuple)) and len(v) == 3 and all(
            isinstance(c, int) and not isinstance(c, bool)
            and 0 <= c <= 255 for c in v)):
        return tuple(v)
    return None


def _normal_baku(nama):
    return " ".join(str(nama or "").strip().lower().replace("-", " ")
                    .split())


def cek_deklarasi_wash(deklarasi, negara_wash, normalisasi=None,
                       frame_km=None):
    """Nilai deklarasi_warna.wash terhadap negara yang di-wash.

    deklarasi: nilai deklarasi_warna.wash beat (None bila tidak
    dinyatakan). negara_wash: nama negara yang wash/mask-nya
    digambar di beat itu ([] = non-wash). normalisasi: fungsi
    nama -> kunci banding (mis. canonical_negara di 04); bawaan
    huruf kecil/renggang. Mengembalikan daftar pesan FAIL
    (kosong = PASS): deklarasi kosong/hilang padahal ada wash,
    entri bukan {negara, rgb:[r,g,b]}, negara wash tanpa entri,
    atau ΔE pigmen < WASH_DELTA_E_MIN terhadap acuan land/sea
    v4 mana pun. Entri negara di luar negara_wash tetap diukur
    ΔE-nya (pigmen terdeklarasi tidak boleh dekat land/sea),
    tapi bukan FAIL tersendiri.
    """
    norm = normalisasi or _normal_baku

    def kunci(nama):
        return norm(nama) or _normal_baku(nama)

    wajib = {}
    for nama in negara_wash or []:
        if str(nama or "").strip():
            wajib.setdefault(kunci(nama), nama)
    if deklarasi is None:
        if wajib:
            return ["deklarasi_warna.wash tidak dinyatakan padahal "
                    "beat punya wash/mask %s; wajib "
                    "[{negara, rgb:[r,g,b]}] per negara wash "
                    "(environment §1M)" % sorted(wajib.values())]
        return []
    if not isinstance(deklarasi, list):
        return ["deklarasi_warna.wash %r bukan daftar "
                "[{negara, rgb:[r,g,b]}] (environment §1M)"
                % (deklarasi,)]
    if wajib and not deklarasi:
        return ["deklarasi_warna.wash kosong padahal beat punya "
                "wash/mask %s; wajib [{negara, rgb:[r,g,b]}] per "
                "negara wash (environment §1M)"
                % sorted(wajib.values())]
    galat = []
    terdeklarasi = {}
    for entri in deklarasi:
        if not isinstance(entri, dict):
            galat.append("deklarasi_warna.wash entri %r bukan objek "
                         "{negara, rgb:[r,g,b]} (environment §1M)"
                         % (entri,))
            continue
        negara = entri.get("negara")
        if not (isinstance(negara, str) and negara.strip()):
            galat.append("deklarasi_warna.wash entri %r tanpa negara "
                         "bernama (environment §1M)" % (entri,))
            continue
        k = kunci(negara)
        if k in terdeklarasi:
            galat.append("deklarasi_warna.wash negara %r dobel "
                         "(satu negara satu pigmen wash, §1M)"
                         % (negara,))
        terdeklarasi[k] = negara
        for _lama in ("dose", "dosis", "peak", "fill", "gradasi_px",
                      "celah_px", "dens", "densitas", "opacity"):
            if _lama in entri:
                galat.append(
                    "wash %r field lama %r superseded: model "
                    "dosis/peak/fill/gradasi/celah/densitas "
                    "digantikan opsi C §1M [LOCKED 2026-12-27 "
                    "18:24]" % (negara, _lama))
        if entri.get("model") != WASH_MODEL_TERKUNCI:
            galat.append(
                "wash %r model %r bukan opsi-c terkunci "
                "(border tebal tinta warna area + tint tipis "
                "0,20; motif D fill gradasi+parch digantikan, "
                "environment §1M [LOCKED Skipper 2026-12-27 "
                "18:24])" % (negara, entri.get("model")))
        tint = entri.get("tint")
        if not (isinstance(tint, (int, float))
                and not isinstance(tint, bool)
                and abs(tint - WASH_TINT_TERKUNCI) < 1e-9):
            galat.append(
                "wash %r tint %r bukan 0,20 terkunci opsi C "
                "(environment §1M [LOCKED Skipper 2026-12-27 "
                "18:24])" % (negara, tint))
        if entri.get("reveal") != WASH_REVEAL_TERKUNCI:
            galat.append(
                "wash %r reveal %r bukan %r: opsi C dengan "
                "rasa reveal model 30s, wash baru muncul "
                "sesudah kamera settle, bukan sejak keyframe "
                "zoom pertama (environment §1M/§1O [LOCKED "
                "Skipper 2026-12-27 19:41 \"Opsi C\"])"
                % (negara, entri.get("reveal"),
                   WASH_REVEAL_TERKUNCI))
        if entri.get("giliran") != WASH_GILIRAN_TERKUNCI:
            galat.append(
                "wash %r giliran %r bukan %r: area wash flash "
                "adalah area yang disebutkan VO, bergantian "
                "mengikuti sebutan VO, bukan semua area "
                "di-wash menetap (environment §1M/§1O "
                "[LOCKED Skipper 2026-12-27 19:45])"
                % (negara, entri.get("giliran"),
                   WASH_GILIRAN_TERKUNCI))
        hilang = entri.get("hilang_setelah_detik")
        if not (isinstance(hilang, (int, float))
                and not isinstance(hilang, bool)
                and WASH_HILANG_SETELAH_DETIK_MIN <= hilang
                <= WASH_HILANG_SETELAH_DETIK_MAKS):
            galat.append(
                "wash %r hilang_setelah_detik %r bukan "
                "2-5 detik sejak wash penuh: wash hilang "
                "dihitung sejak wash penuh (penuh_detik), "
                "bukan sejak mulai muncul, tidak menetap "
                "sepanjang beat/blok (environment §1M/§1O "
                "[LOCKED Skipper 2026-12-27 19:45 + "
                "2026-12-28 07:03 vonis 4]; rentang 2-5 "
                "operasionalisasi checker untuk 'beberapa "
                "detik', bukan angka Skipper)"
                % (negara, hilang))
        penuh = entri.get("penuh_detik")
        hilang_mulai = entri.get("hilang_mulai_detik")
        if penuh is not None or hilang_mulai is not None:
            if not (isinstance(penuh, (int, float))
                    and not isinstance(penuh, bool)
                    and isinstance(hilang_mulai, (int, float))
                    and not isinstance(hilang_mulai, bool)):
                galat.append(
                    "wash %r penuh_detik/hilang_mulai_detik "
                    "%r/%r wajib numerik berpasangan: wash "
                    "hilang dihitung sejak wash penuh "
                    "(environment §1M [LOCKED Skipper "
                    "2026-12-28 07:03 vonis 4])"
                    % (negara, penuh, hilang_mulai))
            elif hilang_mulai < penuh \
                    + WASH_HILANG_SETELAH_DETIK_MIN:
                galat.append(
                    "wash %r hilang_mulai_detik %g < "
                    "penuh_detik %g + %g dtk tampil minimum: "
                    "wash hilang dihitung sejak wash penuh, "
                    "bukan sejak mulai muncul (environment "
                    "§1M [LOCKED Skipper 2026-12-28 07:03 "
                    "vonis 4])"
                    % (negara, hilang_mulai, penuh,
                       WASH_HILANG_SETELAH_DETIK_MIN))
            elif isinstance(hilang, (int, float)) \
                    and abs((hilang_mulai - penuh)
                            - hilang) > 1e-6:
                galat.append(
                    "wash %r hilang_mulai_detik-penuh_detik "
                    "%g != hilang_setelah_detik %g: satu "
                    "timing wash sejak penuh, bukan dua "
                    "angka beda (environment §1M vonis 4 "
                    "2026-12-28)" % (negara,
                                     hilang_mulai - penuh,
                                     hilang))
        # luas perkiraan selalu tint saja (tanpa garis batas tegas)
        border_wajib = WASH_BORDER_DUNIA if entri.get("perkiraan") is True \
            else border_untuk_frame_km(frame_km)
        if entri.get("border") != border_wajib:
            galat.append(
                "wash %r border %r bukan %r untuk frame_km %r: "
                "level dunia (>=8000 km) tint saja tanpa border, "
                "zoom lebih dekat border tebal opsi C "
                "(environment §1M [LOCKED Skipper 2026-12-27 "
                "18:24+18:41])" % (negara, entri.get("border"),
                                    border_wajib, frame_km))
        rgb = rgb_sah(entri.get("rgb"))
        if rgb is None:
            galat.append("deklarasi_warna.wash %r rgb %r bukan "
                         "[r,g,b] bilangan bulat 0-255 "
                         "(environment §1M)"
                         % (negara, entri.get("rgb")))
            continue
        if rgb[2] > rgb[0] + 20 and rgb[2] >= rgb[1]:
            galat.append(
                "wash %r pigmen %s biru laut dilarang: terbaca "
                "sea walau ΔE jauh dari land/sea v4 "
                "(environment §1M [LOCKED Skipper 2026-12-27 "
                "17:18]; opsi C border tebal + tint 0,20, "
                "warna jauh land/sea dan bukan biru laut)"
                % (negara, list(rgb)))
        de_min, acuan = wash_delta_e_min(rgb)
        if de_min < WASH_DELTA_E_MIN:
            galat.append(
                "wash %r pigmen %s terlalu dekat %s: ΔE CIE76 "
                "%.1f < %.0f; wash adalah highlight wilayah, "
                "pigmennya jangan mendekati warna land/sea "
                "palet v4 (environment §1M [LOCKED Skipper "
                "2026-12-27 15:55]; ambang %.0f operasionalisasi "
                "checker, yang diukur pigmen deklarasi bukan "
                "blend fill 0,20)"
                % (negara, list(rgb), acuan, de_min,
                   WASH_DELTA_E_MIN, WASH_DELTA_E_MIN))
    # Tetangga: pigmen wash pihak bersebelahan tidak boleh
    # sama/mirip [LOCKED Skipper 2026-12-27 19:43]. Beat tidak
    # menyatakan graf ketetanggaan, jadi semua pasangan pigmen
    # wash yang tampil bersama di beat diukur (lebih ketat dari
    # tetangga saja, tidak pernah lebih longgar).
    _pigmen = []
    for entri in deklarasi:
        if isinstance(entri, dict):
            _rgb = rgb_sah(entri.get("rgb"))
            if _rgb is not None and isinstance(
                    entri.get("negara"), str):
                _pigmen.append((entri["negara"], _rgb))
    for _i in range(len(_pigmen)):
        for _j in range(_i + 1, len(_pigmen)):
            _de = delta_e_cie76(_pigmen[_i][1], _pigmen[_j][1])
            if _de < WASH_DELTA_E_TETANGGA_MIN:
                galat.append(
                    "wash %r %s dan %r %s warna sama/mirip: "
                    "ΔE CIE76 %.1f < %.0f; warna wash per pihak "
                    "bebas, tapi pihak bersebelahan tidak boleh "
                    "warna yang sama (environment §1M [LOCKED "
                    "Skipper 2026-12-27 19:43]; ambang %.0f "
                    "operasionalisasi checker)"
                    % (_pigmen[_i][0], list(_pigmen[_i][1]),
                       _pigmen[_j][0], list(_pigmen[_j][1]), _de,
                       WASH_DELTA_E_TETANGGA_MIN,
                       WASH_DELTA_E_TETANGGA_MIN))
    # Garis temu: >=2 area wash berdampingan wajib satu border
    # bersama tinta gelap netral, bukan dua tinta berdampingan.
    if len(wajib) >= 2 or len(deklarasi) >= 2:
        for entri in deklarasi:
            temu_wajib = WASH_GARIS_TEMU_DUNIA \
                if isinstance(entri, dict) and entri.get("perkiraan") is True \
                else garis_temu_untuk_frame_km(frame_km)
            if isinstance(entri, dict) and entri.get(
                    "garis_temu") != temu_wajib:
                galat.append(
                    "wash %r garis_temu %r bukan %r untuk "
                    "frame_km %r: level dunia tint saja tanpa "
                    "border; zoom dekat dua area bertemu satu "
                    "border bersama, bukan dua tinta "
                    "berdampingan (environment §1M [LOCKED "
                    "Skipper 2026-12-27 18:24+18:41])"
                    % (entri.get("negara"),
                       entri.get("garis_temu"), temu_wajib,
                       frame_km))
    for k, nama in wajib.items():
        if k not in terdeklarasi:
            galat.append("wash/mask %r tanpa entri "
                         "deklarasi_warna.wash; pigmen wash tiap "
                         "negara wajib dideklarasikan "
                         "[{negara, rgb:[r,g,b]}] (environment §1M)"
                         % (nama,))
    return galat
