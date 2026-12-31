#!/usr/bin/env python3
"""Deklarasi tulisan diganti ukuran render (RANCANGAN-QC butir 3) dan
rentang cek flag dari profil episode."""
import pathlib
import sys

SKILL = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(SKILL / "08-qc/video-qa/review-qc/scripts"))
from gate_beat_gabungan import periksa, tak_diukur  # noqa: E402
from gate_aturan import cek_beat_aturan  # noqa: E402


def info(bergerak, e, wash, **lain):
    return dict({"bergerak": bergerak, "e": e, "alpha_wash": {"mongol": wash},
                 "frame_km": 2000, "frame_km_nominal": 2000,
                 "jalan_piksel": 500, "jumlah_label_digambar": 14,
                 "jumlah_pin": 3, "label_kota": ["Baghdad"],
                 "label_sorot": ["Baghdad"], "mode_uji": False,
                 "metadata_piksel": {"elemen": {"subtitle": None}}}, **lain)


def teks(beat, dek):
    return " | ".join(m for _g, m in periksa(beat, {"kode": "X"}, dek))


def main():
    beat = {"kode": "X", "visual": "kontinu", "frame_km": 2000,
            "deklarasi_model_30s": {"jalan_tampil": True,
                                    "jumlah_label": 15, "warp": False}}
    baik = [[0.0, info(True, 0.0, 0.0)], [1.0, info(False, 1.0, 0.0)],
            [1.5, info(False, 1.0, 1.0)], [4.5, info(False, 1.0, 0.5)]]
    dek = {"info_perubahan": baik}
    pesan = teks(beat, dek)
    assert "jalan_tampil" not in pesan and "jumlah_label=" not in pesan
    assert "tahan" not in pesan and "penuh hanya" not in pesan, pesan
    assert tak_diukur(beat, dek) is None, tak_diukur(beat, dek)

    # tulisan benar, render tidak: FAIL
    buruk = [[0.0, info(True, 0.0, 0.2)]] + [
        [t, dict(i, jalan_piksel=0, jumlah_label_digambar=4, jumlah_pin=0,
                 metadata_piksel={"elemen": {"subtitle": [0, 0, 1, 1]}})]
        for t, i in ([1.0, info(False, 1.0, 0.0)],
                     [1.1, info(False, 1.0, 1.0)],
                     [1.6, info(False, 1.0, 0.0)])]
    buruk[0][1]["alpha_wash"] = {"mongol": 0.0}
    pesan = teks(beat, {"info_perubahan": buruk})
    for potongan in ("jalan_tampil", "jumlah_label=4", "nol pin",
                     "subtitle tergambar", "tahan non-wash", "penuh hanya"):
        assert potongan in pesan, (potongan, pesan)

    # tanpa ukuran = tidak terukur, bukan lulus
    lama = {"info_perubahan": [[0.0, {"bergerak": False}]]}
    alasan = tak_diukur(beat, lama)
    assert "jalan_tampil" in alasan and "jumlah_label" in alasan, alasan

    # flag: rentang dari profil; tanpa episode = episode 2
    usa = {"kode": "X", "party": "USA"}

    def flag(b, plan=None):
        return [g for g, _m in cek_beat_aturan(b, plan=plan)
                if g == "flag_anakronistik"]
    assert flag(usa) and flag(dict(usa, episode=2))
    assert flag(dict(usa, tahun=1258)) and not flag(dict(usa, tahun=1900))
    assert not flag(usa, {"tahun_episode": [1800, 1850]})
    print("PASS test_gate_ukur_render")


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
