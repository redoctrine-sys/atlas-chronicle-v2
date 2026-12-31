import pathlib
import sys
import tempfile

import numpy as np
from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "creator/scripts"))
import lembar_uji as L  # noqa: E402
import render_frame_peta as R  # noqa: E402

hitam = np.zeros((1080, 1920, 3), np.uint8)
assert L.beku([hitam, hitam.copy()]) and not L.beku([hitam, hitam + 9])
assert "BEKU" in L.tanda({"durasi_detik": 5}, {}, [hitam, hitam], [])
assert any("WASH DIBUANG mongol" in x for x in L.tanda(
    {"durasi_detik": 1}, {"wash_dibuang": [{"pihak": "mongol", "alasan": "x"}]},
    [hitam], []))
assert L.tanda({}, {}, [], []) == ["TIDAK DIGAMBAR"]

# frame per perubahan, bukan per jarak waktu
beat = {"durasi_detik": 20.0, "data": {"nama_detik": 3.0, "teks_mulai": 1},
        "legend": {"mulai_detik": 11.0, "durasi_detik": 2.0},
        "subtitle_kartu": [{"mulai_detik": 7.0}],
        "rel_blok": {"fase": [{"nama": "a", "durasi_detik": 1.3},
                              {"nama": "b", "durasi_detik": 3.0}]}}
detik = [t for t, _ in L.titik(beat)]
for t in (0.6, 1.3 + 0.6, 3.0 + 0.6, 11.0 + 0.6, 20 - 1 / 24):
    assert any(abs(t - x) < 0.21 for x in detik), (t, detik)
assert not any(abs(7.6 - x) < 0.21 for x in detik), "subtitle bukan shot"
assert L.titik({"durasi_detik": 0.3}), "shot pendek tidak boleh dilewati"

# hanya frame terpilih digambar, tanpa ffmpeg
R.CONTOH, R.CONTOH_DETIK = [], [0.0, 5.0]
digambar = []
R._tulis_mp4((digambar.append(i) or hitam for i in R._indeks(240)), "x.mp4", "t")
assert digambar == [0, 120] and len(R.CONTOH) == 2
R.CONTOH, R.CONTOH_DETIK = None, ()
assert R._indeks(240) == range(240)

# tiap shot di plan muncul di lembar, juga yang pendek dan yang hilang
plan = {"beats": [{"kode": "B1-%02d" % i, "durasi_detik": 0.3 if i == 3 else 4,
                   "vo": "teks"} for i in range(8)]}


def palsu(b, akar):
    mau = L.titik(b)
    return mau, [hitam + i for i in range(len(mau))], []


L.gambar = palsu
with tempfile.TemporaryDirectory() as t:
    beats = [dict(x) for x in plan["beats"] if x["kode"] != "B1-05"]
    berkas, hasil = L.lembar(beats, plan, t, t)
    assert [h["kode"] for h in hasil] == [b["kode"] for b in plan["beats"]]
    assert all(h["frame"] for h in hasil if h["kode"] != "B1-05")
    assert hasil[5]["gagal"] and hasil[5]["tanda"] == ["TIDAK DIGAMBAR"]
    assert len(berkas) == 2 and Image.open(berkas[0]).size[0] == 1920
print("PASS test_lembar_uji")
