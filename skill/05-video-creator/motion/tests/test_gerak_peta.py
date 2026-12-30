#!/usr/bin/env python3
"""Gerak peta war/micro (troop-rules "Gerak peta"): tiap gerakan punya
kasus lulus dan kasus gagal. Petanya buatan; dari aset LFS hanya
huruf subtitle (git lfs pull)."""
import copy
import hashlib
import os
import pathlib
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = pathlib.Path(HERE).parents[2]
for p in (os.path.join(HERE, "..", "creator", "scripts"),
          SKILL / "03-raw-asset/troop/creator/scripts"):
    sys.path.insert(0, str(p))
import gerak_pakai as g  # noqa: E402
import numpy as np  # noqa: E402
import render_frame_peta as rfp  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

VO = "At dawn they attacked, then withdrew, and the line broke at last."
KOTA = [800, 540]
MERAH, BIRU = [178, 46, 40], [45, 105, 185]


def ll(x, y):
    return [x / 20, 27 - y / 20]


def px(q):
    return [q[0] * 20, (27 - q[1]) * 20]


def langkah(ke, mulai=1.0, lama=2.0, gerak="maju", kata="attacked", **x):
    return dict(ke_lonlat=ll(*ke), mulai=mulai, lama=lama, gerak=gerak,
                kata_pemicu=kata, **x)


def unit(uid, dari, *L, pihak="mongol", rgb=MERAH, **x):
    u = {"unit_id": uid, "pihak": pihak, "wujud": "blok",
         "varian": "infanteri", "warna_rgb": rgb, "sumber": "sumber uji",
         "skematik": True, "posisi": {"lonlat": ll(*dari)}, "gerak": True}
    if L:
        u["posisi"] = {"dari_lonlat": ll(*dari),
                       "lonlat": L[-1]["ke_lonlat"]}
        u["langkah"] = list(L)
    return dict(u, **x)


def beat(*pasukan, zoom="war", dur=8.0, **x):
    return dict({"kode": "UJI", "peran": "peta", "vo": VO,
                 "durasi_detik": dur, "zoom": {"jenis": zoom},
                 "subtitle_kartu": [{"teks": VO, "mulai_detik": 0.0,
                                     "selesai_detik": 6.0}],
                 "pasukan": list(pasukan)}, **x)


def siap(b):
    jadi, galat = g.siapkan(b)
    assert galat == [], galat
    return jadi


def tolak(b, kata):
    teks = " | ".join(g.siapkan(b)[1])
    assert kata in teks, "harusnya ditolak %r, dapat: %s" % (kata, teks)


def peta():
    """Perkamen dengan sungai selebar 60 px di x 930-990."""
    im = Image.new("RGB", (1920, 1080), (228, 208, 164))
    ImageDraw.Draw(im).rectangle((930, 0, 990, 1080), fill=(160, 165, 160))
    return im


def layar(b, **x):
    """Plan -> beat renderer berpiksel."""
    troop = []
    for p in b["pasukan"]:
        it = {k: p.get(k) for k in ("unit_id", "pihak", "varian",
                                    "warna_rgb", "menyeberang",
                                    "label_asal")}
        it.update(xy=px(p["posisi"]["lonlat"]), skala=p.get("skala", 1.0),
                  logo_ref=None)
        if p.get("langkah"):
            g.item(p, it, px, {"timur": [1200, 500]}.__getitem__)
        if p.get("masuk"):
            it.update(dari_xy=px(p["posisi"]["dari_lonlat"]),
                      masuk=p["masuk"])
        troop.append(it)
    assert g.pasang_hadap(b, troop, px, KOTA) == []
    return dict({"troop": troop, "zoom_jenis": b["zoom"]["jenis"],
                 "durasi_detik": b["durasi_detik"], "gerak_peta": {
                     k: v for k, v in (b.get("gerak_peta") or {}).items()
                     if k == "bertahap"}}, **x)


def cek(b, kata=None, label=(), pelat=None, **x):
    out = g.cek_layar(layar(siap(b), **x), peta(), label, pelat)
    if kata is None:
        assert out == [], out
    else:
        assert any(kata in q for q in out), (kata, out)


# --- 1. pasukan datang satu per satu ---------------------------------
def tes_1_datang_bertahap():
    def dua(t2, x1=-80):
        return beat(unit("a", (x1, 300), langkah((500, 300), .5, 3.2)),
                    unit("b", (-80, 700), langkah((500, 700), t2, 3.2)),
                    gerak_peta={"bertahap": True})
    baik = siap(dua(1.2))
    cek(dua(1.2))
    it = layar(baik)["troop"][0]
    # diam sebelum gilirannya, berangkat dan berhenti halus
    assert g.posisi(it, 0) == g.posisi(it, .5) == (-80, 300)
    assert g.posisi(it, 3.7) == g.posisi(it, 8) == (500, 300)
    awal, tengah = (g.posisi(it, t + .1)[0] - g.posisi(it, t)[0]
                    for t in (.5, 2.05))
    assert awal < tengah / 4
    tolak(dua(.6), "selisih")               # tiba nyaris bersamaan
    cek(dua(1.2, x1=200), "sudah berdiri di layar")


def tes_1_waktu_dan_kata():
    def satu(**x):
        return beat(unit("a", (200, 300), dict(langkah((500, 300)), **x)))
    siap(satu())
    b = siap(satu(mulai={"kata": "attacked", "geser": -.5}))
    kata = g.waktu_dari_kartu(b, "attacked")
    assert abs(b["pasukan"][0]["langkah"][0]["mulai_detik"]
               - (kata - .5)) < .002
    siap(satu(mulai=0, lama=1.0, siap_di_kata="withdrew"))
    tolak(satu(lama=2.5, siap_di_kata="withdrew"), "yang butuh pasukan")
    tolak(satu(kata_pemicu="besieged"), "tidak ada di vo")
    tolak(satu(kata_pemicu="last", mulai=0), "jauh dari kata")
    tolak(satu(lama=.4), "terlalu cepat")
    tolak(satu(mulai=5.8, kata_pemicu="last"), "keadaan akhir")
    tolak(satu(tiba=3.0), "isi dua dari")
    tolak(satu(gerak="terbang"), "gerak wajib")
    tolak(satu(gerak="lari"), "lari hanya sesudah bentrok")


def tes_1_sumber_rute():
    def satu(**x):
        return beat(unit("a", (200, 300), langkah((500, 300)), **x))
    tolak(satu(sumber=""), "tanpa sumber")
    tolak(satu(skematik=None), "skematik")
    tolak(satu(skematik=False), "sumber_rute")
    siap(satu(skematik=False, sumber_rute="peta sumber"))
    salah = satu()
    salah["pasukan"][0]["posisi"]["lonlat"] = ll(0, 0)
    tolak(salah, "sama dengan tujuan")
    tolak(beat(unit("a", (0, 0), langkah((500, 300))),
               unit("a", (0, 700), langkah((500, 700)))), "beda-beda")
    tolak(dict(satu(), zoom={"jenis": "region"}), "hanya untuk war/micro")
    tolak(dict(satu(), gerak_peta={"asap": True}), "tidak mengenal")


# --- 2. maju lalu mundur ---------------------------------------------
def tes_2_maju_mundur():
    def dua(mulai2):
        return beat(unit("a", (330, 300), langkah((600, 300), .5, 1.5),
                         langkah((350, 300), mulai2, 1.5, "mundur",
                                 "withdrew")))
    b = siap(dua(2.4))
    cek(dua(2.4))
    it = layar(b)["troop"][0]
    assert g.posisi(it, 2.2) == (600, 300) and g.posisi(it, 8) == (350, 300)
    # tidak ada lompatan: beda antarframe paling jauh di bawah laju maks
    xs = [g.posisi(it, i / 24) for i in range(193)]
    assert max(abs(q[0] - p[0]) for p, q in zip(xs, xs[1:])) \
        < g.LAJU_MAKS / 24 * 1.7
    tolak(dua(1.5), "sebelum langkah sebelumnya selesai")


# --- 3. panah tumbuh di jalur ----------------------------------------
def tes_3_panah():
    def satu(n=1, **x):
        return beat(*[unit("u%d" % i, (200, 200 + 160 * i), dict(langkah(
            (700, 200 + 160 * i), panah=True), **x)) for i in range(n)])
    it = layar(siap(satu()))["troop"]

    def tinta(t):
        im = Image.new("RGBA", (1920, 1080))
        g.gambar_panah(im, it, t, "war")
        return im.getchannel("A").getbbox(), im
    assert tinta(.2)[0] is None                       # belum tumbuh
    assert tinta(.75)[0][2] < tinta(1.0)[0][2] <= 760  # memanjang
    assert tinta(1.0)[0][2] > 680                     # sampai tujuan
    assert tinta(3.0)[0] is None                      # habis saat tiba
    assert tinta(2.75)[1].getextrema()[3][1] < \
        tinta(2.0)[1].getextrema()[3][1]              # memudar
    # mulai di detik 0: panah tetap tumbuh, mendahului pasukannya
    cepat = layar(siap(satu(mulai=0, lama=2.6)))["troop"]
    im = Image.new("RGBA", (1920, 1080))
    g.gambar_panah(im, cepat, 0, "war")
    assert im.getbbox() is None
    g.gambar_panah(im, cepat, .6, "war")
    assert im.getbbox()[2] > g.posisi(cepat[0], .6)[0] + 200
    tolak(satu(kata_pemicu="dawn"), "tidak menyatakan gerak")
    siap(satu(2))
    tolak(satu(3), "bersamaan")


def tes_3_kata_usulan_tertahan():
    b = beat(unit("a", (200, 300), langkah((500, 300), panah=True,
                                           kata="closed on")),
             vo="They closed on it.", subtitle_kartu=[])
    b["pasukan"][0]["langkah"][0].update(mulai=.6)
    siap(b)
    assert "menunggu Skipper" in " ".join(g.tertahan(b))
    b["pasukan"][0]["langkah"][0]["panah"] = False
    assert g.tertahan(b) == []
    # "rode out" sudah disetujui: boleh final
    b["pasukan"][0]["langkah"][0].update(panah=True, kata_pemicu="rode out")
    b["vo"] = "They rode out."
    siap(b)
    assert g.tertahan(b) == []


# --- 4. bentrok -------------------------------------------------------
def bentrok(**x):
    k = dict({"mulai": 2.0, "lama": 1.2, "menang": "mongol",
              "kalah": "abbasid", "pecah": ["b"]}, **x)
    return beat(unit("a", (420, 300), langkah((600, 300), .5, 1.5)),
                unit("b", (760, 300), pihak="abbasid", rgb=BIRU),
                kontak=True, gerak_peta={"bentrok": k},
                simbol=[{"jenis": "contact", "lonlat": ll(680, 300),
                         "pihak": ["mongol", "abbasid"]}])


def tes_4_bentrok():
    b = siap(bentrok())
    k = b["gerak_peta"]["bentrok"]
    troop = layar(b)["troop"]
    assert g.pasang_bentrok(troop, k, [680, 300]) == []
    a, z = k["mulai_detik"], k["selesai_detik"]
    geser = [g.posisi(troop[1], a + i * (z - a) / 40)[0] - 760
             for i in range(41)]
    assert max(geser) > 5 and min(geser) < -5         # maju mundur
    assert max(map(abs, geser)) <= g.DORONG_PX
    assert abs(geser[0]) < 1e-6 and abs(geser[-1]) < 1e-6
    # pihak kalah pecah lalu habis, pemenang utuh sampai akhir
    q = g.Pasukan(troop, "war", (1920, 1080))

    def tinta(t):
        dasar = Image.new("RGB", (1920, 1080), (255, 255, 255))
        d = np.asarray(q.tempel(dasar, t)) != 255
        return d[:, :680].any(-1).sum(), d[:, 700:].any(-1).sum()
    awal, tengah, akhir = (tinta(t) for t in (
        a, (k["pecah_mulai_detik"] + k["pecah_selesai_detik"]) / 2, 8))
    assert akhir[0] == awal[0] > 0 and akhir[1] == 0 < tengah[1]


def tes_4_bentrok_ditolak():
    tolak(bentrok(lama=.4), "minimal")
    tolak(bentrok(menang="georgia"), "dua pihak di simbol")
    tolak(bentrok(pecah=["a"]), "pihak kalah")
    tolak(bentrok(mulai=1.0), "masih berjalan")
    tolak(bentrok(mulai=6.0), "keadaan akhir")
    tanpa = bentrok()
    tanpa["simbol"] = []
    tolak(tanpa, "satu simbol contact")
    tanpa = bentrok()
    del tanpa["gerak_peta"]
    tolak(tanpa, "wajib gerak_peta.bentrok")
    # kalah tetapi utuh: mundur sesudah bentrok, tidak pecah
    mundur = bentrok(menang="abbasid", kalah="mongol", pecah=[])
    mundur["pasukan"][0]["langkah"].append(langkah(
        (300, 300), 3.2, 1.5, "mundur", "withdrew"))
    mundur["pasukan"][0]["posisi"]["lonlat"] = ll(300, 300)
    siap(mundur)
    b = siap(bentrok())
    assert "tempat kosong" in " ".join(g.pasang_bentrok(
        layar(b)["troop"], b["gerak_peta"]["bentrok"], [1200, 900]))


# --- 5. kepungan menutup ---------------------------------------------
def kepungan(n=8, **x):
    def titik(i, r):
        a = 2 * np.pi * i / n
        return 500 + r * np.cos(a), 540 + r * np.sin(a)
    ps = []
    for i in range(n):
        u = unit("k%d" % i, titik(i, 300), mengepung=True)
        u["posisi"]["dari_lonlat"] = ll(*titik(i, 700))
        ps.append(u)
    return beat(*ps, zoom="micro", kepung={"lonlat": ll(500, 540)},
                gerak_peta={"kepung_tutup": dict(
                    {"mulai": 0.0, "selesai": 4.0, "dari_unit": ["k0"]},
                    **x)})


def tes_5_kepungan_menutup():
    b = siap(kepungan())
    tiba = {p["unit_id"]: p["masuk"]["selesai_detik"] for p in b["pasukan"]}
    assert tiba["k0"] == min(tiba.values()) == 1.5
    assert tiba["k0"] < tiba["k1"] < tiba["k2"] < tiba["k3"] < tiba["k4"]
    assert tiba["k1"] == tiba["k7"] and tiba["k4"] == 4.0
    tolak(kepungan(selesai=1.7), "terlalu singkat")
    tolak(kepungan(dari_unit=["zz"]), "dari_unit")
    dobel = kepungan()
    dobel["pasukan"][0]["masuk"] = {"mulai_detik": 0, "selesai_detik": 1}
    tolak(dobel, "menghitung `masuk` sendiri")


# --- 6. kota jatuh ----------------------------------------------------
TEMBOK = [[1200, 300], [1600, 300], [1600, 700], [1200, 700]]


def kota(**x):
    k = dict({"pihak": "mongol", "warna_rgb": MERAH, "gerbang": ["timur"],
              "mulai": 3.0, "selesai": 5.0, "kata_pemicu": "broke",
              "sumber": "sumber uji"}, **x)
    return beat(unit("a", (1040, 500), dict(langkah((1400, 500)),
                                            lewat=["timur"])),
                zoom="micro", gerak_peta={"kota_jatuh": k})


def tes_6_kota_jatuh():
    b = siap(kota())
    k = dict(b["gerak_peta"]["kota_jatuh"], tembok_xy=TEMBOK,
             gerbang_xy=[[1200, 500]])
    assert g.pasang_kota(layar(b)["troop"], k) == []
    tg = k["gerbang_detik"][0]
    assert 1.0 < tg < 3.0
    dasar = np.asarray(peta())
    q = g.KotaJatuh(dasar, k, 20)

    def luas(t):
        d = (np.asarray(q.tempel(Image.fromarray(dasar), t))
             != dasar).any(-1)
        assert not d[:, :1150].any() and not d[:250].any()  # di dalam kota
        return int(d.sum())
    deret = [luas(t) for t in (0, tg, tg + .5, 3.5, 4.2, 5.0, 8.0)]
    assert deret[:2] == [0, 0] and deret == sorted(deret)
    assert 0 < deret[2] < .2 * deret[5] and deret[5] == deret[6]
    assert deret[5] > .9 * 400 * 400                  # seluruh kota
    # warna tidak boleh mendahului pasukan
    jauh = dict(k, gerbang_xy=[[1590, 690]])
    assert "tidak dilewati" in " ".join(
        g.pasang_kota(layar(b)["troop"], jauh))
    dini = dict(k, mulai_detik=1.2)
    assert "gerbang pertama" in " ".join(
        g.pasang_kota(layar(b)["troop"], dini))


def tes_6_kota_ditolak():
    tolak(kota(sumber=""), "tanpa sumber")
    tolak(kota(selesai=3.5), "menyebar")
    tolak(kota(selesai=7.6), "wajib terlihat")
    tolak(kota(kata_pemicu="burned"), "tidak ada di vo")
    tolak(kota(pihak="georgia"), "tidak punya pasukan")
    tolak(dict(kota(), zoom={"jenis": "war"}), "denah kota")
    # tanggal dan pemenang dari data fakta
    b = dict(kota(), pusat="Baghdad")
    tolak(dict(b, tanggal_cerita="1258-01"), "baru jatuh")
    siap(dict(b, tanggal_cerita="1258-02-13"))


# --- pemeriksa layar --------------------------------------------------
def tes_pemeriksa_layar():
    def satu(dari, ke, lama=3.0, **x):
        return beat(unit("a", dari, langkah(ke, lama=lama), **x))
    baik = satu((200, 300), (600, 300))
    cek(baik, label=[("Baghdad", (700, 280, 800, 320))],
        pelat=(1700, 1040, 1910, 1070),
        legend={"mulai_detik": .3, "durasi_detik": 4.0})
    cek(baik, "menutupi nama", label=[("Baghdad", (400, 280, 500, 320))])
    cek(satu((1500, 600), (1800, 1000)), "AI generated",
        pelat=(1700, 1040, 1910, 1070))
    cek(satu((600, 900), (300, 900)), "legend",
        legend={"mulai_detik": .3, "durasi_detik": 4.0})
    cek(satu((200, 300), (10, 300)), "keluar layar")
    cek(satu((200, 300), (850, 300), lama=2.4), "terlalu cepat")
    # `menyeberang` membolehkan lewat, bukan berhenti di air
    henti = satu((600, 300), (960, 300))
    henti["pasukan"][0]["langkah"][0]["menyeberang"] = "jembatan (sumber)"
    cek(henti, "berdiri di air")
    cek(satu((700, 300), (1200, 300)), "melintasi sungai besar")
    lewat = satu((700, 300), (1200, 300))
    lewat["pasukan"][0]["langkah"][0]["menyeberang"] = "jembatan (sumber)"
    cek(lewat)
    cek(satu((200, 300), (600, 300), warna_rgb=[215, 195, 150]),
        "nyaris sama")
    cek(beat(unit("a", (200, 300), langkah((600, 300), lama=3.0)),
             unit("b", (610, 310))), "bertumpuk")


def tes_subtitle_blok_bergerak():
    import troop_pakai as tp
    kartu = [{"teks": VO, "mulai_detik": 0.0, "selesai_detik": 6.0}]
    aman, kena = (layar(siap(beat(unit("a", (960, 400), langkah(
        (960, y)))))) for y in (700, 980))
    assert tp.cek_subtitle(aman["troop"], kartu, "war", durasi=8) == []
    assert tp.cek_subtitle(kena["troop"], kartu, "war", durasi=8)


# --- arah hadap dan kecepatan ----------------------------------------
def beda_sudut(a, b):
    return abs((b - a + 90) % 180 - 90)


def tes_menghadap_jalur_lalu_kota():
    """Skipper 17:10 WIB: barisan menghadap sasarannya."""
    for dari, ke in (((200, 100), (560, 300)), ((800, 60), (800, 300)),
                     ((200, 900), (520, 760)), ((820, 1000), (860, 760))):
        it = layar(siap(beat(unit("a", dari, langkah(ke, lama=3.0)))))[
            "troop"][0]
        jalur = g._arah(dari, ke)
        assert beda_sudut(g.sudut(it, 2.2), jalur) < 8
        assert beda_sudut(g.sudut(it, 4.0), g._arah(ke, KOTA)) < 1
        assert beda_sudut(g.sudut(it, 8.0), g._arah(ke, KOTA)) < 1e-6
        # berputar halus: tidak ada lompatan sudut antarframe
        a = [g.sudut(it, i / 24) for i in range(193)]
        assert max(abs(q - p) for p, q in zip(a, a[1:])) < 9
        # sisi lebar di depan: titiknya memanjang tegak lurus arah hadap
        q = g.titik_blok(it, 8.0, "war") - it["xy"]
        h = np.radians(g._arah(ke, KOTA))
        maju = q @ [np.cos(h), np.sin(h)]
        samping = q @ [-np.sin(h), np.cos(h)]
        assert np.ptp(samping) > 2 * np.ptp(maju)


def tes_hadap_pilihan_dan_salah():
    b = beat(unit("a", (200, 300), langkah((500, 300)), hadap="b"),
             unit("b", (500, 700), hadap="jalur"))
    it = layar(siap(b))["troop"][0]
    assert beda_sudut(g.sudut(it, 8), 90) < 1e-6
    b["pasukan"][0]["hadap"] = "utara"
    t = layar(siap(dict(b, pasukan=[b["pasukan"][1]])))["troop"]
    assert "wajib kota" in " ".join(g.pasang_hadap(
        b, [dict(t[0], unit_id="a")], px, KOTA))
    assert "tidak diketahui" in " ".join(g.pasang_hadap(
        beat(unit("a", (200, 300))), [dict(t[0], unit_id="a")], px, None))


def tes_bentrok_berhadapan_lalu_berbalik():
    b = bentrok(menang="abbasid", kalah="mongol", pecah=[])
    b["pasukan"][0]["langkah"].append(langkah(
        (420, 480), 3.2, 1.6, "mundur", "withdrew"))
    b["pasukan"][0]["posisi"]["lonlat"] = ll(420, 480)
    b = siap(b)
    t = layar(b)["troop"]
    g.pasang_bentrok(t, b["gerak_peta"]["bentrok"], [680, 300])
    g.pasang_hadap(b, t, px, KOTA)
    for it in t:                                  # saling berhadapan
        assert beda_sudut(g.sudut(it, 2.6), 0) < 3
    jalan = g._arah((600, 300), (420, 480))
    assert beda_sudut(g.sudut(t[0], 3.2), jalan) > 20   # berbelok dulu
    assert beda_sudut(g.sudut(t[0], 4.2), jalan) < 3
    assert beda_sudut(g.sudut(t[1], 8.0), 0) < 1e-6


def tes_kepungan_menghadap_pusat():
    b = siap(kepungan())
    t = layar(b)["troop"]
    g.pasang_hadap(b, t, px, [500, 540])
    for it in t:
        assert beda_sudut(g.sudut(it, 8), g._arah(it["xy"], (500, 540))) < 1


def tes_perisai_tegak_di_tepi():
    it = layar(siap(beat(unit("a", (500, 300), varian="leader"))))["troop"][0]
    hx, hy = g._setengah(it, "war")
    assert np.allclose(g.letak_lencana(it, 0, "war"), (hx, -hy))
    lalu = None
    for a in range(0, 181):
        q = np.array(g.letak_lencana(it, a, "war"))
        assert q[0] > 0 > q[1] and np.hypot(*q) <= np.hypot(hx, hy) + 1e-6
        assert lalu is None or np.hypot(*(q - lalu)) < 4   # tidak melompat
        lalu = q


def tes_kecepatan():
    """Batasnya puncak di layar, bukan rata-rata."""
    it = layar(siap(beat(unit("a", (200, 300), langkah(
        (690, 300), lama=2.6)))))["troop"][0]
    v = max(np.hypot(*np.subtract(g.posisi(it, t + 1 / 240),
                                  g.posisi(it, t))) * 240
            for t in np.arange(1, 3.6, .01))
    assert 240 < v < g.LAJU_MAKS
    cek(beat(unit("a", (200, 300), langkah((690, 300), lama=2.6))))
    cek(beat(unit("a", (200, 300), langkah((690, 300), lama=2.4))),
        "terlalu cepat")


def tes_sungai_denah():
    s = {"garis_xy": [[[300, 0], [300, 1080]]], "lebar_px": 60}
    b = siap(beat(unit("a", (500, 300), langkah((300, 300)))))
    r = layar(b)
    r["gerak_peta"]["sungai"] = s
    assert "berdiri di air" in " ".join(g.cek_layar(r, peta())) or \
        "melintasi" in " ".join(g.cek_layar(r, peta()))
    assert not g.air_denah(s)[500, 400] and g.air_denah(s)[500, 300]


# --- determinisme dan hasil lama -------------------------------------
def tes_langsung_dari_detik():
    """Frame sama walau diminta loncat, dan frame akhir = keadaan
    akhir."""
    b = siap(bentrok())
    troop = layar(b)["troop"]
    g.pasang_bentrok(troop, b["gerak_peta"]["bentrok"], [680, 300])
    with tempfile.TemporaryDirectory() as d:
        peta().save(os.path.join(d, "peta.png"))
        r = {"kode": "UJI", "base": "peta.png", "zoom_jenis": "war",
             "frame_km": 350, "durasi_detik": 8.0, "troop": troop,
             "gerak_peta": {"bentrok": b["gerak_peta"]["bentrok"]},
             "labels": [], "kontak_tanda": []}
        q = rfp._PetaGerak(r, d, True)

        def sidik(t):
            return hashlib.sha256(q(t).tobytes()).hexdigest()
        maju = [sidik(i / 4) for i in range(33)]
        mundur = [sidik(i / 4) for i in range(32, -1, -1)][::-1]
        assert maju == mundur
        assert rfp._PetaGerak(copy.deepcopy(r), d, True)(2.6).tobytes() \
            == q(2.6).tobytes()
        assert maju[-1] == sidik(8 - g.AKHIR_TAHAN)
        assert maju[0] != maju[8] != maju[-1]


def tes_plan_lama_tidak_tersentuh():
    lama = beat(unit("a", (200, 300)))
    lama["pasukan"][0]["masuk"] = {"mulai_detik": 0, "selesai_detik": 1}
    assert not g.punya(lama)
    assert g.punya(beat(unit("a", (0, 0), langkah((9, 9)))))
    assert g.punya(dict(lama, gerak_peta={"bertahap": True}))


def main():
    n = 0
    for nama, f in sorted(globals().items()):
        if nama.startswith("tes_") and callable(f):
            f()
            n += 1
            print("ok", nama)
    print("PASS %d kelompok gerak peta" % n)


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
