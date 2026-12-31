import pathlib
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "creator/scripts"))
import data_pakai as dp  # noqa: E402

latar = Image.new("RGB", (1920, 1080), (225, 205, 165))
m = dp.Data({"jenis": "quote", "durasi_detik": 9.0, "hening_detik": 3.0,
             "latar": "x", "teks": "They came and they left.",
             "sumber": "A survivor of Bukhara, 1220."}, lambda p: latar)
diam, penuh = np.asarray(m.frame_pada(0.0)), np.asarray(m.frame_pada(5.0))
dasar = np.asarray(m.latar)
assert (diam != dasar).any(), "hening tidak boleh perkamen kosong"
assert (diam != penuh).any(), "kutipan belum boleh tampil saat hening"
print("PASS test_quote_hening")
