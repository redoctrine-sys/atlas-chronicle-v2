#!/usr/bin/env python3
"""Gate 08 beat lengkap: inventaris/SFX hilang di adapter (6 temuan
bukti prolog 2026-12-28) wajib FAIL."""
import contextlib
import io
import json
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]
                       / "review-qc/scripts"))
from gate_beat_gabungan import periksa, tak_diukur  # noqa: E402
from gate_beat_gabungan import main as utama  # noqa: E402


def main():
    cue = {"cue": "zoom-peta", "detik": 0.65, "file": "audio/sfx.wav"}
    plan = {"kode": "P-02", "sfx": {"terpasang": True,
                                    "direncanakan": [cue]},
            "inventaris_aset": {"environment": {"status": "dipakai",
                                                "ref": "x"}}}
    lama = {"kode": "P-02"}
    pesan = " ".join(m for _g, m in periksa(plan, lama))
    assert "tidak dibawa adapter" in pesan
    assert "tanpa inventaris_aset" in pesan and "tanpa sfx" in pesan
    baru = dict(lama, sfx=plan["sfx"],
                inventaris_aset=plan["inventaris_aset"])
    pesan = " ".join(m for _g, m in periksa(
        plan, baru, {"cue_sfx": []}))  # cue dikarang
    assert "tidak ada di deklarasi render" in pesan
    # tanpa deklarasi render = TIDAK DIUKUR, bukan dilewati diam-diam
    assert tak_diukur(plan, None) and tak_diukur(plan, {})
    assert tak_diukur(plan, {"cue_sfx": []}) is None
    with tempfile.TemporaryDirectory() as d:
        p = pathlib.Path(d)
        (p / "plan.json").write_text(json.dumps({"beats": [{"kode": "X"}]}), encoding="utf-8", newline="\n")
        (p / "beat.json").write_text(json.dumps({"beats": [{"kode": "X"}]}), encoding="utf-8", newline="\n")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = utama(["--plan", str(p / "plan.json"),
                        "--beat", str(p / "beat.json")])
        assert "TIDAK DIUKUR X" in out.getvalue() and rc != 0, out.getvalue()
        # beat plan yang tidak diberikan juga bukan lulus (R-41)
        (p / "plan.json").write_text(json.dumps(
            {"beats": [{"kode": "X"}, {"kode": "Y"}]}), encoding="utf-8", newline="\n")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            utama(["--plan", str(p / "plan.json"),
                   "--beat", str(p / "beat.json")])
        assert "TIDAK DIUKUR Y" in out.getvalue(), out.getvalue()
    print("PASS test_gate_beat_gabungan")


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
