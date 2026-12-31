#!/usr/bin/env python3
"""Regresi fakta peta (Skipper 2026-12-29 12:04-12:10 WIB): kesalahan
yang sudah pernah tampil tidak boleh lolos lagi."""
import pathlib
import sys

from PIL import Image

R = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "creator" / "scripts"))
import fakta_peta as f  # noqa: E402

BBOX = [32.36, 27.5, 56.36, 38.77]


def kota(*nama):
    return [{"kelas": "kota-cerita", "teks": n} for n in nama]


def ada(daftar, teks):
    assert any(teks in x for x in daftar), (teks, daftar)


def main():
    # kota modern, reruntuhan, dan nama belakangan
    salah, belum = f.cek_kota(kota("Amarah", "Kut", "Rayy", "Ahvaz",
                                   "Maragheh", "Ilam", "Wasit"), 1258)
    for n in ("Amarah", "Kut", "Rayy", "Ahvaz"):
        ada(salah, "kota %s di peta 1258" % n)
    ada(salah, "zamannya Maragha")
    ada(belum, "Ilam belum dicek")
    assert not any("Wasit" in x for x in salah + belum)
    ada(f.cek_kota(kota("Kota Karangan"), 1258)[1], "belum dicek")
    ada(f.cek_kota(kota("Cyzicus"), 1261)[0], "reruntuhan")
    # status berubah menurut tahun
    assert f.status_kota("Raqqa", 1258)[0] == "hidup"
    assert f.status_kota("Raqqa", 1262)[0] == "reruntuhan"
    # kota yang disebut narasi wajib ada
    ada(f.cek_kota(kota("Baghdad"), 1259, "a hilltop at Maragha, to")[0],
        "menyebut Maragha")
    # label sungai menempel di sungai lain / tanpa garis bernama
    s = [{"kelas": "sungai", "teks": t, "lonlat": ll} for t, ll in (
        ("Tigris R.", [48.0, 32.9]), ("Diyala R.", [45.8, 34.0]))]
    salah, belum = f.cek_sungai(s, BBOX)
    ada(salah, "menempel di Karkheh")
    ada(belum, "Diyala")
    for n, sg in f.data()["sungai"].items():
        if sg.get("besar"):  # sungai besar sedunia: di luar bingkai Baghdad
            continue
        ll, _sudut = f.tempat_sungai(n, BBOX, wilayah="baghdad")
        assert f.cek_sungai([{"kelas": "sungai", "teks": n + " R.",
                              "lonlat": ll}], BBOX) == ([], [])
    # jalan lama Basra-Shiraz lurus melewati teluk; data sekarang tidak
    laut = Image.new("RGB", (1200, 675), (230, 199, 145))
    laut.paste(f.WARNA_LAUT, tuple(int(v) for v in (
        *f.ke_px(48.5, 30.2, BBOX, laut.size),
        *f.ke_px(51.0, 28.0, BBOX, laut.size))))
    panel = [(BBOX, f.peta_laut(laut))]
    assert f.laut_di_ruas({"dari": "Basra", "ke": "Shiraz"}, panel) > 0
    for w, d in f.data()["jalan"].items():
        for r in f.ruas(w):
            for n in (r["dari"], r["ke"]):
                assert n in f.data()["kota"], n
            if r["dari"] == "Basra" and r["ke"] == "Shiraz":
                assert f.laut_di_ruas(r, panel) == 0
        for a in d["aset"]:
            assert (R / "result" / "road" / a).is_file(), a
    assert f.rute("baghdad", "Baghdad", "Maragha")
    assert f.rute("baghdad", "Baghdad", "London") is None
    # tiap kota ber-zaman punya sumber
    for n, k in f.data()["kota"].items():
        assert k["sumber"] and all(x["url"].startswith("https://")
                                   for x in k["sumber"]), n
    print("PASS test_fakta_peta")


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
