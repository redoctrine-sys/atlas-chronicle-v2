#!/usr/bin/env python3
"""Tes tabel kemampuan renderer + gate jujur + hook/janji [TEST].

Opus 2026-12-28 rek.2-4,7 + uji terkecil 1: beat peta 10 detik yang
hanya berisi efek highlight harus memberi WARN EFEK-TAK-TERGAMBAR
dan jeda kosong terpanjang 10 detik (efek tidak mengisi jeda).
Tabel kemampuan_renderer satu sumber gate 04 + adapter: kosakatanya
wajib sama persis dengan MODE_EFEK/SIMBOL_JENIS/PERAN gate.
"""
import copy
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(HERE, "..", "creator", "scripts"))
import kemampuan_renderer as kem  # noqa: E402
sys.path.insert(0, os.path.join(
    SKILL, "04-shot-plan", "story-and-shots", "review-qc", "scripts"))
import shotplan_check as gate  # noqa: E402

# --- sinkron kosakata gate <-> tabel kemampuan ---
assert set(kem.EFEK) == set(gate.MODE_EFEK), (
    set(kem.EFEK) ^ set(gate.MODE_EFEK))
assert set(kem.SIMBOL) == set(gate.SIMBOL_JENIS), (
    set(kem.SIMBOL) ^ set(gate.SIMBOL_JENIS))
assert set(kem.PERAN) == set(gate.PERAN)
assert kem.PERAN["data"] == "tidak-tergambar"
assert kem.FIELD["popup"] == "tidak-tergambar"
assert not any(kem.mengisi_jeda_efek(j) for j in kem.EFEK), (
    "efek tergambar muncul tanpa bukti frame/vonis: perbarui tabel "
    "dan tes ini bersamaan")
print("PASS sinkron kosakata kemampuan_renderer <-> gate")

FIXTURE = os.path.join(
    SKILL, "04-shot-plan", "story-and-shots", "review-qc", "tests",
    "fixture-good.json")
with open(FIXTURE, encoding="utf-8") as f:
    dasar = json.load(f)


def cek(manifest):
    return gate.check(copy.deepcopy(manifest), stage="sheet")


# --- uji terkecil Opus 1: 10 dtk hanya highlight ---
m = copy.deepcopy(dasar)
beat = next(b for b in m["beats"] if b["kode"] == "B1-01")
beat["durasi_detik"] = 10
beat["pasukan"] = []
beat["efek"] = [{"jenis": "highlight", "mulai": 5,
                 "kata_pemicu": beat["vo"].split()[0],
                 "target": "Baghdad", "redup": [],
                 "keadaan_akhir": "Baghdad tersorot"}]
_f, warns, _h, infos = cek(m)
assert any("EFEK-TAK-TERGAMBAR" in w and "highlight" in w
           for w in warns), warns
assert any("jeda kosong terpanjang [TEST item 22]: 10.00s on B1-01"
           in i for i in infos), infos
print("PASS uji terkecil: highlight WARN + jeda kosong 10.00s")

# --- popup tidak mengisi jeda ---
m2 = copy.deepcopy(m)
beat2 = next(b for b in m2["beats"] if b["kode"] == "B1-01")
beat2["efek"] = []
beat2["popup"] = {"aset_ref": "x", "mulai": 5,
                  "kata_pemicu": beat2["vo"].split()[0]}
_f, warns, _h, infos = cek(m2)
assert any("POPUP-TAK-TERGAMBAR" in w for w in warns), warns
assert any("10.00s on B1-01" in i for i in infos), infos
print("PASS popup WARN + tidak mengisi jeda")

# --- hook/janji/aksi/payoff contoh benar: tanpa WARN hook ---
m3 = copy.deepcopy(dasar)
m3["hook"] = {"beat_akhir": "B1-01", "siapa": "khalifah Baghdad",
              "mau_apa": "menyelamatkan kota dengan menyerah",
              "penghalang": "tentara Hulagu tetap menjarah",
              "lapis": {"suara": "B1-01", "visual": "gerbang kota",
                        "teks": "Feb 1258"}}
m3["janji"] = [{"id": "sale", "tanam": "B1-01", "bayar": "B1-02",
                "motif_visual": "kapal Castile menuju Sale",
                "beda_saat_bayar": "kapal sudah tiba"}]
for b in m3["beats"]:
    if b["peran"] != "rel":
        b["jangkar_mata"] = {"dari": "tengah", "ke": "kanan-atas"}
        b["aksi_cerita"] = {"pelaku": "Hulagu", "tindakan": "mengepung",
                            "sasaran": "Baghdad",
                            "akibat": "kota menyerah"}
b_pay = next(b for b in m3["beats"] if b["kode"] == "B1-02")
b_pay["payoff"] = {"janji_id": "sale", "tahan_detik": 1.0}
_f, warns, _h, _i = cek(m3)
buruk = [w for w in warns if any(s in w for s in (
    "hook", "janji", "aksi_cerita", "payoff", "jangkar_mata"))]
assert not buruk, buruk
print("PASS contoh benar hook/janji/aksi/payoff/jangkar")

# --- contoh salah: hook kosong, bayar tanpa tanam, jangkar kosong,
#     pemicu ambigu ---
m4 = copy.deepcopy(dasar)
b4 = next(b for b in m4["beats"] if b["kode"] == "B1-01")
b4["payoff"] = {"janji_id": "tidak-ada", "tahan_detik": 3}
b4["vo"] = b4["vo"] + " They met local farmers."
b4["kontak"] = True
b4.pop("aksi_cerita", None)
_f, warns, _h, _i = cek(m4)
for frag in ("hook kosong", "bayar tanpa tanam",
             "jangkar_mata kosong", "PEMICU-AMBIGU"):
    assert any(frag in w for w in warns), (frag, warns)
print("PASS contoh salah hook/payoff/jangkar/pemicu-ambigu")

print("PASS test_kemampuan_renderer")
