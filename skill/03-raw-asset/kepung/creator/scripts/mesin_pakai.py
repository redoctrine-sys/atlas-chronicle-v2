#!/usr/bin/env python3
"""Mesin kepung (trebuchet) di beat war/micro yang bergerak.

Aturan boleh-tidaknya di kepung_pakai.py. Di sini hanya waktu, letak,
dan gambarnya: mesin muncul bersama kalimatnya, lalu batunya melengkung
ke tembok. Gambar mesin terkunci tidak diubah dan tidak dipotong; yang
bergerak hanya batunya. Tanpa ledakan dan tanpa retakan tembok.
Angka tampilan LOCKED: Skipper 2026-12-29 17:50 WIB "boleh, kunci".
"""
import functools
import math

PUDAR = 0.35             # detik mesin muncul
BATU_MIN = 1.0           # detik satu lemparan, paling cepat
BATU_MAKS = 2            # lemparan per beat
LENGKUNG = 0.22          # tinggi lengkung, bagian dari jaraknya
BATU_PX = 10.0           # jari-jari batu di layar
JEJAK = 0.30             # detik jejak tipis di belakang batu
AKHIR = 0.3              # detik sesudah batu terakhir tiba
TINGGI = (80, 150)       # px layar: terbaca di HP, tidak mengalahkan kota
DEKAT_TEMBOK = 30.0      # px jarak paling jauh titik jatuh ke tembok
UJUNG = (0.03, 0.03)     # ujung lengan di gambar mesin
SUBTITLE = (480, 930, 1440, 1035)


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) \
        and math.isfinite(v)


def siapkan(beat, dur, w):
    """[galat]; waktu berkata di simbol mesin-kepung jadi detik.
    w(nilai, nama) -> detik atau None (galatnya sudah dicatat)."""
    out, n = [], 0
    for s in beat.get("simbol") or []:
        if not isinstance(s, dict) or s.get("jenis") != "mesin-kepung":
            continue
        nama = "mesin-kepung %r" % (s.get("lonlat"),)
        if s.get("muncul") is None:
            out.append("%s: `muncul` wajib di beat bergerak, {kata, "
                       "geser} atau detik" % nama)
            continue
        a = w(s["muncul"], nama + " muncul")
        if a is None:
            continue
        s["muncul_detik"] = max(0.0, a)
        t = s.get("tinggi")
        if _num(t) and not TINGGI[0] <= t <= TINGGI[1]:
            out.append("%s: tinggi %s px; pakai %d sampai %d supaya "
                       "terbaca di HP dan tidak menutup peta"
                       % ((nama, t) + TINGGI))
        lempar = s.get("lempar") or []
        if not isinstance(lempar, list):
            out.append("%s: `lempar` bukan list" % nama)
            continue
        for q in lempar:
            n += 1
            q = q if isinstance(q, dict) else {}
            m, lama = w(q.get("mulai"), nama + " lempar"), q.get("lama")
            ke = q.get("ke_lonlat")
            if not (isinstance(ke, (list, tuple)) and len(ke) == 2
                    and all(_num(v) for v in ke)):
                out.append("%s: lempar.ke_lonlat %r tidak sah" % (nama, ke))
            if not _num(lama) or lama < BATU_MIN:
                out.append("%s: lemparan %r detik terlalu cepat, minimal "
                           "%.1f" % (nama, lama, BATU_MIN))
            elif m is not None:
                if m < s["muncul_detik"] + PUDAR:
                    out.append("%s: batu terlempar sebelum mesinnya "
                               "terlihat" % nama)
                if m + lama > dur - AKHIR + 1e-6:
                    out.append("%s: batu tiba di detik %.2f; wajib "
                               "sebelum %.2f" % (nama, m + lama,
                                                 dur - AKHIR))
                q["mulai_detik"] = m
                q["selesai_detik"] = round(m + lama, 3)
    if n > BATU_MAKS:
        out.append("%d lemparan di satu beat, maksimal %d"
                   % (n, BATU_MAKS))
    return out


def item(s, ke_px):
    """Kolom tambahan beat renderer untuk satu mesin."""
    if "muncul_detik" not in s:
        return {}
    return {"muncul_detik": s["muncul_detik"], "lempar": [
        {"mulai_detik": q["mulai_detik"],
         "selesai_detik": q["selesai_detik"],
         "ke_xy": list(ke_px(q["ke_lonlat"]))}
        for q in s.get("lempar") or []]}


def _jarak_garis(p, poli):
    d = math.inf
    for a, b in zip(poli, list(poli[1:]) + [poli[0]]):
        vx, vy = b[0] - a[0], b[1] - a[1]
        n = vx * vx + vy * vy
        u = max(0.0, min(1.0, ((p[0] - a[0]) * vx + (p[1] - a[1]) * vy)
                         / n)) if n else 0.0
        d = min(d, math.hypot(p[0] - a[0] - u * vx, p[1] - a[1] - u * vy))
    return d


def kotak(it, buka):
    im = gambar(buka(it["aset"]), it["tinggi"])
    x, y = it["xy"]
    return x, y, x + im.width, y + im.height


def cek_letak(mesin, buka, kotak_blok, terlarang, tembok=None, skala=1.0,
              air=None):
    """[pesan]. kotak_blok(t) -> [(nama, kotak)] pasukan di detik t;
    terlarang = [(nama, kotak)] tulisan dan plakat di layar."""
    def irisan(a, b):
        return min(a[2], b[2]) > max(a[0], b[0]) \
            and min(a[3], b[3]) > max(a[1], b[1])
    out = []
    semua = [kotak(it, buka) for it in mesin]
    for i, (it, k) in enumerate(zip(mesin, semua)):
        nama = "mesin-kepung %d" % (i + 1)
        q = tuple(c + (v - c) * skala for v, c in zip(
            k, (960, 540, 960, 540)))
        if q[0] < 0 or q[1] < 0 or q[2] > 1920 or q[3] > 1080:
            out.append("%s keluar layar" % nama)
        for teks, r in list(terlarang) + [("subtitle", SUBTITLE)]:
            if irisan(k, r) or irisan(q, r):
                out.append("%s menutupi %s; geser mesinnya" % (nama, teks))
        for j in range(i):
            if irisan(k, semua[j]):
                out.append("%s bertumpuk dengan mesin-kepung %d"
                           % (nama, j + 1))
        kena = {}
        t = it["muncul_detik"]
        for m in range(400):
            blok = kotak_blok(t + m / 12)
            if blok is None:
                break
            for b, r in blok:
                if irisan(k, r):
                    kena.setdefault(b, t + m / 12)
        for b, d in kena.items():
            out.append("%s bertumpuk dengan %s (detik %.1f); letakkan di "
                       "belakang barisan" % (nama, b, d))
        if air is not None:
            a = air[int(k[3]) - 20:int(k[3]), int(k[0]):int(k[2])]
            if a.size and a.mean() > .1:
                out.append("%s berdiri di air" % nama)
        for s in it["lempar"]:
            if tembok and _jarak_garis(s["ke_xy"], tembok) > DEKAT_TEMBOK:
                out.append("%s: batunya jatuh %.0f px dari tembok, maks "
                           "%.0f" % (nama, _jarak_garis(
                               s["ke_xy"], tembok), DEKAT_TEMBOK))
    return out


# --- gambar -----------------------------------------------------------
@functools.lru_cache(maxsize=16)
def gambar(path, tinggi):
    """Mesin terkunci, dibersihkan saat digambar: serpihan lepas di tepi
    dibuang dan sisa tepi keunguan diberi warna kayu di dekatnya. Berkas
    aslinya tidak disentuh."""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    im = Image.open(path).convert("RGBA")
    a = np.asarray(im).astype(np.float32)
    # bagian yang tersambung ke mesinnya (celah 2 px dianggap sambung)
    m = Image.fromarray(((a[..., 3] > 24) * 255).astype(np.uint8)).filter(
        ImageFilter.MaxFilter(5)).copy()
    ys, xs = np.nonzero(a[..., 3] > 250)
    k = int(np.argmin((xs - im.width / 2) ** 2 + (ys - im.height / 2) ** 2))
    ImageDraw.floodfill(m, (int(xs[k]), int(ys[k])), 128)
    badan = np.asarray(m) == 128
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    ungu = (b > g + 2) & (r > g + 4)
    # warna pengganti: rata-rata piksel kayu di sekitarnya
    baik = (badan & ~ungu & (a[..., 3] > 200)).astype(np.float32)
    rgb, berat = np.zeros_like(a[..., :3]), np.zeros_like(r)
    for dy in range(-4, 5):
        for dx in range(-4, 5):
            s = np.roll(baik, (dy, dx), (0, 1))
            rgb += np.roll(a[..., :3] * baik[..., None], (dy, dx), (0, 1))
            berat += s
    lum = a[..., :3].mean(-1, keepdims=True)
    kayu = np.where(berat[..., None] > 0,
                    rgb / np.maximum(berat, 1)[..., None],
                    np.array([128., 100., 72.]))
    kayu *= np.clip(lum / np.maximum(kayu.mean(-1, keepdims=True), 1),
                    .45, 1.0)
    a[..., :3] = np.where(ungu[..., None], kayu, a[..., :3])
    a[..., 3] = np.where(badan, a[..., 3], 0)
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")
    t = int(tinggi)
    # alpha berbobot supaya tepi tidak menggelap saat dikecilkan
    return im.convert("RGBa").resize(
        (max(1, round(im.width * t / im.height)), t),
        Image.LANCZOS).convert("RGBA")


def letak_batu(it, s, t, ukuran):
    """(x, y, tinggi di atas tanah, alpha) atau None."""
    a, b = s["mulai_detik"], s["selesai_detik"]
    if not a <= t <= b + .25:
        return None
    u = min(1.0, (t - a) / (b - a))
    x0 = it["xy"][0] + UJUNG[0] * ukuran[0]
    y0 = it["xy"][1] + UJUNG[1] * ukuran[1]
    x1, y1 = s["ke_xy"]
    h = LENGKUNG * math.hypot(x1 - x0, y1 - y0) * 4 * u * (1 - u)
    alpha = min(1.0, (t - a) / .08) * (1 - max(0.0, (t - b) / .25))
    return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, h, alpha


def _jejak(im, it, s, t, ukuran):
    """Garis tipis yang menipis di belakang batu, supaya lengkungnya
    terbaca di layar kecil."""
    from PIL import Image, ImageDraw
    n, q = 10, []
    for i in range(n + 1):
        p = letak_batu(it, s, max(s["mulai_detik"] + .001, min(
            s["selesai_detik"], t) - JEJAK * i / n), ukuran)
        if p:
            q.append((p[0], p[1] - p[2]))
    x0, y0 = (math.floor(min(v)) - 6 for v in zip(*q))
    x1, y1 = (math.ceil(max(v)) + 6 for v in zip(*q))
    S = 3
    lapis = Image.new("RGBA", ((x1 - x0) * S, (y1 - y0) * S))
    d = ImageDraw.Draw(lapis)
    pudar = 1 - max(0.0, min(1.0, (t - s["selesai_detik"]) / .25))
    for i, (a, b) in enumerate(zip(q, q[1:])):
        d.line([((a[0] - x0) * S, (a[1] - y0) * S),
                ((b[0] - x0) * S, (b[1] - y0) * S)],
               fill=(72, 54, 38, round(170 * pudar * (1 - i / n))),
               width=round(S * 5 * (1 - .7 * i / n)))
    lapis = lapis.convert("RGBa").reduce(S).convert("RGBA")
    im.paste(lapis, (x0, y0), lapis)


def tempel(im, mesin, t, buka):
    """Gambar semua mesin dan batunya di detik t ke `im` RGB."""
    from PIL import Image, ImageDraw
    for it in mesin:
        g = gambar(buka(it["aset"]), it["tinggi"])
        u = max(0.0, min(1.0, (t - it["muncul_detik"]) / PUDAR))
        if u > 0:
            im.paste(g, (round(it["xy"][0]), round(it["xy"][1])),
                     g.getchannel("A").point(lambda v: round(v * u)))
    for it in mesin:
        g = gambar(buka(it["aset"]), it["tinggi"])
        for s in it["lempar"]:
            q = letak_batu(it, s, t, g.size)
            if q is None:
                continue
            x, y, h, alpha = q
            _jejak(im, it, s, t, g.size)
            S, R = 4, 24
            fx, fy = x - math.floor(x), (y - h) - math.floor(y - h)
            b = Image.new("RGBA", (2 * R * S, 2 * R * S))
            c = ((R + fx) * S, (R + fy) * S)
            r = BATU_PX * S
            d = ImageDraw.Draw(b)
            d.ellipse((c[0] - r, c[1] - r, c[0] + r, c[1] + r),
                      fill=(104, 92, 78, 255), outline=(52, 38, 26, 255),
                      width=S + 2)
            d.ellipse((c[0] - r * .5, c[1] - r * .6, c[0] + r * .1,
                       c[1]), fill=(150, 138, 118, 255))
            by = Image.new("RGBA", b.size)
            k = 1 - .45 * min(1.0, h / 90)
            ImageDraw.Draw(by).ellipse(
                (c[0] - r * k, R * S - r * .45 * k, c[0] + r * k,
                 R * S + r * .45 * k), fill=(62, 44, 28, 90))
            for lapis, yy in ((by, y), (b, y - h)):
                l2 = lapis.convert("RGBa").reduce(S).convert("RGBA")
                im.paste(l2, (math.floor(x) - R, math.floor(yy) - R),
                         l2.getchannel("A").point(
                             lambda v: round(v * alpha)))
