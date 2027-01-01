#!/usr/bin/env python3
"""Uji sisa audit C12, E20, E22, E29 (07-assembly). Exit 0/1/3."""
import pathlib
import shutil
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parents[1]
SKILL = HERE.parents[1]
sys.path.insert(0, str(HERE / "creator" / "scripts"))
sys.path.insert(0, str(HERE / "review-qc" / "scripts"))
FONT = SKILL / "03-raw-asset/typography/result/font/alegreya/Alegreya.ttf"


def main():
    try:
        import campur_suara as cs
        import manifest_check as mc
        from PIL import ImageFont
        ImageFont.truetype(str(FONT), 20)
    except (ImportError, OSError) as e:
        print("NOT MEASURED:", e)
        return 3
    baca = lambda f: (HERE / f).read_text(encoding="utf-8")
    # C12 / E20
    assert "musik-bgm07" not in baca("creator/scripts/credits.py")
    assert "isinstance(b, str) or b.get" in \
        baca("creator/scripts/susun_manifest.py")
    assert "campur_suara.periksa(" in baca("creator/scripts/assemble_ep2.py")
    with tempfile.TemporaryDirectory() as t:
        td = pathlib.Path(t)
        # E22: laporan basi dibuang; tanpa laporan = tidak terukur
        (td / "laporan-cek.json").write_text('{"gagal": []}', "utf-8")
        asli = cs.subprocess.run
        cs.subprocess.run = lambda *a, **k: None
        try:
            assert cs.periksa(td / "x.mp4", td, td / "p.json") is None
        finally:
            cs.subprocess.run = asli
        # E29: hanya keluarga Alegreya yang diterima
        assert mc.ada_alegreya(td) is False
        (td / "Alegreya.ttf").write_bytes(b"bukan font")
        assert mc.ada_alegreya(td) is False
        shutil.copy(FONT, td / "lain.ttf")
        assert mc.ada_alegreya(td) is True
    print("lulus: test_sisa_audit_07")
    return 0


if __name__ == "__main__":
    sys.exit(main())
