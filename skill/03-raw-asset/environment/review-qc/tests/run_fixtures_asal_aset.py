#!/usr/bin/env python3
"""Fixtures untuk cek_asal_aset.py (§1J preventif plain-tier).

Manifest baik lolos; tiap pelanggaran keluar 1 dengan teks FAIL.
Termasuk fixture negatif review Opus 2026-12-27 P0-1 (status hanya
terkunci/uji + cocok MANIFEST/classify_status), P1-5 (isi field:
izin afirmatif per aset, font cocok, perbedaan string di caption,
berkas frame ada+hash), P1-6 (pola api dua arah), dan P1-4
integrasi preflight memanggil checker ini.
Jalankan: python3 run_fixtures_asal_aset.py
"""
import copy
import hashlib
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CHECK = os.path.join(os.path.dirname(HERE), "scripts", "cek_asal_aset.py")
REPO = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", ".."))
PREFLIGHT = os.path.join(REPO, "skill", "08-qc", "video-qa",
                         "creator", "scripts", "preflight.py")

FRAME_BYTES = b"frame-bukti-fixture"
FRAME_SHA = hashlib.sha256(FRAME_BYTES).hexdigest()
ASET_SHA = "a" * 64

GOOD = {
    "frame": "frame-bukti.jpg",
    "frame_sha256": FRAME_SHA,
    "caption": "World map non-wash prolog, tanpa api. Perbedaan "
               "dari acuan terkunci: tidak ada.",
    # Setiap terkunci di GOOD terbukti entri MANIFEST locked +
    # sha256 cocok (P0-1 ulang): bukan pengakuan nama saja.
    "base": {"aset": "world-map-base-opsi-b.png",
             "status": "terkunci", "manifest": "MANIFEST.json",
             "sha256": "1" * 64},
    "wash": "tidak-ada",
    "aset": [
        {"aset": "city-pin-bulat-besar.png", "status": "terkunci",
         "manifest": "MANIFEST.json", "sha256": "2" * 64},
        {"aset": "kompas-sketsa.png", "status": "terkunci",
         "manifest": "MANIFEST.json", "sha256": "3" * 64},
        {"aset": "base-tanpa-api.png", "status": "terkunci",
         "manifest": "MANIFEST.json", "sha256": "4" * 64},
    ],
    "cek_acuan_terkunci": {"warna_base": "cocok opsi B",
                           "wash": "tidak-ada, sesuai frame non-wash",
                           "font": "cocok Cormorant SC + Italianno"},
    "perbedaan_dari_acuan": "tidak ada",
    "api_dipakai": False,
}

# MANIFEST aset fixture: satu locked, satu test, satu superseded.
ASET_MANIFEST = [
    {"name": "world-map-base-opsi-b.png", "sha256": "1" * 64,
     "status": "[LOCKED Skipper 2026-12-26] fixture base opsi B"},
    {"name": "city-pin-bulat-besar.png", "sha256": "2" * 64,
     "status": "[LOCKED Skipper 2026-12-26] fixture city-pin"},
    {"name": "kompas-sketsa.png", "sha256": "3" * 64,
     "status": "[LOCKED Skipper 2026-12-26] fixture kompas"},
    {"name": "base-tanpa-api.png", "sha256": "4" * 64,
     "status": "[LOCKED Skipper 2026-12-27] fixture tanpa api"},
    {"name": "aset-terkunci.png", "sha256": ASET_SHA,
     "status": "[LOCKED Skipper 2026-12-26] fixture"},
    {"name": "plain-tier-fixture.png", "sha256": "b" * 64,
     "status": "test — [TEST pending Skipper] fixture"},
    {"name": "aset-lama.png", "sha256": "c" * 64,
     "status": "[SUPERSEDED 2026-12-27] fixture"},
]

fails = []


def run(obj):
    with tempfile.TemporaryDirectory() as td:
        with open(os.path.join(td, "frame-bukti.jpg"), "wb") as f:
            f.write(FRAME_BYTES)
        with open(os.path.join(td, "MANIFEST.json"), "w", encoding="utf-8") as f:
            json.dump(ASET_MANIFEST, f)
        with open(os.path.join(td, "aturan-terkunci.md"), "w", encoding="utf-8") as f:
            f.write("[LOCKED Skipper 2026-12-24] warna biru "
                    "Abbasid (45,105,185) terkunci.\n"
                    "Baris biasa tanpa penanda kunci.\n")
        path = os.path.join(td, "manifest-asal.json")
        with open(path, "w", encoding="utf-8") as f:
            f.write(obj if isinstance(obj, str) else json.dumps(obj))
        r = subprocess.run([sys.executable, "-X", "utf8", "-I", CHECK, path],
                           capture_output=True, text=True, encoding="utf-8")
        return r.returncode, r.stdout + r.stderr


def cek(name, cond, detail=""):
    print(f"[{'PASS' if cond else 'FAIL'}] {name}"
          + (f" -- {detail}" if detail and not cond else ""))
    if not cond:
        fails.append(name)


def badcase(name, obj, needle):
    rc, out = run(obj)
    cek(name, rc == 1 and needle in out and "Traceback" not in out, out)


def goodcase(name, obj):
    rc, out = run(obj)
    cek(name, rc == 0, out)


goodcase("manifest baik lolos (termasuk 'tanpa api' P1-6)", GOOD)

bad = copy.deepcopy(GOOD); del bad["base"]
badcase("field base hilang gagal", bad, "base kosong")
bad = copy.deepcopy(GOOD); bad["caption"] = "  "
badcase("caption kosong gagal", bad, "caption kosong")
bad = copy.deepcopy(GOOD); bad["aset"] = []
badcase("daftar aset kosong gagal", bad, "aset kosong")
bad = copy.deepcopy(GOOD); bad["base"]["status"] = ""
badcase("status base kosong gagal", bad, "tidak sah")
bad = copy.deepcopy(GOOD); del bad["cek_acuan_terkunci"]["font"]
badcase("cek font acuan hilang gagal", bad, "cek_acuan_terkunci.font")

# P0-1: status hanya terkunci/uji, selain itu FAIL.
for status in ("uji pending Skipper", "[TEST]", "[TEST pending Skipper]",
               "[UNSELECTED]", "superseded", "candidate", "locked",
               ["uji"], True):
    bad = copy.deepcopy(GOOD)
    bad["aset"].append({"aset": "plain-tier mesopotamia",
                        "status": status,
                        "label_uji_terlihat": True,
                        "izin_skipper": "ya, tercatat Skipper 2026-12-27"})
    badcase(f"status {status!r} gagal (P0-1)", bad, "tidak sah")
bad = copy.deepcopy(GOOD)
bad["base"] = {"aset": "plain tier", "status": "terkunci"}
badcase("plain tier diklaim terkunci tanpa bukti MANIFEST gagal (P0-1)",
        bad, "plain tier diklaim terkunci")
# P0-1 ulang: terkunci nama samaran tanpa bukti apa pun FAIL,
# di aset, base, dan wash.
for letak in ("aset", "base", "wash"):
    bad = copy.deepcopy(GOOD)
    samaran = {"aset": "world map polos", "status": "terkunci"}
    if letak == "aset":
        bad["aset"].append(samaran)
    else:
        bad[letak] = samaran
    badcase(f"terkunci nama samaran tanpa bukti di {letak} gagal "
            "(P0-1 ulang)", bad, "tanpa bukti yang bisa dicek")
bad = copy.deepcopy(GOOD)
bad["aset"].append({"aset": "aset-terkunci.png",
                    "status": "terkunci",
                    "manifest": "MANIFEST.json"})
badcase("entri MANIFEST locked tapi sha tak dinyatakan gagal "
        "(P0-1 ulang)", bad, "sha256 wajib")
# Jalur acuan terkunci yang bisa dicek.
good = copy.deepcopy(GOOD)
good["aset"].append({
    "aset": "warna biru Abbasid", "status": "terkunci",
    "acuan_terkunci": {
        "berkas": "aturan-terkunci.md",
        "kutipan": "[LOCKED Skipper 2026-12-24] warna biru "
                   "Abbasid (45,105,185) terkunci."}})
goodcase("terkunci terbukti acuan terkunci terverifikasi lolos",
         good)
for nama_kasus, acuan, needle in (
        ("kutipan karangan", {"berkas": "aturan-terkunci.md",
         "kutipan": "[LOCKED] warna biru Abbasid karangan"},
         "tidak ditemukan persis"),
        ("berkas acuan hilang", {"berkas": "tidak-ada.md",
         "kutipan": "[LOCKED] warna biru Abbasid"},
         "tidak ada: rujukan"),
        ("kutipan tanpa penanda kunci",
         {"berkas": "aturan-terkunci.md",
          "kutipan": "Baris biasa tanpa penanda kunci."},
         "tidak memuat penanda"),
        ("acuan bukan objek", "aturan-terkunci.md", "bukan objek")):
    bad = copy.deepcopy(GOOD)
    bad["aset"].append({"aset": "warna biru Abbasid",
                        "status": "terkunci",
                        "acuan_terkunci": acuan})
    badcase(f"acuan terkunci {nama_kasus} gagal (P0-1 ulang)",
            bad, needle)
bad = copy.deepcopy(GOOD)
bad["aset"].append({
    "aset": "world map polos", "status": "terkunci",
    "acuan_terkunci": {
        "berkas": "aturan-terkunci.md",
        "kutipan": "[LOCKED Skipper 2026-12-24] warna biru "
                   "Abbasid (45,105,185) terkunci."}})
badcase("nama samaran menempel kutipan terkunci lain gagal "
        "(P0-1 ulang)", bad, "tidak muncul di kutipan")
# Sheet banyak frame: frames[] divalidasi per frame.
sheet = {"frame": GOOD["frame"], "frame_sha256": FRAME_SHA,
         "caption": "Sheet dua frame uji, tanpa api.",
         "api_dipakai": False,
         "frames": [{k: copy.deepcopy(GOOD[k]) for k in
                     ("caption", "base", "wash", "aset",
                      "cek_acuan_terkunci",
                      "perbedaan_dari_acuan")}
                    for _ in range(2)]}
goodcase("sheet frames[] dua frame terbukti lolos", sheet)
bad = copy.deepcopy(sheet)
bad["frames"][1]["aset"].append(
    {"aset": "world map polos", "status": "terkunci"})
badcase("sheet frames[1] nama samaran terkunci gagal",
        bad, "frames[1].aset")
bad = copy.deepcopy(sheet); bad["frames"] = []
badcase("sheet frames kosong gagal", bad, "frames kosong")
# Cocok MANIFEST/classify_status bila manifest dinyatakan.
bad = copy.deepcopy(GOOD)
bad["aset"].append({"aset": "plain-tier-fixture.png",
                    "status": "terkunci", "manifest": "MANIFEST.json",
                    "sha256": "b" * 64})
badcase("aset test di MANIFEST diklaim terkunci gagal (P0-1)", bad,
        "classify_status=test")
bad = copy.deepcopy(GOOD)
bad["aset"].append({"aset": "tidak-ada-di-manifest.png",
                    "status": "terkunci", "manifest": "MANIFEST.json",
                    "sha256": ASET_SHA})
badcase("nama tidak ada di MANIFEST dinyatakan gagal (P0-1)", bad,
        "tidak ada di MANIFEST")
bad = copy.deepcopy(GOOD)
bad["aset"].append({"aset": "aset-terkunci.png", "status": "terkunci",
                    "manifest": "MANIFEST.json", "sha256": "d" * 64})
badcase("sha256 tak sama entri MANIFEST gagal (P0-1)", bad,
        "sha256 tidak sama")
bad = copy.deepcopy(GOOD)
bad["aset"].append({"aset": "aset-terkunci.png", "status": "terkunci",
                    "manifest": "MANIFEST.json"})
badcase("manifest dinyatakan tanpa sha256 gagal (P0-1)", bad,
        "sha256 wajib")
bad = copy.deepcopy(GOOD)
bad["aset"].append({"aset": "aset-lama.png", "status": "uji",
                    "manifest": "MANIFEST.json", "sha256": "c" * 64,
                    "label_uji_terlihat": True,
                    "izin_skipper": "ya, tercatat Skipper 2026-12-27"})
badcase("aset superseded di MANIFEST gagal walau uji+izin (P0-1)", bad,
        "status MANIFEST superseded")
good = copy.deepcopy(GOOD)
good["aset"].append({"aset": "aset-terkunci.png", "status": "terkunci",
                     "manifest": "MANIFEST.json", "sha256": ASET_SHA})
goodcase("aset locked cocok MANIFEST+sha lolos", good)
# Nama yang ada di result/MANIFEST.json repo dicocokkan walau
# field manifest tidak dinyatakan (pin-api superseded sesudah P1-10).
bad = copy.deepcopy(GOOD)
bad["aset"].append({
    "aset": "20261226-umum-pin-api-api-generatif-stop-motion-"
            "alpha-opacity70-frame-1.png", "status": "terkunci"})
badcase("frame pin-api repo tertolak (api + MANIFEST superseded)",
        bad, "memakai api")

# Aset uji: label + izin per aset afirmatif.
bad = copy.deepcopy(GOOD)
bad["aset"].append({"aset": "plain-tier mesopotamia", "status": "uji"})
badcase("aset uji tanpa label+izin gagal", bad, "tanpa label uji")
bad = copy.deepcopy(GOOD)
bad["aset"].append({"aset": "plain-tier mesopotamia", "status": "uji",
                    "label_uji_terlihat": True})
badcase("aset uji berlabel tanpa izin gagal", bad, "tanpa izin Skipper")
bad = copy.deepcopy(GOOD)
bad["aset"].append({"aset": "plain-tier mesopotamia", "status": "uji",
                    "izin_skipper": "ya, tercatat Skipper 2026-12-27"})
badcase("aset uji berizin tanpa label gagal", bad, "tanpa label uji")
good = copy.deepcopy(GOOD)
good["aset"].append({"aset": "plain-tier mesopotamia", "status": "uji",
                     "label_uji_terlihat": True,
                     "izin_skipper": "ya, tercatat Skipper 2026-12-27, "
                                     "frame uji saja"})
goodcase("aset uji berlabel+berizin per aset lolos", good)
bad = copy.deepcopy(GOOD)
bad["base"] = {"aset": "plain tier", "status": "uji"}
badcase("base uji tanpa label+izin gagal", bad, "base berstatus uji")
# P1-5: izin tingkat atas tidak menutupi aset uji; izin "belum" gagal.
bad = copy.deepcopy(GOOD)
bad["izin_skipper"] = "ya, tercatat Skipper 2026-12-27"
bad["label_uji_terlihat"] = True
bad["aset"].append({"aset": "plain-tier mesopotamia", "status": "uji"})
badcase("izin tingkat atas tak menutupi aset uji (P1-5)", bad,
        "izin tingkat atas")
bad = copy.deepcopy(GOOD)
bad["aset"].append({"aset": "plain-tier mesopotamia", "status": "uji",
                    "label_uji_terlihat": True,
                    "izin_skipper": "belum"})
badcase("izin 'belum' gagal (P1-5)", bad, "bukan izin afirmatif")
bad = copy.deepcopy(GOOD)
bad["aset"].append({"aset": "plain-tier mesopotamia", "status": "uji",
                    "label_uji_terlihat": True,
                    "izin_skipper": "Skipper 2026-12-27"})
badcase("izin tanpa ya/tercatat gagal (P1-5)", bad,
        "bukan izin afirmatif")

# P1-5: isi cek acuan afirmatif.
bad = copy.deepcopy(GOOD)
bad["cek_acuan_terkunci"]["font"] = "tidak cocok"
badcase("font 'tidak cocok' gagal (P1-5)", bad,
        "cek_acuan_terkunci.font")
bad = copy.deepcopy(GOOD)
bad["cek_acuan_terkunci"]["warna_base"] = "belum dicek"
badcase("warna_base belum dicek gagal (P1-5)", bad,
        "cek_acuan_terkunci.warna_base")

# Api: P1-6 dua arah.
bad = copy.deepcopy(GOOD); bad["api_dipakai"] = True
badcase("api_dipakai true gagal", bad, "api dihapus semua")
bad = copy.deepcopy(GOOD); del bad["api_dipakai"]
badcase("api_dipakai hilang gagal", bad, "api_dipakai kosong")
for aset_api in ("pin-api frame-1", "kota-terbakar Baghdad",
                 "flame marker", "fire over pin", "api-berdenyut",
                 "api generatif"):
    bad = copy.deepcopy(GOOD)
    bad["aset"].append({"aset": aset_api, "status": "terkunci"})
    badcase(f"entri {aset_api!r} gagal walau terkunci (P1-6)", bad,
            "memakai api")

# P1-5: perbedaan string + tertulis di caption.
bad = copy.deepcopy(GOOD)
bad["perbedaan_dari_acuan"] = "wash lebih pucat dari acuan"
badcase("perbedaan tak ditulis di caption gagal", bad,
        "tidak ditulis di caption")
bad = copy.deepcopy(GOOD)
bad["perbedaan_dari_acuan"] = ["wash lebih pucat dari acuan"]
bad["caption"] = "Bukti. wash lebih pucat dari acuan."
badcase("perbedaan list gagal walau ada di caption (P1-5)", bad,
        "bukan string")
good = copy.deepcopy(GOOD)
good["perbedaan_dari_acuan"] = "wash lebih pucat dari acuan"
good["caption"] = "Bukti wash. Perbedaan dari acuan terkunci: " \
                  "wash lebih pucat dari acuan."
goodcase("perbedaan ditulis di caption lolos", good)

# P1-5: berkas frame ada + hash bila dinyatakan.
bad = copy.deepcopy(GOOD); bad["frame"] = "frame-hilang.jpg"
badcase("berkas frame hilang gagal (P1-5)", bad, "tidak ada")
bad = copy.deepcopy(GOOD); bad["frame_sha256"] = "e" * 64
badcase("frame_sha256 salah gagal (P1-5)", bad,
        "frame_sha256 tidak sama")

badcase("manifest kosong gagal, tidak skip", {}, "kosong")
badcase("JSON rusak gagal", "{bukan json", "tidak terbaca")
r = subprocess.run([sys.executable, "-X", "utf8", "-I", CHECK,
                    "/nonexistent/manifest.json"],
                   capture_output=True, text=True, encoding="utf-8")
cek("file hilang gagal", r.returncode == 1
    and "tidak terbaca" in r.stdout + r.stderr, r.stdout + r.stderr)

# P1-4 integrasi: preflight 08-qc memanggil checker ini lewat
# --asal-aset-manifest; manifest asal buruk = ERROR gate asal_aset,
# manifest baik tidak menghasilkan temuan asal_aset.
with tempfile.TemporaryDirectory() as td:
    # mapstyle (engine v1) absen di clone bersih v2: stub minimal di
    # PYTHONPATH supaya preflight bisa jalan; mapstyle asli di
    # creator/ tetap menang (preflight menyisipkan ENG di sys.path[0]).
    stub = os.path.join(td, "stub", "mapstyle")
    os.makedirs(stub)
    for nama_mod, isi in (
            ("__init__.py", ""),
            ("visual_gate.py",
             "def legend_violations(*a, **k):\n    return []\n"),
            ("pixel_qc.py",
             "NAMA_LOG_LAMA = 'qc-pixel.json'\n"
             "def baca_log_qc(p):\n    return [], []\n"
             "def blok_dari_kode(k):\n    return None\n"
             "def nama_log_qc(n):\n    return 'qc-pixel.json'\n"),
            ("cut_scene_uji.py",
             "def cek_cut_scene_uji(*a, **k):\n    return []\n")):
        with open(os.path.join(stub, nama_mod), "w", encoding="utf-8") as f:
            f.write(isi)
    env = dict(os.environ,
               PYTHONPATH=os.path.join(td, "stub"))
    assets = os.path.join(td, "assets")
    os.makedirs(assets)
    with open(os.path.join(assets, "shot_plan.json"), "w", encoding="utf-8") as f:
        json.dump({"proyek": "Baghdad ep2", "baris": [], "blok": []}, f)
    with open(os.path.join(td, "frame-bukti.jpg"), "wb") as f:
        f.write(FRAME_BYTES)
    with open(os.path.join(td, "MANIFEST.json"), "w", encoding="utf-8") as f:
        json.dump(ASET_MANIFEST, f)
    for nama, obj, harap_error in (
            ("buruk", dict(GOOD, api_dipakai=True), True),
            ("baik", GOOD, False)):
        asal = os.path.join(td, f"asal-{nama}.json")
        with open(asal, "w", encoding="utf-8") as f:
            json.dump(obj, f)
        out_json = os.path.join(td, f"preflight-{nama}.json")
        r = subprocess.run(
            [sys.executable, "-X", "utf8", PREFLIGHT, "--assets", assets,
             "--blocks", "1", "--asal-aset-manifest", asal,
             "--json", out_json],
            capture_output=True, text=True, env=env, encoding="utf-8")
        temuan = []
        if os.path.isfile(out_json):
            with open(out_json, encoding="utf-8") as f:
                temuan = [t for t in json.load(f)
                          if t.get("gate") == "asal_aset"]
        if harap_error:
            cek("preflight memanggil cek_asal_aset: manifest buruk "
                "ERROR asal_aset (P1-4)",
                r.returncode == 2 and temuan
                and temuan[0]["severity"] == "error",
                r.stdout + r.stderr)
        else:
            cek("preflight memanggil cek_asal_aset: manifest baik "
                "tanpa temuan asal_aset (P1-4)",
                not temuan, r.stdout + r.stderr)

print(f"\n{len(fails)} fixture gagal" if fails else "\nsemua fixture lolos")
sys.exit(1 if fails else 0)
