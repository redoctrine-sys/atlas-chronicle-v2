#!/usr/bin/env python3
"""Api prolog ep2: 11 tempat di world 1258 (L7).

Daftar tempat + urutan beat: your_files/tabel-beat-prolog-final-20261224.md.
Koordinat: Sarai, Dali, Delhi, Baghdad sama dengan titik di renderer
render_peta_dunia_1258.py; tujuh lainnya pengetahuan umum pelaksana
(belum diverifikasi ke sumber).

Posisi = proj1 renderer world (diambil dari source renderer yang sudah
dipatch ke 1258, tanpa menjalankan render penuh). Darat = mask darat
yang disimpan render --polos.

Keadaan api: "nyala" (diucapkan), "redup" (sudah pernah disebut),
"mati" (belum disebut, tidak digambar). Ukuran pin sama di semua
tempat dan keadaan; yang berubah hanya warna.

Pakai:  python api_world.py P12 keluaran.png   (butuh render --polos dulu)

SUPERSEDED TOTAL (api dihapus semua termasuk Baghdad [LOCKED
Skipper 2026-12-27], review Opus 2026-12-27 ulang P0-2):
kewajiban lama memakai 6 frame generatif stop-motion pin-api
DICABUT — pin-api bukan lagi jalur produksi dalam bentuk apa
pun. gambar_api() dan pin() keadaan api menolak (ValueError),
tidak menggambar. Yang masih hidup dari file ini hanya daftar
TEMPAT + posisi_ll/posisi (registri koordinat tempat untuk
kamera/inset/label); status()/BEAT riwayat data prolog lama,
jangan dipakai render.
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

# (id, nama, lat, lon)
TEMPAT = [
    ("stepa", "Sarai", 47.20, 47.50),          # P02 western steppe
    ("dali", "Dali", 25.69, 100.27),           # P03
    ("persia", "Alamut", 36.44, 50.59),        # P04
    ("oxford", "Oxford", 51.75, -1.26),        # P05
    ("tunis", "Tunis", 36.81, 10.18),          # P06a
    ("castile", "Toledo", 39.86, -4.02),       # P06b Castile
    ("india", "Madurai", 9.93, 78.12),         # P07 southern India
    ("delhi", "Delhi", 28.61, 77.21),          # P08a
    ("novgorod", "Novgorod", 58.52, 31.27),    # P08b
    ("diaoyu", "Diaoyu", 30.00, 106.31),       # P09
    ("baghdad", "Baghdad", 33.31, 44.37),      # P10
]
IDS = [t[0] for t in TEMPAT]

ALIAS = {"stepa-barat": "stepa", "india-selatan": "india"}


PROLOG_JSON = os.path.normpath(os.path.join(SCRIPT_DIR, "..", "data-shot",
                                            "prolog.json"))


def _beat_dari_data():
    """[(id beat, tempat nyala)] dari data-shot/prolog.json (satu sumber)."""
    if not os.path.isfile(PROLOG_JSON):
        raise FileNotFoundError(
            "data-shot/prolog.json (data beat prolog episode 2) belum ada: "
            "%s. Berkas ini tidak ikut repo v2; asalnya mesin v1 (akar "
            "~/workspace/engine-lanjut-20261218/, environment/CATALOG.md E10), "
            "letak persisnya tidak tercatat. Minta ke pemilik repo; jangan "
            "dikarang." % PROLOG_JSON)
    with open(PROLOG_JSON, encoding="utf-8") as f:
        baris = json.load(f)["baris"]
    return [(t["id"], IDS if t["api_nyala"] == "semua"
             else [ALIAS.get(a, a) for a in t["api_nyala"]])
            for b in baris for t in b["beats"]]


def _world():
    """Renderer world ep2, dimuat saat dipakai (mesin lama bisa tidak ada)."""
    try:
        import render_peta_dunia_1258
    except SystemExit as e:      # renderer keluar bila engines/ tidak ada
        raise ImportError(str(e))
    return render_peta_dunia_1258


def __getattr__(nama):
    """world, BEAT, BEAT_IDS: baru dibaca saat diminta."""
    if nama == "world":
        return _world()
    if nama in ("BEAT", "BEAT_IDS"):
        beat = _beat_dari_data()   # urutan beat -> tempat yang nyala
        return beat if nama == "BEAT" else [b for b, _ in beat]
    raise AttributeError("module %r has no attribute %r" % (__name__, nama))


R_PIN = 7                       # radius pin redup
R_NYALA = 16                    # vonis Skipper 2026-12-24 12:01: api beat dibesarkan + label
R_REDUP = 6
WARNA = {                       # (isi, garis, inti) — usulan, vonis mata
    "nyala": ((255, 184, 40, 255), (60, 30, 12, 255), (255, 246, 200, 255)),
    "redup": ((150, 112, 84, 255), (92, 70, 54, 255), (176, 142, 112, 255)),
}


def _proyeksi():
    """proj1 + SS dari source renderer yang dipatch ke 1258."""
    world = _world()
    with open(f"{world.PETA_REPO}/render_peta_dunia_1204_v4.py", encoding="utf-8") as f:
        src = world.patch_renderer(f.read())

    def potong(awal, akhir):
        a = src.index(awal)
        return src[a:src.index(akhir, a)]

    ns = {"np": np, "math": math}
    exec(potong("W, H = ", "# ---------------- palet"), ns)
    exec(potong("# ---------------- Robinson (Snyder)",
                "# ---------------- geometri"), ns)
    return ns["proj1"], ns["SS"]


_PROJ = None


def posisi_ll(lat, lon):
    """(x, y) piksel di frame world 1920x1080."""
    global _PROJ
    if _PROJ is None:
        _PROJ = _proyeksi()
    proj1, ss = _PROJ
    x, y = proj1(lon, lat)
    return x / ss, y / ss


def posisi(id_tempat):
    _, _, lat, lon = TEMPAT[IDS.index(id_tempat)]
    return posisi_ll(lat, lon)


def status(beat, belum_disebut="mati"):
    """{id: keadaan} untuk beat (id "P03b" atau indeks langkah)."""
    urutan = _beat_dari_data()
    ids = [b for b, _ in urutan]
    i = beat if isinstance(beat, int) else ids.index(beat)
    nama, nyala = urutan[i]
    if nama == "P01a":          # pembuka: 11 titik redup belum bernama
        return dict.fromkeys(IDS, "redup")
    disebut = {t for _, n in urutan[:i] if len(n) < len(IDS) for t in n}
    if i >= ids.index("P12"):
        disebut = set(IDS)
    return {t: "nyala" if t in nyala
            else "redup" if t in disebut else belum_disebut
            for t in IDS}


def pin(keadaan, r=R_PIN):
    """Ditolak: sprite pin keadaan api (nyala/redup) adalah api.

    Api dihapus semua termasuk Baghdad [LOCKED Skipper
    2026-12-27]; penanda kota memakai city-pin bulat terkunci
    (home city-pin) atau titik kota netral inset, bukan pin api.
    """
    raise ValueError(
        "pin api %r ditolak: api dihapus semua termasuk Baghdad "
        "[LOCKED Skipper 2026-12-27]" % (keadaan,))


def tempel_pin(frame, xy, sprite):
    half = sprite.width // 2
    frame.paste(sprite, (round(xy[0]) - half, round(xy[1]) - half), sprite)


def gambar_api(base, beat, belum_disebut="mati"):
    """Ditolak selalu: menggambar api di world dilarang.

    Api dihapus semua termasuk Baghdad [LOCKED Skipper
    2026-12-27]; penanda event = transisi wash/non-wash area
    event + city-pin/label, bukan api (review Opus ulang P0-2).
    """
    raise ValueError(
        "gambar_api ditolak: api dihapus semua termasuk Baghdad "
        "[LOCKED Skipper 2026-12-27]")


def cek_darat(mask_path=None):
    """{id: (darat di pusat, porsi darat di bawah pin)}."""
    m = np.asarray(Image.open(mask_path or _world().OUT_POLOS_DARAT)) > 127
    assert m.shape == (1080, 1920), m.shape
    hasil = {}
    for t in IDS:
        x, y = (round(v) for v in posisi(t))
        yy, xx = np.mgrid[y - R_PIN:y + R_PIN + 1, x - R_PIN:x + R_PIN + 1]
        bulat = (xx - x) ** 2 + (yy - y) ** 2 <= R_PIN ** 2
        hasil[t] = (bool(m[y, x]), float(m[yy[bulat], xx[bulat]].mean()))
    return hasil


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    print("api_world: jalur api ditolak — api dihapus semua "
          "termasuk Baghdad [LOCKED Skipper 2026-12-27]; file "
          "ini hanya registri TEMPAT/posisi_ll", file=sys.stderr)
    sys.exit(2)
