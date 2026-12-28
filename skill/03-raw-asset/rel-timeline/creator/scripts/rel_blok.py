#!/usr/bin/env python3
"""Pembuka blok Rel Timeline — satu definisi gate 04 / adapter /
renderer.

Vonis Skipper 2026-12-28 20:27 WIB persis: "Dan juga aturan rel
timeleine sebagai pembuka block dengan model transisi sama dengan
ketika prolog." Tiap blok bukan prolog dibuka: Rel Timeline
(collage, leader line ke tile blok) -> match-zoom ke tile blok
(dua layer satu kamera log-linear ease in-out, sama dengan
prolog; rail tetap terlihat, rel-timeline-rules "Identity and
layers") -> world map non-wash -> zoom kontinu beat berikutnya.
Model prolog terkunci tidak diubah dan tidak diurus modul ini.
Rel Thumbnail hanya judul episode, tidak membuka blok.

Rect tile diambil dari tata collage v7 terkunci
(rel_timeline_collage.susun), bukan diketik bebas. Tata itu
data Baghdad; episode lain perlu TATA sendiri.
"""
import math
import os
import pathlib
import re
import sys

_HERE = pathlib.Path(__file__).resolve().parent

URUTAN_BLOK = ("rel-timeline", "match-zoom-tile-blok",
               "world-non-wash")
COLLAGE = "20261228-baghdad-rel-timeline-collage-gabungan-v1.6.0.png"
PENGECUALIAN_SAH = "blok-pertama-sesudah-prolog"


def _collage():
    sys.path.insert(0, str(_HERE))
    import rel_timeline_collage
    return rel_timeline_collage


def blok_prolog(blok):
    return "prolog" in str(blok or "").lower()


def nomor_blok(blok):
    """'B3' / 'blok-3' -> 3; 'epilog' -> kunci epilog; None."""
    teks = str(blok or "").strip().lower()
    if "epilog" in teks:
        return _collage().E
    m = re.fullmatch(r"(?:blok|b)[\s\-_]*0*(\d+)", teks)
    return int(m.group(1)) if m else None


def geometri(n):
    """Rect tile, node rail, fokus crop blok n (koordinat
    collage) atau None bila blok tidak punya tile."""
    c = _collage()
    ubin = c.susun()
    if n not in ubin or n == c.P:
        return None
    u = ubin[n]
    return {"tile": list(u["still"]), "node": [u["stem"], c.rail_y(n)],
            "fokus": c.DATA[n].fokus, "ukuran": [c.W, c.H]}


def kotak_kamera(geo, margin=0.12):
    """Kotak 16:9 akhir zoom: tile + node rail tetap terlihat."""
    x0, y0, x1, y1 = geo["tile"]
    nx, ny = geo["node"]
    W, H = geo["ukuran"]
    ax0, ay0 = min(x0, nx - 6), min(y0, ny - 6)
    ax1, ay1 = max(x1, nx + 6), max(y1, ny + 6)
    w = max((ax1 - ax0), (ay1 - ay0) * 16 / 9) * (1 + 2 * margin)
    w = min(w, W, H * 16 / 9)
    h = w * 9 / 16
    cx = min(max((ax0 + ax1) / 2, w / 2), W - w / 2)
    cy = min(max((ay0 + ay1) / 2, h / 2), H - h / 2)
    return [cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2]


def _teks(v):
    return isinstance(v, str) and bool(v.strip())


def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) \
        and math.isfinite(x)


def validasi_rel_blok(beat, blok):
    """-> daftar galat beat pembuka blok (shot-plan/adapter)."""
    galat = []
    if beat.get("peran") != "rel":
        return ["blok %r tidak dibuka Rel Timeline: beat pertama "
                "peran %r, wajib rel ber-urutan_blok %s"
                % (blok, beat.get("peran"), list(URUTAN_BLOK))]
    if beat.get("urutan_blok") != list(URUTAN_BLOK):
        galat.append("urutan_blok %r != persis %r"
                     % (beat.get("urutan_blok"), list(URUTAN_BLOK)))
    rel = beat.get("rel_blok")
    if not isinstance(rel, dict):
        return galat + ["rel_blok{timeline_ref,tile_ref,world_ref,"
                        "tile_rect_collage,world_proyeksi,world_resep,"
                        "fase} hilang"]
    for k in ("timeline_ref", "tile_ref", "world_ref"):
        if not _teks(rel.get(k)):
            galat.append("rel_blok.%s kosong" % k)
    n = nomor_blok(blok)
    geo = geometri(n) if n is not None else None
    if geo is None:
        galat.append("header blok %r tidak punya tile di collage v7" % blok)
    elif rel.get("tile_rect_collage") != geo["tile"]:
        galat.append("rel_blok.tile_rect_collage %r != tile blok %r "
                     "di collage %r" % (rel.get("tile_rect_collage"),
                                        blok, geo["tile"]))
    if rel.get("world_proyeksi") != "mercator" \
            or rel.get("world_resep") != "palet-v4":
        galat.append("rel_blok world wajib world_proyeksi mercator + "
                     "world_resep palet-v4 (sama dengan prolog)")
    fase = rel.get("fase")
    if not (isinstance(fase, list)
            and [f.get("nama") if isinstance(f, dict) else None
                 for f in fase] == list(URUTAN_BLOK)
            and all(_num(f.get("durasi_detik"))
                    and f["durasi_detik"] > 0 for f in fase)):
        galat.append("rel_blok.fase wajib urut persis %r ber-"
                     "durasi_detik > 0" % (list(URUTAN_BLOK),))
    elif not _num(beat.get("durasi_detik")) or abs(
            sum(f["durasi_detik"] for f in fase)
            - beat["durasi_detik"]) > 1e-6:
        galat.append("jumlah durasi fase != durasi_detik beat")
    if beat.get("subtitle_terbakar") is True:
        galat.append("pembuka blok bersih subtitle (burn-in 07)")
    return galat


def validasi_path(n, timeline, tile):
    """Path ter-resolve wajib collage terkunci + still-card blok."""
    galat = []
    if os.path.basename(timeline) != COLLAGE:
        galat.append("timeline %r bukan collage %s"
                     % (timeline, COLLAGE))
    akhir = ("-epilog.png" if not isinstance(n, int)
             else "-blok%02d.png" % n)
    nama = os.path.basename(tile)
    if "rel-timeline-still-card" not in nama or not nama.endswith(akhir):
        galat.append("tile %r bukan still-card blok itu (%s)"
                     % (tile, akhir))
    return galat


def validasi_pengecualian(x, blok):
    """Pengecualian tertulis tanpa pembuka rel (header plan)."""
    if not isinstance(x, dict):
        return ["pengecualian_pembuka_rel bukan objek"]
    galat = []
    if x.get("jenis") != PENGECUALIAN_SAH or x.get("tile_sama") is not True:
        galat.append("pengecualian_pembuka_rel hanya %r dengan "
                     "tile_sama: true" % PENGECUALIAN_SAH)
    if nomor_blok(blok) != 1:
        galat.append("pengecualian_pembuka_rel hanya blok pertama "
                     "sesudah prolog, bukan %r" % blok)
    if not _teks(x.get("alasan")) or not _teks(x.get("vonis")):
        galat.append("pengecualian_pembuka_rel wajib alasan + vonis "
                     "tertulis")
    return galat
