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

Port vs pensiun efek_beat.py = keputusan Skipper TERTUNDA; selama
belum diputus, semua efek[] berstatus tidak-tergambar di sini.
Jangan naikkan status tanpa bukti frame + vonis Skipper.
"""

# peran beat -> status di jalur plan_ke_beat
PERAN = {
    "peta": "tergambar",
    "rel": "tergambar",
    "still": "tergambar",   # hanya mode_still fullscreen (STILL_MODE)
    "data": "tidak-tergambar",  # unmapped: scroll/family-tree/kartu
}

# peran still: mode_still -> status. Mode lain (popup/inset/kosong)
# unmapped di adapter (review Opus S3, 2026-12-29).
STILL_MODE = {"fullscreen": "tergambar"}

# furniture[] -> status; yang tidak tercantum di sini tidak diklaim
# apa pun (review Opus P4, 2026-12-29).
FURNITURE = {
    "legend": "tidak-tergambar",
    "kartu-tanggal": "tidak-tergambar",
    "judul-act": "tidak-tergambar",
    "kartu-quote": "tidak-tergambar",
    "label-ai": "tidak-tergambar",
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

# pasukan wujud blok: belum digambar renderer sah; mode final
# menolak, mode uji melaporkan tidak ada di frame.
TROOP_BLOK = "held"


def status_efek(jenis):
    """Status efek; jenis tak dikenal = tidak-tergambar juga."""
    return EFEK.get(jenis, "tidak-tergambar")


def mengisi_jeda_efek(jenis):
    """Hanya efek tergambar yang boleh mengisi jeda kosong."""
    return status_efek(jenis) == "tergambar"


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
