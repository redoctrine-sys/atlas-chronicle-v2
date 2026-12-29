#!/usr/bin/env python3
"""Validasi pemakaian simbol kepung — satu definisi bersama.

Aturan kapan-pakai rumahnya `../kepung-rules.md` bagian
"Kapan dipakai" (lane A + Opus review 2026-12-26; tiga simbol
terkunci Skipper 2026-12-26 19:56 WIB). Vonis Skipper
2026-12-28 19:26 WIB persis: "Aturan pakainya terapkan ke
renderer" — aturan yang sama ditegakkan gate 04
(shotplan_check), adapter 04->05 (plan_ke_beat) dan renderer
sah (render_frame_peta) lewat modul ini, bukan disalin tiga
kali:

- war/micro saja; beat kontinu/world/rel ditolak.
- hanya bila aksinya dinarasikan VO: kata_pemicu wajib ada di
  VO (word boundary) DAN semantik aksinya per jenis —
  ponton = jembatan perahu disebut, tanggul = pekerjaan
  tanah kepung disebut, mesin-kepung = mesin pelontar
  disebut. Kata generik "dikepung"/"besieged"/"crossed"
  saja FAIL (ponton bukan untuk VO "crossed" saja).
- mesin-kepung punya jalan kedua [LOCKED Skipper 2026-12-29
  17:35 WIB "Boleh"]: VO cukup menyebut pengepungannya bila
  `sumber` di shot plan mencatat mesin itu di pengepungan yang
  sama (cek_sumber_mesin). Ponton dan tanggul tidak.
- aset wajib file terkunci persis jenisnya (basename persis;
  aset jenis lain / file bebas FAIL).
- ford BELUM ADA asetnya: ditolak sebagai simbol ter-render;
  di shot-plan ia hanya boleh skematik tercatat belum ada
  (validasi_ford_skematik), tidak boleh diklaim aset
  terkunci. Aset ford tidak dikarang di sini.
- simbol kepung tidak menggantikan ring pengepung (aturan
  shot, rumahnya motion constraint-rules; tidak dicek di
  modul ini).

Murni data/teks: tanpa PIL/numpy, supaya gate 04 dan adapter
bisa mengimpornya tanpa menarik renderer.
"""
import math
import os
import re

# Jenis -> file terkunci 2026-12-26 (path repo + basename).
ASET_TERKUNCI = {
    "ponton": "skill/03-raw-asset/kepung/result/"
              "20261226-umum-kepung-ponton-alpha.png",
    "tanggul": "skill/03-raw-asset/kepung/result/"
               "20261226-umum-kepung-tanggul-alpha.png",
    "mesin-kepung": "skill/03-raw-asset/kepung/result/"
                    "20261226-umum-kepung-mesin-kepung-alpha.png",
}
JENIS_TERKUNCI = frozenset(ASET_TERKUNCI)
# Kosakata simbol kepung shot-plan, termasuk ford yang belum
# ada asetnya (skematik saja).
JENIS_KEPUNG = JENIS_TERKUNCI | {"ford"}
ZOOM_SAH = ("war", "micro")

# Frasa aksi yang menarasikan simbolnya (kepung-rules
# "Kapan dipakai"). Kata_pemicu wajib memuat salah satu frasa
# jenisnya (word boundary, jamak -s pada kata terakhir
# diterima: "trebuchets", "siege engines").
KATA_AKSI = {
    "ponton": ("jembatan perahu", "ponton", "bridge of boats",
               "boat bridge"),
    "tanggul": ("tanggul", "pekerjaan tanah", "earthwork",
                "ramp", "dike"),
    "mesin-kepung": ("trebuchet", "katapel", "catapult",
                     "mesin kepung", "siege engine"),
}
# Kata generik pengepungan/penyeberangan: disebut VO pun
# tidak cukup untuk simbol mana pun.
KATA_GENERIK = ("dikepung", "mengepung", "besieged",
                "besieging", "crossed", "crossing")


# Mesin kepung bersumber: kata pengepungan yang wajib terdengar di VO,
# dan kata mesin yang wajib ada di kutipan sumbernya.
KATA_PENGEPUNGAN = ("siege", "besieged", "besieging", "besieges",
                    "dikepung", "mengepung", "pengepungan")
KATA_MESIN = KATA_AKSI["mesin-kepung"] + ("mangonel", "ballista",
                                          "manjaniq", "pelontar")


def konteks_kepung(beat):
    """{kota, tahun} pengepungan yang diceritakan beat shot plan."""
    tahun = str(beat.get("tanggal_cerita") or beat.get("tahun_layar")
                or "")[:4]
    k = beat.get("kepung")
    return {"kota": k.get("kota") if isinstance(k, dict) else None,
            "tahun": int(tahun) if tahun.isdigit() else None}


def cek_sumber_mesin(sumber, konteks):
    """[pesan] `sumber` {kota, tahun, rujukan, kutipan} simbol
    mesin-kepung terhadap pengepungan di beat-nya."""
    if not isinstance(sumber, dict):
        return ["tanpa `sumber` {kota, tahun, rujukan, kutipan}; kata "
                "pengepungan saja tidak cukup"]
    out, konteks = [], konteks or {}
    kota = str(konteks.get("kota") or "").strip().lower()
    if not kota or not konteks.get("tahun"):
        out.append("beat-nya wajib punya kepung.kota dan tanggal_cerita "
                   "atau tahun_layar")
    elif str(sumber.get("kota") or "").strip().lower() != kota \
            or sumber.get("tahun") != konteks["tahun"]:
        out.append("sumbernya tentang %s %s, bukan pengepungan %s %s"
                   % (sumber.get("kota"), sumber.get("tahun"),
                      konteks["kota"], konteks["tahun"]))
    if len(str(sumber.get("rujukan") or "").strip()) < 8:
        out.append("sumber.rujukan kosong; tulis nama kronik atau buku "
                   "dan tempat membacanya")
    if not any(_frasa_di(m, sumber.get("kutipan")) for m in KATA_MESIN):
        out.append("sumber.kutipan %r tidak menyebut mesin pelontar"
                   % (sumber.get("kutipan"),))
    return out


def _frasa_di(frasa, teks):
    """Frasa di teks, word boundary, jamak -s kata terakhir."""
    if not frasa or not teks:
        return False
    pola = r"(?<!\w)" + re.escape(str(frasa).strip()) \
        + r"s?(?!\w)"
    return re.search(pola, str(teks), re.IGNORECASE) is not None


def kata_di_teks(kata, teks):
    """kata_pemicu persis di VO (word boundary, tanpa jamak
    longgar: kata yang dideklarasikan yang harus terdengar)."""
    if not kata or not isinstance(kata, str) or not kata.strip():
        return False
    pola = r"(?<!\w)" + re.escape(kata.strip()) + r"(?!\w)"
    return re.search(pola, teks or "", re.IGNORECASE) is not None


def aksi_disebut(jenis, teks):
    """Frasa aksi jenis ini yang ada di teks, atau None."""
    for frasa in KATA_AKSI.get(jenis, ()):
        if _frasa_di(frasa, teks):
            return frasa
    return None


def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) \
        and math.isfinite(x)


def lonlat_sah(v):
    return (isinstance(v, (list, tuple)) and len(v) == 2
            and all(_num(x) for x in v)
            and -180 <= v[0] <= 180 and -85 < v[1] < 85)


def aset_persis_jenis(jenis, ref):
    """ref menunjuk file terkunci persis jenisnya (basename
    persis; id manifest/path repo/path file sama-sama sah
    selama basename-nya file terkunci jenis itu)."""
    if jenis not in ASET_TERKUNCI or not isinstance(ref, str) \
            or not ref.strip():
        return False
    return os.path.basename(ref.strip()) == os.path.basename(
        ASET_TERKUNCI[jenis])


def validasi_kepung(entri, vo, zoom_jenis, aset_field="aset_ref",
                    cek_lonlat=True, konteks=None):
    """-> daftar galat (kosong = sah). entri simbol shot-plan
    {jenis, kata_pemicu, lonlat, tinggi, aset_ref} atau entri
    beat renderer {jenis, kata_pemicu, xy, tinggi, aset,
    aset_ref} (cek_lonlat=False, aset_field="aset"). konteks =
    konteks_kepung(beat), untuk mesin-kepung bersumber."""
    galat = []
    if not isinstance(entri, dict):
        return ["simbol kepung %r bukan objek" % (entri,)]
    jenis = entri.get("jenis")
    if jenis == "ford":
        return ["simbol ford ditolak: aset ford BELUM ADA "
                "(kepung-rules Kapan dipakai); ford hanya "
                "skematik tercatat belum ada di shot-plan, "
                "tidak digambar renderer dan tidak boleh "
                "diklaim aset terkunci"]
    if jenis not in JENIS_TERKUNCI:
        return ["simbol kepung jenis %r tidak dikenal; sah %s "
                "(ford belum ada asetnya)"
                % (jenis, sorted(JENIS_TERKUNCI))]
    if zoom_jenis not in ZOOM_SAH:
        galat.append(
            "simbol %s zoom %r ditolak: kepung war/micro saja "
            "bila aksinya dinarasikan VO (kepung-rules Kapan "
            "dipakai, vonis Skipper 2026-12-28 19:26 "
            "\"Aturan pakainya terapkan ke renderer\")"
            % (jenis, zoom_jenis))
    kata = entri.get("kata_pemicu")
    if not kata_di_teks(kata, vo):
        galat.append(
            "simbol %s kata_pemicu %r tidak ada di vo; simbol "
            "kepung hanya bila aksinya dinarasikan VO"
            % (jenis, kata))
    elif jenis == "mesin-kepung" and aksi_disebut(jenis, kata) is None \
            and any(_frasa_di(p, kata) for p in KATA_PENGEPUNGAN):
        galat += ["simbol mesin-kepung kata_pemicu %r bukan aksi "
                  "mesin-kepung; %s" % (kata, g) for g in
                  cek_sumber_mesin(entri.get("sumber"), konteks)]
    elif aksi_disebut(jenis, kata) is None:
        generik = [g for g in KATA_GENERIK
                   if _frasa_di(g, kata)]
        galat.append(
            "simbol %s kata_pemicu %r bukan aksi %s; wajib "
            "salah satu %s disebut VO%s (kata generik "
            "dikepung/besieged/crossed saja tidak cukup)"
            % (jenis, kata, jenis, list(KATA_AKSI[jenis]),
               " — %r generik" % generik[0] if generik else ""))
    elif aksi_disebut(jenis, vo) is None:
        galat.append(
            "simbol %s aksi %s tidak dinarasikan vo; kata "
            "generik dikepung/besieged/crossed saja tidak "
            "cukup" % (jenis, list(KATA_AKSI[jenis])))
    ref = entri.get(aset_field)
    if not aset_persis_jenis(jenis, ref):
        galat.append(
            "simbol %s %s %r bukan file terkunci persis "
            "jenisnya %s (aset jenis lain/file bebas FAIL)"
            % (jenis, aset_field, ref, ASET_TERKUNCI[jenis]))
    # Field aset kedua (aset_ref di beat renderer) bila ada
    # wajib persis juga, tidak boleh menunjuk jenis lain.
    for lain in ("aset", "aset_ref"):
        if lain != aset_field and entri.get(lain) is not None \
                and not aset_persis_jenis(jenis, entri[lain]):
            galat.append(
                "simbol %s %s %r bukan file terkunci persis "
                "jenisnya %s"
                % (jenis, lain, entri[lain],
                   ASET_TERKUNCI[jenis]))
    if cek_lonlat and not lonlat_sah(entri.get("lonlat")):
        galat.append(
            "simbol %s lonlat %r invalid; posisi simbol wajib "
            "lonlat sah supaya xy panel dihitung, bukan "
            "ditempel bebas" % (jenis, entri.get("lonlat")))
    tinggi = entri.get("tinggi")
    if not _num(tinggi) or tinggi <= 0:
        galat.append(
            "simbol %s tinggi %r invalid; wajib angka > 0 "
            "(skala produksi data shot, PNG terkunci tidak "
            "digambar ulang)" % (jenis, tinggi))
    return galat


def validasi_ford_skematik(entri, vo):
    """Ford di shot-plan: skematik tercatat belum ada saja.
    -> daftar galat. Tidak ada aset yang dikarang: aset_ref
    menunjuk file terkunci / klaim status terkunci FAIL."""
    galat = []
    if not isinstance(entri, dict):
        return ["simbol ford %r bukan objek" % (entri,)]
    if not kata_di_teks(entri.get("kata_pemicu"), vo):
        galat.append(
            "simbol ford tanpa kata_pemicu di vo; ford hanya "
            "bila penyeberangannya dinarasikan VO")
    if entri.get("skematik") is not True \
            and entri.get("schematic") is not True:
        galat.append(
            "simbol ford wajib skematik: true tercatat belum "
            "ada (aset ford BELUM ADA, kepung-rules); tanpa "
            "itu ford terbaca aset sungguhan")
    ref = entri.get("aset_ref") or entri.get("aset")
    if ref is not None and any(
            aset_persis_jenis(j, ref) for j in JENIS_TERKUNCI):
        galat.append(
            "simbol ford aset_ref %r file terkunci kepung; "
            "ford belum ada asetnya, tidak boleh diklaim "
            "aset terkunci" % (ref,))
    status = str(entri.get("status_kunci") or "").lower()
    if "terkunci" in status or "locked" in status:
        galat.append(
            "simbol ford status_kunci %r diklaim terkunci; "
            "aset ford BELUM ADA" % (entri.get("status_kunci"),))
    return galat
