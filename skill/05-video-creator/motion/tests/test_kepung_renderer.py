#!/usr/bin/env python3
"""Kepung masuk renderer sah (vonis Skipper 2026-12-28
19:26 WIB "Aturan pakainya terapkan ke renderer").

Adapter plan_ke_beat: simbol kepung war -> beat still
kepung[] xy dari lonlat panel + asal_aset; kontinu
ber-kepung ditolak jelas; ford/generik/salah-aset ditolak.
Renderer render_beat_peta: kepung[] digambar layer
troop-banner (di atas pin, di bawah label §1N), validasi
kepung_pakai penuh fail-closed (kontinu, VO tanpa aksi,
aset salah jenis, ford, alpha sudut kotor), deklarasi
memuat kepung[] apa adanya. Aset sintetis alpha bernama
file terkunci persis di tmp (file asli pointer LFS di
worktree sparse; bukti frame UJI memakai file asli)."""
import os
import sys
import tempfile

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(HERE, "..", "creator", "scripts"))
sys.path.insert(0, os.path.join(
    ROOT, "skill", "03-raw-asset", "kepung", "creator",
    "scripts"))
import plan_ke_beat as pb  # noqa: E402
import render_frame_peta as rfp  # noqa: E402
from kepung_pakai import ASET_TERKUNCI  # noqa: E402

VO = ("The army crossed on a bridge of boats, raised an "
      "earthwork, and trebuchets hurled stones.")
SIMBOL = [
    {"jenis": "ponton", "kata_pemicu": "bridge of boats",
     "lonlat": [44.30, 33.35], "tinggi": 90,
     "aset_ref": ASET_TERKUNCI["ponton"]},
    {"jenis": "tanggul", "kata_pemicu": "earthwork",
     "lonlat": [44.36, 33.31], "tinggi": 110,
     "aset_ref": ASET_TERKUNCI["tanggul"]},
    {"jenis": "mesin-kepung", "kata_pemicu": "trebuchets",
     "lonlat": [44.42, 33.27], "tinggi": 130,
     "aset_ref": ASET_TERKUNCI["mesin-kepung"]},
]
PANEL = [{"bbox": [43.9, 32.9, 44.9, 33.7],
          "proyeksi": "mercator", "frame_km": 350}]

# Entri uji yang lengkap: catatan kerja, sha256, dan lisensi wajib ada.
LENGKAP = {"sha256": "0" * 64, "licence": "own code", "source": "tes",
           "catatan_kerja": dict(
               dict.fromkeys(("siapa", "diminta", "alat", "cara",
                              "diperiksa"), "fixture tes"),
               tanggal="2026-12-29", versi_repo="0000000")}


def assets():
    return {ASET_TERKUNCI[j]: (
        dict(LENGKAP, id=ASET_TERKUNCI[j], path=ASET_TERKUNCI[j],
             status="LOCKED fixture tes"), ROOT)
        for j in ASET_TERKUNCI}


def beat_plan(**kw):
    b = {"kode": "UJI-kepung", "peran": "peta", "vo": VO,
         "zoom": {"jenis": "war"}, "simbol": SIMBOL}
    b.update(kw)
    return b


def tolak_adapter(beat, potongan):
    ad = pb.Adapter({}, {}, assets(), mode="final")
    asal = []
    try:
        ad.kepung("UJI-kepung", beat, PANEL, asal)
    except pb.TolakBeat as e:
        assert potongan in str(e), (potongan, e)
    else:
        raise AssertionError("adapter harus menolak: %r" % beat)


def tes_adapter():
    ad = pb.Adapter({}, {}, assets(), mode="final")
    asal = []
    out = ad.kepung("UJI-kepung", beat_plan(), PANEL, asal)
    assert [o["jenis"] for o in out] == [
        "ponton", "tanggul", "mesin-kepung"], out
    for o, s in zip(out, SIMBOL):
        assert o["aset"] == ASET_TERKUNCI[o["jenis"]]
        assert o["aset_ref"] == s["aset_ref"]
        assert o["xy"] == pb.xy_dari_lonlat_panel(
            s["lonlat"][0], s["lonlat"][1], PANEL[0]), o
        assert o["tinggi"] == s["tinggi"]
        assert o["kata_pemicu"] == s["kata_pemicu"]
        assert o["vo"] == VO and o["zoom_jenis"] == "war"
    assert [a["jenis"] for a in asal] == ["kepung"] * 3, asal
    assert all(a["status"] == "locked" for a in asal), asal
    # kontinu ditolak jelas di beat(), bukan hilang diam-diam
    ad = pb.Adapter({}, {}, assets(), mode="final")
    try:
        ad.beat(beat_plan(zoom={"jenis": "kontinu",
                                "gerak": "zoom-in"}))
    except pb.TolakBeat as e:
        assert "kontinu" in str(e) and "war/micro" in str(e), e
    else:
        raise AssertionError("kontinu ber-kepung harus ditolak")
    # ford belum ada asetnya
    tolak_adapter(beat_plan(simbol=[
        {"jenis": "ford", "kata_pemicu": "crossed",
         "lonlat": [44.3, 33.3], "tinggi": 60,
         "skematik": True}]), "BELUM ADA")
    # kata generik crossed saja untuk ponton FAIL
    tolak_adapter(beat_plan(
        vo="Kitbuqa crossed the river.",
        simbol=[dict(SIMBOL[0], kata_pemicu="crossed")]),
        "bukan aksi")
    # aset salah jenis FAIL
    tolak_adapter(beat_plan(simbol=[
        dict(SIMBOL[0], aset_ref=ASET_TERKUNCI["tanggul"])]),
        "bukan file terkunci persis")
    # aset_ref tidak di manifest: tidak dikarang
    tolak_adapter(beat_plan(simbol=[
        dict(SIMBOL[0],
             aset_ref="kepung/" + os.path.basename(
                 ASET_TERKUNCI["ponton"]))]),
        "tidak ada di manifest")


def sintetis(d, jenis, warna, sudut_kotor=False):
    sub = os.path.join(d, jenis)
    os.makedirs(sub, exist_ok=True)
    p = os.path.join(sub, os.path.basename(ASET_TERKUNCI[jenis]))
    im = Image.new("RGBA", (120, 90), (0, 0, 0, 0))
    for x in range(20, 100):
        for y in range(15, 75):
            im.putpixel((x, y), warna + (255,))
    if sudut_kotor:
        im.putpixel((0, 0), warna + (255,))
    im.save(p)
    return p


def tes_renderer():
    with tempfile.TemporaryDirectory() as d:
        Image.new("RGB", (960, 540), (220, 205, 175)).save(
            os.path.join(d, "base.png"))
        warna = {"ponton": (40, 90, 160),
                 "tanggul": (120, 80, 40),
                 "mesin-kepung": (160, 40, 40)}
        kepung = []
        for i, s in enumerate(SIMBOL):
            kepung.append({
                "jenis": s["jenis"],
                "aset": sintetis(d, s["jenis"],
                                 warna[s["jenis"]]),
                "aset_ref": s["aset_ref"],
                "xy": [80 + i * 300, 200],
                "tinggi": s["tinggi"],
                "kata_pemicu": s["kata_pemicu"],
                "vo": VO, "zoom_jenis": "war"})
        # pin sintetis di bawah kepung pertama
        pin = Image.new("RGBA", (60, 60), (0, 200, 0, 255))
        pin.save(os.path.join(d, "pin.png"))
        # Tanpa labels: font terkunci typography tidak ada
        # di worktree sparse; urutan layer dicek dari
        # deklarasi_layer §1N di bawah.
        beat = {"kode": "UJI-kepung", "frame_km": 350,
                "base": "base.png", "areas": [],
                "pin": [{"aset": "pin.png", "xy": [100, 220],
                         "tinggi": 60}],
                "kepung": kepung}
        frame, dek = rfp.render_beat_peta(beat, d)
        assert frame.shape == (540, 960, 3), frame.shape
        # ketiga simbol benar-benar tergambar
        for i, s in enumerate(SIMBOL):
            px = frame[245, 80 + i * 300 + 45]
            assert tuple(px) == warna[s["jenis"]], (s, px)
        # kepung di atas pin (pin hijau tertutup ponton)
        assert tuple(frame[245, 125]) == warna["ponton"]
        # urutan layer §1N: pin-kota < troop-banner < label
        urut = dek["deklarasi_layer"]
        assert urut.index("pin-kota") \
            < urut.index("troop-banner") \
            < urut.index("label"), urut
        # deklarasi kepung apa adanya
        assert dek["kepung"] == kepung, dek["kepung"]

        def tolak(ubah, potongan):
            import copy
            b = copy.deepcopy(beat)
            ubah(b)
            try:
                rfp.render_beat_peta(b, d)
            except ValueError as e:
                assert potongan in str(e), (potongan, e)
            else:
                raise AssertionError(
                    "renderer harus menolak %s" % potongan)

        tolak(lambda b: b["kepung"][0].update(
            zoom_jenis="kontinu"), "war/micro saja")
        tolak(lambda b: b["kepung"][0].update(
            vo="Baghdad was besieged.",
            kata_pemicu="besieged"), "bukan aksi")
        tolak(lambda b: b["kepung"][0].update(
            aset=ASET_TERKUNCI["tanggul"]),
            "bukan file terkunci persis")
        tolak(lambda b: b["kepung"].append(
            {"jenis": "ford", "aset": "x.png",
             "xy": [0, 0], "tinggi": 60,
             "kata_pemicu": "crossed", "vo": VO,
             "zoom_jenis": "war"}), "BELUM ADA")
        kotor = sintetis(d, "ponton", warna["ponton"],
                         sudut_kotor=True)
        tolak(lambda b: b["kepung"][0].update(aset=kotor),
              "alpha sudut tidak bersih")
        # sekuens kontinu ber-kepung ditolak sebelum ffmpeg
        try:
            rfp.render_sekuens_mp4(
                {"sekuens": {"kepung": kepung}}, d,
                os.path.join(d, "x.mp4"))
        except ValueError as e:
            assert "war/micro saja" in str(e), e
        else:
            raise AssertionError("sekuens ber-kepung ditolak")


def main():
    tes_adapter()
    tes_renderer()
    print("PASS test_kepung_renderer: adapter kepung[] + "
          "asal_aset, kontinu/ford/generik/salah-aset "
          "ditolak; renderer gambar troop-banner di atas "
          "pin, deklarasi apa adanya, fail-closed")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
