#!/usr/bin/env python3
"""Transisi dua model kartu tokoh: waktu dari VO, letak tanpa menutupi
isi peta, dan tulisan "AI generated" di frame."""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(HERE, "..", "creator", "scripts")
sys.path[:0] = [HERE, S, os.path.join(
    HERE, "..", "..", "..", "07-assembly", "assembly-and-delivery",
    "creator", "scripts")]
import render_frame_peta  # noqa: E402,F401  (memasang jalur modul 03)
import data_pakai as D  # noqa: E402
import kartu_tokoh as K  # noqa: E402
import still_pakai as P  # noqa: E402

TR = {"nama": "Someone Here", "gelar": "a title", "nama_detik": 4.0,
      "vo_selesai_detik": 9.5}
KP = {"nama": "Someone", "nama_detik": 4.5, "kota": "X", "kota_detik": 6.0,
      "vo_selesai_detik": 9.0, "potong": [0, 0.1, 1, 0.5]}


def ditolak(f, *a):
    try:
        f(*a)
    except ValueError as e:
        return str(e)
    raise AssertionError("tidak ditolak")


def kartu():
    k = np.zeros((2400, 720, 3), np.uint8)
    k[..., 0] = np.linspace(0, 255, 2400)[:, None]
    return Image.fromarray(k)


def tes_waktu_layar():
    f = K.hitung_layar(TR, 10.0)
    # satu gerakan: zoom mulai sebelum geseran selesai
    assert f["utuh"][1] == f["geser"][0] < f["zoom"][0] < f["geser"][1]
    assert f["geser"][1] < f["zoom"][1] and f["nama"][0] == 4.0
    # nama di awal kalimat: tanpa gerakan, namanya tetap muncul
    f = K.hitung_layar(dict(TR, nama_detik=0.4), 10.0)
    assert f["zoom"] is None and f["nama"][0] == 0.4
    # nama terlalu dekat ke akhir beat
    assert "tahan" in ditolak(K.hitung_layar, dict(TR, nama_detik=8.5),
                              10.0)
    ditolak(K.hitung_layar, {"nama_detik": 1}, 10.0)


def tes_waktu_peta():
    f = K.hitung_peta(KP, 10.0, 3.0)
    assert f["masuk"][0] == 4.3 and f["garis"][0] == 5.9
    assert f["keluar"] == [9.0, 9.45]
    # kamera masih bergerak saat nama diucapkan: kartu menunggu
    assert K.hitung_peta(KP, 10.0, 5.0)["masuk"][0] == 5.2
    assert "menutup" in ditolak(K.hitung_peta, KP, 9.2, 3.0)
    assert "tahan" in ditolak(K.hitung_peta, KP, 10.0, 8.0)


def tes_letak_peta():
    k = K.KartuPeta(KP, kartu(), 10.0, 3.0)
    # (kotak nama, kotak pin)
    kota = {"X": [(945, 505, 1100, 545), (900, 500, 940, 540)],
            "Y": [(1200, 300, 1500, 360), (1160, 310, 1190, 340)]}
    halangan = [b for v in kota.values() for b in v] \
        + [(0, 0, 320, 156), (600, 933, 1320, 1041)]
    jalan = np.zeros((1080, 1920), np.uint8)
    jalan[:, 1150:1156] = 255
    x0, y0, x1, y1 = k.tempatkan(halangan, jalan, kota)
    assert not jalan[y0:y1, x0:x1].any()
    assert not any(K._iris((x0, y0, x1, y1), h) for h in halangan)
    # garis sampai ke pin, tidak menembus nama kotanya
    t = k.garis
    assert abs(((t[-1][0] - 920) ** 2 + (t[-1][1] - 520) ** 2) ** .5
               - 23) < 1
    assert not any(K._garis_kena(p, q, kota["X"][0])
                   for p, q in zip(t, t[1:]))
    # peta penuh: ditolak, bukan menutupi
    ditolak(k.tempatkan, [(i, j, i + 90, j + 90)
                          for i in range(0, 1920, 180)
                          for j in range(0, 1080, 180)], jalan, kota)
    ditolak(k.tempatkan, halangan, jalan, {"Y": kota["Y"]})


def tes_frame_peta():
    k = K.KartuPeta(KP, kartu(), 10.0, 3.0)
    k.tempatkan([], None, {"X": [(945, 505, 1100, 545), (900, 500, 940, 540)]})
    dasar = Image.new("RGB", (1920, 1080), (200, 190, 150))
    for t in (0, 4.29, 9.46):
        assert k.tempel(dasar, t) is dasar        # peta utuh
    f = k.tempel(dasar, 7.0)
    assert not P.label_di_gambar(f, k.kotak_ai())
    assert not P.cek_label_layar(k.kotak_ai())
    beda = np.any(np.asarray(f) != np.asarray(dasar), axis=2)
    x0, y0, x1, y1 = k.kotak
    beda[y0:y1, x0:x1] = False
    for p, q in [*zip(k.garis, k.garis[1:]), ((900, 500), (940, 540))]:
        beda[int(min(p[1], q[1])) - 15:int(max(p[1], q[1])) + 16,
             int(min(p[0], q[0])) - 15:int(max(p[0], q[0])) + 16] = False
    assert not beda.any()                  # di luar kartu + garis: utuh


def tes_frame_layar():
    data = {"jenis": "tokoh", "durasi_detik": 10.0, "aset": "k",
            "latar": "l", "transisi": TR}
    m = D.Data(data, lambda p: kartu() if p == "k" else
               Image.new("RGB", (2048, 1152), (210, 190, 150)))
    assert not m.diam
    # satu kamera: lebar kartu tidak pernah menyusut, tanpa lompatan
    lebar = [m.gerak.kamera(i / 24) for i in range(240)]
    assert all(b[0] >= a[0] for a, b in zip(lebar, lebar[1:]))
    for i in (1, 2):
        assert max(abs(b[i] - a[i]) for a, b in
                   zip(lebar, lebar[1:])) < 60
    # tidak pernah berhenti di tengah gerakan
    f = m.gerak.fase
    for i in range(round(f["geser"][0] * 24) + 3,
                   round(f["zoom"][1] * 24) - 12):
        assert max(abs(lebar[i + 1][j] - lebar[i][j])
                   for j in range(3)) > 0.5, i
    # kartu tidak bertumpuk dengan subtitle (lebar dua baris terpanjang)
    for w, x, y, _p in lebar:
        assert y + w * 2400 / 720 < 933 or x - w / 2 > 1200, (w, x, y)
    for t in (0, 2, 9.9):
        assert not P.label_di_gambar(m.frame_pada(t), m.gerak.kotak_ai())
    # kartu utuh di awal tidak masuk daerah subtitle
    w, _x, y, _p = m.gerak.kamera(0)
    assert y + w * 2400 / 720 <= 901
    ditolak(D.Data, dict(data, transisi=dict(TR, bidik=[0.1, 0.9])),
            lambda p: kartu())


ISI = {"nama": [700, 590, 1220, 665], "wajah": [640, 130, 700, 215],
       "deskripsi": [[714, 828, 1204, 886], [557, 895, 1361, 953]]}
AI = {"teks": "AI generated", "kotak": [1731, 1022, 1907, 1069]}
TM = {"bentuk": "mendatar", "nama_detik": 4.0, "vo_selesai_detik": 10.0,
      "deskripsi_detik": [5.0, 7.0], "bidik": [0.1, 0.1]}


def kartu_mendatar(ukuran=(1920, 1080)):
    im = Image.new("RGB", (1920, 1080), (240, 222, 190))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(K.FONT_NAMA, 40)
    for k, t in ((ISI["nama"], "SOMEONE HERE"),
                 (ISI["deskripsi"][0], "First line here."),
                 (ISI["deskripsi"][1], "Second line here.")):
        d.text(((k[0] + k[2]) / 2, (k[1] + k[3]) / 2), t, font=f,
               fill=(60, 40, 20), anchor="mm")
    d.rectangle(AI["kotak"], fill=(20, 20, 20))
    d.text((1819, 1045), "AI generated", font=ImageFont.truetype(
        K.FONT_NAMA, 24), fill=(255, 255, 255), anchor="mm")
    return im.resize(ukuran, Image.LANCZOS)


def gelap(im, k):
    g = np.asarray(im.convert("L").crop(tuple(k)))
    return int((g < 110).sum())


def tes_kartu_mendatar():
    asli = kartu_mendatar()
    m = D.Data({"jenis": "tokoh", "durasi_detik": 11.0, "aset": "k",
                "transisi": TM, "kotak_kartu": ISI, "label_ai": AI},
               lambda p: asli)
    # frame terakhir = kartu kiriman, tanpa teks kedua
    beda = np.abs(np.asarray(m.frame_pada(10.95)).astype(int)
                  - np.asarray(asli)).mean()
    assert beda < 0.3, beda
    # tiap tulisan baru tampil saat diucapkan
    for t, ada in ((3.9, 0), (4.6, 1), (6.9, 2), (7.6, 3)):
        im, (s, x0, y0) = m.frame_pada(t), m.gerak.kamera(t)
        for i, k in enumerate([ISI["nama"], *ISI["deskripsi"]]):
            q = [round((k[0] - x0) * s), round((k[1] - y0) * s),
                 round((k[2] - x0) * s), round((k[3] - y0) * s)]
            assert (gelap(im, q) > 200) == (i < ada), (t, i)
    # tulisan AI yang tercetak: satu, diam, di setiap frame
    for t in (0, 1, 2.5, 4, 6, 10.9):
        im = m.frame_pada(t)
        assert not P.label_di_gambar(im, m.gerak.kotak_ai()), t
        x0, y0, x1, y1 = AI["kotak"]
        assert gelap(im, (x1 + 1, y0 - 40, 1920, 1080)) == 0, t
    # kamera hanya mundur, tidak berhenti sebelum kalimat selesai
    s = [m.gerak.kamera(i / 24)[0] for i in range(240)]
    assert s[0] == K.DEKAT and all(b < a for a, b in zip(s[3:], s[4:235]))


def tes_kartu_mendatar_ditolak():
    satu = [{"teks": "x" * 30, "mulai_detik": 0, "selesai_detik": 10}]
    dua = [dict(satu[0], teks="x" * 50)]
    assert K.cek_mendatar(TM, 11.0, ISI, satu) == []
    assert any("tertutup" in g for g in K.cek_mendatar(TM, 11.0, ISI, dua))
    assert K.cek_mendatar(TM, 11.0, {"nama": ISI["nama"]}, satu)
    # wajah terpotong kamera
    assert any("wajah" in g for g in K.cek_mendatar(
        dict(TM, bidik=[1, 1]), 11.0, ISI, satu))
    assert "nama" in ditolak(K.hitung_layar, dict(TM, nama="X"), 11.0)
    assert "tahan" in ditolak(
        K.hitung_layar, dict(TM, vo_selesai_detik=9.0), 9.4)
    ditolak(K.KartuMendatar, kartu(), TM, 11.0, ISI, AI)
    ditolak(K.KartuMendatar, kartu_mendatar(), TM, 11.0, ISI, None)
    import build_subtitles
    assert K.HURUF_SEBARIS == build_subtitles.MAX_CHARS


def tes_kartu_tegak_utuh_di_peta():
    im = kartu()
    d = ImageDraw.Draw(im)
    d.rectangle((600, 2350, 700, 2384), fill=(0, 0, 0))
    d.text((650, 2367), "AI generated", font=ImageFont.truetype(
        K.FONT_NAMA, 14), fill=(255, 255, 255), anchor="mm")
    kp = {k: v for k, v in KP.items() if k not in ("potong", "nama")}
    kp.update(kotak_kartu={"pelat": [120, 2200, 620, 2320]},
              label_ai={"kotak": [600, 2350, 700, 2384]})
    k = K.KartuPeta(kp, im, 10.0, 3.0)
    k.tempatkan([], None, {"X": [(945, 505, 1100, 545), (900, 500, 940, 540)]})
    f = k.tempel(Image.new("RGB", (1920, 1080), (200, 190, 150)), 7.0)
    assert not P.label_di_gambar(f, k.kotak_ai())
    assert not P.cek_label_layar(k.kotak_ai())
    # pelat di atas: menjulur ke luar kartu, badan kartu tidak tertutup
    atas = K.KartuPeta(dict(kp, kotak_kartu={"pelat": [60, 80, 660, 300]}),
                       im, 10.0, 3.0)
    s, ai = atas._bentuk(4)
    h = round(K.TINGGI_PETA * K.SUSUT_PETA[4])
    pelat = round(220 * K.PELAT_PETA / 600)
    assert s.height == h + 16 + pelat - round(300 * h / 2400)
    assert ai[3] < s.height and ai[3] - ai[1] == 28
    ditolak(K.KartuPeta, dict(kp, nama="X"), im, 10.0, 3.0)
    ditolak(K.KartuPeta, dict(kp, kotak_kartu=None), im, 10.0, 3.0)


def tes_plan_tanpa_transisi_tidak_berubah():
    b = {"kartu": {"varian": "tokoh-a"}, "kartu_ref": "x",
         "durasi_detik": 2.0}
    assert D.kurang_data(b) == []
    b["kartu"]["transisi"] = TR
    assert D.kurang_data(b)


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
