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
print("PASS test_wash_perkiraan")
