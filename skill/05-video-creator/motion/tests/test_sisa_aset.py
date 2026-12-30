#!/usr/bin/env python3
"""Sisa aset 11-19 (vonis Skipper 2026-12-28 20:27 WIB): ikon
proporsional, pembuka blok Rel Timeline, still fullscreen.
Tes positif + negatif modul, gate 04, adapter, renderer. Aset sintetis
bernama file terkunci persis di tmp (tidak bergantung LFS);
bukti frame dari aset asli dibuat terpisah."""
import copy
import os
import sys
import tempfile

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "creator", "scripts"))
import plan_ke_beat as pb  # noqa: E402
import render_frame_peta as rfp  # noqa: E402
import ikon_gambar  # noqa: E402
import panah_pakai  # noqa: E402
import rel_blok  # noqa: E402
import shield_pakai  # noqa: E402
import ship_pakai  # noqa: E402
import still_pakai  # noqa: E402
from troop_pakai import validasi_blok  # noqa: E402

VO = "Armada Mongol berlayar lalu pasukan maju menyerang Hulagu."
PANEL = [{"bbox": [43.9, 32.9, 44.9, 33.7],
          "proyeksi": "mercator", "frame_km": 350}]
KAPAL = {"jenis": "kapal", "pihak": "mongol", "lonlat": [44.2, 33.4],
         "tinggi_frac": 0.08, "kata_pemicu": "berlayar",
         "aset_ref": ship_pakai.ASET}
PANAH = {"jenis": "panah-serang", "pihak": "mongol",
         "rute": [[44.0, 33.0], [44.4, 33.2], [44.7, 33.3]],
         "lebar_frac": 0.013, "warna_rgb": [178, 34, 34],
         "kata_pemicu": "menyerang", "schematic": True,
         "aset_ref": panah_pakai.ASET["panah-serang"]}
BLOK = {"pihak": "mongol", "wujud": "blok", "gerak": True,
        "kata_pemicu": "maju"}
SHIELD = {"jenis": "shield", "pihak": "mongol",
          "lonlat": [44.6, 33.5], "tinggi_frac": 0.056,
          "kata_pemicu": "Hulagu", "sumber_coa": "coa",
          "aset_ref": shield_pakai.token("mongol")}


def ada(galat, potongan):
    assert any(potongan in g for g in galat), (potongan, galat)


def tes_modul():
    assert ship_pakai.validasi_kapal(KAPAL, VO, "war") == []
    for ubah, zoom, pesan in (
            ({}, "micro", "kontinu/war"),
            ({"tinggi_frac": 0.3}, "war", "di luar batas"),
            ({"tinggi_frac": 0.01}, "war", "di luar batas"),
            ({"tinggi_frac": float("nan")}, "war", "bukan angka"),
            ({"tinggi": 90}, "war", "px absolut"),
            ({"kata_pemicu": "maju"}, "war", "bukan armada"),
            ({"kata_pemicu": "kapalnya"}, "war", "tidak ada di vo"),
            ({"aset_ref": "x/kapal.png"}, "war", "terkunci"),
            ({"armada": [[44, 33]] * 8}, "war", "armada")):
        ada(ship_pakai.validasi_kapal(dict(KAPAL, **ubah), VO, zoom),
            pesan)
    assert panah_pakai.validasi_panah(PANAH, VO, "war") == []
    for ubah, pesan in (
            ({"lebar_frac": 0.05}, "di luar batas"),
            ({"kata_pemicu": "berlayar"}, "bukan gerak"),
            ({"rute": [[44, 33]]}, "rute"),
            ({"schematic": None}, "schematic"),
            ({"schematic": False}, "sumber_rute"),
            ({"aset_ref": panah_pakai.ASET["panah-rout"]}, "spesimen")):
        ada(panah_pakai.validasi_panah(dict(PANAH, **ubah), VO, "war"),
            pesan)
    ada(panah_pakai.validasi_panah(PANAH, VO, "world"), "world")
    ada(panah_pakai.validasi_panah(dict(
        PANAH, jenis="panah-rout", kata_pemicu="lari",
        aset_ref=panah_pakai.ASET["panah-rout"]),
        "Mereka lari.", "war"), "sesudah kontak")
    ada(panah_pakai.validasi_jumlah([PANAH] * 3), "> 2")
    assert shield_pakai.validasi_shield(SHIELD, VO, "war", [BLOK]) == []
    for ubah, zoom, pas, pesan in (
            ({}, "kontinu", [BLOK], "war/micro"),
            ({}, "war", [], "tidak berdiri sendiri"),
            ({"pihak": "atlantis"}, "war", [BLOK], "tidak terpetakan"),
            ({"sumber_coa": "flag"}, "war", [BLOK], "sumber_coa"),
            ({"aset_ref": shield_pakai.token("song")}, "war", [BLOK],
             "token terkunci"),
            ({"tinggi_frac": 0.2}, "war", [BLOK], "di luar batas")):
        ada(shield_pakai.validasi_shield(
            dict(SHIELD, **ubah), VO, zoom, pas), pesan)
    assert validasi_blok(BLOK, VO) == []
    ada(validasi_blok(dict(BLOK, kata_pemicu=None), VO), "tidak ada di vo")
    assert still_pakai.validasi_ukuran_gambar(1920, 1080) == []
    ada(still_pakai.validasi_ukuran_gambar(1000, 1000), "memotong")
    ada(still_pakai.validasi_ukuran_gambar(640, 360), "terlalu kecil")

# Entri uji yang lengkap: catatan kerja, sha256, dan lisensi wajib ada.
LENGKAP = {"sha256": "0" * 64, "licence": "own code", "source": "tes",
           "catatan_kerja": dict(
               dict.fromkeys(("siapa", "diminta", "alat", "cara",
                              "diperiksa"), "fixture tes"),
               tanggal="2026-12-29", versi_repo="0000000")}


def aset_map(refs):
    return {r: (dict(LENGKAP, id=r, path=p, status=s), HERE)
            for r, (p, s) in refs.items()}


def tolak(fn, potongan):
    try:
        fn()
    except (pb.TolakBeat, ValueError) as e:
        assert potongan in str(e), (potongan, e)
    else:
        raise AssertionError("harus ditolak: %s" % potongan)


def sprite(d, nama, warna):
    p = os.path.join(d, nama)
    im = Image.new("RGBA", (100, 120), (0, 0, 0, 0))
    im.paste(Image.new("RGBA", (80, 100), warna + (255,)), (10, 10))
    im.save(p)
    return p


def tes_ikon(d):
    peta = {e["aset_ref"]: sprite(
        d, os.path.basename(e["aset_ref"]), w)
        for e, w in ((KAPAL, (10, 60, 120)), (SHIELD, (20, 120, 20)))}
    refs = {r: (p, "LOCKED") for r, p in peta.items()}
    refs[PANAH["aset_ref"]] = (PANAH["aset_ref"], "LOCKED")
    plan = {"kode": "UJI", "peran": "peta", "vo": VO,
            "zoom": {"jenis": "war"}, "pasukan": [BLOK],
            "simbol": [KAPAL, PANAH, SHIELD]}
    ad = pb.Adapter({}, {}, aset_map(refs), mode="final")
    ikon = ad.ikon("UJI", plan, [])
    assert [i["jenis"] for i in ikon] == ["kapal", "panah-serang",
                                          "shield"]
    for it in ikon:
        it["xy_titik"] = [list(pb.xy_dari_lonlat_panel(
            a, b, PANEL[0])) for a, b in ikon_gambar.titik_ikon(it)]
    tolak(lambda: ad.ikon("UJI", dict(plan, zoom={"jenis": "micro"}),
                          []), "kontinu/war")
    # blok troop digambar tersendiri di war/micro, tidak di kontinu
    assert ad.pasukan("UJI", plan, PANEL, [], False) == []
    uji = pb.Adapter({}, {}, {}, mode="uji")
    tolak(lambda: uji.pasukan("UJI", plan, PANEL, [], True), "war/micro")
    tolak(lambda: uji.pasukan("UJI", dict(plan, pasukan=[dict(
        BLOK, gerak=False)]), PANEL, [], False), "diam")
    tolak(lambda: uji.pasukan("UJI", dict(plan, pasukan=[{
        "pihak": "song", "wujud": "kapal"}]), PANEL, [], False),
        "tanpa simbol kapal")

    Image.new("RGB", (1920, 1080), (220, 205, 175)).save(
        os.path.join(d, "base.png"))
    beat = {"kode": "UJI", "frame_km": 350, "base": "base.png",
            "areas": [], "ikon": ikon, "zoom_jenis": "war", "vo": VO}
    frame, dek = rfp.render_beat_peta(beat, d)
    info = {i["jenis"]: i for i in dek["ikon"]}
    assert info["kapal"]["tinggi_px"] == round(0.08 * 1080), info
    assert info["shield"]["tinggi_px"] == round(0.056 * 1080), info
    assert "Paradox" in info["shield"]["kredit"]
    dasar = frame[5, 5]
    for it in ikon:
        x, y = it["xy_titik"][len(it["xy_titik"]) // 2]
        assert not np.array_equal(frame[int(y), int(x)], dasar), it
    buruk = copy.deepcopy(beat)
    buruk["ikon"][0]["tinggi_frac"] = 0.5
    tolak(lambda: rfp.render_beat_peta(buruk, d), "di luar batas")
    return ikon


def tes_sekuens(d, ikon):
    from grammar_temporal_30s import render_sekuens
    for n in ("p0.png", "p1.png"):
        Image.new("RGB", (960, 540), (220, 205, 175)).save(
            os.path.join(d, n))
    panel = [{"base": "p%d.png" % i, "span_deg": s, "frame_km": k,
              "proyeksi": "mercator", "resep": "palet-v4",
              "bbox": [-s / 2, -s * 9 / 32, s / 2, s * 9 / 32],
              "anchor_lonlat": [0, 0], "anchor_xy": [480, 270]}
             for i, (s, k) in enumerate(((120, 12000), (40, 9000)))]
    kapal = dict(ikon[0], lonlat=[5, 3], tinggi_frac=0.06)
    panah = dict(ikon[1], rute=[[-8, -3], [0, 0], [4, 1]],
                 lebar_frac=0.01)
    beat = {"panel": panel, "areas": [], "labels": [], "pin": [],
            "ikon": [kapal, panah], "vo": VO,
            "zoom": {"mulai_detik": 0.0, "durasi_detik": 3.0},
            "durasi_detik": 3.2, "mode_uji": True}
    out = list(render_sekuens(beat, d, ukuran=(960, 540),
                              hanya_frame={0, 76}))
    for _t, f, inf in out:
        assert [i["jenis"] for i in inf["ikon"]] == [
            "panah-serang", "kapal"], inf["ikon"]
        assert inf["ikon"][1]["tinggi_px"] == round(0.06 * 540)
        assert (f != f[5, 5]).any()
    assert not np.array_equal(out[0][1], out[1][1])
    buruk = dict(beat, ikon=[dict(kapal, tinggi_frac=0.5)])
    tolak(lambda: list(render_sekuens(buruk, d, ukuran=(960, 540),
                                      hanya_frame={0})), "di luar batas")


HEAD = {"blok": "B2", "episode": 2}
EP = rel_blok.episode_data.cari(HEAD)[0]


def tes_troop_dan_legend(d):
    """R-11: lima varian blok dan legend digambar renderer sah; warna,
    varian, atau nama yang kosong ditolak, bukan dikarang."""
    warna = {"mongol": [168, 52, 42], "abbasid": [45, 105, 185],
             "song": [196, 138, 32]}
    bb = PANEL[0]["bbox"]
    ll = [[bb[0] + (bb[2] - bb[0]) * f, (bb[1] + bb[3]) / 2]
          for f in (0.2, 0.35, 0.5, 0.65, 0.8)]
    pas = [dict(BLOK, pihak=q, varian=v, warna_rgb=warna[q],
                posisi={"lonlat": p}) for q, v, p in zip(
        ("mongol", "mongol", "abbasid", "abbasid", "song"),
        ("leader", "cav", "infanteri", "arch", "vassal"), ll)]
    pas[4]["label_asal"] = "Mosul"
    leg = {"jenis": "legend", "sifat": "sementara", "entri": [
        {"pihak": "mongol", "teks": "Mongols"},
        {"pihak": "abbasid", "teks": "Abbasids"}]}
    plan = {"vo": VO, "zoom": {"jenis": "war"}, "pasukan": pas,
            "furniture": [leg]}
    ad, asal = pb.Adapter({}, {}, {}, mode="final"), []
    troop = ad.troop("UJI", plan, PANEL, asal)
    assert len(troop) == 5 and all(os.path.isfile(a["path"]) and
                                   a["jenis"] == "troop" for a in asal)
    for rusak, pesan in (({"warna_rgb": None}, "tanpa warna_rgb"),
                         ({"varian": None}, "varian"),
                         ({"posisi": {}}, "posisi.lonlat")):
        tolak(lambda: ad.troop("UJI", dict(plan, pasukan=[
            dict(pas[0], **rusak)]), PANEL, []), pesan)
    for e in ([], [{"pihak": "venice", "teks": "x"}],
              [{"pihak": "mongol", "teks": " "}]):
        tolak(lambda: ad.legend("UJI", dict(plan, furniture=[
            dict(leg, entri=e)]), troop), "legend.entri")
    Image.new("RGB", (1920, 1080), (220, 205, 175)).save(
        os.path.join(d, "base.png"))
    beat = {"kode": "UJI", "frame_km": 350, "base": "base.png",
            "areas": [], "zoom_jenis": "war", "vo": VO, "troop": troop,
            "legend": ad.legend("UJI", plan, troop), "durasi_detik": 5.0,
            "skala_akhir": 1.0}
    frame, dek = rfp.render_beat_peta(beat, d)
    for t in dek["troop"]:
        x0, y0, x1, y1 = t["kotak"]
        isi = frame[y0 + 30:y1, x0:x1].astype(int)
        beda = abs(isi - np.array(t["warna_tampil"])).sum(-1)
        assert (beda < 90).mean() > 0.15, t      # titik warna pihaknya
    tolak(lambda: rfp.render_beat_peta(dict(beat, zoom_jenis="kontinu"), d),
          "war/micro")
    ambil = []
    asli, rfp._tulis_mp4 = rfp._tulis_mp4, \
        lambda f, *_: ambil.extend(np.array(x) for x in f)
    try:
        rfp.render_beat_peta_mp4(beat, d, "x.mp4")
        tolak(lambda: rfp.render_beat_peta_mp4(
            dict(beat, durasi_detik=3.0), d, "x.mp4"), "lebih lama")
    finally:
        rfp._tulis_mp4 = asli
    pojok = [abs(f[810:1000, 45:380].astype(int) -
                 frame[810:1000, 45:380]).mean() for f in ambil[:120]]
    assert pojok[0] < 1 and pojok[48] > 5 and pojok[119] < 1, (
        pojok[0], pojok[48], pojok[119])   # muncul lalu hilang


def plan_blok():
    return {"kode": "B2-R", "peran": "rel",
            "urutan_blok": list(rel_blok.URUTAN_BLOK),
            "durasi_detik": 2.0,
            "rel_blok": {
                "timeline_ref": "t", "tile_ref": "s", "world_ref": "w",
                "tile_rect_collage": rel_blok.geometri(2, EP)["tile"],
                "world_proyeksi": "mercator", "world_resep": "palet-v4",
                "fase": [{"nama": n, "durasi_detik": d} for n, d in
                         zip(rel_blok.URUTAN_BLOK, (0.5, 0.6, 0.3, 0.3, 0.3))]}}


def tes_blok(d):
    b = plan_blok()
    assert rel_blok.validasi_rel_blok(b, HEAD) == []
    ada(rel_blok.validasi_rel_blok({"peran": "peta"}, HEAD),
        "tidak dibuka")
    ada(rel_blok.validasi_rel_blok(b, dict(HEAD, blok="B3")), "!= tile blok")
    ada(rel_blok.validasi_rel_blok(
        dict(b, urutan_blok=["world-non-wash"]), HEAD), "urutan_blok")
    # penutup world hanya bila beat berikutnya peta (2026-12-29 12:06)
    peta, still = ({"beats": [b, {"peran": p}]} for p in ("peta", "still"))
    assert rel_blok.validasi_rel_blok(b, dict(HEAD, **peta)) == []
    # 2026-12-30: peta boleh menutup pembuka juga sebelum beat bukan
    # peta, karena membawa sisa narasi JN
    assert rel_blok.validasi_rel_blok(b, dict(HEAD, **still)) == []
    lgs = copy.deepcopy(b)
    lgs["urutan_blok"] = list(rel_blok.URUTAN_LANGSUNG)
    lgs["durasi_detik"] = b["durasi_detik"] - lgs["rel_blok"]["fase"].pop()[
        "durasi_detik"]
    for k in ("world_ref", "world_proyeksi", "world_resep"):
        lgs["rel_blok"].pop(k)
    assert rel_blok.validasi_rel_blok(lgs, dict(HEAD, **still)) == []
    ada(rel_blok.validasi_rel_blok(lgs, dict(HEAD, **peta)),
        "wajib menutup")
    ok = {"jenis": rel_blok.PENGECUALIAN_SAH, "tile_sama": True,
          "alasan": "tile sama dengan prolog", "vonis": "contoh tes"}
    assert rel_blok.validasi_pengecualian(ok, "B1") == []
    ada(rel_blok.validasi_pengecualian(ok, "B2"), "blok pertama")
    ada(rel_blok.validasi_pengecualian(dict(ok, vonis=""), "B1"),
        "vonis")
    col = os.path.join(d, EP["collage"])
    Image.new("RGB", (2048, 1152), (210, 190, 150)).save(col)
    tile = os.path.join(d, "x-baghdad-rel-timeline-still-card-blok02.png")
    Image.new("RGB", (2048, 1152), (120, 20, 20)).save(tile)
    world = os.path.join(d, "world.png")
    Image.new("RGB", (1920, 1080), (20, 90, 150)).save(world)
    tetangga = {}
    for n in rel_blok.kartu_lain(2, EP):
        if n != "P":
            nama = "x-baghdad-rel-timeline-still-card-blok%02d.png" % n
            Image.new("RGB", (2048, 1152), (60, 60, 60)).save(
                os.path.join(d, nama))
            tetangga["still-card/" + nama] = (
                os.path.join(d, nama), "LOCKED")
    inti = {"t": (col, "LOCKED"), "s": (tile, "LOCKED"),
            "w": (world, "LOCKED")}
    refs = aset_map(dict(inti, **tetangga))
    # kartu tetangga tanpa still: buram dari collage, final menolak
    tolak(lambda: pb.Adapter(HEAD, {}, aset_map(inti),
                             mode="final").beat(b), "tetangga")
    uji = pb.Adapter(HEAD, {}, aset_map(inti), mode="uji")
    assert uji.beat(b)["rel_blok"]["tetangga"] == {}
    ada(uji.report["held"], "tetangga")
    ad = pb.Adapter(HEAD, {}, refs, mode="final")
    beat = ad.beat(b)
    assert beat["rel_blok"]["tile"] == tile
    tolak(lambda: ad.beat(dict(b, rel_blok=dict(
        b["rel_blok"], tile_ref="t"))), "still-card")
    mesin = rfp._RelBlok(beat, d)
    awal, akhir = mesin.frame_zoom(0), mesin.frame_buka(1)
    hitung = lambda im: int((np.asarray(im) == (120, 20, 20))
                            .all(axis=2).sum())
    # kartu berakhir jadi still layar penuh, bukan berhenti di tile
    assert hitung(awal) == 0 and hitung(akhir) == 1920 * 1080
    assert hitung(mesin._gambar_pada(1.5)) == 1920 * 1080
    assert mesin._gambar_pada(1.9).getpixel((5, 5)) == (20, 90, 150)
    dek = rfp.render_rel_blok_mp4(beat, d, os.path.join(d, "b.mp4"))
    assert dek["urutan_blok"] == list(rel_blok.URUTAN_BLOK)
    assert dek["subtitle_terbakar"] is False
    tolak(lambda: rfp.render_rel_blok_mp4(
        dict(beat, kepung=[{}]), d, os.path.join(d, "c.mp4")),
        "war/micro")


def tes_still(d):
    p = os.path.join(d, "still.png")
    Image.new("RGB", (1920, 1080), (90, 60, 30)).save(p)
    ad = pb.Adapter({}, {}, aset_map({"st": (p, "LOCKED"),
                                      "ts": (p, "UNSELECTED")}),
                    mode="final")
    plan = {"kode": "S", "peran": "still", "mode_still": "fullscreen",
            "aset_ref": "st", "durasi_detik": 1.0}
    beat = ad.beat(plan)
    dek = rfp.render_still_mp4(beat, d, os.path.join(d, "s.mp4"))
    assert dek["subtitle_terbakar"] is False
    assert os.path.getsize(os.path.join(d, "s.mp4")) > 0
    tolak(lambda: ad.beat(dict(plan, aset_ref="ts")), "HELD")
    tolak(lambda: ad.beat(dict(plan, aset_ref="hilang")), "manifest")
    assert ad.beat(dict(plan, mode_still="popup")) is None
    tolak(lambda: rfp.render_still_mp4(
        dict(beat, subtitle_terbakar=True), d,
        os.path.join(d, "t.mp4")), "subtitle")


def tes_gate():
    """Gate 04: pembuka blok + ikon. Hanya pesan aturan baru yang
    dinilai (fixture-good punya kegagalan baseline sendiri)."""
    st = os.path.join(HERE, "..", "..", "..", "04-shot-plan",
                      "story-and-shots", "review-qc")
    sys.path.insert(0, os.path.join(st, "scripts"))
    import json
    import shotplan_check as sc
    with open(os.path.join(st, "tests", "fixture-good.json"),
              encoding="utf8") as f:
        good = json.load(f)

    def gagal(ubah):
        m = copy.deepcopy(good)
        ubah(m)
        return sc.check(m)[0]

    def bersih(fails):
        return [x for x in fails if "pembuka blok" in x
                or "rel_blok" in x or "pengecualian" in x]

    assert bersih(gagal(lambda m: None)) == []
    r = lambda m: m["beats"][0]
    ada(gagal(lambda m: r(m).pop("urutan_blok")), "urutan_blok")
    ada(gagal(lambda m: r(m).pop("rel_blok")), "rel_blok{")
    ada(gagal(lambda m: m["beats"].pop(0)), "tidak dibuka Rel Timeline")
    ada(gagal(lambda m: m.update(blok="B2")), "!= tile blok")
    ada(gagal(lambda m: r(m)["inventaris_aset"].update(
        {"rel-thumbnail": {"status": "dipakai", "ref": "x" * 9}})),
        "tidak membuka blok")
    kecuali = {"jenis": rel_blok.PENGECUALIAN_SAH, "tile_sama": True,
               "alasan": "tile sama", "vonis": "contoh tes"}

    def tanpa_pembuka(m):
        m["beats"].pop(0)
        m["pengecualian_pembuka_rel"] = kecuali
    f = gagal(tanpa_pembuka)
    assert bersih(f) == [] and not any(
        "opening rel beat" in x for x in f), f
    ada(gagal(lambda m: m.update(pengecualian_pembuka_rel={})),
        "pengecualian_pembuka_rel")
    # prolog tidak diurus aturan pembuka blok
    assert not any("pembuka blok" in x for x in
                   gagal(lambda m: m.update(blok="prolog")))

    def ikon(m):
        b = m["beats"][2]
        b["simbol"] = [dict(KAPAL, tinggi_frac=0.9),
                       dict(PANAH, lebar_frac=0.9),
                       dict(SHIELD, tinggi_frac=0.9)]
    f = gagal(ikon)
    for pesan in ("(ship-rules)", "(panah-gerak-rules)",
                  "(shield-rules)", "di luar batas"):
        ada(f, pesan)
    ada(gagal(lambda m: m["beats"][2]["pasukan"][0].pop(
        "kata_pemicu")), "(troop-rules)")


def main():
    tes_gate()
    tes_modul()
    with tempfile.TemporaryDirectory() as d:
        tes_sekuens(d, tes_ikon(d))
        tes_blok(d)
        tes_still(d)
    print("PASS test_sisa_aset: gate+modul+adapter+renderer ikon "
          "proporsional, pembuka blok, still fullscreen, negatif")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
