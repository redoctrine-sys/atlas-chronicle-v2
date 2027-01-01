import pathlib, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "creator" / "scripts"))
from kunci_blok import kunci  # noqa: E402

d = pathlib.Path(tempfile.mkdtemp())
rak = d / "rak"
v = d / "A1_BLOK.mp4"
v.write_bytes(b"video")
for n in ("A1-uji_BLOK.mp4", "A1.mp4", "A1_BLOK_UJI.mp4", "A1_ANIMATIC.mp4"):
    (d / n).write_bytes(b"video")


def ditolak(**ubah):
    isi = dict(video=v, blok=6, vonis="kunci", tanggal="2027-01-01",
               versi="1.0.0", rak=rak)
    isi.update(ubah)
    try:
        kunci(**isi)
    except ValueError:
        return True
    return False


assert ditolak(vonis="  ")
assert ditolak(video=d / "tidak-ada.mp4")
for n in ("A1-uji_BLOK.mp4", "A1.mp4", "A1_BLOK_UJI.mp4", "A1_ANIMATIC.mp4"):
    assert ditolak(video=d / n), n
assert ditolak(versi="1")
assert not ditolak()
assert (rak / "20270101-baghdad-block-result-blok06-v1.0.0.mp4").read_bytes() == b"video"
assert "| kunci |" in (rak / "KUNCI.md").read_text(encoding="utf-8")
assert ditolak()  # tidak menimpa
assert not ditolak(versi="1.0.1")
print("SEMUA LOLOS")
