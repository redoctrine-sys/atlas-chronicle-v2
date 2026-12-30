#!/usr/bin/env python3
"""Tes checklist pra-tampil (preventif cacat, Skipper 2026-12-28
08:39 WIB): asal-aset lengkap PASS, hilang satu butir FAIL menyebut
butirnya, butir tanpa hasil FAIL, hasil FAIL ditolak, template
memuat 46 butir (butir 29 jejak-banner-dotted 16:42, butir 30 banner-coa-konsistensi 16:44, butir 31 banner-nama-country-label 17:06, butir 32 inventaris-bahan-sumber-coa 17:26, butir 33 data-sheet-folder-baru 18:13, butir 34 environment-basi 18:17, butir 35 data-jalan-kota-per-wilayah 18:21, butir 36 legend-environment 18:31, butir 37 kartu-family-generate-konsisten 18:33, butir 38 flag-anakronistik-periode 18:42, butir 39 perbaiki-review-raw1-5-lane-a 18:42, butir 40 footage-data-saja 19:09, butir 41 kepung-aturan-pakai-renderer 19:26, butir 42 contact-aturan-pakai-renderer 20:07, butir 43 flag-daftar-izin-dan-mentah 20:23, butir 44 ukuran-troop-kastil 20:23, butir 45 sisa-aset-ikon-pembuka-blok 20:27, butir 46 gate-jujur-kemampuan-renderer Opus 2026-12-28) dan template kosong belum lulus."""
import json
import os
import subprocess
import sys
import tempfile

SKRIP = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "..", "review-qc", "scripts",
                     "checklist_pra_tampil.py")
sys.path.insert(0, os.path.dirname(os.path.abspath(SKRIP)))
from checklist_pra_tampil import (BUTIR_MANUAL, BUTIR_WAJIB, REPO,  # noqa: E402
                                  periksa, sha256_berkas, templat,
                                  tulis_hasil)

KUNCI = [k for k, _ in BUTIR_WAJIB]
assert len(KUNCI) == 46, KUNCI


TMP = tempfile.mkdtemp(prefix="checklist-")


def tulis(nama, teks):
    path = os.path.join(TMP, nama)
    with open(path, "w", encoding="utf-8") as f:
        f.write(teks)
    return path


KLIP = tulis("klip.mp4", "klip uji")
SHA = sha256_berkas(KLIP)
# alat ukur mana pun di repo; sha-nya dihitung, bukan ditulis tangan
_UKUR = "skill/08-qc/video-qa/creator/scripts/pixel_qc.py"
ALAT = {"alat": _UKUR, "sha256_alat": sha256_berkas(os.path.join(REPO, _UKUR))}
HASIL = {"sha256_klip": SHA, "butir": {
    k: {"status": "PASS", "angka": "terukur 0", **ALAT}
    for k in KUNCI if k not in BUTIR_MANUAL}}
SHA_HASIL = sha256_berkas(tulis("hasil.json", json.dumps(HASIL)))
ASAL = "sumber=hasil.json sha256=" + SHA_HASIL


def jalankan(teks, klip=True):
    path = tulis("asal-aset.md", teks)
    r = subprocess.run([sys.executable, "-X", "utf8", SKRIP, path]
                       + (["--klip", KLIP] if klip else []),
                       capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def asal_aset(lewati=(), hasil=None):
    hasil = hasil or {}
    baris = ["sha256-klip: " + SHA]
    for k in KUNCI:
        if k in lewati:
            continue
        penanda = "manual" if k in BUTIR_MANUAL else "skrip"
        bawaan = "PASS [%s] terukur 0" % penanda
        if penanda == "skrip":
            bawaan += " " + ASAL
        baris.append("- [x] %s: %s" % (k, hasil.get(k, bawaan)))
    return "\n".join(baris) + "\n"


# Lengkap: PASS exit 0.
kode, keluar = jalankan(asal_aset())
assert kode == 0 and "PASS" in keluar, (kode, keluar)

# S4/S5: tanpa --klip bukan klaim PASS.
kode, keluar = jalankan(asal_aset(), klip=False)
assert kode != 0, (kode, keluar)
# S4/S5: PASS [skrip] ketik tangan (tanpa asal / sha karangan / berkas
# tidak ada / butir tidak PASS di hasil / hasil milik klip lain) ditolak.
tulis("lain.json", json.dumps(dict(HASIL, sha256_klip="b" * 64)))
tulis("kosong.json", json.dumps({"sha256_klip": SHA, "butir": {}}))
for buruk in (
        "PASS [skrip] terukur 0",
        "PASS [skrip] sumber=hasil.json sha256=" + "c" * 64,
        "PASS [skrip] sumber=tidak-ada.json sha256=" + SHA_HASIL,
        "PASS [skrip] sumber=lain.json sha256=%s"
        % sha256_berkas(os.path.join(TMP, "lain.json")),
        "PASS [skrip] sumber=kosong.json sha256=%s"
        % sha256_berkas(os.path.join(TMP, "kosong.json"))):
    kode, keluar = jalankan(asal_aset(hasil={"rasio-upscale": buruk}))
    assert kode == 1 and "rasio-upscale" in keluar, (buruk, kode, keluar)

# PASS ketik tangan tanpa penanda skrip/manual ditolak;
# TIDAK DIUKUR dan WARISAN bukan lulus (preventif U/P/L).
for hasil_buruk in ("PASS terukur 0", "TIDAK DIUKUR [skrip]",
                    "WARISAN [skrip] dari klip lama",
                    "rasio maks 1,0"):
    kode, keluar = jalankan(asal_aset(
        hasil={"rasio-upscale": hasil_buruk}))
    assert kode == 1 and "rasio-upscale" in keluar, (
        hasil_buruk, kode, keluar)

# tulis_hasil: butir tanpa hasil = TIDAK DIUKUR, sha dan asal terikat.
satu = {"sha256_klip": SHA, "butir": {
    "rasio-upscale": {"status": "PASS", "angka": "maks 1,0", **ALAT}}}
teks = tulis_hasil(satu, {}, SHA, ("h.json", "d" * 64))
assert "sha256-klip: " + SHA in teks
assert "- [x] rasio-upscale: PASS [skrip] maks 1,0 sumber=h.json" in teks
assert "- [x] anchor-proyeksi: TIDAK DIUKUR [skrip]" in teks
# hasil karangan (tanpa alat ukur, alat tak ada, alat versi lain,
# tanpa angka) bukan PASS walau sha klip dan berkasnya cocok (R-41)
for rusak in ({"alat": ""}, {"alat": "skill/tidak-ada.py"},
              {"alat": "../luar.py"}, {"sha256_alat": "e" * 64},
              {"angka": " "}):
    palsu = {"sha256_klip": SHA, "butir": {"rasio-upscale": dict(
        satu["butir"]["rasio-upscale"], **rusak)}}
    assert "PASS [skrip]" not in tulis_hasil(
        palsu, {}, SHA, ("h.json", "d" * 64)), rusak
    sha_p = sha256_berkas(tulis("palsu.json", json.dumps(palsu)))
    kode, keluar = jalankan(asal_aset(hasil={
        "rasio-upscale": "PASS [skrip] sumber=palsu.json sha256=" + sha_p}))
    assert kode == 1 and "rasio-upscale" in keluar, (rusak, keluar)
# hasil milik klip lain tidak menjadi PASS
assert "PASS [skrip]" not in tulis_hasil(satu, {}, "b" * 64,
                                         ("h.json", "d" * 64))
r = subprocess.run(
    [sys.executable, "-X", "utf8", SKRIP, "--tulis-hasil",
     os.path.join(TMP, "hasil.json"), "--klip", KLIP, "--keluar",
     os.path.join(TMP, "keluar.md"), "--manual",
     tulis("manual.json", json.dumps(
         {k: {"status": "PASS", "angka": "dicek"} for k in BUTIR_MANUAL}))],
    capture_output=True, text=True, encoding="utf-8")
assert r.returncode == 0, r.stdout + r.stderr
kurang, fail, belum = periksa(asal_aset(), "b" * 64, TMP)
assert "sha256-klip-tidak-cocok" in kurang, kurang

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

# Template: memuat 46 butir (butir 29 jejak-banner-dotted 16:42, butir 30 banner-coa-konsistensi 16:44, butir 31 banner-nama-country-label 17:06, butir 32 inventaris-bahan-sumber-coa 17:26, butir 33 data-sheet-folder-baru 18:13, butir 34 environment-basi 18:17, butir 35 data-jalan-kota-per-wilayah 18:21, butir 36 legend-environment 18:31, butir 37 kartu-family-generate-konsisten 18:33, butir 38 flag-anakronistik-periode 18:42, butir 39 perbaiki-review-raw1-5-lane-a 18:42, butir 40 footage-data-saja 19:09, butir 41 kepung-aturan-pakai-renderer 19:26, butir 42 contact-aturan-pakai-renderer 20:07, butir 43 flag-daftar-izin-dan-mentah 20:23, butir 44 ukuran-troop-kastil 20:23, butir 45 sisa-aset-ikon-pembuka-blok 20:27, butir 46 gate-jujur-kemampuan-renderer Opus 2026-12-28) persis; template kosong belum lulus.
r = subprocess.run([sys.executable, "-X", "utf8", SKRIP, "--template"],
                   capture_output=True, text=True, encoding="utf-8")
assert r.returncode == 0, r.stderr
for kunci in KUNCI:
    assert "- [ ] %s:" % kunci in r.stdout, kunci
assert templat() == r.stdout
kurang, fail, belum = periksa(r.stdout)
assert kurang == ["sha256-klip", "klip-wajib"] + KUNCI and fail == [] \
    and belum == [], (kurang, fail, belum)
kode, _keluar = jalankan(r.stdout)
assert kode == 1, kode

print("PASS test_checklist_pra_tampil")
