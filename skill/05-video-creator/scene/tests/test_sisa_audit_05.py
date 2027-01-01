#!/usr/bin/env python3
"""Uji sisa audit E7, E30, D2, D3, E16 (05-video-creator). Exit 0/1/3."""
import os
import pathlib
import sys
import tempfile
import zipfile

SKILL = pathlib.Path(__file__).resolve().parents[3]
SCENE = SKILL / "05-video-creator/scene/creator/scripts"
sys.path.insert(0, str(SCENE))
sys.path.insert(0, str(SKILL / "05-video-creator/motion/creator/scripts"))


def main():
    try:
        import engine
        import frame_beat
        import render_blok
    except ImportError as e:
        print("NOT MEASURED:", e)
        return 3
    with tempfile.TemporaryDirectory() as t:
        td = pathlib.Path(t)
        # E30: impor tidak membuat folder
        os.environ["MAP_OUT"] = str(td / "keluar")
        import importlib
        importlib.reload(engine)
        assert not (td / "keluar").exists()
        # E7: tile ditulis atomik, tanpa sisa .part
        import io
        import urllib.request
        asli = urllib.request.urlopen
        urllib.request.urlopen = lambda *a, **k: io.BytesIO(b"\x89PNG\r\n\x1a\nx")
        try:
            engine.TILES = str(td)
            p = engine.fetch_tile(1, 0, 0)
        finally:
            urllib.request.urlopen = asli
        assert os.listdir(os.path.dirname(p)) == ["0.png"]
    return 0


def sisa():
    import engine
    import frame_beat
    import render_blok
    sys.path.append(str(SKILL / "03-raw-asset/environment/creator/scripts"))
    import river_route
    asli = river_route._muat
    river_route._muat = lambda d: [("Tigris", "g1"), (None, "g2")]
    try:
        engine.DATA = "x"
        assert engine.load_rivers(["Tigris"]) == [("Tigris", "g1")]
        import landscape
        landscape._RIV = None
        assert landscape._rivers("x") == ["g1", "g2"]
    finally:
        river_route._muat = asli
    # D2: data/modul hilang = AsetBeatBelumAda, bukan crash mentah
    sys.modules["api_world"] = None
    try:
        frame_beat._tempat("baghdad")
        raise AssertionError("harus ditolak")
    except frame_beat.AsetBeatBelumAda:
        pass
    finally:
        del sys.modules["api_world"]
    # E16: tanggal sama, 0.x lawan 1.x = ditolak
    P = pathlib.Path
    render_blok.tolak_ambigu(P("20261231-a-v1.0.0.json"),
                             P("20261231-a-v1.6.0.json"))
    try:
        render_blok.tolak_ambigu(P("20261231-a-v0.1.0.json"),
                                 P("20261231-a-v1.6.0.json"))
        raise AssertionError("harus ditolak")
    except ValueError:
        pass
    return 0


if __name__ == "__main__":
    kode = main()
    if not kode:
        kode = sisa()
        print("lulus: test_sisa_audit_05")
    sys.exit(kode)
