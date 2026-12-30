#!/usr/bin/env python3
"""Tabel kemampuan renderer sah ep2+ — SATU sumber (Opus 2026-12-28).

Masukan Opus shotplan-vs-rawasset 2026-12-28, rekomendasi 2-3 yang
bisa diterapkan tanpa vonis mata Skipper: gate 04 meloloskan efek[]
dan popup sebagai pengisi jeda padahal renderer sah
(plan_ke_beat.py -> render_frame_peta.py / grammar_temporal_30s.py)
tidak membacanya. Tabel ini dibaca gate 04 (shotplan_check.py) DAN
adapter (plan_ke_beat.py) supaya keduanya tidak bisa berbeda diam-
diam; kesamaannya dites test_kemampuan_renderer.py.

Status:
- "tergambar": renderer sah benar-benar menggambarnya.
- "held": dikenal, ditahan menunggu vonis/data (bukan PASS diam).
- "tidak-tergambar": direncanakan di shot plan, TIDAK tergambar;
  gate memberi WARN bernama dan tidak menghitungnya pengisi jeda.
- "catatan-saja": field rencana/QC, renderer tidak membacanya.

efek_beat.py (Skipper 2026-12-30: ikut rekomendasi): TIDAK dipindahkan
utuh. Pensiun menunggu highlight dan label-stagger, dua efek yang dipakai
shot plan selain wash-reveal, ada di renderer sah. Sampai itu file lama
tetap ada dan semua efek[] berstatus tidak-tergambar di sini.
Jangan naikkan status tanpa bukti frame + vonis Skipper.
"""

# peran beat -> status di jalur plan_ke_beat
PERAN = {
    "peta": "tergambar",
    "rel": "tergambar",
    "still": "tergambar",   # hanya mode_still fullscreen (STILL_MODE)
    "data": "tergambar",    # varian di data_pakai.VARIAN (03)
}

# peran still: mode_still -> status. Mode lain (popup/inset/kosong)
# unmapped di adapter (review Opus S3, 2026-12-29).
STILL_MODE = {"fullscreen": "tergambar"}

# furniture[] -> status; yang tidak tercantum di sini tidak diklaim
# apa pun (review Opus P4, 2026-12-29).
FURNITURE = {
    # war/micro, isi dari legend_pakai.py (R-11, 2026-12-29)
    "legend": "tergambar",
    "kartu-tanggal": "tidak-tergambar",
    "judul-act": "tidak-tergambar",
    "kartu-quote": "tidak-tergambar",
    # tulisan ada di dalam gambar AI itu sendiri, wajib (Skipper
    # 2026-12-29 11:44 WIB); renderer menolak bila terpotong
    # (still_pakai.py). Kartu kredit dan deskripsi tetap memuatnya.
    "label-ai": "tergambar",
    "inset": "tidak-tergambar",
    "shield-kota": "held",
}

# efek[].jenis -> status. Kosakata = MODE_EFEK gate 04 (union tabel
# mode turunan + efek_beat.JENIS jalur lama). Renderer sah tidak
# membaca efek[] sama sekali, jadi semuanya tidak-tergambar.
EFEK = {jenis: "tidak-tergambar" for jenis in (
    "route-draw", "arrow-grow", "leader-grow", "highlight", "dim",
    "container-fill", "label-stagger", "pin-drop", "contact-pop",
    "hatch-grow", "counter", "wash-reveal", "border-morph", "merge",
    "trail-fade", "belah-wilayah", "gabung-wilayah", "wash-menyebar",
    "arsir-tumbuh", "dim-wilayah", "border-chase", "rute-draw-on",
    "panah-lengkung", "jejak-memudar", "pin-spring", "leader-line",
    "kamera-drift", "momentum-handoff", "data-sheet",
)}
# wash-reveal direalisasikan renderer lewat areas[] (mask + wash,
# envelope saat disebut VO), bukan lewat efek[]: tanpa WARN bila
# beat mendeklarasikan mask, tetap tidak mengisi jeda (efek.mulai
# tidak dibaca).
EFEK["wash-reveal"] = "lewat-areas"

# transisi_masuk.jenis -> status. Assembly 07 menyambung segmen
# dengan potong langsung; zoom kontinu hidup di dalam satu beat
# sekuens, bukan di sambungan. Jenis lain (termasuk yang tidak
# dikenal) direncanakan tetapi jadi potong langsung. Jangan tambah
# crossfade: gate 08 melarangnya (R-22, 2026-12-29).
TRANSISI = {"awal": "tergambar", "tanpa": "tergambar",
            "cut": "tergambar", "zoom-kontinu": "tergambar"}

# Unsur di luar beat visual (R-49, 2026-12-29). Hanya yang terbukti
# dari kode: teks label/plakat digambar renderer 05 dari font
# typography; subtitle dibakar 07; cue SFX hanya dicatat di
# deklarasi segmen, suaranya dipasang 07.
LAIN = {
    "typography-label": "tergambar",
    "typography-plakat-negara": "tergambar",
    "typography-subtitle": "tergambar-07",
    "typography-judul-act": "tidak-tergambar",
    "typography-kartu-quote": "tidak-tergambar",
    "cue-sfx": "catatan-saja",
}

# field beat/top-level di luar efek[]
FIELD = {
    "popup": "tidak-tergambar",
    "redup": "catatan-saja",
    "keadaan_akhir": "catatan-saja",
    "jangkar_mata": "catatan-saja",
    "hook": "catatan-saja",        # [TEST Opus 2026-12-28]
    "janji": "catatan-saja",       # [TEST Opus 2026-12-28]
    "aksi_cerita": "catatan-saja",  # [TEST Opus 2026-12-28]
    "payoff": "catatan-saja",      # [TEST Opus 2026-12-28]
}

# simbol[].jenis -> status (gate SIMBOL_JENIS)
SIMBOL = {
    "panah-serang": "tergambar", "panah-flank": "tergambar",
    "panah-mundur": "tergambar", "panah-rout": "tergambar",
    "panah-tembakan": "tergambar", "kapal": "tergambar",
    "shield": "tergambar", "contact": "tergambar",
    "ponton": "tergambar", "tanggul": "tergambar",
    "mesin-kepung": "tergambar", "pin-besar": "tergambar",
    "pin-sedang": "tergambar", "pin-kecil": "tergambar",
    "ford": "held",  # belum ada aset; skematik tercatat saja
}

# pasukan wujud blok di war/micro: troop_pakai.gambar_blok (R-11,
# 2026-12-29). Diam, `masuk`, atau `langkah` (gerak_pakai).
TROOP_BLOK = "tergambar"


def status_efek(jenis):
    """Status efek; jenis tak dikenal = tidak-tergambar juga."""
    return EFEK.get(jenis, "tidak-tergambar")


def mengisi_jeda_efek(jenis):
    """Hanya efek tergambar yang boleh mengisi jeda kosong."""
    return status_efek(jenis) == "tergambar"


def transisi_tak_tergambar(beat):
    """Jenis transisi_masuk yang tidak digambar; None bila aman."""
    tm = beat.get("transisi_masuk") if isinstance(beat, dict) else None
    jenis = tm.get("jenis") if isinstance(tm, dict) else None
    if jenis is None or TRANSISI.get(jenis) == "tergambar":
        return None
    return str(jenis)


def negara_tanpa_plakat(label, zoom):
    """Label negara teks polos di zoom-in kontinu (vonis Skipper
    2026-12-28 17:06). Satu definisi gate 04 dan adapter supaya
    label dari dataset_geometri_ref tidak lolos (R-24)."""
    z = zoom if isinstance(zoom, dict) else {}
    return (isinstance(label, dict) and label.get("kelas") == "negara"
            and label.get("banner_nama") is None
            and z.get("jenis") == "kontinu"
            and z.get("gerak") == "zoom-in")


def status_still(mode_still):
    return STILL_MODE.get(mode_still, "tidak-tergambar")


def furniture_tak_tergambar(beat):
    """Nama furniture[] beat yang tidak digambar renderer sah."""
    furn = beat.get("furniture") if isinstance(beat, dict) else None
    out = []
    for f in furn if isinstance(furn, list) else []:
        nama = f.get("jenis") if isinstance(f, dict) else f
        if isinstance(nama, str) and FURNITURE.get(nama) \
                in ("tidak-tergambar", "held") and nama not in out:
            out.append(nama)
    return out


def efek_tergambar_di(beat, jenis):
    """True bila efek tidak perlu WARN pada beat ini."""
    st = status_efek(jenis)
    if st == "lewat-areas":
        return bool(beat.get("mask"))
    return st == "tergambar"
