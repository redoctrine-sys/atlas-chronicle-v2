import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "creator/scripts"))
import still_prompt as sp  # noqa: E402

P = sp.susun("Baghdad", 1258, "The caliph on a low throne",
             [("the caliph", "profil"), ("an envoy", "belakang")])
assert sp.cek(P, "Baghdad", 1258) == [], sp.cek(P, "Baghdad", 1258)
assert "side profile" in P
assert any("ST-04" in g for g in sp.cek(P, "Cairo", 1258))
assert any("ST-04" in g for g in sp.cek(P.replace("palette ONLY", "palette"), "Baghdad", 1258))
assert any("ST-19" in g for g in sp.cek(P.replace("no inscriptions", ""), "Baghdad", 1258))
assert any("daerah" in g for g in sp.cek(P, "", 1258))
for paksa in ("All figures are seen from behind.",
              "named historical people are shown only from behind, far away"):
    assert any("belakang" in g for g in sp.cek(P + " " + paksa, "Baghdad", 1258)), paksa
try:
    sp.susun("Baghdad", 1258, "x", [("a", "depan")])
    raise SystemExit("sudut depan lolos")
except ValueError:
    pass
print("PASS test_still_prompt")
