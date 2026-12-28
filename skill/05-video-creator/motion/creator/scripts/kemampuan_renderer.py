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
    "still": "tergambar",   # mode_still fullscreen (beat_still)
    "data": "tidak-tergambar",  # unmapped: scroll/family-tree/kartu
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
