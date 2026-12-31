import pathlib
import sys

from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "creator/scripts"))
from grammar_temporal_30s import label_terpotong  # noqa: E402

s = Image.new("RGBA", (100, 40))
s.paste((0, 0, 0, 255), (10, 10, 90, 30))
assert not label_terpotong(s, 500, 500, (1920, 1080))
assert not label_terpotong(s, -10, 500, (1920, 1080))  # hanya tepi kosong
assert label_terpotong(s, -20, 500, (1920, 1080))
assert label_terpotong(s, 1850, 500, (1920, 1080))
assert label_terpotong(s, 500, 1060, (1920, 1080))
print("PASS test_label_tepi")
