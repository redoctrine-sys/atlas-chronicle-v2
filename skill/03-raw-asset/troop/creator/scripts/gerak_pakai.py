#!/usr/bin/env python3
"""Gerak peta war/micro: langkah pasukan, panah, bentrok, kepungan yang
menutup, kota jatuh. Satu definisi untuk gate 04, adapter, dan renderer
05. Aturan dan contoh isian: ../troop-rules.md "Gerak peta".

Semua opsional: beat tanpa `pasukan[].langkah` dan tanpa `gerak_peta`
tidak pernah sampai ke modul ini, jadi hasil lamanya sama persis.

Letak di detik t dihitung langsung dari t: tidak ada keadaan yang
disimpan antarframe dan tidak ada angka acak. Jalur, potong, dan panah
yang tumbuh dipindah dari motion/movement.py (mesin itu sendiri tidak
bisa jalan di repo ini)."""
import copy
import functools
import math
import pathlib
import re
import sys

_HERE = pathlib.Path(__file__).resolve()
_RAW = _HERE.parents[3]
for _k in ("kepung", "panah-gerak"):
    sys.path.insert(0, str(_RAW / _k / "creator" / "scripts"))
sys.path.insert(0, str(_HERE.parent))
import mesin_pakai  # noqa: E402
import troop_pakai as tp  # noqa: E402
from kepung_pakai import kata_di_teks, lonlat_sah  # noqa: E402
from panah_pakai import KATA as KATA_PANAH  # noqa: E402
from panah_pakai import MAKS_PER_PIHAK  # noqa: E402

# --- angka, semua [TEST] sampai dinilai Skipper --------------------
PANAH_TUMBUH = 0.6      # detik panah tumbuh sebelum pasukannya jalan
PANAH_PUDAR = 0.5       # detik panah memudar, habis saat pasukan tiba
LAJU_MAKS = 260.0       # px layar per detik, puncak satu langkah
JALAN_HALUS = 0.25      # bagian awal dan akhir langkah untuk melaju/rem
BELOK = 1.0             # detik yang dipakai barisan untuk berbelok
JEDA_DATANG = 0.4       # detik antar kedatangan pada `bertahap`
KATA_DEKAT = 1.0        # langkah paling jauh dari kata pemicunya, detik
AKHIR_TAHAN = 0.5       # detik keadaan akhir terlihat sebelum potong
DORONG_PX, DORONG_MIN = 18.0, 1.0   # saling dorong: px, detik
KONTAK_JAUH = 120.0     # px barisan terdekat ke tanda bentrok
PECAH_MIN = 0.9         # detik barisan pecah sampai hilang
PECAH_PX = (60.0, 90.0)  # sebaran titik: paling dekat, tambahan
KEPUNG_LAMA = 1.5       # detik sampai blok pertama di tempatnya
KOTA_GERBANG_PX = 78.0  # jari-jari warna di gerbang
KOTA_GERBANG = 0.5      # detik warna muncul di gerbang
KOTA_SEBAR_MIN, KOTA_TAHAN = 1.2, 0.8    # detik
KOTA_TEPI = 46.0        # px tepi warna yang melebur
AIR_LEBAR, AIR_BAGIAN = 9, 0.25  # sungai besar: px; bagian blok di air
WARNA_BEDA = 30.0       # beda warna titik ke peta (CIE76) agar terbaca
LANGKAH_DTK = 1 / 12    # jarak contoh waktu pemeriksa

TIPE = {"maju": "serang", "memutar": "flank", "mundur": "mundur",
        "lari": "rout"}
# Kata gerak yang jelas di naskah tetapi belum ada di daftar panah:
# boleh di mode uji, tertahan di final sampai Skipper memutuskan.
KATA_PANAH_UJI = {"serang": ("closed on",), "flank": (),
                  "mundur": (), "rout": ()}


def punya(beat):
    """Beat memakai kolom gerak baru?"""
    return bool(beat.get("gerak_peta")) or any(
        isinstance(p, dict) and p.get("langkah")
        for p in beat.get("pasukan") or [])


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) \
        and math.isfinite(v)


def _nama(p):
    return p.get("unit_id") or p.get("pihak")


# --- waktu ----------------------------------------------------------
def jepit(x):
    return max(0.0, min(1.0, x))


def halus(u):
    u = jepit(u)
    return u * u * (3 - 2 * u)


def jalan(u):
    """Bagian jalur yang sudah ditempuh: melaju halus, tetap, lalu
    mengerem halus. Puncaknya 1/(1 - JALAN_HALUS) kali rata-rata."""
    u, r = jepit(u), JALAN_HALUS

    def awal(q):
        x = q / r
        return r * (x ** 3 - x ** 4 / 2) / (1 - r)
    if u < r:
        return awal(u)
    return 1 - awal(1 - u) if u > 1 - r else (u - r / 2) / (1 - r)


def laju(t, a, b):
    return jepit((t - a) / (b - a)) if b > a else float(t >= b)


def waktu_dari_kartu(beat, kata):
    """Detik kata diucapkan, perkiraan dari kartu subtitle (gate 04).
    Adapter memakai waktu rekaman bila sudah ada."""
    kata = str(kata or "").strip()
    if not kata_di_teks(kata, beat.get("vo")):
        raise ValueError("kata %r tidak ada di vo" % (kata,))
    for k in beat.get("subtitle_kartu") or []:
        m = re.search(r"(?<!\w)" + re.escape(str(kata)) + r"(?!\w)",
                      str(k.get("teks") or ""), re.I)
        if m and _num(k.get("mulai_detik")) and _num(
                k.get("selesai_detik")):
            return k["mulai_detik"] + m.start() / max(
                len(k["teks"]), 1) * (k["selesai_detik"]
                                      - k["mulai_detik"])
    m = re.search(r"(?<!\w)" + re.escape(str(kata)) + r"(?!\w)",
                  beat["vo"], re.I)
    return m.start() / len(beat["vo"]) * float(beat["durasi_detik"])


# --- plan -> plan dengan detik --------------------------------------
def siapkan(beat, waktu=None):
    """-> (beat baru, [galat]). Semua waktu berkata jadi detik,
    `kepung_tutup` jadi `masuk` tiap blok. `waktu(kata)` -> detik."""
    waktu = waktu or (lambda k: waktu_dari_kartu(beat, k))
    b, galat = copy.deepcopy(beat), []
    dur = b.get("durasi_detik")
    if not _num(dur) or dur <= 0:
        return b, ["gerak peta butuh durasi_detik"]
    if (b.get("zoom") or {}).get("jenis") not in ("war", "micro"):
        return b, ["langkah dan gerak_peta hanya untuk war/micro"]

    def w(v, nama):
        """Angka, atau {"kata": ..., "geser": detik}."""
        if _num(v):
            return float(v)
        try:
            if not isinstance(v, dict) or not _num(v.get("geser", 0)):
                raise ValueError("wajib detik atau {kata, geser}, bukan "
                                 "%r" % (v,))
            return round(float(waktu(v.get("kata")))
                         + float(v.get("geser", 0)), 3)
        except ValueError as e:
            galat.append("%s: %s" % (nama, e))
            return None

    gp = b.get("gerak_peta") or {}
    if not isinstance(gp, dict):
        return b, ["gerak_peta bukan objek"]
    asing = set(gp) - {"bertahap", "bentrok", "kepung_tutup", "kota_jatuh"}
    if asing:
        galat.append("gerak_peta tidak mengenal %s" % sorted(asing))
    pas = [p for p in b.get("pasukan") or [] if isinstance(p, dict)
           and p.get("wujud") == "blok"]
    ids = [_nama(p) for p in pas]
    if len(set(ids)) != len(ids):
        galat.append("unit_id pasukan wajib beda-beda di beat bergerak")

    for p in pas:
        if p.get("langkah") is not None:
            galat += _langkah(p, b, dur, w, waktu, bool(gp.get("bentrok")))
    if gp.get("kepung_tutup") is not None:
        galat += _kepung_tutup(b, gp["kepung_tutup"], pas, dur, w)
    if gp.get("bentrok") is not None:
        galat += _bentrok(b, gp["bentrok"], pas, dur, w)
    elif any(isinstance(s, dict) and s.get("jenis") == "contact"
             for s in b.get("simbol") or []):
        galat.append("pedang silang di beat bergerak wajib gerak_peta."
                     "bentrok; tanpa itu tandanya tampil sebelum "
                     "pasukannya bertemu")
    if gp.get("kota_jatuh") is not None:
        galat += _kota_jatuh(b, gp["kota_jatuh"], pas, dur, w)
    galat += mesin_pakai.siapkan(b, dur, w)
    if not galat:
        galat += _panah_sekaligus(pas)
        if gp.get("bertahap"):
            galat += _bertahap(pas)
    return b, galat


def titik_mulai(beat):
    """Detik tiap gerak mulai: pengisi jeda kosong di gate 04."""
    b, _ = siapkan(beat)
    gp = b.get("gerak_peta")
    lapis = list(gp.values()) if isinstance(gp, dict) else []
    for p in b.get("pasukan") or []:
        if isinstance(p, dict):
            lapis += (p.get("langkah") or []) + [p.get("masuk")]
    return [x["mulai_detik"] for x in lapis if isinstance(x, dict)
            and _num(x.get("mulai_detik"))]


def _langkah(p, b, dur, w, waktu, ada_bentrok):
    n, out = "pasukan %r" % _nama(p), []
    if p.get("masuk") is not None or p.get("mengepung"):
        return ["%s: pilih `langkah` atau `masuk`/`mengepung`, tidak "
                "dua-duanya" % n]
    if not isinstance(p["langkah"], list) or not p["langkah"]:
        return ["%s: langkah wajib daftar berisi" % n]
    pos = p.get("posisi") or {}
    if not lonlat_sah(pos.get("dari_lonlat")):
        out.append("%s: posisi.dari_lonlat (titik mulai) kosong" % n)
    if not str(p.get("sumber") or "").strip():
        out.append("%s: rute tanpa sumber ditolak" % n)
    if not isinstance(p.get("skematik"), bool):
        out.append("%s: tulis skematik true atau false; rute perkiraan "
                   "tidak diklaim persis" % n)
    elif not p["skematik"] and not str(p.get("sumber_rute") or "").strip():
        out.append("%s: skematik false wajib sumber_rute" % n)
    akhir = -1.0
    for i, L in enumerate(p["langkah"]):
        nl = "%s langkah %d" % (n, i + 1)
        if not isinstance(L, dict) or L.get("gerak") not in TIPE:
            out.append("%s: gerak wajib %s" % (nl, "|".join(TIPE)))
            continue
        if not lonlat_sah(L.get("ke_lonlat")) or not all(
                isinstance(q, str) or lonlat_sah(q)
                for q in L.get("lewat") or []):
            out.append("%s: ke_lonlat/lewat tidak sah" % nl)
        isi = [k for k in ("mulai", "tiba", "lama") if L.get(k) is not None]
        if len(isi) != 2:
            out.append("%s: isi dua dari mulai, tiba, lama" % nl)
            continue
        v = {k: (float(L[k]) if _num(L[k]) else None) if k == "lama"
             else w(L[k], "%s %s" % (nl, k)) for k in isi}
        if None in v.values():
            continue
        a = v["mulai"] if "mulai" in v else v["tiba"] - v["lama"]
        z = v["tiba"] if "tiba" in v else v["mulai"] + v["lama"]
        L["mulai_detik"], L["selesai_detik"] = a, z = round(a, 3), \
            round(z, 3)
        if a < -1e-6 or z > dur - AKHIR_TAHAN + 1e-6:
            out.append("%s: detik %.2f-%.2f tidak muat; mulai paling cepat "
                       "0 dan keadaan akhir wajib terlihat %.1f detik "
                       "sebelum potong (beat %.2f)"
                       % (nl, a, z, AKHIR_TAHAN, dur))
        if z - a < tp.MASUK_MIN - 1e-6:
            out.append("%s: %.2f detik terlalu cepat dibaca, minimal %.1f"
                       % (nl, z - a, tp.MASUK_MIN))
        if a < akhir - 1e-6:
            out.append("%s mulai %.2f sebelum langkah sebelumnya selesai "
                       "%.2f" % (nl, a, akhir))
        akhir = z
        kata = L.get("kata_pemicu")
        if not kata_di_teks(kata, b.get("vo")):
            out.append("%s: kata_pemicu %r tidak ada di vo" % (nl, kata))
        else:
            t = float(waktu(kata))
            if a > t + KATA_DEKAT or z < t - KATA_DEKAT:
                out.append("%s: gerak detik %.2f-%.2f jauh dari kata %r "
                           "di detik %.2f (maks %.1f)"
                           % (nl, a, z, kata, t, KATA_DEKAT))
        if L.get("siap_di_kata") is not None:
            t = w({"kata": L["siap_di_kata"]}, nl + " siap_di_kata")
            if t is not None and z > t + 1e-6:
                out.append("%s tiba %.2f, sesudah kata %r di detik %.2f "
                           "yang butuh pasukan sudah di tempat"
                           % (nl, z, L["siap_di_kata"], t))
        if L["gerak"] == "lari" and not ada_bentrok:
            out.append("%s: lari hanya sesudah bentrok" % nl)
        if L.get("panah"):
            if _kata_panah(L) is None:
                out.append("%s: kata %r tidak menyatakan gerak %s; panah "
                           "tidak digambar" % (nl, kata, L["gerak"]))
    ke = p["langkah"][-1].get("ke_lonlat") \
        if isinstance(p["langkah"][-1], dict) else None
    if lonlat_sah(ke) and (not lonlat_sah(pos.get("lonlat")) or max(
            abs(ke[i] - pos["lonlat"][i]) for i in (0, 1)) > 1e-6):
        out.append("%s: posisi.lonlat wajib sama dengan tujuan langkah "
                   "terakhir (keadaan akhir)" % n)
    return out


def _kata_panah(L):
    """"sah", "uji" (menunggu Skipper), atau None."""
    tipe, kata = TIPE[L["gerak"]], str(L.get("kata_pemicu") or "")
    for daftar, hasil in ((KATA_PANAH, "sah"), (KATA_PANAH_UJI, "uji")):
        if any(kata_di_teks(k, kata) for k in daftar[tipe]):
            return hasil
    return None


def tertahan(beat):
    """[pesan] yang boleh diuji tetapi belum boleh final."""
    return ["pasukan %r: kata panah %r belum di daftar panah-gerak, "
            "menunggu Skipper" % (_nama(p), L.get("kata_pemicu"))
            for p in beat.get("pasukan") or [] if isinstance(p, dict)
            for L in p.get("langkah") or []
            if isinstance(L, dict) and L.get("panah")
            and L.get("gerak") in TIPE and _kata_panah(L) == "uji"]


def _panah_sekaligus(pas):
    """Maksimal dua panah per pihak pada saat yang sama."""
    jendela = {}
    for p in pas:
        for L in p.get("langkah") or []:
            if L.get("panah"):
                jendela.setdefault(p.get("pihak"), []).append(
                    (L["mulai_detik"] - PANAH_TUMBUH, L["selesai_detik"]))
    out = []
    for pihak, js in jendela.items():
        n = max(sum(a <= t < z for a, z in js) for t, _ in js)
        if n > MAKS_PER_PIHAK:
            out.append("pihak %r: %d panah tampil bersamaan, maks %d; "
                       "geser waktunya" % (pihak, n, MAKS_PER_PIHAK))
    return out


def _bertahap(pas):
    datang = sorted((p["langkah"][0]["selesai_detik"], _nama(p))
                    for p in pas if p.get("langkah"))
    if len(datang) < 2:
        return ["bertahap butuh minimal dua pasukan ber-langkah"]
    return ["bertahap: %r dan %r tiba selisih %.2f detik, minimal %.1f"
            % (m, n, b - a, JEDA_DATANG)
            for (a, m), (b, n) in zip(datang, datang[1:])
            if b - a < JEDA_DATANG - 1e-6]


def _kepung_tutup(b, k, pas, dur, w):
    """Isi `masuk` tiap blok: `dari_unit` tiba dulu, lalu tetangganya
    ke kanan-kiri sampai celah terakhir tertutup."""
    ring = [p for p in pas if p.get("mengepung") is True]
    pusat = (b.get("kepung") or {}).get("lonlat")
    if not isinstance(k, dict) or not ring or not lonlat_sah(pusat):
        return ["kepung_tutup butuh pasukan mengepung dan kepung.lonlat"]
    if any(p.get("masuk") is not None for p in ring):
        return ["kepung_tutup menghitung `masuk` sendiri; hapus `masuk` "
                "dari blok pengepung"]
    if any(not lonlat_sah((p.get("posisi") or {}).get(q))
           for p in ring for q in ("lonlat", "dari_lonlat")):
        return ["kepung_tutup: tiap blok pengepung wajib posisi.lonlat "
                "dan posisi.dari_lonlat"]
    a = w(k.get("mulai", 0.0), "kepung_tutup.mulai")
    z = w(k.get("selesai"), "kepung_tutup.selesai")
    if None in (a, z):
        return []
    c = math.cos(math.radians(pusat[1]))
    ring.sort(key=lambda p: math.atan2(
        p["posisi"]["lonlat"][1] - pusat[1],
        (p["posisi"]["lonlat"][0] - pusat[0]) * c))
    awal = [i for i, p in enumerate(ring)
            if _nama(p) in (k.get("dari_unit") or [])]
    if not awal or len(awal) != len(k.get("dari_unit") or []):
        return ["kepung_tutup.dari_unit wajib unit_id blok pengepung, "
                "bukan %r" % (k.get("dari_unit"),)]
    n = len(ring)
    urut = [min(min((i - j) % n, (j - i) % n) for j in awal)
            for i in range(n)]
    jeda = (z - a - KEPUNG_LAMA) / max(1, max(urut))
    if jeda < 0.15:
        return ["kepung_tutup %.2f-%.2f terlalu singkat untuk %d giliran; "
                "minimal %.2f detik" % (a, z, max(urut) + 1,
                                        KEPUNG_LAMA + .15 * max(urut))]
    # Tiba bergiliran, laju semua blok sama.
    jauh = [math.hypot((q["lonlat"][0] - q["dari_lonlat"][0]) * c,
                       q["lonlat"][1] - q["dari_lonlat"][1])
            for q in (p["posisi"] for p in ring)]
    tiba = [a + KEPUNG_LAMA + u * jeda for u in urut]
    laju_ = max(j / (t - a) for j, t in zip(jauh, tiba))
    if laju_ <= 0:
        return ["kepung_tutup: titik mulai sama dengan tempatnya"]
    for p, j, t in zip(ring, jauh, tiba):
        p["masuk"] = {"mulai_detik": round(max(a, t - max(
            tp.MASUK_MIN, j / laju_)), 3), "selesai_detik": round(t, 3)}
    return []  # cincinnya diperiksa troop_pakai.cek_kepung


def _bentrok(b, k, pas, dur, w):
    """Letak dan kata bentrok milik simbol contact; di sini waktunya."""
    if not isinstance(k, dict):
        return ["bentrok bukan objek"]
    tanda = [s for s in b.get("simbol") or [] if isinstance(s, dict)
             and s.get("jenis") == "contact"]
    out = []
    if len(tanda) != 1 or b.get("kontak") is not True:
        return ["bentrok wajib kontak: true dan satu simbol contact "
                "(panah-contact-rules)"]
    a, lama = w(k.get("mulai"), "bentrok.mulai"), k.get("lama", 1.4)
    if a is None:
        return []
    if not _num(lama) or lama < DORONG_MIN:
        return ["bentrok.lama minimal %.1f detik" % DORONG_MIN]
    k.update(mulai_detik=a, selesai_detik=round(a + lama, 3),
             lonlat=list(tanda[0]["lonlat"]))
    pihak = [k.get("menang"), k.get("kalah")]
    if sorted(map(str, pihak)) != sorted(map(str, tanda[0].get(
            "pihak") or [])):
        out.append("bentrok menang/kalah %r wajib dua pihak di simbol "
                   "contact" % (pihak,))
    ikut = k.get("unit") or [_nama(p) for p in pas
                             if p.get("pihak") in pihak]
    ada = {_nama(p): p for p in pas}
    k["unit"] = ikut
    for u in ikut:
        if u not in ada:
            out.append("bentrok.unit %r tidak ada di pasukan" % u)
            continue
        for L in ada[u].get("langkah") or []:
            if L.get("mulai_detik", a) < a < L.get("selesai_detik", a) \
                    or a <= L.get("mulai_detik", a - 1) \
                    < k["selesai_detik"] - 1e-6:
                out.append("%r masih berjalan saat bentrok %.2f-%.2f"
                           % (u, a, k["selesai_detik"]))
                break
    pecah = k.get("pecah") or []
    mulai, lp = k.get("pecah_mulai"), k.get("pecah_lama", 1.2)
    if pecah:
        mulai = k["selesai_detik"] - 0.2 if mulai is None \
            else w(mulai, "bentrok.pecah_mulai")
        if not _num(lp) or lp < PECAH_MIN:
            out.append("bentrok.pecah_lama minimal %.1f detik" % PECAH_MIN)
            lp = PECAH_MIN
        if mulai is not None:
            k.update(pecah_mulai_detik=round(mulai, 3),
                     pecah_selesai_detik=round(mulai + lp, 3))
            if mulai < a:
                out.append("pasukan pecah sebelum bentrok")
            if mulai + lp > dur - AKHIR_TAHAN + 1e-6:
                out.append("pecah selesai %.2f; keadaan akhir wajib "
                           "terlihat %.1f detik (beat %.2f)"
                           % (mulai + lp, AKHIR_TAHAN, dur))
    for u in pecah:
        p = ada.get(u)
        if p is None or p.get("pihak") != k.get("kalah"):
            out.append("yang pecah %r wajib pasukan pihak kalah" % u)
        elif (p.get("langkah") or [{}])[-1].get("mulai_detik", 0) \
                > k["selesai_detik"] - 1e-6:
            out.append("%r pecah, jadi tidak bisa berjalan lagi" % u)
    if k["selesai_detik"] > dur - AKHIR_TAHAN + 1e-6:
        out.append("bentrok selesai %.2f terlalu dekat potongan %.2f"
                   % (k["selesai_detik"], dur))
    return out


def _kota_jatuh(b, k, pas, dur, w):
    if not isinstance(k, dict):
        return ["kota_jatuh bukan objek"]
    out = []
    if (b.get("zoom") or {}).get("jenis") != "micro":
        out.append("kota_jatuh hanya di denah kota (micro)")
    if k.get("pihak") not in {p.get("pihak") for p in pas}:
        out.append("kota_jatuh.pihak %r tidak punya pasukan di beat ini"
                   % k.get("pihak"))
    if not str(k.get("sumber") or "").strip():
        out.append("kota_jatuh tanpa sumber")
    rgb = k.get("warna_rgb")
    if not (isinstance(rgb, (list, tuple)) and len(rgb) == 3
            and all(_num(c) and 0 <= c <= 255 for c in rgb)):
        out.append("kota_jatuh.warna_rgb wajib [r,g,b]")
    if not k.get("gerbang") or not isinstance(k["gerbang"], list):
        out.append("kota_jatuh.gerbang wajib daftar nama gerbang denah")
    if not kata_di_teks(k.get("kata_pemicu"), b.get("vo")):
        out.append("kota_jatuh kata_pemicu %r tidak ada di vo"
                   % k.get("kata_pemicu"))
    a, z = (w(k.get(n), "kota_jatuh." + n) for n in ("mulai", "selesai"))
    if None in (a, z):
        return out
    k.update(mulai_detik=a, selesai_detik=z)
    if z - a < KOTA_SEBAR_MIN - 1e-6:
        out.append("warna menyebar %.2f detik, minimal %.1f"
                   % (z - a, KOTA_SEBAR_MIN))
    if z > dur - KOTA_TAHAN + 1e-6:
        out.append("kota penuh warna di detik %.2f; wajib terlihat %.1f "
                   "detik sebelum potong (beat %.2f)" % (z, KOTA_TAHAN, dur))
    return out + _tanggal_jatuh(b, k)


def _tanggal_jatuh(b, k):
    """Kota tidak berganti warna sebelum tanggal jatuhnya di data."""
    sys.path.insert(0, str(_RAW / "environment" / "creator" / "scripts"))
    import fakta_peta
    tgl = str(b.get("tanggal_cerita") or "")
    out = []
    for d in fakta_peta.data().get("kekuasaan") or []:
        if d["kota"] != b.get("pusat"):
            continue
        if len(tgl) < 7 or tgl < d["tanggal"][:len(tgl)]:
            out.append("%s baru jatuh %s; tanggal_cerita beat %r"
                       % (d["kota"], d["tanggal"], tgl or None))
        if k.get("pihak") != d["ke"]:
            out.append("%s jatuh ke %r, bukan %r"
                       % (d["kota"], d["ke"], k.get("pihak")))
    return out


# --- letak di layar --------------------------------------------------
@functools.lru_cache(maxsize=256)
def _jalur(titik, n=18):
    """Catmull-Rom -> (titik rapat, panjang kumulatif)."""
    import numpy as np
    P = [tuple(map(float, p)) for p in titik]
    if len(P) == 2:
        out = P
    else:
        out = []
        for i in range(len(P) - 1):
            p0, p1 = P[max(0, i - 1)], P[i]
            p2, p3 = P[i + 1], P[min(len(P) - 1, i + 2)]
            for j in range(n):
                t = j / n
                out.append(tuple(0.5 * (
                    2 * p1[k] + (p2[k] - p0[k]) * t
                    + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t * t
                    + (3 * p1[k] - p0[k] - 3 * p2[k] + p3[k]) * t ** 3)
                    for k in (0, 1)))
        out.append(P[-1])
    T = np.asarray(out, float)
    return T, np.r_[0, np.cumsum(np.hypot(*np.diff(T, axis=0).T))]


def jalur(titik):
    return _jalur(tuple(map(tuple, titik)))


def di_jalur(titik, u):
    import numpy as np
    T, c = jalur(titik)
    s = jepit(u) * c[-1]
    return float(np.interp(s, c, T[:, 0])), float(np.interp(s, c, T[:, 1]))


def langkah_item(it):
    """Langkah satu blok, termasuk bentuk lama `dari_xy` + `masuk`."""
    if it.get("langkah"):
        return it["langkah"]
    if it.get("dari_xy"):
        return [dict(it["masuk"], titik=[list(it["dari_xy"]),
                                         list(it["xy"])], gerak="maju",
                     menyeberang=it.get("menyeberang"))]
    return []


def posisi(it, t):
    """Tengah blok di detik t, dihitung langsung dari t."""
    L = langkah_item(it)
    x, y = L[0]["titik"][0] if L else it["xy"]
    for s in L:
        if t >= s["mulai_detik"]:
            x, y = di_jalur(s["titik"], jalan(laju(
                t, s["mulai_detik"], s["selesai_detik"])))
    d = it.get("dorong")
    if d:
        u = laju(t, d["mulai_detik"], d["selesai_detik"])
        f = math.sin(math.pi * u) ** 2 * math.sin(2 * math.pi * u)
        x, y = x + d["v"][0] * f, y + d["v"][1] * f
    return x, y


# --- arah hadap --------------------------------------------------------
# Skipper 2026-12-29 17:10 WIB: "arah sudut miring block pasukan aneh.
# tidak searah menghadap target (castle) atau pasukan". Sisi lebar
# barisan (13 titik) = depannya. Barisan simetris depan-belakang, jadi
# sudut dihitung per 180 derajat dan selalu berbelok lewat jalan pendek.
def _selisih(a, b):
    """Belokan terpendek a -> b, derajat, -90..90."""
    return (b - a + 90) % 180 - 90


def _arah(a, b):
    return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))


def _arah_jalur(titik, u, jendela=30.0):
    """Arah jalur di bagian u, dirata-rata +-jendela px."""
    c = jalur(titik)[1][-1]
    d = min(.5, jendela / c) if c else .5
    a, b = max(0.0, u - d), min(1.0, u + d)
    return _arah(di_jalur(titik, a), di_jalur(titik, b))


def sudut(it, t):
    """Arah hadap barisan di detik t, derajat layar (0 = tegak).
    Dihitung dari isi `it` saja: tabelnya selalu sama untuk item yang
    sama, tidak bergantung frame yang diminta sebelumnya."""
    d = it.get("dorong")
    tabel = _tabel_sudut(
        tuple((tuple(map(tuple, s["titik"])), s["mulai_detik"],
               s["selesai_detik"]) for s in langkah_item(it)),
        tuple(it["xy"]), tuple(it["hadap_xy"]) if it.get("hadap_xy")
        else None, (tuple(d["v"]), d["mulai_detik"], d["selesai_detik"])
        if d else None)
    i = max(0.0, min(len(tabel) - 1.0, t * 48))
    a = int(i)
    b = min(a + 1, len(tabel) - 1)
    return tabel[a] + (tabel[b] - tabel[a]) * (i - a)


@functools.lru_cache(maxsize=256)
def _tabel_sudut(langkah, xy, hadap, dorong):
    import numpy as np
    H = 48
    sumbu = _arah((0, 0), dorong[0]) if dorong else None

    def berdiri(i):
        """Arah saat berdiri sesudah langkah ke-i (-1 = sebelum
        langkah pertama)."""
        di = langkah[i][0][-1] if i >= 0 else (
            langkah[0][0][0] if langkah else xy)
        lalu = langkah[i][2] if i >= 0 else 0.0
        nanti = langkah[i + 1][1] if i + 1 < len(langkah) else math.inf
        if dorong and lalu <= dorong[1] + 1e-6 and nanti > dorong[1]:
            return sumbu           # berhadapan dengan lawannya
        if i + 1 < len(langkah) and i < 0:
            return _arah_jalur(langkah[0][0], 0.0)
        if hadap and math.dist(hadap, di) > 1:
            return _arah(di, hadap)
        return _arah_jalur(langkah[i][0], 1.0) if langkah else 0.0

    akhir = max([L[2] for L in langkah] + [dorong[2] if dorong else 0.0])
    n = int((akhir + 2 * BELOK) * H) + 1
    tuju = np.empty(n)
    for j in range(n):
        t, g = j / H, None
        for i, (titik, a, z) in enumerate(langkah):
            # belok ke jalur sedikit sebelum jalan, dan sudah menghadap
            # sasaran saat tiba
            mulai = a - BELOK / 4
            if dorong and a >= dorong[2] - 1e-6:
                mulai = max(mulai, dorong[2])
            henti = max(z - BELOK / 2, (a + z) / 2)
            if t >= henti:
                g = berdiri(i)
            elif t >= mulai:
                g = _arah_jalur(titik, jalan(laju(t, a, z)))
        g = berdiri(-1) if g is None else g
        tuju[j] = g if j == 0 else tuju[j - 1] + _selisih(tuju[j - 1], g)
    tuju -= 180 * round(tuju[-1] / 180)     # keadaan akhir di -90..90
    m = int(BELOK * H / 2)
    k = 1 + np.cos(np.linspace(-np.pi, np.pi, 2 * m + 1))
    q = np.convolve(np.pad(tuju, m, mode="edge"), k / k.sum(), "valid")
    return tuple(float(v) for v in q)


def pasang_hadap(beat, items, ke_px, kota_px, tembok=None):
    """Isi `hadap_xy` tiap blok -> [pesan]. `pasukan[].hadap`: "kota",
    "jalur", unit_id pasukan lain, atau [lon, lat]. Tanpa isian:
    pengepung dan penyerang menghadap kota; yang mundur, lari, atau
    sudah di dalam kota menghadap arah jalannya. Yang bentrok selalu
    berhadapan (sumbu `dorong`)."""
    out, ada = [], {it["unit_id"]: it for it in items}
    for p in beat.get("pasukan") or []:
        it = ada.get(_nama(p))
        if it is None:
            continue
        it["hadap_xy"] = None
        h, L = p.get("hadap"), p.get("langkah") or []
        akhir = tuple(it["xy"])
        if h is None:
            dalam = tembok and _di_dalam(akhir, tembok) or (
                kota_px and math.dist(akhir, kota_px) < 60)
            h = "jalur" if dalam or (L and L[-1]["gerak"] in (
                "mundur", "lari")) else "kota"
            if it.get("dorong"):
                h = "jalur" if h == "jalur" and L and L[-1][
                    "mulai_detik"] > it["dorong"]["mulai_detik"] \
                    else "lawan"
        if h == "lawan" and it.get("dorong"):
            v = it["dorong"]["v"]
            it["hadap_xy"] = [akhir[0] + 100 * v[0], akhir[1] + 100 * v[1]]
        elif h == "kota":
            if not kota_px:
                out.append("pasukan %r: letak kota tidak diketahui; isi "
                           "hadap" % _nama(p))
            it["hadap_xy"] = kota_px and list(kota_px)
        elif isinstance(h, str) and h in ada and h != _nama(p):
            it["hadap_xy"] = list(ada[h]["xy"])
        elif lonlat_sah(h):
            it["hadap_xy"] = list(ke_px(h))
        elif h != "jalur":
            out.append("pasukan %r: hadap %r wajib kota, jalur, unit_id "
                       "lain, atau [lon, lat]" % (_nama(p), h))
    return out


def _di_dalam(q, poli):
    dalam = False
    for (x0, y0), (x1, y1) in zip(poli, poli[1:] + poli[:1]):
        if (y0 > q[1]) != (y1 > q[1]) and q[0] < (x1 - x0) * (
                q[1] - y0) / (y1 - y0) + x0:
            dalam = not dalam
    return dalam


def tampak(it, t):
    """0..1 bagian barisan yang masih ada (pecah = habis)."""
    p = it.get("pecah")
    return 1.0 if not p else 1 - laju(t, p["mulai_detik"],
                                      p["selesai_detik"])


def item(p, it, ke_px, titik_px):
    """Tambahkan langkah berpiksel ke item blok adapter. `titik_px`
    menerjemahkan nama gerbang; ValueError bila tidak ada."""
    ujung, out = ke_px(p["posisi"]["dari_lonlat"]), []
    for L in p["langkah"]:
        ke = ke_px(L["ke_lonlat"])
        out.append({
            "titik": [list(ujung)] + [
                list(titik_px(q) if isinstance(q, str) else ke_px(q))
                for q in L.get("lewat") or []] + [list(ke)],
            "mulai_detik": L["mulai_detik"],
            "selesai_detik": L["selesai_detik"], "gerak": L["gerak"],
            "panah": bool(L.get("panah")),
            "menyeberang": L.get("menyeberang")})
        ujung = ke
    it["langkah"] = out


def pasang_bentrok(items, k, titik):
    """Dorong dan pecah untuk blok yang ikut bentrok (piksel)."""
    ikut = [it for it in items if it.get("unit_id") in k["unit"]]
    tengah = {}
    for pihak in (k["menang"], k["kalah"]):
        q = [posisi(it, k["mulai_detik"]) for it in ikut
             if it["pihak"] == pihak]
        if q:
            tengah[pihak] = [sum(v) / len(q) for v in zip(*q)]
    if len(tengah) < 2:
        return ["bentrok butuh pasukan kedua pihak"]
    a, b = tengah[k["menang"]], tengah[k["kalah"]]
    d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1.0
    v = [(b[0] - a[0]) / d, (b[1] - a[1]) / d]
    for it in ikut:
        it["dorong"] = {"mulai_detik": k["mulai_detik"],
                        "selesai_detik": k["selesai_detik"],
                        "v": [c * DORONG_PX for c in v]}
        if it["unit_id"] in (k.get("pecah") or []):
            it["pecah"] = {"mulai_detik": k["pecah_mulai_detik"],
                           "selesai_detik": k["pecah_selesai_detik"],
                           "v": v}
    out = []
    for pihak in tengah:
        q = min(math.dist(posisi(it, k["mulai_detik"]), titik)
                for it in ikut if it["pihak"] == pihak)
        if q > KONTAK_JAUH:
            out.append("pasukan %r berhenti %.0f px dari tanda bentrok "
                       "(maks %.0f): bentroknya di tempat kosong"
                       % (pihak, q, KONTAK_JAUH))
    return out


def pasang_kota(items, k):
    """Detik tiap gerbang dilewati pasukan pihak itu; di situ warnanya
    muncul. -> [pesan]."""
    tiba = []
    for nama, g in zip(k["gerbang"], k["gerbang_xy"]):
        t = next((i / 24 for i in range(int(k["selesai_detik"] * 24) + 1)
                  if any(math.dist(posisi(it, i / 24), g) < 40
                         for it in items if it["pihak"] == k["pihak"])),
                 None)
        if t is None:
            return ["gerbang %r tidak dilewati pasukan %r sebelum kota "
                    "penuh warna" % (nama, k["pihak"])]
        tiba.append(round(t, 3))
    k["gerbang_detik"] = tiba
    if k["mulai_detik"] < min(tiba) + KOTA_GERBANG - 1e-6:
        return ["warna menyebar di detik %.2f; gerbang pertama baru "
                "dilewati %.2f dan wajib tertandai %.1f detik dulu"
                % (k["mulai_detik"], min(tiba), KOTA_GERBANG)]
    return []


# --- pemeriksa layar --------------------------------------------------
def _setengah(it, level):
    w0, h0, _ = tp.UKURAN_BLOK[level]
    m = float(it.get("skala") or 1.0)
    return w0 * m / 2, h0 * m / 2


def titik_blok(it, t, level):
    """65 titik barisan di detik t, sesudah diputar: array 65x2."""
    import numpy as np
    hx, hy = _setengah(it, level)
    X, Y = np.meshgrid(np.linspace(-hx + 5, hx - 5, 5),
                       np.linspace(-hy + 6, hy - 6, 13))
    a = math.radians(sudut(it, t))
    x, y = posisi(it, t)
    c, d = math.cos(a), math.sin(a)
    return np.stack([x + X * c - Y * d, y + X * d + Y * c], -1).reshape(
        -1, 2)


def letak_lencana(it, a, level):
    """Perisai tetap tegak, di tepi kanan atas barisan yang berputar:
    garis dari tengah ke pojok kanan atas kotaknya."""
    hx, hy = _setengah(it, level)
    c, d = abs(math.cos(math.radians(a))), abs(math.sin(math.radians(a)))
    vx, vy = hx * c + hy * d, -(hx * d + hy * c)
    ca, da = math.cos(math.radians(a)), math.sin(math.radians(a))
    u, v = vx * ca + vy * da, -vx * da + vy * ca
    k = min(hx / abs(u) if u else math.inf, hy / abs(v) if v else math.inf)
    return vx * k, vy * k


def _kotak(it, t, level):
    """Kotak layar blok di detik t: barisan, perisai, tulisan asal."""
    q = titik_blok(it, t, level)
    x, y = posisi(it, t)
    x0, y0 = q.min(0) - 5
    x1, y1 = q.max(0) + 5
    if tp.VARIAN[it["varian"]] != (None, False):
        bx, by = letak_lencana(it, sudut(it, t), level)
        r = 16 * float(it.get("skala") or 1.0) * tp.UKURAN_BLOK[level][2]
        x0, x1 = min(x0, x + bx - r), max(x1, x + bx + r)
        y0, y1 = min(y0, y + by - r), max(y1, y + by + r)
    asal = str(it.get("label_asal") or "")
    if asal:
        r = 5.8 * len(asal)
        x0, x1, y1 = min(x0, x - r), max(x1, x + r), y1 + 30
    return float(x0), float(y0), float(x1), float(y1)


def _irisan(a, b):
    return max(0.0, min(a[2], b[2]) - max(a[0], b[0])) * max(
        0.0, min(a[3], b[3]) - max(a[1], b[1]))


def air_besar(gambar):
    """Boolean sungai besar dan laut: biru abu di atas perkamen, lebih
    lebar dari AIR_LEBAR piksel. Tidak ada air = semua False."""
    import numpy as np
    from PIL import Image, ImageFilter
    a = np.asarray(gambar.convert("RGB")).astype(int)
    m = (a[..., 2] - a[..., 0] > -14) & (a.mean(-1) > 110)
    im = Image.fromarray(m.astype(np.uint8) * 255).filter(
        ImageFilter.MedianFilter(5))
    k = AIR_LEBAR | 1
    im = im.filter(ImageFilter.MinFilter(k)).filter(
        ImageFilter.MaxFilter(k))
    return np.asarray(im) > 127


def air_denah(sungai, ukuran=(1920, 1080)):
    """Mask sungai dari garis tengah dan lebarnya (MANIFEST `denah`).
    Dipakai di denah micro: warna sungainya terlalu dekat ke perkamen
    untuk dikenali dari gambar."""
    import numpy as np
    from PIL import Image, ImageDraw
    im = Image.new("L", ukuran)
    d = ImageDraw.Draw(im)
    for g in sungai["garis_xy"]:
        d.line([tuple(q) for q in g], fill=255,
               width=int(round(sungai["lebar_px"])), joint="curve")
    return np.asarray(im) > 127


def cek_layar(beat, gambar=None, label=(), pelat=None):
    """[pesan] untuk beat renderer yang bergerak. `gambar` = base yang
    sudah dibingkai (sungai); `label` = [(teks, kotak)]; `pelat` = kotak
    tulisan "AI generated" di layar."""
    level, dur = beat["zoom_jenis"], float(beat["durasi_detik"])
    blok = beat.get("troop") or []
    skala = float(beat.get("skala_akhir") or 1.0)
    sungai = (beat.get("gerak_peta") or {}).get("sungai")
    air = air_denah(sungai) if sungai else (
        air_besar(gambar) if gambar is not None else None)
    leg = beat.get("legend")
    temuan = {}

    def catat(jenis, it, t, pesan):
        temuan.setdefault((jenis, it.get("unit_id") or it["pihak"]),
                          "%s (detik %.1f): %s" % (
                              it.get("unit_id") or it["pihak"], t, pesan))

    for it in blok:
        for s in langkah_item(it):
            v = jalur(s["titik"])[1][-1] / (
                s["selesai_detik"] - s["mulai_detik"]) / (1 - JALAN_HALUS)
            if v > LAJU_MAKS:
                catat("laju", it, s["mulai_detik"],
                      "terlalu cepat, puncak %.0f px per detik, maks %.0f; "
                      "tambah waktunya atau dekatkan titik mulainya"
                      % (v, LAJU_MAKS))
        if gambar is not None:
            _cek_warna(it, gambar, catat)
        if (beat.get("gerak_peta") or {}).get("bertahap") \
                and langkah_item(it):
            q = _kotak(it, 0, level)
            if _irisan(q, (0, 0, 1920, 1080)) > 0:
                catat("datang", it, 0, "sudah berdiri di layar sebelum "
                      "gilirannya; mulai dari luar layar")
    masuk = set()
    n = int(dur / LANGKAH_DTK) + 1
    for i in range(n + 1):
        t = min(dur, i * LANGKAH_DTK)
        z = 1 + (skala - 1) * halus(t / dur)
        kotak, badan = {}, {}
        for j, it in enumerate(blok):
            if tampak(it, t) < 1:
                continue
            p = _kotak(it, t, level)
            q = tuple(960 + (v - 960) * z if e % 2 == 0
                      else 540 + (v - 540) * z for e, v in enumerate(p))
            dalam = q[0] >= 0 and q[1] >= 0 and q[2] <= 1920 \
                and q[3] <= 1080
            L = langkah_item(it)
            if dalam:
                masuk.add(j)
            elif j in masuk or not L or t >= L[0]["selesai_detik"]:
                catat("layar", it, t, "keluar layar")
            if q[2] > 0 and q[3] > 0 and q[0] < 1920 and q[1] < 1080:
                kotak[j], badan[j] = p, titik_blok(it, t, level)
            for teks, k in label:
                if _irisan(p, (k[0] - 4, k[1] - 4, k[2] + 4, k[3] + 4)):
                    catat("label", it, t, "menutupi nama %r" % teks)
            if pelat and _irisan(q, pelat):
                catat("pelat", it, t, "menutupi tulisan AI generated")
            if leg and leg["mulai_detik"] < t < leg["mulai_detik"] \
                    + leg["durasi_detik"] and _irisan(q, LEGENDA):
                catat("legend", it, t, "lewat di belakang legend")
            if air is not None and dalam:
                _cek_air(it, L, badan[j], t, air, catat)
        for a in kotak:
            for b in kotak:
                if a < b and _irisan(kotak[a], kotak[b]) > 0 and max(
                        _bagian_di(badan[a], blok[b], t, level),
                        _bagian_di(badan[b], blok[a], t, level)
                        ) > tp.TUMPUK_MAKS:
                    catat("tumpuk", blok[a], t, "bertumpuk dengan %s"
                          % (blok[b].get("unit_id") or blok[b]["pihak"]))
    return list(temuan.values())


def _bagian_di(titik, it, t, level):
    """Bagian titik yang jatuh di dalam barisan `it`."""
    hx, hy = _setengah(it, level)
    a = math.radians(sudut(it, t))
    q = titik - posisi(it, t)
    u = q[:, 0] * math.cos(a) + q[:, 1] * math.sin(a)
    v = -q[:, 0] * math.sin(a) + q[:, 1] * math.cos(a)
    return float(((abs(u) < hx) & (abs(v) < hy)).mean())


def _cek_warna(it, gambar, catat):
    """Titik pasukan harus terbaca di atas peta di tempat berhentinya."""
    sys.path.insert(0, str(_RAW / "environment" / "creator" / "scripts"))
    import troop
    from wash_warna import delta_e_cie76
    x, y = it["xy"]
    k = (max(0, int(x) - 60), max(0, int(y) - 60), int(x) + 60,
         int(y) + 60)
    peta = gambar.convert("RGB").crop(k).resize((1, 1), 4).getpixel((0, 0))
    beda = delta_e_cie76(troop.warna_titik_terbaca(it["warna_rgb"]), peta)
    if beda < WARNA_BEDA:
        catat("warna", it, 0, "warna %s nyaris sama dengan petanya (beda "
              "%.0f, minimal %.0f); ganti warna_rgb"
              % (list(it["warna_rgb"]), beda, WARNA_BEDA))


LEGENDA = (40, 800, 390, 1010)   # letak plakat legend di layar


def _cek_air(it, L, titik, t, air, catat):
    h, w = air.shape
    q = titik.round().astype(int)
    q = q[(q[:, 0] >= 0) & (q[:, 0] < w) & (q[:, 1] >= 0) & (q[:, 1] < h)]
    if not len(q) or air[q[:, 1], q[:, 0]].mean() <= AIR_BAGIAN:
        return
    s = next((s for s in L if s["mulai_detik"] < t < s["selesai_detik"]),
             None)
    if s is None:
        catat("air", it, t, "berdiri di air")
    elif not s.get("menyeberang"):
        catat("air", it, t, "melintasi sungai besar; tulis `menyeberang` "
              "(jembatan, perahu) bila sumbernya menyebut, atau belokkan "
              "lewat `lewat`")


# --- menggambar -------------------------------------------------------
def potong(P, frac):
    """Garis P sampai bagian `frac` panjangnya."""
    import numpy as np
    P = np.asarray(P, float)
    c = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    s = jepit(frac) * c[-1]
    ujung = np.array([np.interp(s, c, P[:, 0]), np.interp(s, c, P[:, 1])])
    n = max(24, len(P))
    u = np.linspace(0, s, n)
    Q = np.stack([np.interp(u, c, P[:, 0]), np.interp(u, c, P[:, 1])], 1)
    Q[-1] = ujung
    return Q


def gambar_panah(kanvas, items, t, level):
    """Panah gradasi A terkunci di jalur langkahnya: tumbuh sebelum
    pasukan jalan, habis saat pasukan tiba."""
    from PIL import Image, ImageDraw
    sys.path.insert(0, str(_HERE.parents[4] / "05-video-creator"
                           / "motion" / "creator" / "scripts"))
    from war_anim import _draw_arrow_gradasi
    S, lebar = 2, {"war": 1.0, "micro": 1.3}[level]
    for it in items:
        for s in langkah_item(it):
            if not s.get("panah"):
                continue
            a, z = s["mulai_detik"], s["selesai_detik"]
            m = max(0.0, a - PANAH_TUMBUH)   # tumbuh lalu diikuti
            frac = halus(laju(t, m, m + PANAH_TUMBUH))
            pudar = 1 - halus(laju(t, z - PANAH_PUDAR, z))
            if frac <= 0.05 or pudar <= 0.01:
                continue
            Q = potong(jalur(s["titik"])[0], frac)
            m = int(48 * lebar) + 8
            x0, y0 = (max(0, int(v) - m) for v in Q.min(0))
            x1 = min(kanvas.width, int(Q[:, 0].max()) + m)
            y1 = min(kanvas.height, int(Q[:, 1].max()) + m)
            if x1 <= x0 or y1 <= y0:
                continue
            lay = Image.new("RGBA", ((x1 - x0) * S, (y1 - y0) * S))
            rgb = tuple(int(c) for c in it["warna_rgb"])
            _draw_arrow_gradasi(
                ImageDraw.Draw(lay), (Q - [x0, y0]) * S, 1.0, rgb,
                tuple(int(c * 0.6) for c in rgb), pudar, TIPE[s["gerak"]],
                S, lebar=lebar)
            kanvas.alpha_composite(
                lay.resize((x1 - x0, y1 - y0), Image.LANCZOS), (x0, y0))


class Pasukan:
    """Titik tiap blok dibuat sekali di 3x ukuran; per frame hanya
    diputar dan diletakkan, lalu dikecilkan, jadi tepinya halus dan
    teksturnya tidak berkedip. Perisai dan tulisan tidak ikut berputar.
    Blok yang pecah: 65 titiknya menyebar menjauh lalu memudar."""

    def __init__(self, items, level, ukuran):
        self.items, self.level = items, level
        self.titik, self.lencana, self.nama = [], [], []
        self.keping, self.akhir = {}, {}
        for i, it in enumerate(items):
            self._cek_ukuran(it, ukuran)
            self.titik.append(self._titik(it, i))
            self.lencana.append(self._lencana(it))
            self.nama.append(self._nama_asal(it))
            if it.get("pecah"):
                self.keping[i] = self._keping(i, it)

    def _cek_ukuran(self, it, ukuran):
        import troop
        w0, h0, logo = tp.UKURAN_BLOK[self.level]
        m = float(it.get("skala") or 1.0)
        unit, leader = tp.VARIAN[it["varian"]]
        troop.wajib_ukuran_troop(self.level, troop.ukuran_tampil(
            w0 * m, h0 * m, unit=unit, leader=leader, skala_logo=logo * m),
            troop.kastil_px(self.level, lebar_kanvas=ukuran[0]))

    def _titik(self, it, i):
        """Resep titik terkunci (troop.wash_dot), tegak, 3x ukuran.
        `pekat` = troop_pakai.PEKAT, sama dengan wash_dot_block."""
        import random
        import troop
        from PIL import Image, ImageFilter
        hx, hy = _setengah(it, self.level)
        bw, bh = int(round(2 * hx)), int(round(2 * hy))
        rng = random.Random((i + 1) * 104729 + 960 * 31 + 540)
        S = troop.SS
        r = max(1.2, 3.6 * bw / 46.0) * float(it.get("pekat") or 1.0)
        im = Image.new("RGBA", ((bw + 16) * S, (bh + 16) * S))
        for b in range(13):
            for k in range(5):
                troop.wash_dot(im, 13 + k * (bw - 10) / 4,
                               14 + b * (bh - 12) / 12, r,
                               troop.warna_titik_terbaca(it["warna_rgb"]),
                               rng)
        im = im.filter(ImageFilter.GaussianBlur(0.6 * S))
        if it.get("pekat"):
            im.alpha_composite(im.copy())
        return im

    def _lencana(self, it):
        import troop
        from PIL import Image, ImageDraw
        unit, leader = tp.VARIAN[it["varian"]]
        if not (unit or leader):
            return None
        im = Image.new("RGBA", (120, 120))
        # badge() menaruh porosnya di (x0 + bw - 2, y0 - 2)
        troop.badge(ImageDraw.Draw(im), 60, 62, 2, troop.warna_titik_terbaca(
            it["warna_rgb"]), unit, leader,
            skala=tp.UKURAN_BLOK[self.level][2] * float(
                it.get("skala") or 1.0))
        return im

    def _nama_asal(self, it):
        if not it.get("label_asal"):
            return None
        import troop
        from PIL import Image, ImageDraw, ImageFont
        f = ImageFont.truetype(str(_RAW / "typography" / "result" / "font"
                                   / "alegreya" / "Alegreya.ttf"), 24)
        w = int(f.getlength(it["label_asal"])) + 12
        im = Image.new("RGBA", (w, 44))
        ImageDraw.Draw(im).text(
            (w / 2, 4), it["label_asal"], font=f, anchor="ma",
            fill=troop.INK + (255,), stroke_width=3,
            stroke_fill=troop.CREAM + (220,))
        # jaraknya tetap: tidak naik turun saat barisan berbelok
        a = math.radians(sudut(it, 1e9))
        hx, hy = _setengah(it, self.level)
        return im, hx * abs(math.sin(a)) + hy * abs(math.cos(a)) + 8

    def _keping(self, i, it):
        hx, hy = _setengah(it, self.level)
        kecil = self.titik[i].reduce(3)
        bw, bh = kecil.width - 16, kecil.height - 16
        xs = [13 + c * (bw - 10) / 4 for c in range(5)]
        ys = [14 + r * (bh - 12) / 12 for r in range(13)]

        def batas(v):
            q = [(a + b) / 2 for a, b in zip(v, v[1:])]
            return [round(v) for v in [v[0] - 8] + q + [v[-1] + 8]]
        bx, by = batas(xs), batas(ys)
        out = []
        for r in range(13):
            for c in range(5):
                im = kecil.crop((bx[c], by[r], bx[c + 1], by[r + 1]))
                k = r * 5 + c + 1
                # deret emas: tersebar rata, selalu sama
                out.append((im, (bx[c] + bx[c + 1] - kecil.width) / 2,
                            (by[r] + by[r + 1] - kecil.height) / 2,
                            c / 4 - .5, k * .61803 % 1, k * .75488 % 1,
                            k * .56984 % 1))
        return out

    def tempel(self, im, t):
        """Gambar semua blok di detik t ke `im` RGB."""
        for i, it in enumerate(self.items):
            sisa = tampak(it, t)
            if sisa >= 1:
                self._utuh(im, i, it, t)
            elif sisa > 0:
                self._pecah(im, i, it, t, 1 - sisa)
        return im

    @staticmethod
    def _letak(im, g, x, y):
        """Tempel g dengan tengah di (x, y), geser subpiksel."""
        from PIL import Image
        x, y = x - g.width / 2, y - g.height / 2
        ix, iy = math.floor(x), math.floor(y)
        if ix + g.width < 0 or iy + g.height < 0 or ix >= im.width \
                or iy >= im.height:
            return
        if (x, y) != (ix, iy):
            g = g.transform((g.width + 1, g.height + 1), Image.AFFINE,
                            (1, 0, ix - x, 0, 1, iy - y), Image.BILINEAR)
        im.paste(g, (ix, iy), g)

    def _putar(self, i, x, y, a):
        """Titik blok i diputar `a` derajat -> (gambar, pojok kiri
        atas). Letak pecahan piksel ikut di putaran 3x."""
        from PIL import Image
        kunci = (round(x, 3), round(y, 3), round(a, 3))
        if self.akhir.get(i, (None,))[0] == kunci:
            return self.akhir[i][1:]
        g = self.titik[i]
        r = int(math.hypot(*g.size) / 6) + 2
        x0, y0 = math.floor(x) - r, math.floor(y) - r
        n = (2 * r + 1) * 3
        c, d = math.cos(math.radians(a)), math.sin(math.radians(a))
        px, py = (x - x0) * 3, (y - y0) * 3
        out = g.transform((n, n), Image.AFFINE, (
            c, d, g.width / 2 - c * px - d * py,
            -d, c, g.height / 2 + d * px - c * py), Image.BICUBIC)
        out = out.resize((2 * r + 1, 2 * r + 1), Image.LANCZOS)
        self.akhir[i] = (kunci, out, (x0, y0))
        return out, (x0, y0)

    def _utuh(self, im, i, it, t):
        x, y = posisi(it, t)
        a = sudut(it, t)
        g, pojok = self._putar(i, x, y, a)
        im.paste(g, pojok, g)
        if self.lencana[i]:
            bx, by = letak_lencana(it, a, self.level)
            self._letak(im, self.lencana[i], x + bx, y + by)
        if self.nama[i]:
            g, turun = self.nama[i]
            self._letak(im, g, x, y + turun + g.height / 2)

    def _pecah(self, im, i, it, t, T):
        x, y = posisi(it, t)
        a = math.radians(sudut(it, t))
        ca, da = math.cos(a), math.sin(a)
        vx, vy = it["pecah"]["v"]
        for g, dx, dy, du, a, b, c in self.keping[i]:
            tunda = .30 * b
            u = jepit((T - tunda) / (1 - tunda))
            maju = (1 - (1 - u) ** 2) * (PECAH_PX[0] + PECAH_PX[1] * a)
            samping = halus(u) * (90 * (c - .5) + 30 * du)
            alfa = 1 - halus((u - .3) / .7)
            if alfa <= .01:
                continue
            if alfa < 1:
                g = g.copy()
                g.putalpha(g.getchannel("A").point(
                    lambda v: round(v * alfa)))
            self._letak(im, g, x + dx * ca - dy * da + vx * maju
                        - vy * samping, y + dx * da + dy * ca + vy * maju
                        + vx * samping)


class KotaJatuh:
    """Warna wilayah terkunci (opsi C) di dalam tembok kota: mulai di
    gerbang, lalu menyebar sampai seluruh kota."""

    def __init__(self, dasar, k, frame_km):
        import numpy as np
        from PIL import Image, ImageDraw
        sys.path.insert(0, str(_RAW / "environment" / "creator"
                               / "scripts"))
        from renderer_opsi_c import render_opsi_c
        self.k, (h, w) = k, dasar.shape[:2]
        im = Image.new("L", (w, h))
        ImageDraw.Draw(im).polygon([tuple(p) for p in k["tembok_xy"]],
                                   fill=255)
        kota = np.asarray(im) > 127
        penuh = render_opsi_c(
            dasar, [{"negara": k["pihak"], "rgb": list(k["warna_rgb"]),
                     "mask": kota, "hilang_setelah_detik": 3}],
            frame_km=frame_km)["frame"]
        ys, xs = np.nonzero((penuh != dasar).any(-1))
        self.kotak = (int(xs.min()), int(ys.min()), int(xs.max()) + 1,
                      int(ys.max()) + 1)
        x0, y0, x1, y1 = self.kotak
        yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        self.jarak = []
        for gx, gy in k["gerbang_xy"]:
            a = np.arctan2(yy - gy, xx - gx)
            # tepi berombak tetap, bukan lingkaran
            self.jarak.append(np.hypot(xx - gx, yy - gy) * (
                1 + .10 * np.sin(3 * a + gx) + .07 * np.sin(7 * a + gy)))
        self.dasar = dasar[y0:y1, x0:x1].astype(np.float32)
        self.penuh = penuh[y0:y1, x0:x1].astype(np.float32)

    def tempel(self, im, t):
        import numpy as np
        from PIL import Image
        k, a = self.k, None
        for tg, jarak in zip(k["gerbang_detik"], self.jarak):
            if t <= tg:
                continue
            depan = (KOTA_GERBANG_PX + KOTA_TEPI) * halus(laju(
                t, tg, tg + KOTA_GERBANG))
            depan += (float(jarak.max()) - KOTA_GERBANG_PX) * halus(laju(
                t, max(k["mulai_detik"], tg), k["selesai_detik"]))
            q = np.clip((depan - jarak) / KOTA_TEPI, 0, 1)
            a = q if a is None else np.maximum(a, q)
        if a is None:
            return im
        a = a[..., None]
        im.paste(Image.fromarray(np.round(
            self.dasar * (1 - a) + self.penuh * a).astype(np.uint8)),
            self.kotak[:2])
        return im
