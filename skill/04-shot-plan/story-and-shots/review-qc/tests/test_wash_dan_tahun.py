import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import shotplan_check as sc  # noqa: E402

beat = {"kode": "B1-01", "wash_rencana": ["mongol"], "mask": []}
fails, warns = [], []
sc.ringkas_wash_rencana([beat], fails, warns)
assert fails and "mongol" in fails[0], fails
fails, warns = [], ["lain"]
baris = sc.ringkas_wash_rencana([dict(beat, wash_dibuang=[
    {"pihak": "mongol", "alasan": "tidak disebut"}])], fails, warns)
assert not fails and baris.startswith("PERINGATAN WASH: 1 dari 1"), baris
assert "tidak disebut" in warns[-1]
# chip tahun di luar TAHUN baris
naskah = b"**B4-01** [TAHUN: 1258] x"
b = {"kode": "B4-01", "baris": ["B4-01"], "tahun_layar": 1251}
assert sc.cek_tahun_naskah([b], naskah)
assert not sc.cek_tahun_naskah([dict(b, tahun_layar=1258)], naskah)
print("PASS test_wash_dan_tahun")
