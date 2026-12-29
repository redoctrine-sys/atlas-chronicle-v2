#!/usr/bin/env python3
"""Validasi pemakaian tanda contact (pedang silang): satu definisi bersama.

Aturan kapan-pakai rumahnya `../panah-contact-rules.md`. Vonis
Skipper 2026-12-28 20:07 WIB persis: "Oke. Minya sonnet terapkan
ini dan saran penerapan flag" (menerapkan saran panah-contact
Sonnet 20:04 + pendapat Kowalski). Ditegakkan gate 04
(shotplan_check), adapter 04->05 (plan_ke_beat) dan renderer sah
(render_frame_peta) lewat modul ini:

- war/micro saja; kontinu, Rel, dan beat non-peta FAIL.
- kontak: true wajib punya tanda, dan sebaliknya.
- kata_pemicu ada di VO DAN memuat kata kontak (marched /
  approached / besieged saja FAIL).
- tepat dua pihak berbeda (bila pasukan[] diketahui, keduanya
  ada di sana).
- aset hanya PNG pedang silang terkunci dari result/MANIFEST.json.
- posisi PUSAT tanda eksplisit: lonlat di shot plan, xy di beat
  renderer. Beda dengan banner/kepung: di sana xy = pojok kiri
  atas.
- ukuran default 72 px pada lebar 1920 [TEST] (uji 56/72/96).

Kata saja tidak pernah memunculkan tanda: beat harus menyatakan
kontak, dua pihak, dan titiknya. "won"/"attacked" juga diperiksa
kalimatnya (kata_bukan_tempur). Tidak bisa dijamin mesin, tetap dicek
manusia: "met" pertemuan diplomatik, "never fought", pengepungan tanpa
bentrokan sungguhan.

Armada laut memakai tanda yang sama (pendapat Kowalski),
MENUNGGU vonis Skipper.

Murni data/teks (stdlib): gate dan adapter mengimpornya tanpa
menarik renderer.
"""
import json
import math
import os
import re

_HERE = os.path.dirname(os.path.abspath(__file__))
_RESULT = os.path.normpath(os.path.join(_HERE, "..", "..", "result"))

NAMA_ASET = "20261226-umum-panah-contact-pedang-silang-alpha.png"
ASET_TERKUNCI = "skill/03-raw-asset/panah-contact/result/" + NAMA_ASET
ZOOM_SAH = ("war", "micro")
UKURAN_DEFAULT = 72            # px pada lebar 1920 [TEST]
UKURAN_UJI = (56, 72, 96)      # [TEST]
# Daftar aturan terkunci: clashed / met / fought / stormed, plus
# bentuk kini clashes/meets. Bentuk infinitif (clash/meet/fight/
# storm) sengaja tidak dipakai: "marched to meet" baru niat.
# "won" dan "attacked" ditambahkan [LOCKED Skipper 2026-12-29 16:45 WIB
# "Boleh", atas pertanyaan 'Boleh kata "won" dan "attacked" memunculkan
# pedang silang di peta blok 4?'], dengan syarat kata_bukan_tempur().
KATA_KONTAK = ("clashed", "clashes", "met", "meets", "fought",
               "stormed", "won", "attacked")
KATA_BERSYARAT = ("won", "attacked")
_BATAL = re.compile(
    r"\b(not|never|nobody|no one|nearly|almost|would|could|might|if|"
    r"unless)\b|n['\u2019]t\b", re.IGNORECASE)
_TEMPUR = re.compile(
    r"\b(battles?|wars?|fights?|fighting|fields?|siege|day|victory|"
    r"victories)\b", re.IGNORECASE)
_KETERANGAN = re.compile(      # "won there", "won at Ain Jalut": tanpa objek
    r"(there|here|again|at|in|on|near|outside|by|with|after|and|but)\b",
    re.IGNORECASE)


def entri_manifest():
    """Entri MANIFEST aset terkunci (sha256/size sumber kebenaran)."""
    with open(os.path.join(_RESULT, "MANIFEST.json"),
              encoding="utf8") as f:
        ada = [e for e in json.load(f) if e.get("name") == NAMA_ASET]
    if len(ada) != 1:
        raise ValueError("MANIFEST panah-contact: entri terkunci != 1")
    return ada[0]


def aset_persis(ref):
    return isinstance(ref, str) and bool(ref.strip()) \
        and os.path.basename(ref.strip()) == NAMA_ASET


def _ada_kata(frasa, teks):
    return re.search(r"(?<!\w)" + re.escape(frasa) + r"(?!\w)",
                     teks or "", re.IGNORECASE) is not None


def kata_bukan_tempur(k, vo):
    """-> alasan bila "won"/"attacked" di vo ini bukan pertempuran yang
    terjadi, None bila lolos. Dilihat per anak kalimat:
    - dibatalkan atau baru andaian sebelum katanya: "never attacked",
      "had they won";
    - "won" dengan yang dimenangkan bukan pertempuran: "won the throne",
      "won over the nobles". "and won", "won the battle" lolos.
    Kata yang sama di dua anak kalimat: cukup satu yang lolos."""
    alasan = None
    for bagian in re.split(r"[.!?;:,]", vo or ""):
        for m in re.finditer(r"(?<!\w)%s(?!\w)" % re.escape(k), bagian,
                             re.IGNORECASE):
            depan, sesudah = bagian[:m.start()], bagian[m.end():].strip()
            if _BATAL.search(depan) \
                    or re.match(r"\s*(and |but )?had\s+\w+(\s+\w+)?\s*$",
                                depan, re.IGNORECASE):
                alasan = "tidak terjadi atau baru andaian"
            elif k.lower() == "won" and sesudah \
                    and not _KETERANGAN.match(sesudah) \
                    and not _TEMPUR.search(sesudah):
                alasan = "yang dimenangkan bukan pertempuran"
            else:
                return None
    return alasan


def kata_sah(kata, vo):
    """-> galat atau None untuk kata_pemicu."""
    if not isinstance(kata, str) or not kata.strip() \
            or not _ada_kata(kata.strip(), vo):
        return ("tanda contact kata_pemicu %r tidak ada di vo; tanda "
                "hanya bila kontaknya dinarasikan VO" % (kata,))
    if not any(_ada_kata(k, kata) for k in KATA_KONTAK):
        return ("tanda contact kata_pemicu %r bukan kata kontak; wajib "
                "memuat salah satu %s (marched/approached/besieged "
                "saja tidak memicu)" % (kata, list(KATA_KONTAK)))
    if not any(_ada_kata(k, kata) for k in KATA_KONTAK
               if k not in KATA_BERSYARAT):
        for k in KATA_BERSYARAT:
            g = _ada_kata(k, kata) and kata_bukan_tempur(k, vo)
            if g:
                return ("tanda contact kata_pemicu %r: %s di %r; pedang "
                        "silang hanya untuk pertempuran yang terjadi"
                        % (kata, g, vo))
    return None


def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) \
        and math.isfinite(x)


def _pasang(v):
    return isinstance(v, (list, tuple)) and len(v) == 2 \
        and all(_num(x) for x in v)


def validasi_pasangan(ada_kontak, ada_tanda, zoom_jenis):
    """Aturan tingkat beat: kontak <-> tanda, war/micro saja."""
    if not ada_kontak and not ada_tanda:
        return []
    galat = []
    if zoom_jenis not in ZOOM_SAH:
        galat.append(
            "tanda contact war/micro saja (zoom %r ditolak: kontinu/Rel "
            "FAIL): kontak yang dinarasikan cut bersih ke war; kontak "
            "sepintas tetap banner + jejak tanpa kontak dan tanpa tanda "
            "(isi alasan_visual)" % (zoom_jenis,))
    if ada_kontak and not ada_tanda:
        galat.append(
            "kontak true but contact furniture not declared: wajib "
            "simbol {jenis: contact} berposisi; shot kontak tanpa tanda "
            "pedang silang FAIL")
    if ada_tanda and not ada_kontak:
        galat.append(
            "tanda contact tanpa kontak: no pasukan kontak / beat "
            "kontak; tanda hanya di titik dua pasukan bertemu")
    return galat


def validasi_tanda(entri, vo, zoom_jenis, pihak_pasukan=None,
                   aset_field="aset_ref", posisi="lonlat"):
    """-> daftar galat satu tanda (kosong = sah).

    entri shot-plan {jenis: contact, lonlat, tinggi?, aset_ref,
    pihak: [A, B], kata_pemicu, skematik?}; entri beat renderer
    memakai aset_field="aset", posisi="xy"."""
    if not isinstance(entri, dict):
        return ["tanda contact %r bukan objek" % (entri,)]
    galat = []
    if zoom_jenis not in ZOOM_SAH:
        galat.append("tanda contact war/micro saja (zoom %r ditolak)"
                     % (zoom_jenis,))
    g = kata_sah(entri.get("kata_pemicu"), vo)
    if g:
        galat.append(g)
    pihak = entri.get("pihak")
    if not (isinstance(pihak, list) and len(pihak) == 2
            and all(isinstance(p, str) and p.strip() for p in pihak)
            and pihak[0].strip().casefold()
            != pihak[1].strip().casefold()):
        galat.append("tanda contact pihak %r invalid; wajib dua pihak "
                     "berbeda [A, B]" % (pihak,))
    elif pihak_pasukan is not None:
        ada = {str(p).strip().casefold() for p in pihak_pasukan}
        hilang = [p for p in pihak if p.strip().casefold() not in ada]
        if hilang:
            galat.append("tanda contact pihak %s tidak ada di pasukan[]"
                         % hilang)
    wajib = [aset_field] + [k for k in ("aset", "aset_ref")
                            if k != aset_field
                            and entri.get(k) is not None]
    for k in wajib:
        if not aset_persis(entri.get(k)):
            galat.append("tanda contact %s %r bukan PNG pedang silang "
                         "terkunci %s (aset lain/X merah FAIL)"
                         % (k, entri.get(k), ASET_TERKUNCI))
    v = entri.get(posisi)
    sah = _pasang(v)
    if sah and posisi == "lonlat":
        sah = -180 <= v[0] <= 180 and -85 < v[1] < 85
    if not sah:
        galat.append("tanda contact %s %r invalid; posisi pusat tanda "
                     "wajib eksplisit" % (posisi, v))
    tinggi = entri.get("tinggi", UKURAN_DEFAULT)
    if not _num(tinggi) or tinggi <= 0:
        galat.append("tanda contact tinggi %r invalid; wajib angka > 0 "
                     "(default %d [TEST])" % (tinggi, UKURAN_DEFAULT))
    return galat


def bertumpuk(a, b):
    """Dua kotak (x0, y0, x1, y1) saling menimpa."""
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def kotak_tanda(xy, tinggi):
    """Kotak tanda dari PUSAT xy (PNG terkunci persegi, ring penuh)."""
    x0 = int(round(xy[0] - tinggi / 2))
    y0 = int(round(xy[1] - tinggi / 2))
    return (x0, y0, x0 + int(tinggi), y0 + int(tinggi))
