#!/usr/bin/env python3
"""Preflight ep2+ (--plan): frame cacat sengaja FAIL; tanpa
deklarasi/segmen = TIDAK DIUKUR, bukan PASS (review Opus T2/T3)."""
import contextlib
import io
import json
import pathlib
import sys
import tempfile

from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]
                       / "creator/scripts"))
from preflight import main_plan  # noqa: E402


def jalan(d):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        rc = main_plan(["--plan", str(d / "plan.json"),
                        "--segmen-dir", str(d)])
    return rc, out.getvalue()


def main():
    with tempfile.TemporaryDirectory() as tmp:
        d = pathlib.Path(tmp)
        (d / "plan.json").write_text(json.dumps(
            {"blok": "B2", "beats": [{"kode": "X", "peran": "peta"}]}), encoding="utf-8", newline="\n")
        rc, out = jalan(d)
        assert rc == 3 and "TIDAK DIUKUR X: tanpa deklarasi" in out, out
        assert "0 FAIL" in out, out
        (d / "X.deklarasi.json").write_text(json.dumps({"kode": "X"}), encoding="utf-8", newline="\n")
        # cacat sengaja: laut biru superseded
        Image.new("RGB", (1920, 1080), (172, 199, 217)).save(d / "X.png")
        rc, out = jalan(d)
        assert rc == 2 and "SEA_BIRU_SUPERSEDED" in out, out
        assert (d / "qc-pixel-blok02.json").is_file()
        # cacat sengaja: ukuran frame salah
        Image.new("RGB", (1280, 720), (204, 195, 169)).save(d / "X.png")
        rc, out = jalan(d)
        assert rc == 2 and "UKURAN_FRAME" in out, out
        # B1: beat non-peta = gate piksel TIDAK BERLAKU, bukan tak terukur
        (d / "plan.json").write_text(json.dumps(
            {"blok": "B2", "beats": [{"kode": "X", "peran": "data",
             "tahun_layar": 1400, "aset_ref": "ENG-england.png"}]}),
            encoding="utf-8", newline="\n")
        Image.new("RGB", (1920, 1080), (204, 195, 169)).save(d / "X.png")
        rc, out = jalan(d)
        assert "TIDAK BERLAKU X: peran 'data'" in out, out
        assert "TIDAK DIUKUR X: peran" not in out, out
        # B20
        assert "TIDAK DIUKUR X: flag anakronistik" in out, out
    print("PASS test_preflight_plan")


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()


def tes_pembuka_blok():
    """Beat pembuka blok (urutan_blok persis) bukan rel prolog;
    rel tanpa urutan_blok atau prolog tetap FAIL."""
    from gate_aturan import cek_beat_aturan
    buka = {"kode": "B2-R", "peran": "rel", "urutan_blok": [
        "rel-timeline", "match-zoom-tile-blok", "buka-still-landscape",
        "still-layar-penuh", "world-non-wash"]}

    def rel(beat):
        return [g for g, _m in cek_beat_aturan(beat) if g == "rel_prolog"]

    assert rel(buka) == []
    assert rel({"kode": "B2-R", "peran": "rel"})
    assert rel(dict(buka, urutan_blok=["world-non-wash"]))
    # bentuk lama (zoom berhenti di tile) tidak sah lagi
    assert rel(dict(buka, urutan_blok=[
        "rel-timeline", "match-zoom-tile-blok", "world-non-wash"]))
    assert rel(dict(buka, kode="P01"))
    print("PASS tes_pembuka_blok")


tes_pembuka_blok()
