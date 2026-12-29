#!/usr/bin/env python3
"""Jejak dotted banner kain di world map zoom (model TERKUNCI).

Aturan banner-CoA-konsistensi [TERKUNCI Skipper 2026-12-28 16:44 WIB]
persis: "Aturannya juga. Penggunaan banner type harus udah checklist dengan COA nya dan pastikan unit dengan bannernya konsisten sepanjang episode. Dan harus berbeda antara unit 1 dan lainnya. Jkka ada 2 unit dari negara atau vassal yang sama pastikan colour benderanya sama namun logonya beda" — ditegakkan validasi_banner_unit di bawah dan
gate 04 shotplan_check lintas-beat.

Vonis Skipper 2026-12-28 16:32 WIB: "Nah banner kain itu digunakan
pada world map zoom. Sebagai penanda unit pasukan atau leader yang
akan melakukan suatu tindakan terhadap wilayah lain. Aku ingkn ada
animasi jejak pergerakannya dari unit ini berupa garis bulat bulat.
Asal garisnya dari a. Kota utama ke kota utama b. Dari dan ke
wilayah spesifik yang disebutkan di naskah"

Modul ini hanya menggambar jejak + posisi ujungnya; banner kain
sendiri aset banner-label (set 87 file status UJI, belum terkunci
asetnya), peta panel environment. Tersambung renderer zoom
kontinu sah 2026-12-28 (lane B, review Sonnet B1):
grammar_temporal_30s.render_sekuens memanggil gambar_jejak
per frame di layer troop-banner §1N dan menggambar banner
dua layer mengikuti ujungnya; adapter plan_ke_beat
meneruskan pasukan[].banner+jejak dari shot-plan. Sebelum
sambungan itu gambar_jejak hanya dipanggil test dan
adapter menyatakan banner sekuens NOT MEASURED.

Vonis kunci Skipper 2026-12-28 16:42 WIB persis: "Nice kunci" atas klip contoh banner kain jejak dotted dua jenis UJI sha256 608daf7138f9d0347a8589a13f6a1d075c15cbaac65444b345a7b34476bded66 (6,0 dtk 1920x1080@24; (a) Hamadan->Baghdad kota utama, (b) Hamadan->Khuzistan wilayah naskah).
Angka di bawah angka model terkunci dari contoh itu (asal-aset
contoh 2026-12-28; sebelumnya angka checker [TEST]): radius 9px,
jarak pusat 31px, lengkung 0,12. Rekomendasi terkunci: titik
sedang jarak rapat tidak menyatu, busur landai, banner ikut ujung
jejak, jejak bertahan selama beat.
"""
import math
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..",
    "..", "..", "03-raw-asset", "shield", "creator",
    "scripts")))
from shield_flag_coa import validasi_coa_party  # noqa: E402

JENIS_TITIK = ("kota-utama", "wilayah-naskah")
RADIUS_TITIK = 9         # px, TERKUNCI 2026-12-28 16:42 "Nice kunci" (contoh sha 608daf71)
JARAK_TITIK = 31         # px antar pusat titik, TERKUNCI idem
LENGKUNG = 0.12          # tinggi busur / jarak lurus, TERKUNCI idem


def validasi_jejak(jejak, vo=""):
    """ValueError bila asal/tujuan bukan dua jenis vonis Skipper."""
    if not isinstance(jejak, dict):
        raise ValueError("jejak bukan objek")
    for sisi in ("dari", "ke"):
        t = jejak.get(sisi)
        if not isinstance(t, dict) or t.get("jenis") not in JENIS_TITIK \
                or not t.get("nama") \
                or not (isinstance(t.get("lonlat"), (list, tuple))
                        and len(t["lonlat"]) == 2):
            raise ValueError(
                f"jejak.{sisi} wajib {{jenis: kota-utama|wilayah-naskah, "
                "nama, lonlat[2]}")
        if t["jenis"] == "wilayah-naskah" \
                and str(t["nama"]).lower() not in str(vo).lower():
            raise ValueError(
                f"jejak.{sisi} wilayah-naskah {t['nama']!r} tidak "
                "disebut di VO beat")
    return True


def titik_busur(a, b, lengkung=LENGKUNG):
    """Titik-titik busur kuadratik a->b, tegak lurus ke atas layar."""
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    dx, dy = b[0] - a[0], b[1] - a[1]
    jarak = math.hypot(dx, dy) or 1.0
    # normal menghadap atas layar (y negatif)
    nx, ny = -dy / jarak, dx / jarak
    if ny > 0:
        nx, ny = -nx, -ny
    cx, cy = mx + nx * jarak * lengkung, my + ny * jarak * lengkung
    pts, langkah = [], max(2, int(jarak / 4))
    for i in range(langkah + 1):
        t = i / langkah
        x = (1 - t) ** 2 * a[0] + 2 * (1 - t) * t * cx + t ** 2 * b[0]
        y = (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * cy + t ** 2 * b[1]
        pts.append((x, y))
    return pts


def gambar_jejak(base, a, b, fraksi, warna=(178, 34, 34),
                 radius=RADIUS_TITIK, jarak=JARAK_TITIK, balik=False,
                 lengkung=LENGKUNG):
    """Gambar titik bulat-bulat sejauh fraksi 0..1; kembalikan ujung.

    Draw-on bertahap mengikuti kata pemicu VO; fraksi 0 = belum ada
    titik, banner masih di asal. Titik digambar ke layer
    yang diberikan pemanggil (renderer: layer troop-banner
    §1N, di atas pin, di bawah label; banner digambar
    sesudah jejak di layer yang sama).
    """
    fraksi = min(1.0, max(0.0, fraksi))
    pts = titik_busur(a, b, -lengkung if balik else lengkung)
    total, akum = 0.0, [0.0]
    for p, q in zip(pts, pts[1:]):
        total += math.hypot(q[0] - p[0], q[1] - p[1])
        akum.append(total)
    batas = total * fraksi
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    ujung = pts[0]
    s = 0.0
    while s <= batas:
        # interpolasi posisi pada panjang busur s
        i = next((i for i, v in enumerate(akum) if v >= s), len(akum) - 1)
        if i == 0:
            ujung = pts[0]
        else:
            seg = akum[i] - akum[i - 1] or 1.0
            t = (s - akum[i - 1]) / seg
            ujung = (pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * t,
                     pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * t)
        d.ellipse([ujung[0] - radius, ujung[1] - radius,
                   ujung[0] + radius, ujung[1] + radius],
                  fill=warna + (255,), outline=(248, 235, 203, 255),
                  width=2)
        s += jarak
    base.alpha_composite(layer)
    # ujung tepat pada fraksi (posisi banner unit)
    if fraksi >= 1.0:
        return pts[-1]
    i = next((i for i, v in enumerate(akum) if v >= batas), len(akum) - 1)
    if i == 0:
        return pts[0]
    seg = akum[i] - akum[i - 1] or 1.0
    t = (batas - akum[i - 1]) / seg
    return (pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * t,
            pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * t)


def _tanda_banner(banner):
    return (banner.get("bentuk"), banner.get("warna_kain"),
            banner.get("tekstur"), banner.get("layer1_ref"),
            banner.get("coa_id") or banner.get("layer2_ref"))


def validasi_banner_unit(pasukan_episode):
    # ValueError bila aturan banner-CoA-konsistensi 16:44 dilanggar.
    # pasukan_episode: daftar pasukan[] semua beat episode.
    per_unit = {}
    for p in pasukan_episode or []:
        if not isinstance(p, dict) or p.get("wujud") != "banner":
            continue
        banner = p.get("banner") if isinstance(p.get("banner"), dict) else {}
        unit = p.get("unit_id") or p.get("unit") or (
            f"{p.get('pemimpin')}|{p.get('pihak')}" if p.get("pemimpin") else None)
        negara = p.get("negara") or p.get("induk") or p.get("pihak")
        if not banner.get("coa_id") or banner.get("checklist_coa") is not True:
            raise ValueError(f"unit {unit!r} banner tanpa checklist CoA")
        if banner.get("sumber_coa") not in ("coa", "flag"):
            raise ValueError(f"unit {unit!r} banner tanpa sumber_coa coa|flag (inventaris bahan sumber jujur, vonis 2026-12-28 17:26)")
        _err = validasi_coa_party(
            negara, banner.get("coa_id"),
            banner.get("sumber_coa"),
            coa_id_wajib_cocok=False)
        if _err:
            raise ValueError(f"unit {unit!r} banner {_err} "
                             "(B4/C1 review Sonnet raw1-5, "
                             "vonis 2026-12-28 18:42)")
        if not unit or not negara:
            raise ValueError("banner tanpa identitas unit/negara")
        rec = {"negara": negara, "tanda": _tanda_banner(banner),
               "warna": banner.get("warna_kain"),
               "logo": banner.get("coa_id") or banner.get("layer2_ref")}
        tetap = per_unit.setdefault(unit, rec)
        if tetap["tanda"] != rec["tanda"]:
            raise ValueError(f"unit {unit!r} ganti banner tengah episode")
        for lain_unit, lain in per_unit.items():
            if lain_unit == unit:
                continue
            if lain["tanda"] == rec["tanda"]:
                raise ValueError(f"unit {unit!r} dan {lain_unit!r} banner identik")
            if lain["negara"] == negara:
                if lain["warna"] != rec["warna"]:
                    raise ValueError(f"negara sama {negara!r} warna bendera beda")
                if lain["logo"] is not None and lain["logo"] == rec["logo"]:
                    raise ValueError(f"negara sama {negara!r} logo sama")
    return True
