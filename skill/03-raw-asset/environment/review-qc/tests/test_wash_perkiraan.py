import pathlib
import sys

S = pathlib.Path(__file__).resolve().parents[2] / "creator/scripts"
sys.path.insert(0, str(S))
import buat_mask_wilayah as bm  # noqa: E402
import tier_render as tr  # noqa: E402
import wash_warna  # noqa: E402
import wilayah_perkiraan as wp  # noqa: E402

# penguasa hanya pihaknya sendiri, hanya pada tahunnya
assert tr.pemicu_pihak("mongol", "Hulagu was marching.", 1256)
assert tr.pemicu_pihak("ilkhanate", "Hulagu was marching.", 1262)
assert not tr.pemicu_pihak("ilkhanate", "Hulagu was marching.", 1256)
assert tr.pemicu_pihak("abbasid", "The caliph refused.", 1258)
assert not tr.pemicu_pihak("golden-horde", "Berke was angry.", 1251)
assert not tr.pemicu_pihak("mongol", "His army closed on Baghdad.", 1258)
assert not tr.pemicu_pihak("abbasid", "Baghdad fell.", 1258)
# Cliopatria
for c in ("norway", "nicaea", "cilicia"):
    assert c in bm.PETA_NAMA, c
# perkiraan: bertanda, bersumber, dan ditolak bila bertepi garis
f = wp.fitur("nizari", 1256)
assert f["properties"]["perkiraan"] and f["properties"]["rujukan"]
assert f["geometry"]["type"] == "MultiPolygon"
assert wp.fitur("nizari", 1000) is None
import tier_render as tr  # noqa: E402

assert tr.pemicu_pihak("armenia", "the clerks reached Armenia.", 1254)
for k in ("Hetum, king of Armenia, rode.", "from Georgia and Armenia, whose kings had bowed"):
    assert tr.pemicu_pihak("cilicia", k, 1259), k
    assert not tr.pemicu_pihak("armenia", k, 1259), k
# jangkar bertahun: Quhistan Nizari hanya sampai 1256
assert len(wp.fitur("nizari", 1256)["geometry"]["coordinates"]) == 3
assert len(wp.fitur("nizari", 1257)["geometry"]["coordinates"]) == 2
assert "Urgench" not in wp.fitur("golden-horde", 1263)["properties"]["jangkar"]
# semua cincin tetap poligon sah (tidak menyilang diri)
from itertools import combinations


def silang(a, b, c, d):
    o = lambda p, q, s: (q[0]-p[0])*(s[1]-p[1]) - (q[1]-p[1])*(s[0]-p[0])
    return o(a, b, c)*o(a, b, d) < 0 and o(c, d, a)*o(c, d, b) < 0


for cid, e in wp.PERKIRAAN.items():
    for th in range(e["tahun"][0], e["tahun"][1] + 1):
        for poly in wp.fitur(cid, th)["geometry"]["coordinates"]:
            p = poly[0]
            sisi = list(zip(p, p[1:]))
            assert not any(silang(a, b, c, d) for (a, b), (c, d) in combinations(sisi, 2)), (cid, th)
print("PASS test_wash_perkiraan")
