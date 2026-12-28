#!/usr/bin/env python3
"""Tes checklist pra-tampil (preventif cacat, Skipper 2026-12-28
08:39 WIB): asal-aset lengkap PASS, hilang satu butir FAIL menyebut
butirnya, butir tanpa hasil FAIL, hasil FAIL ditolak, template
memuat 22 butir dan template kosong belum lulus."""
import os
import subprocess
import sys
import tempfile

SKRIP = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "..", "review-qc", "scripts",
                     "checklist_pra_tampil.py")
sys.path.insert(0, os.path.dirname(os.path.abspath(SKRIP)))
from checklist_pra_tampil import BUTIR_WAJIB, periksa, templat  # noqa: E402

KUNCI = [k for k, _ in BUTIR_WAJIB]
assert len(KUNCI) == 22, KUNCI


def jalankan(teks):
    with tempfile.NamedTemporaryFile("w", suffix=".md",
                                     delete=False) as f:
        f.write(teks)
        path = f.name
    try:
        r = subprocess.run([sys.executable, SKRIP, path],
                           capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr
    finally:
        os.unlink(path)


def asal_aset(lewati=(), hasil=None):
    hasil = hasil or {}
    return "\n".join(
        "- [x] %s: %s" % (k, hasil.get(k, "PASS terukur 0"))
        for k in KUNCI if k not in lewati) + "\n"


# Lengkap: PASS exit 0 (hasil angka saja tanpa kata PASS juga sah).
kode, keluar = jalankan(asal_aset(
    hasil={"rasio-upscale": "rasio maks 1,0",
           "cakupan-tint": "coverage luar mask 0"}))
assert kode == 0 and "PASS" in keluar, (kode, keluar)

# Hilang satu butir: FAIL exit 1 menyebut butirnya.
for kunci in KUNCI:
    kode, keluar = jalankan(asal_aset(lewati=(kunci,)))
    assert kode == 1 and kunci in keluar, (kunci, kode, keluar)

# Butir tanpa hasil / belum dicentang: FAIL menyebut butirnya.
kode, keluar = jalankan(asal_aset(
    hasil={"anchor-proyeksi": "sudah dicek"}))
assert kode == 1 and "anchor-proyeksi" in keluar, (kode, keluar)
kode, keluar = jalankan(asal_aset().replace(
    "- [x] urutan-terkunci", "- [ ] urutan-terkunci"))
assert kode == 1 and "urutan-terkunci" in keluar, (kode, keluar)

# Hasil FAIL tertulis: bukti tetap ditolak, butir disebut.
kode, keluar = jalankan(asal_aset(
    hasil={"layer-label-wash": "FAIL label tertutup wash"}))
assert kode == 1 and "layer-label-wash" in keluar, (kode, keluar)

# FAIL+PASS satu baris tetap FAIL (Sonnet preventif).
kode, keluar = jalankan(asal_aset(
    hasil={"sungai-garis": "FAIL sungai hilang PASS deklarasi"}))
assert kode == 1 and "sungai-garis" in keluar, (kode, keluar)

# Template: memuat 22 butir persis; template kosong belum lulus.
r = subprocess.run([sys.executable, SKRIP, "--template"],
                   capture_output=True, text=True)
assert r.returncode == 0, r.stderr
for kunci in KUNCI:
    assert "- [ ] %s:" % kunci in r.stdout, kunci
assert templat() == r.stdout
kurang, fail = periksa(r.stdout)
assert kurang == KUNCI and fail == [], (kurang, fail)
kode, _keluar = jalankan(r.stdout)
assert kode == 1, kode

print("PASS test_checklist_pra_tampil")
