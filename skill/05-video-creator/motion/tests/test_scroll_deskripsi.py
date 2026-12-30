#!/usr/bin/env python3
"""Registri abr: isi scroll tidak menyentuh gulungan, judul kecil, dan
deskripsinya ada, bersumber, sempat dibaca. Delapan border."""
import copy
import os
import pathlib
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DS = pathlib.Path(HERE).parents[2] / "03-raw-asset/data-sheets"
sys.path.insert(0, str(DS / "creator/scripts"))
import data_pakai as dp  # noqa: E402
import scroll_peletakan1 as sp  # noqa: E402
from PIL import Image  # noqa: E402

JUDUL = "The canals were already failing"
TEKS = ("The Nahrawan canal fed Baghdad. Breached in 937, it had mostly "
        "silted up by the 1220s, and its farms stood empty.")
BEAT = {"peran": "data", "durasi_detik": 8.8, "teks_layar": [JUDUL],
        "vo": "Baghdad's canals had been failing before Hulagu came.",
        "kartu": {"varian": "scroll", "border": "r1c1", "still_ref": "a",
                  "deskripsi": {"teks": TEKS, "sumber": ["uji"]}}}


def tes_deskripsi_wajib():
    assert dp.kurang_data(BEAT) == []
    for ubah, kata in (
            ({"deskripsi": None}, "kosong"),
            ({"deskripsi": {"teks": TEKS}}, "tanpa sumber"),
            ({"deskripsi": {"teks": "Canals had been failing",
                            "sumber": ["uji"]}}, "mengulang narasi"),
            ({"deskripsi": {"teks": TEKS * 2, "sumber": ["uji"]}},
             "tidak sempat dibaca")):
        b = copy.deepcopy(BEAT)
        b["kartu"].update(ubah)
        assert kata in " ".join(dp.kurang_data(b)), kata


def lapis(b, still=None):
    still = still or (90, 180, 970, 972)   # letak lama klip blok 5
    im = Image.new("RGBA", (sp.W, sp.H), (0, 0, 0, 0))
    im.paste((120, 90, 50, 255), still)
    border = Image.open(DS / "result/scroll-fact" / (
        "%s-border-%s-alpha.png" % (sp.PREFIX, b))).convert("RGBA")
    return {"still": im, "border": border,
            "font": dp.font_scroll(JUDUL, border, TEKS)}


def tes_semua_border():
    n = 0
    for b in sp.BORDERS:
        try:
            lama = lapis(b)
        except OSError:      # aset LFS belum ditarik
            continue
        assert "menyentuh gulungan" in " ".join(sp.cek_letak_scroll(lama))
        for kotak in (None, (0, 0, 1500, 1152), (300, 300, 700, 600)):
            x = lapis(b, kotak)
            x["still"] = sp.atur_still(x["still"], x["border"])
            assert sp.cek_letak_scroll(x) == [], (b, kotak)
        n += 1
    print("border diperiksa:", n)


def main():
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
