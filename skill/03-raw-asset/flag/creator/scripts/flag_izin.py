#!/usr/bin/env python3
"""Daftar izin flag + tolak PNG flag mentah (fail-closed).

Vonis Skipper 2026-12-28 20:23 WIB persis: "Oke minta sonnet
terapkan. ..." (dua saran: daftar izin flag, tutup pin flag
mentah). Rumah aturan: ../flag-rules.md; modul ini satu definisi
dipakai gate 04, adapter plan_ke_beat, renderer
render_frame_peta/grammar dan gate 08.

Dua cek, keduanya tidak tergantung tahun atau episode:

1. cek_flag_izin: ref ke file perpustakaan flag sah hanya bila
   file itu sumber flag pihak terpetakan (PARTIES shield_flag_coa,
   game "eu4"). Berlaku di slot mana pun, termasuk pencatatan
   sumber (inventaris, coa_id).
2. cek_flag_mentah: PNG flag mentah (flag/result/) tidak boleh
   berada di slot TAMPIL (pin, aset, banner, simbol, jalan, base,
   dst), termasuk pihak sah. Flag hanya tampil lewat token shield.
   Field pencatatan sumber (KUNCI_CATATAN) tidak dinilai di cek
   ini karena tidak ditempel ke frame.
"""
import hashlib
import json
import os
import pathlib
import re
import sys

_DIR_FLAG = pathlib.Path(__file__).resolve().parents[2]
_HASIL = _DIR_FLAG / "result"
sys.path.insert(0, str(_DIR_FLAG.parent / "shield" / "creator" / "scripts"))
from shield_flag_coa import PARTIES  # noqa: E402

# File flag yang boleh di-ref: turunan PARTIES, bukan daftar salinan.
IZIN = frozenset(f for g, f, _ in PARTIES.values() if g == "eu4")
_STEM_IZIN = frozenset(f[:-4].lower() for f in IZIN)

# Field yang mencatat asal/identitas, tidak pernah digambar.
KUNCI_CATATAN = frozenset({
    "asal_aset", "inventaris_aset", "coa_id", "coa_ref", "sumber_coa",
    "celah_aset", "vo", "catatan", "alasan"})

_RE_TOKEN = re.compile(r"(?<![A-Za-z0-9])[A-Za-z0-9]{3}-[A-Za-z0-9-]+")
_CACHE = None


def _perpustakaan():
    """(stem flag lowercase, sha256 flag) dari MANIFEST. MANIFEST
    hilang/rusak = exception: tanpa daftar tidak ada yang lolos."""
    global _CACHE
    if _CACHE is None:
        data = json.loads((_HASIL / "MANIFEST.json").read_text("utf-8"))
        entri = [data] if isinstance(data, dict) else data
        if isinstance(data, dict):
            entri = next(v for v in data.values() if isinstance(v, list))
        stem = frozenset(e["name"][:-4].lower() for e in entri)
        sha = frozenset(e["sha256"] for e in entri)
        if not stem:
            raise ValueError("MANIFEST flag kosong: NOT MEASURED")
        _CACHE = (stem, sha)
    return _CACHE


def _stem_flag(teks):
    """Stem flag perpustakaan yang disebut string ini."""
    stem = _perpustakaan()[0]
    for tok in _RE_TOKEN.findall(teks):
        bagian = tok.lower().split("-")
        # prefiks terpanjang: "MAM-mamluks-alpha" tetap MAM-mamluks.
        for n in range(len(bagian), 1, -1):
            kandidat = "-".join(bagian[:n])
            if kandidat in stem:
                yield kandidat
                break


def _di_folder_flag(teks):
    p = "/" + teks.replace("\\", "/").lower()
    p = os.path.normpath(p).replace("\\", "/")
    return "/flag/result/" in p + "/"


def _jalan(v, lewati=frozenset(), jalur=""):
    """(jalur field, string) seluruh isi v kecuali kunci lewati."""
    if isinstance(v, str):
        yield jalur, v
    elif isinstance(v, dict):
        for k, x in v.items():
            if str(k) in lewati:
                continue
            yield from _jalan(x, lewati, f"{jalur}.{k}" if jalur else str(k))
    elif isinstance(v, (list, tuple)):
        for i, x in enumerate(v):
            yield from _jalan(x, lewati, f"{jalur}[{i}]")


def _pesan_izin(apa, teks):
    return (f"flag {apa} di {teks!r} tidak ada di daftar izin "
            f"({', '.join(sorted(IZIN))}; PARTIES sumber flag): FAIL "
            "(flag-rules, vonis Skipper 2026-12-28 20:23)")


def cek_flag_izin(obj):
    """Daftar pesan FAIL ref flag di luar daftar izin; [] = lolos."""
    fails, sudah = [], set()
    for jalur, teks in _jalan(obj):
        for stem in _stem_flag(teks):
            if stem not in _STEM_IZIN and stem not in sudah:
                sudah.add(stem)
                fails.append(f"{jalur}: " + _pesan_izin(stem, teks))
        if _di_folder_flag(teks):
            nama = os.path.basename(teks.replace("\\", "/")).lower()
            nama = nama[:-4] if nama.endswith(".png") else nama
            if nama and nama not in _STEM_IZIN and nama not in sudah \
                    and nama != "manifest.json":
                sudah.add(nama)
                fails.append(f"{jalur}: " + _pesan_izin(nama, teks))
    return fails


def cek_ref_sumber_flag(ref, path=None):
    """Ref kategori inventaris 'flag' dipakai: wajib file izin."""
    nilai = path or ref
    nama = os.path.basename(str(nilai).replace("\\", "/"))
    if not nama.lower().endswith(".png"):
        nama += ".png"
    return None if nama in IZIN else _pesan_izin("sumber", str(ref))


def mentah(teks, basis=()):
    """Alasan string ini menunjuk PNG flag mentah, atau None.

    basis: folder untuk me-resolve path relatif; file yang ada juga
    dicek realpath + sha256 MANIFEST (salinan ganti nama/symlink)."""
    if _di_folder_flag(teks):
        return "path flag/result/"
    nama = os.path.basename(teks.replace("\\", "/"))
    if nama.lower().endswith(".png") and \
            nama[:-4].lower() in _perpustakaan()[0]:
        return "nama file flag mentah"
    if not nama.lower().endswith((".png", ".webp", ".jpg", ".jpeg")):
        return None
    for b in ("",) + tuple(basis):
        p = os.path.join(str(b), teks) if b else teks
        if os.path.isfile(p):
            if _di_folder_flag(os.path.realpath(p)):
                return "symlink/path ke flag/result/"
            with open(p, "rb") as f:
                if hashlib.sha256(f.read()).hexdigest() \
                        in _perpustakaan()[1]:
                    return "isi file = flag mentah (sha256 MANIFEST)"
    return None


def cek_flag_mentah(obj, basis=()):
    """Daftar pesan FAIL PNG flag mentah di slot tampil."""
    basis = tuple(basis) + (_DIR_FLAG.parents[1], _DIR_FLAG.parents[0])
    fails = []
    for jalur, teks in _jalan(obj, KUNCI_CATATAN):
        alasan = mentah(teks, basis)
        if alasan:
            fails.append(
                f"{jalur}: PNG flag mentah {teks!r} di slot tampil "
                f"({alasan}): FAIL; flag hanya tampil lewat token shield "
                "shield_flag_coa/PARTIES (flag-rules, vonis Skipper "
                "2026-12-28 20:23)")
    return fails


def cek_flag(obj, basis=()):
    """Gabungan daftar izin + flag mentah."""
    return cek_flag_izin(obj) + cek_flag_mentah(obj, basis)


def tolak_flag(obj, basis=()):
    """ValueError bila ada pelanggaran (pintu renderer)."""
    gagal = cek_flag(obj, basis)
    if gagal:
        raise ValueError("flag FAIL sebelum gambar: " + "; ".join(gagal))
