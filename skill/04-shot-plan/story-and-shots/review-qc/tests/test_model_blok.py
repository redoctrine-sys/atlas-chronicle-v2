#!/usr/bin/env python3
"""Uji cek_model_blok: satu pelanggaran per aturan, dan pengecualian beralasan."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import cek_model_blok as c  # noqa: E402

peta = {"kode": "A", "peran": "peta", "vo": "It was water. The army marched along the Tigris.",
        "panel": [{"span_deg": 40}], "zoom": {"jenis": "kontinu", "ke": 40}, "pin": [], "labels": [
            {"kelas": "negara", "teks": "MONGOL EMPIRE", "banner_nama": {"tanpa_lambang": True}}],
        "world_furniture": {"label-samudra": True, "label_samudra": []}, "data_blok": {"label_alam": True}}
got = {a for _, a, _ in c.periksa({"beats": [peta, dict(peta, kode="B")]})}
assert got == {"sungai", "banner-nama", "banner-kain", "samudra", "transisi"}, got
dekat = dict(peta, vo="It was water.", zoom={"jenis": "kontinu", "ke": 12}, labels=[], world_furniture={},
             pin=[{"teks": "Baghdad", "lonlat": [44.4, 33.3]}],
             data_blok={"subjek_kota": "Baghdad", "sungai_wajib": ["Tigris"]})
got = {a for a, _ in c.periksa_beat(dekat)}
assert got == {"kota", "jalan", "sungai-menyala"}, got
kartu = {"kode": "K", "peran": "still", "aset_ref": "x/kartu-mendatar-a.png"}
assert c.periksa({"beats": [kartu]})[0][1] == "kartu-bergerak"
assert c.periksa({"beats": [dict(kartu, pengecualian_model={"kartu-bergerak": "diminta"})]}) == []
assert c.periksa_beat({"kartu": {"varian": "scroll"}})[0][0] == "data-bersumber"
assert c.periksa_beat({"peran": "peta", "kartu_peta": {"kota": "Maragha"}})[0][0] == "sorot"
assert c.dikecualikan({"beats": [dict(kartu, pengecualian_model={"transisi": "x"})]}) == [("K", "transisi", "x")]
assert ("sungai-menyala" in {a for a, _ in c.periksa_beat(dict(peta, data_blok={}))})
assert "banner-kain" not in {a for a, _ in c.periksa_beat(dict(peta, pasukan=[{"jejak": {"dari": 1}}]))}
# aturan khusus episode hanya berlaku untuk episode pemilik profilnya
def aturan(plan):
    return {a for _, a, _ in c.periksa(plan)}


assert "banner-nama" in aturan({"episode": 2, "beats": [peta]})
assert "banner-nama" not in aturan({"episode": 99, "beats": [peta]})
assert "jalan" not in aturan({"episode": 99, "beats": [dekat]})
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "08-qc/video-qa/creator/scripts"))
import audit_shotplan_qc as q  # noqa: E402

salah = {"beats": [{"id": "B1-1", "el": [{"t": "blok", "teks": "mongol", "warna": [0, 0, 0]}]}]}
assert "warna-pihak" in {t["kode"] for t in q.audit(salah)}
assert "warna-pihak" in {t["kode"] for t in q.audit(dict(salah, episode=2))}
assert "warna-pihak" not in {t["kode"] for t in q.audit(dict(salah, episode=99))}
print("PASS test_model_blok")
