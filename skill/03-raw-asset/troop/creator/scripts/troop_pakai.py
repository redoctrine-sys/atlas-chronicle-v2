#!/usr/bin/env python3
"""Validasi pemakaian blok troop (hanya beraksi) — dipakai gate
04 dan adapter. Aturan rumahnya ../troop-rules.md + 05
constraint-rules "Acting-troops law" [LOCKED 2026-12-24].

Tidak mengatur ukuran (dipegang lane paralel). Label vassal,
kontak terlihat sudah ditegakkan gate 04, tidak disalin."""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]
                       / "kepung" / "creator" / "scripts"))
from kepung_pakai import kata_di_teks  # noqa: E402



def validasi_blok(pasukan, vo):
    """pasukan wujud blok: kata_pemicu aksinya ada di VO."""
    if kata_di_teks(pasukan.get("kata_pemicu"), vo):
        return []
    return ["pasukan %r blok kata_pemicu %r tidak ada di vo; blok "
            "hanya untuk pasukan yang aksinya dinarasikan"
            % (pasukan.get("pihak"), pasukan.get("kata_pemicu"))]


CELAH_KEPUNG_MAKS = 75.0  # derajat antarblok bersebelahan [TEST]
KEPUNG_TAHAN = 0.8        # detik cincin tertutup sebelum potong [TEST]
MASUK_MIN = 1.0           # detik gerak masuk paling cepat [TEST]
SUBTITLE_KARTU = (56, 6, 51)   # tinggi, celah baris, jarak bawah (07)
SUBTITLE_BARIS_MAKS = 42       # huruf per baris (07 cue_rules)


def cek_kepung(beat):
    """[pesan] pasukan `mengepung`: cincinnya wajib tertutup mengelilingi
    `kepung.lonlat` dan bersumber (constraint-rules: "A siege must be
    encircled", LOCKED 2026-12-21). Bukan pintu untuk garnisun diam:
    pihak yang dikepung tidak boleh memakai tanda ini."""
    ring = [p for p in beat.get("pasukan") or []
            if isinstance(p, dict) and p.get("mengepung") is True]
    if not ring:
        return []
    k = beat.get("kepung") or {}
    pusat = k.get("lonlat")
    if not (isinstance(pusat, (list, tuple)) and len(pusat) == 2):
        return ["pasukan mengepung tanpa kepung.lonlat (kota yang dikepung)"]
    out = []
    if not str(k.get("sumber") or "").strip():
        out.append("kepung tanpa sumber: letak pengepung tidak dikarang")
    if any(p.get("pihak") == k.get("pihak_dikepung") for p in ring) \
            or not k.get("pihak_dikepung"):
        out.append("kepung.pihak_dikepung kosong atau sama dengan pengepung")
    sudut = sorted(math.degrees(math.atan2(
        p["posisi"]["lonlat"][1] - pusat[1],
        (p["posisi"]["lonlat"][0] - pusat[0])
        * math.cos(math.radians(pusat[1])))) for p in ring
        if (p.get("posisi") or {}).get("lonlat"))
    celah = max([b - a for a, b in zip(sudut, sudut[1:])]
                + [sudut[0] + 360 - sudut[-1]]) if sudut else 360.0
    if celah > CELAH_KEPUNG_MAKS:
        out.append("cincin pengepung terbuka %.0f derajat (maks %.0f): "
                   "terbaca serangan, bukan pengepungan"
                   % (celah, CELAH_KEPUNG_MAKS))
    diam = [p for p in ring if not (p.get("posisi") or {}).get(
        "dari_lonlat")]
    if diam:
        out.append("%d dari %d blok pengepung tanpa posisi.dari_lonlat: "
                   "pengepungan digambar sebagai gerakan masuk dan menutup "
                   "lingkaran, bukan pasukan yang sudah berdiri"
                   % (len(diam), len(ring)))
    dur = beat.get("durasi_detik")
    for p in ring:
        if p in diam:
            continue
        galat = cek_masuk(p, dur)
        out += galat
        if not galat and isinstance(dur, (int, float)) \
                and p["masuk"]["selesai_detik"] > dur - KEPUNG_TAHAN + 1e-6:
            out.append("blok %r menutup lingkaran di detik %.2f; cincin "
                       "tertutup wajib tampil %.1f detik sebelum potong"
                       % (p.get("unit_id") or p.get("pihak"),
                          p["masuk"]["selesai_detik"], KEPUNG_TAHAN))
    return out


def cek_masuk(p, dur=None):
    """[pesan] blok bergerak: `posisi.dari_lonlat` (titik mulai) dan
    `masuk {mulai_detik, selesai_detik}` berpasangan dan wajar."""
    dari, m = (p.get("posisi") or {}).get("dari_lonlat"), p.get("masuk")
    if p.get("langkah") or (dari is None and m is None):
        return []
    nama = p.get("unit_id") or p.get("pihak")
    if not (isinstance(dari, (list, tuple)) and len(dari) == 2
            and isinstance(m, dict)):
        return ["blok %r: posisi.dari_lonlat dan masuk harus ada dua-duanya"
                % nama]
    a, b = m.get("mulai_detik"), m.get("selesai_detik")
    if not all(isinstance(v, (int, float)) and not isinstance(v, bool)
               for v in (a, b)) or a < 0 or b - a < MASUK_MIN - 1e-6 \
            or (isinstance(dur, (int, float)) and b > dur + 1e-6):
        return ["blok %r: masuk %r tidak sah (minimal %.1f detik, di dalam "
                "beat)" % (nama, m, MASUK_MIN)]
    return []


def xy_pada(it, t):
    """Tengah blok di detik t: diam di `xy`, atau meluncur dari
    `dari_xy` selama `masuk` (ease masuk-keluar)."""
    if "hadap_xy" in it:
        import gerak_pakai
        return gerak_pakai.posisi(it, t)
    if not it.get("dari_xy"):
        return tuple(it["xy"])
    a, b = it["masuk"]["mulai_detik"], it["masuk"]["selesai_detik"]
    u = min(1.0, max(0.0, (t - a) / (b - a)))
    u = u * u * (3 - 2 * u)
    return tuple(p + (q - p) * u for p, q in zip(it["dari_xy"], it["xy"]))


def cek_subtitle(items, kartu, level, skala_akhir=1.0, durasi=None):
    """[pesan] blok yang tertutup kartu subtitle di layar, memakai
    ukuran kartu 07 dan zoom pelan beat."""
    from PIL import ImageFont
    f = ImageFont.truetype(str(
        pathlib.Path(__file__).resolve().parents[3] / "typography"
        / "result" / "font" / "alegreya" / "Alegreya.ttf"), 28)
    w0, h0, _ = UKURAN_BLOK[level]
    tinggi, celah, bawah = SUBTITLE_KARTU
    out = []
    for k in kartu or []:
        kata, baris = str(k["teks"]).split(), [""]
        for w in kata:
            if len((baris[-1] + " " + w).strip()) > SUBTITLE_BARIS_MAKS:
                baris.append(w)
            else:
                baris[-1] = (baris[-1] + " " + w).strip()
        lebar = max(f.getlength(b) for b in baris) + 60
        kx = (960 - lebar / 2, 960 + lebar / 2)
        ky = 1080 - bawah - len(baris) * tinggi - (len(baris) - 1) * celah
        t, akhir = float(k["mulai_detik"]), float(k["selesai_detik"])
        kena = set()
        while t <= akhir + 1e-6:
            u = min(1.0, t / durasi) if durasi else 1.0
            s = 1 + (skala_akhir - 1) * u * u * (3 - 2 * u)
            for i, it in enumerate(items):
                if t > (it.get("pecah") or {}).get("mulai_detik", t):
                    continue  # barisan yang sudah pecah
                x, y = xy_pada(it, t)
                m = float(it.get("skala") or 1.0)
                hx, hy = w0 * m / 2 + 12, h0 * m / 2 + 8
                if "hadap_xy" in it:   # barisan yang berputar
                    import gerak_pakai
                    q = gerak_pakai.titik_blok(it, t, level) - (x, y)
                    hx, hy = abs(q).max(0) + 12
                if 960 + (x + hx - 960) * s > kx[0] \
                        and 960 + (x - hx - 960) * s < kx[1] \
                        and 540 + (y + hy - 540) * s > ky \
                        and 540 + (y - hy - 540) * s < 1080 - bawah:
                    kena.add(i)
            t += 0.1
        if kena:
            out.append("subtitle %r menutupi %d blok pasukan (%s); geser "
                       "blok atau rapatkan bingkai" % (
                           k["teks"][:30], len(kena), ", ".join(
                               "%d,%d" % tuple(round(v) for v in
                                               items[i]["xy"])
                               for i in sorted(kena))))
    return out


# --- menggambar blok troop terkunci di peta war/micro -------------
# Titik + badge digambar troop.wash_dot_block, resep yang sama dengan
# token terkunci result/; hanya warna pihak dan posisinya dari plan.
VARIAN = {"infanteri": (None, False), "leader": (None, True),
          "cav": ("cav", False), "arch": ("arch", False),
          "vassal": (None, True)}
UKURAN_BLOK = {"war": (36, 88, 1.0), "micro": (37.8, 92.4, 0.85)}
# LOCKED, Skipper 2026-12-29 17:25 WIB "oke boleh, kunci" (sepertiga
# lebih besar dan lebih pekat): semua blok war dan micro di luar prolog terkunci.
BESAR_PASUKAN = 1.33   # dikalikan ke `skala` plan
PEKAT = 1.15           # titik 15% lebih besar, dua lapis
TUMPUK_MAKS = 0.30     # bagian blok yang boleh tertutup blok lain


def tampilan(p, prolog):
    """{skala, pekat} tampil satu blok. Satu tempat untuk adapter dan
    gate 04; prolog terkunci memakai ukuran lamanya persis."""
    s = p.get("skala", 1.0)
    return {"skala": s} if prolog else {
        "skala": round((s or 1.0) * BESAR_PASUKAN, 4), "pekat": PEKAT}


def cek_diam(items, level, label=(), durasi=None):
    """[pesan] blok tegak (tanpa `langkah`) yang bertumpuk atau menutupi
    nama kota, sepanjang gerak masuknya. label = [(teks, kotak)]. Blok
    yang berputar diperiksa gerak_pakai.cek_layar."""
    w0, h0, logo = UKURAN_BLOK[level]
    akhir = float(durasi or 0)
    out = {}

    def kotak(it, t):
        x, y = xy_pada(it, t)
        s = float(it.get("skala") or 1.0)
        return x - w0 * s / 2, y - h0 * s / 2, x + w0 * s / 2, y + h0 * s / 2

    def irisan(a, b):
        return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(
            0, min(a[3], b[3]) - max(a[1], b[1]))
    for i in range(int(akhir * 12) + 2):
        t = min(akhir, i / 12)
        q = [kotak(it, t) for it in items]
        for a, it in enumerate(items):
            nama = it.get("unit_id") or it["pihak"]
            for b in range(a + 1, len(items)):
                luas = min((k[2] - k[0]) * (k[3] - k[1]) for k in (q[a], q[b]))
                if irisan(q[a], q[b]) > TUMPUK_MAKS * luas:
                    out.setdefault((a, "tumpuk"), "blok %s bertumpuk dengan "
                                   "%s (detik %.1f); renggangkan" % (
                                       nama, items[b].get("unit_id")
                                       or items[b]["pihak"], t))
            # badge menonjol di pojok kanan atas
            unit, leader = VARIAN[it["varian"]]
            r = 16 * float(it.get("skala") or 1.0) * logo \
                if unit or leader else 0
            k = (q[a][0], q[a][1] - r, q[a][2] + r, q[a][3])
            for teks, n in label:
                if irisan(k, n):
                    out.setdefault((a, "label"), "blok %s menutupi nama %r "
                                   "(detik %.1f); geser blok atau labelnya"
                                   % (nama, teks, t))
    return list(out.values())


def kurang_blok(p, wash_rgb=None):
    """[pesan] data gambar blok yang belum ada di plan; tidak ada warna,
    varian, atau posisi yang dikarang."""
    nama, out = p.get("pihak"), []
    if p.get("varian") not in VARIAN:
        out.append("pasukan %r varian %r bukan salah satu %s" % (
            nama, p.get("varian"), "|".join(VARIAN)))
    if warna_blok(p, wash_rgb) is None:
        out.append("pasukan %r tanpa warna_rgb dan tanpa wash pihak itu"
                   % nama)
    else:
        import troop
        try:
            troop.warna_titik_terbaca(warna_blok(p, wash_rgb))
        except ValueError as e:  # dulu baru ketahuan saat render
            out.append("pasukan %r: %s" % (nama, e))
    pos = (p.get("posisi") or {}).get("lonlat")
    if not (isinstance(pos, (list, tuple)) and len(pos) == 2):
        out.append("pasukan %r posisi.lonlat kosong" % nama)
    if p.get("varian") == "vassal" and not p.get("label_asal"):
        out.append("pasukan %r vassal tanpa label_asal" % nama)
    return out


def warna_blok(p, wash_rgb=None):
    w = p.get("warna_rgb") or (wash_rgb or {}).get(p.get("pihak"))
    return tuple(w) if isinstance(w, (list, tuple)) and len(w) == 3 \
        else None


def stempel_blok(items, level, ukuran):
    """Tiap blok digambar sekali -> [(gambar kecil RGBA, dx, dy)]; dx,dy
    = sudut kiri atas relatif tengah blok. Blok bergerak menempel gambar
    yang sama per frame, jadi tekstur titiknya tidak berkedip."""
    from PIL import Image
    out = []
    for i, it in enumerate(items):
        lapis = Image.new("RGBA", ukuran)
        gambar_blok(lapis, [dict(it, xy=(ukuran[0] // 2, ukuran[1] // 2))],
                    level, seed0=i)
        k = lapis.getbbox()
        out.append((lapis.crop((k[0] - 2, k[1] - 2, k[2] + 2, k[3] + 2)),
                    k[0] - 2 - ukuran[0] // 2, k[1] - 2 - ukuran[1] // 2))
    return out


def tempel_blok(im, items, stempel, t):
    """Tempel semua blok di detik t ke `im` (RGB/RGBA); geser subpiksel,
    boleh sebagian di luar layar selama masuk."""
    from PIL import Image
    for it, (s, dx, dy) in zip(items, stempel):
        x, y = xy_pada(it, t)
        x, y = x + dx, y + dy
        ix, iy = math.floor(x), math.floor(y)
        if ix + s.width < 0 or iy + s.height < 0 \
                or ix >= im.width or iy >= im.height:
            continue
        g = s if (x, y) == (ix, iy) else s.transform(
            (s.width + 1, s.height + 1), Image.AFFINE,
            (1, 0, ix - x, 0, 1, iy - y), Image.BILINEAR)
        im.paste(g, (ix, iy), g)
    return im


def gambar_blok(kanvas, items, level, seed0=0):
    """Gambar blok di kanvas RGBA -> [deklarasi]. item: {pihak, varian,
    warna_rgb, xy (tengah blok), skala?, pekat?, label_asal?}."""
    import troop
    from PIL import ImageDraw, ImageFont
    k = kanvas.width / 1920
    w0, h0, logo = UKURAN_BLOK[level]
    out = []
    for it in items:
        unit, leader = VARIAN[it["varian"]]
        s = float(it.get("skala") or 1.0) * k
        troop.wajib_ukuran_troop(level, troop.ukuran_tampil(
            w0 * s, h0 * s, unit=unit, leader=leader, skala_logo=logo * s),
            troop.kastil_px(level, lebar_kanvas=kanvas.width))
        x, y = it["xy"]
        if not (0 <= x - w0 * s / 2 and x + w0 * s / 2 <= kanvas.width
                and 0 <= y - h0 * s / 2
                and y + h0 * s / 2 <= kanvas.height):
            raise ValueError("blok pasukan %r di luar frame (%d,%d)"
                             % (it["pihak"], x, y))
        kotak = troop.wash_dot_block(
            kanvas, x, y, it["warna_rgb"], unit=unit, leader=leader,
            bw=w0 * s, bh=h0 * s, seed=seed0 + len(out) + 1,
            skala_logo=logo * s, pekat=float(it.get("pekat") or 1.0))
        if it.get("label_asal"):
            f = ImageFont.truetype(str(
                pathlib.Path(__file__).resolve().parents[3] / "typography"
                / "result" / "font" / "alegreya" / "Alegreya.ttf"),
                max(14, round(24 * k)))
            ImageDraw.Draw(kanvas).text(
                (x, kotak[3] + 4 * k), it["label_asal"], font=f,
                anchor="ma", fill=troop.INK + (255,),
                stroke_width=max(1, round(3 * k)),
                stroke_fill=troop.CREAM + (220,))
        out.append(dict(it, warna_tampil=troop.warna_titik_terbaca(
            it["warna_rgb"]), kotak=list(kotak)))
    return out
