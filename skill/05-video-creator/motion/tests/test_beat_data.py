#!/usr/bin/env python3
"""R-04: beat data (kartu tokoh, scroll, lembar, quote) sampai jadi
gambar lewat adapter dan renderer sah; yang kurang ditolak dengan nama."""
import json
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(HERE, "..", "creator", "scripts")
sys.path[:0] = [HERE, S]
import plan_ke_beat as pb  # noqa: E402
import render_frame_peta as R  # noqa: E402
import data_pakai as D  # noqa: E402

RAW = os.path.normpath(os.path.join(HERE, "../../../03-raw-asset"))

# Entri uji yang lengkap: catatan kerja, sha256, dan lisensi wajib ada.
LENGKAP = {"sha256": "0" * 64, "licence": "own code", "source": "tes",
           "catatan_kerja": dict(
               dict.fromkeys(("siapa", "diminta", "alat", "cara",
                              "diperiksa"), "fixture tes"),
               tanggal="2026-12-29", versi_repo="0000000")}


def aset(d):
    """MANIFEST uji: kartu, still scroll, lembar buatan + aset repo."""
    k = np.zeros((2400, 720, 3), np.uint8)
    k[..., 0] = np.linspace(0, 255, 2400)[:, None]
    Image.fromarray(k).save(os.path.join(d, "kartu.png"))
    s = Image.new("RGBA", (2048, 1152))
    s.paste((120, 90, 60, 255), (150, 200, 900, 950))
    s.save(os.path.join(d, "still.png"))
    Image.new("RGB", (1920, 1080), (9, 99, 199)).save(
        os.path.join(d, "lembar.png"))
    man = [dict(LENGKAP, name=n, status="UJI", status_kunci="UJI")
           for n in ("kartu.png", "still.png", "lembar.png")]
    p = os.path.join(d, "MANIFEST.json")
    json.dump(man, open(p, "w", encoding="utf-8"))
    return pb.load_assets([p] + [os.path.join(
        RAW, x, "result/MANIFEST.json")
        for x in ("data-sheets", "rel-timeline")])


def beat(kode, varian, **k):
    b = {"kode": kode, "peran": "data", "baris": [kode], "vo": "x",
         "kartu": dict(k.pop("kartu", {}), varian=varian),
         "durasi_detik": 2.0}
    b.update(k)
    return b


KEPALA = {"episode": 3, "fps": 24, "jalur_renderer":
          "render_frame_peta.py", "subtitle_dibakar_di": "07-assembly",
          "subtitle_terbakar": False, "mode_uji": True,
          "status_kunci": {"mask": "TEST", "banner": "UJI"}}
BEATS = [
    beat("D-1", "tokoh-a", kartu_ref="kartu.png", tokoh_id="siapa-saja"),
    beat("D-2", "scroll", teks_layar=["Any two words here"],
         kartu={"border": "r2c4", "still_ref": "still.png",
                "deskripsi": {"teks": "Extra.", "sumber": ["uji"]}}),
    beat("D-3", "tree", aset_ref="lembar.png"),
    beat("D-4", "quote", durasi_detik=10.0, kutipan={
        "teks": "They came.", "sumber": "Someone, a book, p. 1",
        "hening_detik": 3.0})]
KURANG = [
    (beat("K-1", "tokoh-a", tokoh_id="x"), "kartu_ref tokoh 'x'"),
    (beat("K-2", "scroll", teks_layar=["a"],
          kartu={"border": "r1c1"}), "still_ref"),
    (beat("K-3", "scroll", teks_layar=["a"],
          kartu={"border": "r1c2", "still_ref": "still.png"}),
     "border scroll"),
    (beat("K-7", "tokoh-a", kartu_ref="kartu.png", tokoh_id="x",
          kartu={"model": "kartu-di-peta"}), "di beat peta"),
    (beat("K-4", "t3"), "belum punya render"),
    (beat("K-5", "quote", kutipan={"teks": "a", "sumber": "b"}),
     "durasi quote"),
    (beat("K-6", "quote", durasi_detik=7.0, kutipan={"teks": "a"}),
     "kutipan.sumber")]


def tes_empat_jenis_jadi_gambar():
    with tempfile.TemporaryDirectory() as d:
        a = aset(d)
        beats, rep = pb.konversi(dict(KEPALA, beats=BEATS), None, a,
                                 mode="uji")
        assert not rep["ditolak"] and not rep["unmapped"], rep
        assert [b["data"]["jenis"] for b in beats] == [
            "tokoh", "scroll", "lembar", "quote"]
        m = {b["kode"]: D.Data(b["data"], lambda p: Image.open(p))
             for b in beats}
        f = [np.asarray(m["D-1"].frame_pada(t)).astype(int)
             for t in (0, 1.0, 1.9)]
        # layar turun: isi kartu di titik tetap makin ke bawah kartu
        assert f[0][500, 960, 0] < f[1][500, 960, 0] < f[2][500, 960, 0]
        assert abs(f[0][500, 60] - f[2][500, 60]).max() == 0  # latar
        s = np.asarray(m["D-2"].frame_pada(0)).astype(int)
        x0, y0, x1, y1 = [round(v * 1920 / 2048) for v in Image.open(
            beats[1]["data"]["lapis"]["border"]).convert("RGBA")
            .getchannel("A").getbbox()]
        n, t = round(0.14 * (x1 - x0)), round(0.3 * (y1 - y0))
        gelap = np.argwhere(
            s[y0 + t:y1 - t, x0 + n:x1 - n].sum(2) < 260)
        assert len(gelap) > 500                          # teks tergambar
        tengah = (gelap[:, 1].min() + gelap[:, 1].max()) / 2 + n
        assert abs(tengah - (x1 - x0) / 2) < 6           # di tengah border
        q0, q1 = (np.asarray(m["D-4"].frame_pada(t)).astype(int)
                  for t in (2.9, 3.1))
        assert abs(q0 - q1).max() > 100


def tes_yang_kurang_disebut():
    with tempfile.TemporaryDirectory() as d:
        a = aset(d)
        for b, pesan in KURANG:
            _b, rep = pb.konversi(dict(KEPALA, beats=[b]), None, a,
                                  mode="uji")
            assert not _b and pesan in rep["ditolak"][0], (pesan, rep)
            if "border scroll" not in pesan:
                assert D.kurang_data(b), b["kode"]


def tes_mode_final_menolak_uji():
    with tempfile.TemporaryDirectory() as d:
        b, rep = pb.konversi(dict(KEPALA, beats=BEATS[:1],
                                  mode_uji=False), None, aset(d),
                             mode="final")
        assert not b and rep["ditolak"]


def tes_label_ai_dan_aset_akan_diganti():
    """Gambar AI tanpa tulisan dicap renderer; label salah dan
    bingkai bertanda akan_diganti: uji tertahan, final ditolak."""
    lab = {"teks": "AI generated", "kotak": [550, 2350, 700, 2380]}
    for f, extra, pesan in (
            (0, {"licence": "AI generated (project)"}, None),
            (0, {"gambar_ai": True, "label_ai": dict(lab, teks="AI")},
             "label_ai.teks"),
            (0, {"gambar_ai": True, "label_ai": lab}, None),
            (1, {"akan_diganti": "bingkai akan diganti"},
             "akan diganti")):
        with tempfile.TemporaryDirectory() as d:
            a = aset(d)
            for ref in ("kartu.png", "still.png"):
                a[ref][0].update(extra, status="LOCKED uji")
            ada, rep = pb.konversi(dict(KEPALA, beats=[BEATS[f]]), None,
                                   a, mode="uji")
            assert ada and (pesan is None) == (
                not any(pesan in h for h in rep["held"])
                if pesan else True), rep["held"]
            ada, rep = pb.konversi(dict(
                KEPALA, beats=[BEATS[f]], mode_uji=False), None, a,
                mode="final")
            if f == 0 and pesan is None:
                cap = ada[0]["data"]["label_ai"]
                assert cap == (lab if "label_ai" in extra
                               else {"cap": True}), cap
            if pesan:
                assert not ada and any(
                    pesan in x for x in rep["ditolak"]), rep


def tes_mp4_dan_fase_jeda():
    with tempfile.TemporaryDirectory() as d:
        beats, _ = pb.konversi(dict(KEPALA, beats=BEATS[3:]), None,
                               aset(d), mode="uji")
        json.dump(beats[0], open(os.path.join(d, "b.json"), "w", encoding="utf-8"))
        out = os.path.join(d, "q.mp4")
        r = subprocess.run([sys.executable, "-X", "utf8", os.path.join(
            S, "render_frame_peta.py"), "--beat", os.path.join(
                d, "b.json"), "--out", out], capture_output=True,
            text=True, encoding="utf-8")
        assert r.returncode == 0, r.stderr
        k = json.load(open(out[:-4] + ".deklarasi.json", encoding="utf-8"))
        assert [(f["jenis"], f["mulai_detik"], f["selesai_detik"])
                for f in k["fase_jeda"]] == [
            ("silence", 0.0, 3.0), ("quote", 3.0, 10.0)]
        assert os.path.getsize(out) > 1000


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    gagal = 0
    for n, f in sorted(globals().copy().items()):
        if n.startswith("tes_"):
            try:
                f()
                print("[PASS]", n)
            except Exception as e:  # noqa: BLE001
                gagal += 1
                import traceback
                print("[FAIL]", n, type(e).__name__, str(e)[:400],
                      traceback.format_exc().splitlines()[-4:-1])
    print("FAILURES", gagal)
    sys.exit(1 if gagal else 0)
