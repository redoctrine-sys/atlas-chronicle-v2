#!/usr/bin/env python3
"""Review klip prolog versi 2 dan blok 5 (2026-12-29 13:56 WIB):
registri abk-abq. Tanpa aset LFS."""
import copy
import os
import pathlib
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = pathlib.Path(HERE).parents[2]
for p in (HERE, os.path.join(HERE, "..", "creator", "scripts"),
          SKILL / "03-raw-asset/troop/creator/scripts",
          SKILL / "03-raw-asset/still/creator/scripts",
          SKILL / "03-raw-asset/data-sheets/creator/scripts",
          SKILL / "03-raw-asset/environment/creator/scripts",
          SKILL / "07-assembly/assembly-and-delivery/creator/scripts"):
    sys.path.insert(0, str(p))
import data_pakai as dp  # noqa: E402
import fakta_peta as fakta  # noqa: E402
import numpy as np  # noqa: E402
import plan_ke_beat as pb  # noqa: E402
import still_pakai as sp  # noqa: E402
import troop_pakai as tp  # noqa: E402
from PIL import Image  # noqa: E402
from test_prolog_versi_2 import beat_kepung  # noqa: E402


def tes_label_ai_denah():
    denah = {"licence": "Generated imagery (project)",
             "source": "x/aset-generatif/base-micro.webp"}
    assert sp.gambar_ai(denah)
    assert not sp.gambar_ai({"licence": "own render from Natural Earth"})
    assert not sp.gambar_ai(dict(denah, gambar_ai=False))
    pelat, k = sp.pelat_layar()
    assert pelat.size == sp.FRAME and pelat.getbbox() == tuple(k)
    assert sp.cek_label_layar(k) == []


def tes_blok_masuk():
    b = beat_kepung(range(0, 360, 45))
    assert tp.cek_kepung(b) == []
    diam = copy.deepcopy(b)
    del diam["pasukan"][0]["posisi"]["dari_lonlat"]
    del diam["pasukan"][0]["masuk"]
    assert "dari_lonlat" in " ".join(tp.cek_kepung(diam))
    telat = copy.deepcopy(b)
    telat["pasukan"][0]["masuk"]["selesai_detik"] = 2.9
    assert "sebelum potong" in " ".join(tp.cek_kepung(telat))
    kilat = copy.deepcopy(b)
    kilat["pasukan"][0]["masuk"] = {"mulai_detik": 0,
                                    "selesai_detik": 0.4}
    assert "tidak sah" in " ".join(tp.cek_kepung(kilat))
    it = {"xy": (900, 500), "dari_xy": (1900, 500),
          "masuk": {"mulai_detik": 0.5, "selesai_detik": 1.5}}
    assert tp.xy_pada(it, 0) == (1900, 500)
    assert tp.xy_pada(it, 1.0) == (1400, 500)
    assert tp.xy_pada(it, 3) == (900, 500)
    # tempel: blok tergambar di tempatnya dan boleh lewat tepi layar
    s = [(Image.new("RGBA", (10, 10), (255, 0, 0, 255)), -5, -5)]
    im = tp.tempel_blok(Image.new("RGB", (1920, 1080)), [it], s, 3)
    assert im.getpixel((900, 500)) == (255, 0, 0)
    luar = dict(it, dari_xy=(1922, 500))
    assert tp.tempel_blok(Image.new("RGB", (1920, 1080)), [luar], s,
                          0).getpixel((1919, 500)) == (255, 0, 0)


def tes_subtitle_tidak_menutupi():
    kartu = [{"teks": "In February 1258,", "mulai_detik": 2.0,
              "selesai_detik": 3.0}]
    it = {"xy": (960, 880), "skala": 0.8}
    assert tp.cek_subtitle([it], kartu, "micro", 1.03, 3.4) == []
    kena = tp.cek_subtitle([dict(it, xy=(960, 960))], kartu, "micro",
                           1.03, 3.4)
    assert "menutupi 1 blok" in kena[0]
    assert tp.cek_subtitle([dict(it, xy=(300, 960))], kartu, "micro",
                           1.03, 3.4) == []
    # dua baris lebih tinggi
    dua = [dict(kartu[0], teks="In February 1258, its caliph came out "
                               "of the city,")]
    assert tp.cek_subtitle([it], dua, "micro", 1.03, 3.4)
    sub = [{"teks": "x", "mulai_detik": 0.3, "selesai_detik": 11.0}]
    assert "pelat nama" in dp.cek_nama_subtitle((736, 2432), 11.4, sub)[0]
    assert dp.cek_nama_subtitle((736, 2432), 11.4, []) == []
    assert dp.cek_nama_subtitle((640, 850), 11.4, sub) == []


def tes_bingkai():
    a = object.__new__(pb.Adapter)
    beat = {"zoom": {"jenis": "micro"}}
    p = {"bbox": [44.0, 33.0, 44.2, 33.094], "bingkai_px":
         [240, 270, 1680, 1080]}
    q = a._bingkai("X", beat, p, {})
    assert abs(q["bbox"][0] - 44.025) < 1e-6
    assert abs(q["bbox"][1] - 33.0) < 1e-6 and q["bbox"][3] < 33.094
    # titik yang sama jatuh di piksel yang sama di gambar yang dipotong
    x, y = pb.xy_dari_lonlat_panel(44.1, 33.04, p)
    u, v = pb.xy_dari_lonlat_panel(44.1, 33.04, q)
    k = 1920 / 1440
    assert abs((x - 240) * k - u) < 0.6 and abs((y - 270) * k - v) < 0.6
    for salah, b in (([0, 0, 960, 540], beat), ([0, 0, 1700, 1080], beat),
                     ([240, 270, 1680, 1080], {"zoom": {"jenis":
                                                        "kontinu"}})):
        try:
            a._bingkai("X", b, dict(p, bingkai_px=salah), {})
        except pb.TolakBeat:
            continue
        raise AssertionError("bingkai %r lolos" % salah)


def tes_wilayah_berpindah():
    b = {"tahun_layar": 1258, "tanggal_cerita": "1258-02-10",
         "mask_ref": [{"negara": "abbasid", "tahun": 1258},
                      {"negara": "mongol", "tahun": 1258,
                       "gabung": [{"negara": "abbasid"}]}],
         "deklarasi_warna": {"wash": [
             {"negara": "abbasid", "kata_pemicu_hilang": "surrendered",
              "hilang_mulai_detik": 4.0},
             {"negara": "mongol", "penuh_detik": 7.5}]}}
    assert fakta.cek_kekuasaan(b) == ([], [])
    c = copy.deepcopy(b)        # pengganti menyala sebelum yang lama padam
    c["deklarasi_warna"]["wash"][1]["penuh_detik"] = 3.0
    assert fakta.cek_kekuasaan(c)[0]
    c = copy.deepcopy(b)        # pengganti tanpa tanah yang direbut
    del c["mask_ref"][1]["gabung"]
    assert "belum memuat" in fakta.cek_kekuasaan(c)[0][0]


def tes_master_kena_target():
    import assemble_ep2 as am
    teks = pathlib.Path(am.__file__).read_text("utf-8")
    assert am.LOUDNESS_TOLERANSI == 0.5 and am.LOUDNESS_ULANG_MAX >= 2
    assert "gain += TARGET_LUFS - mas_i" in teks
    assert "aresample=192000" in teks


def main():
    assert np is not None
    for nama, f in list(globals().items()):
        if nama.startswith("tes_"):
            f()
            print("PASS", nama)


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
