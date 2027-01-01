#!/usr/bin/env python3
"""Pembuka blok Rel Timeline — satu definisi gate 04 / adapter /
renderer.

Vonis Skipper 2026-12-28 20:27 WIB persis: "Dan juga aturan rel
timeleine sebagai pembuka block dengan model transisi sama dengan
ketika prolog." Tiap blok bukan prolog dibuka: Rel Timeline
(collage, leader line ke tile blok) -> match-zoom ke still card
blok itu (dua layer satu kamera log-linear ease in-out, sama
dengan prolog) -> kartu membuka jadi still landscape aslinya ->
still itu ditahan layar penuh -> potong langsung ke world map
non-wash -> zoom kontinu beat berikutnya. Bila beat berikutnya bukan
peta, potongannya langsung ke beat itu (urutan_untuk).

Keputusan Skipper 2026-12-29 09:34 WIB persis: "ketika ke still
card, aku ingin sampai fullscreen, jadi awalan block tetap
gambar still"; bentuknya 09:53 WIB persis: "jangan still
framenya diperbesar, tapi zoom berhentimu ketika screeen menjadi
full, atau transisikan ketika udah full diatas dan bawah dari
still timeline yang berbentuk kotak cropped lalu menjadi
landscape still asli". Selama zoom hanya kamera yang bergerak:
kartu tetap kotak cropped dan tidak menutup kartu tetangga. Zoom
berhenti saat kartu penuh dari tepi atas sampai bawah layar,
lalu potongannya membuka ke kiri dan kanan; gambar di tengah
tidak bergeser dan tidak berubah skala. Aturan lama "zoom
berhenti di tile, rail tetap terlihat" SUPERSEDED untuk pembuka
blok.
Model prolog terkunci tidak diubah dan tidak diurus modul ini.
Rel Thumbnail hanya judul episode, tidak membuka blok.

Rect tile diambil dari tata collage model v7 terkunci
(rel_timeline_collage.susun) atas data episode plan itu
(episode_data, ../support/data-episode/episode-*.json), bukan diketik bebas.
Header plan/beat (episode_id / episode / tahun_episode) wajib
cocok dengan data: episode lain yang menyalin rect atau collage
ditolak di gate 04, adapter, dan renderer (satu definisi ini).
"""
import math
import os
import pathlib
import re
import sys

_HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(_HERE))
import episode_data  # noqa: E402

URUTAN_BLOK = ("rel-timeline", "match-zoom-tile-blok",
               "buka-still-landscape", "still-layar-penuh",
               "world-non-wash")
# Beat sesudah pembuka bukan peta: still pembuka langsung dipotong ke
# beat itu, tanpa peta dunia kosong di antaranya (Skipper 2026-12-29
# 12:06 WIB: "jeda hening antara rel timeline ke fullscreen itu ke
# still toko itu kurangi 1 detik").
URUTAN_LANGSUNG = URUTAN_BLOK[:-1]
URUTAN_SAH = (URUTAN_BLOK, URUTAN_LANGSUNG)
PENGECUALIAN_SAH = "blok-pertama-sesudah-prolog"
# Detik baku tiap fase pembuka (klip blok 5, Skipper 2026-12-29 10:05
# dan 12:06 WIB) [TEST]. Hanya still yang boleh lebih lama, yaitu bila
# kalimat jembatan (JN) lebih panjang dari pembukanya.
# DIGANTI Skipper 2026-12-30 ("Setuju"): still ditahan persis 2 detik;
# sisa narasi JN tampil di atas peta dunia (fase world-non-wash, juga
# bila beat berikutnya bukan peta).
FASE_DETIK = {"rel-timeline": 1.3, "match-zoom-tile-blok": 3.2,
              "buka-still-landscape": 1.0, "still-layar-penuh": 2.0}


def cek_fase_detik(fase):
    """[pesan] fase pembuka yang menyimpang dari FASE_DETIK."""
    out = []
    for f in fase or []:
        baku, d = FASE_DETIK.get(f.get("nama")), f.get("durasi_detik")
        if baku is None or not isinstance(d, (int, float)):
            continue
        if abs(d - baku) > 1e-6:
            out.append("fase %s %g detik, baku %g%s" % (
                f["nama"], d, baku,
                " (sisa narasi JN di world-non-wash)"
                if f["nama"] == "still-layar-penuh" else ""))
    return out


def urutan_sah(v):
    return isinstance(v, (list, tuple)) and tuple(v) in URUTAN_SAH


def urutan_untuk(peran_berikut):
    """Urutan pembuka menurut peran beat sesudahnya."""
    return URUTAN_BLOK if peran_berikut == "peta" else URUTAN_LANGSUNG


def ref_wajib(beat):
    """Field ref rel_blok yang wajib untuk urutan beat ini."""
    return ("timeline_ref", "tile_ref") + (
        () if tuple(beat.get("urutan_blok") or ()) == URUTAN_LANGSUNG
        else ("world_ref",))


def _collage():
    sys.path.insert(0, str(_HERE))
    import rel_timeline_collage
    return rel_timeline_collage


def blok_prolog(blok):
    return "prolog" in str(blok or "").lower()


def nomor_blok(blok, ep=None):
    """'B3' / 'blok-3' -> 3; 'epilog' -> blok epilog data episode
    (tanpa ep: None, tidak ditebak); selain itu None."""
    teks = str(blok or "").strip().lower()
    if "epilog" in teks:
        return ep["epilog_blok"] if ep else None
    m = re.fullmatch(r"(?:blok|b)[\s\-_]*0*(\d+)", teks)
    return int(m.group(1)) if m else None


def geometri(n, ep):
    """Rect tile, node rail, fokus crop blok n (koordinat
    collage) data episode ep, atau None bila tidak punya tile."""
    if ep is None:
        return None
    c = _collage()
    ubin = c.susun(ep)
    if n not in ubin or n == c.P:
        return None
    return _geometri_ubin(c, ubin[n], n, ep)


def _geometri_ubin(c, u, n, ep):
    return {"tile": list(u["still"]), "node": [u["stem"], c.rail_y(n, ep)],
            "fokus": c.konteks(ep)[0][n].fokus, "ukuran": [c.W, c.H],
            "ubin": u,
            "warna_rel": list(ep["arcs"][c.konteks(ep)[1][n]][2])}


PETA_PROLOG = "base-map-world-mercator"  # isi kartu prolog


def kartu_lain(n, ep):
    """{kunci: geometri} semua kartu collage selain blok n; tile
    prolog berkunci 'P'."""
    c = _collage()
    return {k: _geometri_ubin(c, u, k, ep)
            for k, u in c.susun(ep).items() if k != n}


def detik_chip(fase):
    """Kotak tahun muncul saat kartu mulai membuka. Sebelum itu
    tempatnya dipakai judul episode di timeline (review klip blok 5,
    2026-12-29)."""
    t = 0.0
    for f in fase:
        if f["nama"] == "buka-still-landscape":
            break
        t += float(f["durasi_detik"])
    return round(t, 3)


def rect_akhir_zoom(crop_tile, crop_penuh, layar):
    """Rect kartu di layar saat zoom berhenti = tempat potongan itu
    berada di still layar penuh. crop_tile dihitung dari `fokus`
    kartu di data episode (rumus collage), bukan ditebak, jadi
    membukanya kartu tidak menggeser gambar. ValueError bila
    potongan tidak setinggi penuh still: tidak ada titik berhenti
    yang penuh atas-bawah."""
    W, H = layar
    kx = W / (crop_penuh[2] - crop_penuh[0])
    ky = H / (crop_penuh[3] - crop_penuh[1])
    r = [(crop_tile[0] - crop_penuh[0]) * kx,
         (crop_tile[1] - crop_penuh[1]) * ky,
         (crop_tile[2] - crop_penuh[0]) * kx,
         (crop_tile[3] - crop_penuh[1]) * ky]
    if r[1] > 0.5 or r[3] < H - 0.5:
        raise ValueError(
            "potongan still card tidak setinggi penuh still "
            "landscape (atas %.0f, bawah %.0f dari %d px): zoom "
            "tidak bisa berhenti penuh atas-bawah" % (r[1], r[3], H))
    return r


def kamera_tile(e, tile, akhir, layar):
    """Zoom kamera saja: rect kartu e=0 `tile` -> e=1 `akhir`.
    -> (skala, titik collage di tengah layar, rect kartu)."""
    W, H = layar
    s = math.exp(e * math.log(
        (akhir[3] - akhir[1]) / (tile[3] - tile[1])))
    pusat = []
    for i, layar_i in ((0, W), (1, H)):
        a = (tile[i] + tile[i + 2]) / 2
        b = (akhir[i] + akhir[i + 2]) / 2
        pusat.append(a - (a + (b - a) * e - layar_i / 2) / s)
    return s, tuple(pusat), [
        (tile[i] - pusat[i % 2]) * s + (W, H)[i % 2] / 2
        for i in range(4)]


def jendela_buka(e, akhir, lebar):
    """Tepi kiri dan kanan potongan still saat membuka."""
    return akhir[0] * (1 - e), akhir[2] + (lebar - akhir[2]) * e


def _teks(v):
    return isinstance(v, str) and bool(v.strip())


def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) \
        and math.isfinite(x)


def cek_nama_ref(ep, n, timeline=None, tile=None):
    """Ref/path berupa nama file wajib milik data episode ep."""
    galat = []
    if _teks(timeline) and timeline.lower().endswith(".png") \
            and os.path.basename(timeline) != ep["collage"] \
            and os.path.basename(timeline) not in ep.get("collage_lama", []):
        # collage_lama: plan naskah lama tetap bisa dinilai ulang
        galat.append("timeline %r bukan collage %s episode %s"
                     % (timeline, ep["collage"], ep["episode_id"]))
    if _teks(tile) and tile.lower().endswith(".png"):
        akhir = "-blok%02d.png" % n
        nama = os.path.basename(tile)
        if ep["still_card_mengandung"] not in nama \
                or not nama.endswith(akhir):
            galat.append("tile %r bukan still-card blok itu (%s, "
                         "memuat %r)" % (tile, akhir,
                                         ep["still_card_mengandung"]))
    return galat


def cek_collage_prolog(header, timeline):
    """Prolog: collage rel-timeline wajib milik episode header."""
    if not (_teks(timeline)
            and "rel-timeline-collage" in os.path.basename(timeline)):
        return []
    ep, galat = episode_data.cari(header)
    return galat or cek_nama_ref(ep, 0, timeline=timeline)


def validasi_rel_blok(beat, header):
    """-> daftar galat beat pembuka blok. header = dict plan
    (shot-plan/adapter) atau beat renderer: blok, episode,
    episode_id, tahun_episode."""
    header = header if isinstance(header, dict) else {}
    blok = header.get("blok")
    galat = []
    if beat.get("peran") != "rel":
        return ["blok %r tidak dibuka Rel Timeline: beat pertama "
                "peran %r, wajib rel ber-urutan_blok %s"
                % (blok, beat.get("peran"), list(URUTAN_BLOK))]
    urutan = beat.get("urutan_blok")
    if not urutan_sah(urutan):
        galat.append("urutan_blok %r != persis %r atau %r"
                     % (urutan, list(URUTAN_BLOK), list(URUTAN_LANGSUNG)))
        urutan = list(URUTAN_BLOK)
    lain = [b for b in header.get("beats") or [] if isinstance(b, dict)]
    if len(lain) > 1 and urutan_sah(beat.get("urutan_blok")):
        mau = urutan_untuk(lain[1].get("peran"))
        # peta dunia boleh menutup pembuka sebelum beat bukan peta:
        # ia membawa sisa narasi JN (2026-12-30)
        if tuple(urutan) != mau and mau == URUTAN_BLOK:
            galat.append(
                "beat sesudah pembuka berperan %r: %s" % (
                    lain[1].get("peran"),
                    "world-non-wash wajib menutup pembuka"))
    rel = beat.get("rel_blok")
    if not isinstance(rel, dict):
        return galat + ["rel_blok{timeline_ref,tile_ref,world_ref,"
                        "tile_rect_collage,world_proyeksi,world_resep,"
                        "fase} hilang"]
    dunia = "world_ref" in ref_wajib(beat)
    for k in ref_wajib(beat):
        if not _teks(rel.get(k)):
            galat.append("rel_blok.%s kosong" % k)
    ep, galat_ep = episode_data.cari(header)
    galat += galat_ep
    n = nomor_blok(blok, ep)
    geo = geometri(n, ep) if n is not None else None
    if ep is not None and geo is None:
        galat.append("header blok %r tidak punya tile di data "
                     "episode %s" % (blok, ep["episode_id"]))
    if geo is not None:
        galat += cek_nama_ref(ep, n, rel.get("timeline_ref"),
                              rel.get("tile_ref"))
    if geo is not None and rel.get("tile_rect_collage") != geo["tile"]:
        galat.append("rel_blok.tile_rect_collage %r != tile blok %r "
                     "di collage %r" % (rel.get("tile_rect_collage"),
                                        blok, geo["tile"]))
    if dunia and (rel.get("world_proyeksi") != "mercator"
                  or rel.get("world_resep") != "palet-v4"):
        galat.append("rel_blok world wajib world_proyeksi mercator + "
                     "world_resep palet-v4 (sama dengan prolog)")
    fase = rel.get("fase")
    if not (isinstance(fase, list)
            and [f.get("nama") if isinstance(f, dict) else None
                 for f in fase] == list(urutan)
            and all(_num(f.get("durasi_detik"))
                    and f["durasi_detik"] > 0 for f in fase)):
        galat.append("rel_blok.fase wajib urut persis %r ber-"
                     "durasi_detik > 0" % (list(urutan),))
    elif not _num(beat.get("durasi_detik")) or abs(
            sum(f["durasi_detik"] for f in fase)
            - beat["durasi_detik"]) > 1e-6:
        galat.append("jumlah durasi fase != durasi_detik beat")
    if beat.get("subtitle_terbakar") is True:
        galat.append("pembuka blok bersih subtitle (burn-in 07)")
    return galat + cek_tanda(rel)


# kota-tambahan sah: renderer label §1H mewajibkan kelas itu untuk
# kota peran tambahan (perbaikan Kowalski auto 2027-01-01)
TANDA_KELAS = ("negara", "kota-penting", "kota-cerita", "kota-tambahan")


def cek_tanda(rel):
    """Peta pembuka yang tampil lebih dari 2 detik wajib menyebut
    wilayah atau titik yang dibahas (Skipper 2026-12-30)."""
    tanda = rel.get("tanda") or []
    lama = sum(f.get("durasi_detik") or 0 for f in rel.get("fase") or []
               if isinstance(f, dict) and f.get("nama") == "world-non-wash")
    if lama > 2.0 and not tanda:
        return ["peta pembuka %.1f detik tanpa rel_blok.tanda: isi nama "
                "wilayah atau titik yang dibahas sebelum/sesudahnya" % lama]
    for t in tanda:
        if not (isinstance(t, dict) and _teks(t.get("teks"))
                and t.get("kelas") in TANDA_KELAS
                and isinstance(t.get("lonlat"), list)
                and len(t["lonlat"]) == 2 and all(map(_num, t["lonlat"]))):
            return ["rel_blok.tanda %r harus {teks, kelas %s, lonlat}"
                    % (t, "/".join(TANDA_KELAS))]
    return []


def validasi_path(n, timeline, tile, header):
    """Path ter-resolve wajib collage + still-card episode header."""
    ep, galat = episode_data.cari(header)
    if galat:
        return galat
    if os.path.basename(timeline) != ep["collage"]:
        galat.append("timeline %r bukan collage %s episode %s"
                     % (timeline, ep["collage"], ep["episode_id"]))
    akhir = "-blok%02d.png" % n
    nama = os.path.basename(tile)
    if ep["still_card_mengandung"] not in nama or not nama.endswith(akhir):
        galat.append("tile %r bukan still-card blok itu (%s, memuat %r)"
                     % (tile, akhir, ep["still_card_mengandung"]))
    return galat


def validasi_pengecualian(x, blok):
    """Pengecualian tertulis tanpa pembuka rel (header plan)."""
    if not isinstance(x, dict):
        return ["pengecualian_pembuka_rel bukan objek"]
    galat = []
    if x.get("jenis") != PENGECUALIAN_SAH or x.get("tile_sama") is not True:
        galat.append("pengecualian_pembuka_rel hanya %r dengan "
                     "tile_sama: true" % PENGECUALIAN_SAH)
    if nomor_blok(blok) != 1:
        galat.append("pengecualian_pembuka_rel hanya blok pertama "
                     "sesudah prolog, bukan %r" % blok)
    if not _teks(x.get("alasan")) or not _teks(x.get("vonis")):
        galat.append("pengecualian_pembuka_rel wajib alasan + vonis "
                     "tertulis")
    return galat
