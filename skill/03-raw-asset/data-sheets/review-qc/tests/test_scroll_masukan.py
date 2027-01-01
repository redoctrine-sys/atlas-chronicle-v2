"""Masukan yang tidak ada disebut namanya; tidak ada yang ditulis."""
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]
                       / "creator/scripts"))
import scroll_border_variatif as S  # noqa: E402

with tempfile.TemporaryDirectory() as d:
    S.SCROLL = S.RES = d
    S.SHEET = str(pathlib.Path(d) / "sheet.png")
    assert any("still-a-alpha" in p for p in S.masukan_kurang())
    assert S.main() == 2 and not list(pathlib.Path(d).iterdir())
print("PASS test_scroll_masukan")
