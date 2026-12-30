#!/usr/bin/env python3
"""tulis_segments.py: dua klip uji + deklarasi -> manifest lolos
manifest_check; PNG (juga PNG diganti nama .mp4) ditolak jelas
(review Opus T5/K2). Exit 3 bila ffmpeg absen (NOT MEASURED)."""
import json
import pathlib
import shutil
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from test_assembly_ep2 import run, write_tree  # noqa: E402

TULIS = "creator/scripts/tulis_segments.py"


def main():
    if not shutil.which("ffmpeg"):
        print("NOT MEASURED: ffmpeg absen")
        return 3
    with tempfile.TemporaryDirectory() as tmp:
        td = pathlib.Path(tmp)
        write_tree(td)
        man = json.loads((td / "assembly-manifest.json").read_text(encoding="utf-8")) \
            if (td / "assembly-manifest.json").exists() else None
        assert man, "fixture tanpa manifest.json"
        lama = man.pop("segments")
        (td / "tanpa.json").write_text(json.dumps(man), encoding="utf-8", newline="\n")
        rc, out = run(TULIS, "--manifest", str(td / "tanpa.json"),
                      "--segmen", str(td / "seg/B01.mp4"),
                      "--segmen", str(td / "seg/B02.mp4"),
                      "--out", str(td / "baru.json"))
        assert rc == 0, out
        baru = json.loads((td / "baru.json").read_text(encoding="utf-8"))["segments"]
        for a, b in zip(lama, baru):
            for k in ("sha256", "frames", "durasi_s", "onset_s",
                      "width", "height", "fps"):
                assert a[k] == b[k], (k, a[k], b[k])
            assert b["status"] == "UJI"
        rc, out = run("review-qc/scripts/manifest_check.py",
                      "--manifest", str(td / "baru.json"),
                      "--script", str(td / "script.md"),
                      "--vo-manifest", str(td / "vo-manifest.json"))
        assert rc == 0, out
        # R-25: pembuka rel_blok dari deklarasi render menggantikan
        # rel_in; tanpa bukti render, atau di detik lain, tetap FAIL
        def cek(ubah_dek, onset=None):
            m = json.loads((td / "baru.json").read_text(encoding="utf-8"))
            blok = [b for a in m["acts"] for b in a["blocks"]][1]
            blok.pop("rel_in")
            seg = next(s for s in m["segments"]
                       if abs(s["onset_s"] - blok["onset_s"]) < 0.05)
            d = json.loads((td / seg["deklarasi"]).read_text(encoding="utf-8"))
            d.update(ubah_dek(blok["id"]))
            (td / "seg/R.deklarasi.json").write_text(json.dumps(d), encoding="utf-8", newline="\n")
            seg["deklarasi"] = "seg/R.deklarasi.json"
            seg.pop("deklarasi_sha256", None)
            if onset is not None:
                blok["onset_s"] += onset
            (td / "r.json").write_text(json.dumps(m), encoding="utf-8", newline="\n")
            return run("review-qc/scripts/manifest_check.py",
                       "--manifest", str(td / "r.json"),
                       "--script", str(td / "script.md"),
                       "--vo-manifest", str(td / "vo-manifest.json"))
        urut = ["rel-timeline", "match-zoom-tile-blok",
                "buka-still-landscape", "still-layar-penuh",
                "world-non-wash"]
        rc, out = cek(lambda b: {"blok": b, "urutan_blok": urut})
        assert rc == 0, out
        rc, out = cek(lambda b: {})
        assert rc == 1 and "rel_in missing" in out, out
        rc, out = cek(lambda b: {"blok": "B99", "urutan_blok": urut})
        assert rc == 1 and "rel_in missing" in out, out
        rc, out = cek(lambda b: {"blok": b, "urutan_blok": urut[:2]})
        assert rc == 1 and "rel_in missing" in out, out
        rc, out = cek(lambda b: {"blok": b, "urutan_blok": urut}, 0.2)
        assert rc == 1 and "bukan di awal blok" in out, out
        # label AI: di deskripsi dan kartu kredit bila ada still
        # generatif, tidak digambar di frame
        def label(ubah_dek, *teks):
            m = json.loads((td / "baru.json").read_text(encoding="utf-8"))
            seg = m["segments"][0]
            d = json.loads((td / seg["deklarasi"]).read_text(encoding="utf-8"))
            d.update(ubah_dek)
            (td / "seg/A.deklarasi.json").write_text(json.dumps(d), encoding="utf-8", newline="\n")
            seg["deklarasi"] = "seg/A.deklarasi.json"
            seg.pop("deklarasi_sha256", None)
            for nama, isi in zip(("d.txt", "k.txt"), teks):
                (td / nama).write_text(isi, encoding="utf-8", newline="\n")
            m.setdefault("audio", {}).update(
                description="d.txt", credit_card="k.txt")
            (td / "a.json").write_text(json.dumps(m), encoding="utf-8", newline="\n")
            return run("review-qc/scripts/manifest_check.py",
                       "--manifest", str(td / "a.json"),
                       "--script", str(td / "script.md"),
                       "--vo-manifest", str(td / "vo-manifest.json"))[1]
        still, ai = {"mode_still": "fullscreen"}, "Images made with AI.\n"
        assert "gambar AI" not in label(still, ai, ai)
        assert "gambar AI" not in label({}, "x\n", "x\n")
        out = label(still, "x\n", ai)
        assert "description tidak menyebut gambar AI" in out \
            and "credit_card tidak menyebut" not in out, out
        # negatif: PNG war/micro, dan PNG yang diganti nama
        (td / "seg/W.png").write_bytes(b"\x89PNG\r\n\x1a\n")
        rc, out = run(TULIS, "--manifest", str(td / "tanpa.json"),
                      "--segmen", str(td / "seg/W.png"),
                      "--out", str(td / "x.json"))
        assert rc == 1 and "PNG war/micro" in out, out
        import subprocess
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi",
                        "-i", "color=s=64x64", "-frames:v", "1",
                        str(td / "seg/G.png")], check=True)
        (td / "seg/G.png").rename(td / "seg/G.mp4")
        (td / "seg/G.deklarasi.json").write_text(
            json.dumps({"subtitle_terbakar": False}), encoding="utf-8", newline="\n")
        rc, out = run(TULIS, "--manifest", str(td / "tanpa.json"),
                      "--segmen", str(td / "seg/G.mp4"),
                      "--out", str(td / "x.json"))
        assert rc == 1 and "FAIL" in out, out
        assert not (td / "x.json").exists()
    print("PASS test_tulis_segments")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
