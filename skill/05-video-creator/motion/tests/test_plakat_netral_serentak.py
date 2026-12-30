"""Plakat negara tanpa lambang (Skipper 2026-12-30: "A") dan batas render serentak."""
import pathlib
import sys

SKILL = pathlib.Path(__file__).resolve().parents[3]
for _d in ("03-raw-asset/shield/creator/scripts",
           "03-raw-asset/banner-label/creator/scripts",
           "05-video-creator/motion/creator/scripts"):
    sys.path.insert(0, str(SKILL / _d))

from shield_flag_coa import validasi_tanpa_lambang  # noqa: E402
from banner_name import compose  # noqa: E402
from render_blok import serentak_bawaan  # noqa: E402

NETRAL = {"tanpa_lambang": True, "lebar_px": 270}


def test_netral_hanya_untuk_yang_tidak_punya_lambang():
    assert validasi_tanpa_lambang(NETRAL, "SICILY") is None
    assert "punya lambang" in validasi_tanpa_lambang(NETRAL, "ENGLAND")
    assert "punya lambang" in validasi_tanpa_lambang(NETRAL, "KINGDOM OF ENGLAND")


def test_netral_wajib_lebar():
    assert "lebar_px" in validasi_tanpa_lambang({"tanpa_lambang": True}, "SICILY")


def test_plakat_netral_tergambar():
    assert compose("SICILY", None, None, w=600).getbbox()


def test_serentak_ikut_memori():
    assert serentak_bawaan(inti=16, bebas_gb=17.0) == 6
    assert serentak_bawaan(inti=16, bebas_gb=1.0) == 1
    assert serentak_bawaan(inti=4, bebas_gb=64.0) == 3
