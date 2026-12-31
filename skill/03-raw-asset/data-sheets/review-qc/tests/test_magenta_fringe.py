import pathlib
import sys
import tempfile

from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import data_sheets_check as d  # noqa: E402

with tempfile.TemporaryDirectory() as t:
    def gambar(nama, rgb):
        f = pathlib.Path(t) / nama
        Image.new("RGBA", (64, 64), rgb + (128,)).save(f)
        return str(f)
    assert d.magenta_fringe(gambar("pink.png", (190, 110, 112)), "pink.png")
    assert not d.magenta_fringe(gambar("merah-tua.png", (98, 44, 40)), "merah-tua.png")
    assert not d.magenta_fringe(gambar("sepia.png", (180, 140, 100)), "sepia.png")
    p = pathlib.Path(t) / "lfs.png"
    p.write_bytes(b"version https://git-lfs.github.com/spec/v1\noid sha256:0\n")
    assert d.pointer_lfs(str(p)) and not d.pointer_lfs(gambar("a.png", (1, 2, 3)))
print("PASS test_magenta_fringe")
