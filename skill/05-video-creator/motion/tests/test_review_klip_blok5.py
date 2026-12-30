#!/usr/bin/env python3
"""Lima catatan review klip blok 5 (2026-12-29): layar beku, kotak
tahun di atas judul, tulisan AI, wilayah sesudah jatuh, dan sungai yang
ditunjuk narasi. Tanpa aset LFS kecuali font pelat."""
import copy
import os
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(HERE, "..", "creator", "scripts"))
import plan_ke_beat as pb  # noqa: E402
import render_frame_peta as r  # noqa: E402

model, still, rel, fakta = (sys.modules[n] for n in (
    "model_30s", "still_pakai", "rel_blok", "fakta_peta"))


def tes_layar_beku():
    ukur = r.LayarBeku()
    diam = np.zeros((1080, 1920, 3), np.uint8)
    for i in range(48):
        ukur(diam)
    assert ukur.detik == 2.0
    ukur(diam + 40)
    assert ukur.detik == 2.0
    maks = model.LAYAR_BEKU_MAKS_DETIK
    assert model.cek_layar_beku(maks) == []
    assert "tidak berubah" in model.cek_layar_beku(maks + .1, "X")[0]
    b = {"durasi_detik": 9, "zoom": {"mulai_detik": .6,
                                     "durasi_detik": 2.4}}
    assert model.jeda_beku_rencana(b, lambda k: None) == 6.0
    b["sungai_sorot"] = [{"sungai": "Tigris", "kata_pemicu": "water"}]
    assert model.jeda_beku_rencana(b, lambda k: 5.0) == 2.5


def tes_still_bergerak_dan_label_tetap():
    acak = np.random.default_rng(1).integers(0, 255, (1080, 1920, 3))
    im = Image.fromarray(acak.astype(np.uint8)).resize((480, 270)).resize(
        (1920, 1080))
    capan, kotak = still.cap_label(im)
    assert still.label_di_gambar(capan, kotak) == []
    assert still.cek_label_layar(kotak) == []
    persen = model.WAJIB["still_kenburns_persen"]
    awal = still.perbesar(capan, 0, persen, kotak)
    akhir = still.perbesar(capan, 1, persen, kotak)
    assert np.array_equal(np.asarray(awal), np.asarray(capan))
    a, b = (np.asarray(x.crop(tuple(kotak))) for x in (capan, akhir))
    assert np.array_equal(a, b), "pelat bergeser"
    assert np.abs(np.asarray(akhir, int) - np.asarray(capan)).mean() > 5
    # titik tengah tetap, tepi terdorong keluar 2%
    g = Image.new("L", (1920, 1080))
    g.paste(255, (100, 500, 110, 580))
    x = np.nonzero(np.asarray(still.perbesar(g, 1, 4))[540] > 128)[0]
    assert abs(x.mean() - (960 + (104.5 - 960) * 1.04)) < 1, x


def tes_kotak_tahun_sesudah_judul():
    fase = [{"nama": "rel-timeline", "durasi_detik": 1.3},
            {"nama": "match-zoom-tile-blok", "durasi_detik": 3.2},
            {"nama": "buka-still-landscape", "durasi_detik": 1.0},
            {"nama": "still-layar-penuh", "durasi_detik": 2.0}]
    assert rel.detik_chip(fase) == 4.5


def tes_wilayah_sesudah_jatuh():
    b = {"tahun_layar": 1258, "mask_ref": [
        {"negara": "mongol", "tahun": 1258}]}
    assert "tanggal_cerita" in fakta.cek_kekuasaan(b)[1][0]
    b["tanggal_cerita"] = "1258-01"
    assert fakta.cek_kekuasaan(b) == ([], [])
    b["tanggal_cerita"] = "1258-03"
    assert "belum memuat Baghdad" in fakta.cek_kekuasaan(b)[0][0]
    c = copy.deepcopy(b)
    c["mask_ref"][0]["gabung"] = [{"negara": "abbasid", "tahun": 1258}]
    assert fakta.cek_kekuasaan(c) == ([], [])
    c["tanggal_cerita"] = "1258-01"
    assert "padahal baru jatuh" in fakta.cek_kekuasaan(c)[0][0]
    d = {"tahun_layar": 1259, "mask_ref": [
        {"negara": "abbasid", "tahun": 1258}]}
    assert "sudah jatuh" in fakta.cek_kekuasaan(d)[0][0]
    d.update(tahun_layar=1258, tanggal_cerita="1258-02-10")
    assert fakta.cek_kekuasaan(d) == ([], [])


def tes_sungai_ditunjuk_narasi():
    a = object.__new__(pb.Adapter)
    a.report, a.vo_units = {"warnings": []}, {}
    lab = [{"kelas": "sungai", "teks": "Tigris R."}]
    b = {"data_blok": {"label_alam": True}, "vo": "It was water.",
         "durasi_detik": 6, "sungai_sorot": [
             {"sungai": "Tigris", "kata_pemicu": "water"}]}
    s = a._sungai_sorot("x", b, lab)
    assert [x["nama"] for x in s] == ["Tigris"]
    assert 3 < s[0]["mulai_detik"] < 4
    # kartu subtitle lebih tepat daripada panjang beat
    b["subtitle_kartu"] = [{"teks": "It was water.", "mulai_detik": 1,
                            "selesai_detik": 2.3}]
    assert a.disebut_vo("x", b, "water") == (1.7, True)
    b["durasi_detik"] = 3  # 1,7 + 1,5 + tahan 0,7 tidak muat
    try:
        a._sungai_sorot("x", b, lab)
    except pb.TolakBeat as e:
        assert "tidak sempat" in str(e)
    else:
        raise AssertionError
    # nyala padam di kata yang membantah, dan harus sempat terlihat
    b.update(durasi_detik=9, vo="It was water. No writer says so.",
             sungai_padam=[{"sungai": "Tigris", "kata_pemicu": "writer"}])
    b["subtitle_kartu"].append({"teks": "No writer says so.",
                                "mulai_detik": 5, "selesai_detik": 8})
    s = a._sungai_sorot("x", b, lab)[0]
    assert s["padam_detik"] > s["mulai_detik"] + 2 and s["padam_durasi"]
    for ubah in ({"kata_pemicu": "water"}, {"sungai": "Euphrates"}):
        try:
            a._sungai_sorot("x", dict(b, sungai_padam=[
                dict(b["sungai_padam"][0], **ubah)]), lab)
        except pb.TolakBeat as e:
            assert "sungai_padam" in str(e)
        else:
            raise AssertionError(ubah)
    b.pop("sungai_padam")
    b["sungai_sorot"][0]["sungai"] = "Euphrates"
    try:
        a._sungai_sorot("x", b, lab)
    except pb.TolakBeat as e:
        assert "tidak berlabel" in str(e)
    else:
        raise AssertionError


def tes_waktu_kata_dari_jeda():
    """Kartu dan sorot mengikuti jeda rekaman, bukan jumlah huruf."""
    import math
    import struct
    import tempfile
    import wave
    from pathlib import Path
    akar = Path(__file__).resolve().parents[4] / "skill"
    sys.path.insert(0, str(akar / "02-voice-over/vo-production/creator"
                           "/scripts"))
    sys.path.insert(0, str(akar / "04-shot-plan/story-and-shots"
                           "/review-qc/scripts"))
    import vo_manifest as vm
    import shotplan_check as sc
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "x.wav")
        with wave.open(f, "wb") as w:  # suara 1 s, diam 2 s, suara 1 s
            w.setparams((1, 2, 8000, 0, "NONE", ""))
            for bunyi, detik in ((1, 1), (0, 2), (1, 1)):
                w.writeframes(b"".join(struct.pack(
                    "<h", int(bunyi * 9000 * math.sin(i)))
                    for i in range(8000 * detik)))
        kata = vm.kata_dari_jeda(f, "The river stopped. Then it rose.")
    t = {k["kata"]: k["mulai_s"] for k in kata}
    assert abs(t["Then"] - 3.0) < 0.03 and t["stopped."] < 1.0, t
    kartu = [{"teks": "The river stopped.", "mulai_detik": 0.3,
              "selesai_detik": 2.6},
             {"teks": "Then it rose.", "mulai_detik": 2.6,
              "selesai_detik": 4.3}]
    b = {"kode": "x", "baris": ["L"], "subtitle_kartu": kartu}

    def gate(k):
        f, w, h = [], [], []
        sc.check_waktu_subtitle(b, {"L": k}, "render", f, w, h)
        return f, h
    f, _h = gate(kata)
    assert len(f) == 1 and "suaranya 3.3" in f[0], f
    kartu[0]["selesai_detik"] = kartu[1]["mulai_detik"] = \
        vm.waktu_kartu(kartu, kata)[1][0]
    assert gate(kata) == ([], [])
    assert "belum punya waktu kata" in gate(None)[1][0]
    a = object.__new__(pb.Adapter)
    a.report, a.vo_units = {"warnings": []}, {"L": {"kata_ts": kata}}
    assert a.disebut_vo("x", b, "Then")[0] == kartu[1]["mulai_detik"]


def tes_banner_ikut_padam():
    import grammar_temporal_30s as g
    area = {"negara": "abbasid", "disebut_vo_detik": 0,
            "hilang_setelah_detik": 2, "padam_di_kata": "surrendered"}
    mulai = g.timing_wash(area, 0.0)["hilang_mulai_detik"]
    lab = {"banner_nama": {"party": "abbasid"}}
    assert g.sisa_banner([area], lab, mulai, 0.0) == 1
    assert g.sisa_banner([area], lab, mulai + 1, 0.0) == 0
    lain = {"banner_nama": {"party": "mongol"}}
    assert g.sisa_banner([area], lain, mulai + 1, 0.0) == 1
    area.pop("padam_di_kata")
    assert g.sisa_banner([area], lab, mulai + 1, 0.0) == 1


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    for nama, f in list(globals().items()):
        if nama.startswith("tes_"):
            f()
            print("PASS", nama)
