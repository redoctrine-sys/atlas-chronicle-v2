#!/usr/bin/env python3
"""Catatan efek tergambar: detik dari frame yang benar digambar, kata
dari plan apa adanya; efek yang tidak pernah tampil tidak dicatat."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]
                       / "creator" / "scripts"))
import render_frame_peta as R  # noqa: E402


def main():
    sek = {"durasi_detik": 8.0, "areas": [
        {"negara": "X", "rgb": [1, 2, 3], "kata_pemicu_wash": "fell",
         "disebut_vo_detik": 1.0},
        {"negara": "Y", "rgb": [1, 2, 3], "disebut_vo_detik": 9.0}],
        "banner": [{"pihak": "X", "jejak": {
            "dari": {"nama": "a"}, "ke": {"nama": "b"}, "mulai_detik": 2.0,
            "durasi_detik": None, "kata_pemicu": "marched"}}],
        "sungai_sorot": [{"nama": "Tigris", "kata_pemicu": "water",
                          "durasi_detik": 1.5}]}
    mulai = {}
    for t, alpha, fraksi, sorot in ((0.0, 0, 0, []), (2.5, 0.2, 0, []),
                                    (3.0, 1.0, 0.1,
                                     [["sungai", "Tigris"]])):
        R._catat_mulai(mulai, sek, 0.0, t, {
            "alpha_wash": {"X": alpha, "Y": 0},
            "banner": [{"fraksi_jejak": fraksi}], "sorot_tergambar": sorot})
    out = {e["id"]: e for e in R._efek_tergambar(sek, mulai)}
    assert sorted(out) == ["jejak-0", "sungai-Tigris", "wash-X"], out
    assert out["wash-X"]["mulai_detik"] == 2.5
    assert out["jejak-0"]["mulai_detik"] == 3.0
    assert out["jejak-0"]["duration_s"] == 6.0
    assert out["sungai-Tigris"]["trigger_word"] == "water"
    print("PASS test_efek_tergambar")
    return 0


if __name__ == "__main__":
    sys.exit(main())
