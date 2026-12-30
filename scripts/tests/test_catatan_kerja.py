#!/usr/bin/env python3
"""Siapa pun yang mengerjakan, langkahnya tercatat (Skipper 2026-12-29).

1. Semua hasil kerja di repo punya catatan atau ada sebelum aturan ini.
2. Pemeriksanya menolak catatan yang hilang, kosong, atau dikarang asal.
"""
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import types

AKAR = pathlib.Path(__file__).resolve().parents[2]
RAW = AKAR / "skill/03-raw-asset"
MOTION = AKAR / "skill/05-video-creator/motion/creator/scripts"
sys.path[:0] = [str(RAW), str(MOTION)]
import asset_manifest as A  # noqa: E402

BAIK = {"siapa": "Muse", "tanggal": "2026-12-29 15:38 WIB",
        "diminta": "still pasar", "alat": "alat gambar X versi 2",
        "cara": "prompt utuh ...", "versi_repo": "2c0b92d",
        "diperiksa": "Claude, dilihat per detik di klip"}
JUMLAH_LAMA = 3068      # isi aset-sebelum-catatan.txt; hanya boleh turun


def entri(**k):
    return dict({"name": "a.png", "sha256": "f" * 64, "source": "x",
                 "licence": "own code", "status": "UJI",
                 "catatan_kerja": dict(BAIK)}, **k)


def ditolak(e, potongan):
    galat = A.kurang_entri(e)
    assert any(potongan in g for g in galat), (potongan, galat)


def tes_repo():
    galat, ada, lama, _ = A.cek_catatan()
    assert not galat, "\n".join(galat)
    assert ada and lama
    n = len(A.sebelum_catatan())
    assert n <= JUMLAH_LAMA, (
        "aset-sebelum-catatan.txt bertambah (%d > %d): aset baru dicatat, "
        "bukan ditambahkan ke daftar itu" % (n, JUMLAH_LAMA))


def tes_ditolak():
    assert A.kurang_entri(entri()) == []
    ditolak(entri(catatan_kerja=None), "catatan_kerja tidak ada")
    for k in A.CATATAN:
        for isi in ("", "  ", None, "ISI", "<isi di sini>",
                    "tidak diketahui", "Tidak diketahui: -"):
            ditolak(entri(catatan_kerja=dict(BAIK, **{k: isi})),
                    "catatan_kerja." + k)
        jujur = dict(BAIK, **{k: "tidak diketahui: tidak diserahkan"})
        assert A.kurang_catatan(jujur) == [], k
    ditolak(entri(catatan_kerja=dict(BAIK, tanggal="kemarin")), "tanggal")
    ditolak(entri(catatan_kerja=dict(BAIK, versi_repo="terbaru")),
            "versi_repo")
    for k in ("sha256", "licence", "source", "status", "name"):
        ditolak(entri(**{k: ""}), k)
    # aset lama lolos; berkasnya diganti = wajib dicatat
    tua = sorted(A.sebelum_catatan())[0]
    assert A.kurang_entri({"name": "x", "sha256": tua + "0" * 52}) == []


def tes_repo_rusak():
    """Berkas dan entri baru tanpa catatan ditemukan di tempatnya."""
    with tempfile.TemporaryDirectory() as d:
        r = pathlib.Path(d, "skill/03-raw-asset/still/result")
        (r / "still").mkdir(parents=True)
        (r / "still/a.png").write_bytes(b"gambar")
        (r / "MANIFEST.json").write_text("[]", encoding="utf-8", newline="\n")
        galat = A.cek_catatan(d)[0]
        assert len(galat) == 1 and "tidak ada di MANIFEST" in galat[0]

        def daftar(*tambah):
            return subprocess.run(
                [sys.executable, "-X", "utf8", str(RAW / "asset_manifest.py"),
                 "--daftar", str(r / "still/a.png"), "--manifest",
                 str(r / "MANIFEST.json"), "--siapa", "Muse",
                 "--diminta", "still pasar", "--alat", "alat X",
                 "--versi-repo", "2c0b92d", "--source", "Muse",
                 "--licence", "AI generated (project)", "--status",
                 "UJI: belum divonis", "--gambar-ai", *tambah],
                capture_output=True, text=True, encoding="utf-8")
        x = daftar("--diperiksa", "Claude, dilihat")
        assert x.returncode == 1 and "cara kosong" in x.stdout, x
        assert json.loads((r / "MANIFEST.json").read_text(encoding="utf-8")) == []
        (pathlib.Path(d) / "prompt.txt").write_text(
            "A market at dawn.\nNo text.", encoding="utf-8", newline="\n")
        x = daftar("--diperiksa", "Claude, dilihat", "--cara-berkas",
                   str(pathlib.Path(d) / "prompt.txt"))
        assert x.returncode == 0, x
        e = json.loads((r / "MANIFEST.json").read_text(encoding="utf-8"))[0]
        assert e["name"] == "still/a.png" and e["gambar_ai"] is True
        assert e["catatan_kerja"]["cara"] == "A market at dawn.\nNo text."
        assert A.cek_catatan(d)[:2] == ([], 1)
        # calon gambar di shot plan ikut diperiksa
        p = pathlib.Path(d, "skill/04-shot-plan/story-and-shots/result/"
                            "shot-manifest")
        p.mkdir(parents=True)
        (p / "a.json").write_text(json.dumps({"beats": [
            {"celah_aset": {"calon": [entri(catatan_kerja=None)]}}]}), encoding="utf-8", newline="\n")
        assert "catatan_kerja tidak ada" in A.cek_catatan(d)[0][0]


def tes_adapter():
    """Uji: tertahan dan disebut. Final: beatnya ditolak."""
    import plan_ke_beat as pb
    kosong = {"id": "x", "path": "/x.png", "sha256": "e" * 64,
              "licence_status": "own-code", "status": "LOCKED"}
    for mode in ("uji", "final"):
        ad = pb.Adapter({}, {}, {"x": (kosong, AKAR)}, mode=mode)
        try:
            ad.resolve("B1", "still", "x")
            assert mode == "uji"
        except pb.TolakBeat as e:
            assert mode == "final" and "tanpa catatan kerja" in str(e)
        assert "tanpa catatan kerja" in ad.report["held"][0]
        baik = dict(kosong, catatan_kerja=BAIK)
        ad = pb.Adapter({}, {}, {"x": (baik, AKAR)}, mode=mode)
        ad.resolve("B1", "still", "x")
        assert ad.report["held"] == []


def tes_catatan_render():
    import render_blok as rb
    with tempfile.TemporaryDirectory() as d:
        d = pathlib.Path(d)
        (d / "seg").mkdir()
        (d / "seg/B1-01.mp4").write_bytes(b"video")
        (d / "plan.json").write_text("{}", encoding="utf-8", newline="\n")
        ep = types.SimpleNamespace(kerja=d, sha="ab", plan={
            1: (d / "plan.json", {})})
        for oleh in ("Muse", ""):
            rb.catat_render(types.SimpleNamespace(oleh=oleh, mode="uji"),
                            ep, [(1, None)],
                            {"B1-01": "jadi", "B1-02": "GAGAL x"}, 0,
                            ["--blok", "1", "--kerja", "a b"],
                            ("abc123", []))
        c = json.loads((d / "catatan-render.json").read_text("utf-8"))
        assert len(c) == 2 and c[0]["siapa"] == "Muse"
        assert c[1]["siapa"].startswith("tidak diketahui")
        assert c[0]["cara"].endswith("render_blok.py --blok 1 --kerja 'a b'")
        assert c[0]["segmen"]["B1-01"]["sha256"] == rb.sha(
            d / "seg/B1-01.mp4")
        assert c[0]["versi_repo"] == "abc123" and c[0]["dari_folder"]
        assert c[0]["segmen"]["B1-02"] == {"status": "GAGAL x"}


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    os.environ.setdefault("PYTHONUTF8", "1")
    for n, f in list(globals().items()):
        if n.startswith("tes_"):
            f()
            print("[PASS]", n)
