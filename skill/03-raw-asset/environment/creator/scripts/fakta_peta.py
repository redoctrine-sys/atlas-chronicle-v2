#!/usr/bin/env python3
"""Fakta peta: kota pada zamannya, sungai bernama, jalan, nama alam.

Satu rumah aturan "Cek fakta peta dan label alam" (environment-rules,
Skipper 2026-12-29). Dipakai gate 04, adapter 05, dan renderer 05.
Data: result/kota/20261229-umum-environment-fakta-peta.json; tidak ada
nama kota, tahun, atau wilayah yang tertulis di kode ini.

Membuat aset jalan dari data (menolak ruas yang melewati laut):

  python3 fakta_peta.py jalan --wilayah <slug> --pita luas \\
      --bbox <lon0,lat0,lon1,lat1> --panel <panel.png> --out <jalan.png>

--panel boleh diulang; laut dibaca dari panel yang memuat titiknya.
Exit 0 = tertulis, 1 = ada ruas yang ditolak, 2 = argumen salah.
"""
import argparse
import json
import math
import os
import re
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.normpath(os.path.join(
    _HERE, "..", "..", "result", "kota",
    "20261229-umum-environment-fakta-peta.json"))
HIDUP, MENURUN = "hidup", "menurun"
DITOLAK = ("reruntuhan", "belum-ada")
JARAK_SUNGAI_PX = 45        # label ke garisnya, 1920 px [TEST]
WARNA_LAUT = (203, 194, 168)  # isi laut panel palet v4
_cache = {}


def data():
    if not _cache:
        with open(FILE, encoding="utf-8") as f:
            _cache.update(json.load(f))
        _cache["_nama"] = {n: n for n in _cache["kota"]}
        for n, k in _cache["kota"].items():
            for a in k.get("alias") or []:
                _cache["_nama"][a] = n
    return _cache


def nama_baku(teks):
    """Nama pada zamannya untuk nama/alias, atau None."""
    return data()["_nama"].get(teks)


def status_kota(teks, tahun):
    """-> (status, catatan). status: hidup / menurun / reruntuhan /
    belum-ada / belum-dicek."""
    n = nama_baku(teks)
    if n is None:
        return "belum-dicek", "tidak ada di data fakta kota"
    k = data()["kota"][n]
    if not k.get("sumber"):
        return "belum-dicek", "tanpa sumber"
    for z in k["zaman"]:
        if z["dari"] <= tahun <= z["sampai"]:
            return z["status"], z.get("catatan") or k["sumber"][0]["isi"]
    return "belum-dicek", "tahun %d tidak tercakup sumbernya (%s)" % (
        tahun, k["sumber"][0]["isi"])


def nama_kota(labels):
    return [str(l.get("teks") or l.get("nama")) for l in labels or []
            if str(l.get("kelas", "")).startswith("kota-")]


def disebut(nama, vo):
    return bool(re.search(r"(?<!\w)%s(?!\w)" % re.escape(nama),
                          str(vo or "")))


def sungai_disebut(vo):
    return [n for n in data()["sungai"] if disebut(n, vo)]


def kota_disebut(vo):
    """Nama baku kota di data fakta yang diucapkan VO, urut ucapan."""
    d, out = data(), []
    for nama, baku in d["_nama"].items():
        m = re.search(r"(?<!\w)%s(?!\w)" % re.escape(nama), str(vo or ""))
        if m:
            out.append((m.start(), baku))
    return list(dict.fromkeys(b for _, b in sorted(out)))


def cek_kota(labels, tahun, vo=None):
    """-> (salah[], belum_dicek[]) untuk kota berlabel di satu beat."""
    salah, belum = [], []
    ada = nama_kota(labels)
    for teks in ada:
        st, ket = status_kota(teks, tahun)
        baku = nama_baku(teks)
        if st in DITOLAK:
            salah.append("kota %s di peta %d: %s (%s)"
                         % (teks, tahun, st, ket))
        elif st == "belum-dicek":
            belum.append("kota %s belum dicek untuk %d: %s"
                         % (teks, tahun, ket))
        elif baku != teks:
            salah.append("kota %s: nama pada zamannya %s" % (teks, baku))
    baku_ada = {nama_baku(t) for t in ada}
    for n in kota_disebut(vo):
        if n not in baku_ada:
            salah.append("narasi menyebut %s tetapi kotanya tidak ada "
                         "di peta" % n)
    return salah, belum


def _merc(lat):
    return math.asinh(math.tan(math.radians(lat)))


def ke_px(lon, lat, bbox, ukuran=(1920, 1080)):
    a, b = _merc(bbox[1]), _merc(bbox[3])
    return ((lon - bbox[0]) / (bbox[2] - bbox[0]) * ukuran[0],
            (b - _merc(lat)) / (b - a) * ukuran[1])


def ke_lonlat(x, y, bbox, ukuran=(1920, 1080)):
    a, b = _merc(bbox[1]), _merc(bbox[3])
    return (bbox[0] + x / ukuran[0] * (bbox[2] - bbox[0]),
            math.degrees(math.atan(math.sinh(b - y / ukuran[1] * (b - a)))))


def _jarak_garis(p, garis):
    """(jarak, titik terdekat, sudut layar) p ke garis patah."""
    best = (1e18, None, 0.0)
    for a, b in zip(garis, garis[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]
        t = 0.0 if dx == dy == 0 else max(0.0, min(1.0, (
            (p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)))
        q = (a[0] + t * dx, a[1] + t * dy)
        d = math.hypot(p[0] - q[0], p[1] - q[1])
        if d < best[0]:
            best = (d, q, math.degrees(math.atan2(dy, dx)))
    return best


def nama_sungai(teks):
    return str(teks or "").replace(" R.", "").strip()


def cek_sungai(labels, bbox, ukuran=(1920, 1080)):
    """Label sungai dekat garis bernama sama. -> (salah, belum)."""
    salah, belum = [], []
    garis = {n: [ke_px(lo, la, bbox, ukuran) for lo, la in s["titik"]]
             for n, s in data()["sungai"].items()}
    for l in labels or []:
        if l.get("kelas") != "sungai" or not l.get("lonlat"):
            continue
        n = nama_sungai(l["teks"])
        if n not in garis:
            belum.append("sungai %s tidak punya garis bernama di data "
                         "fakta: jangan dilabeli" % n)
            continue
        p = ke_px(*l["lonlat"], bbox, ukuran)
        d = _jarak_garis(p, garis[n])[0]
        if d > JARAK_SUNGAI_PX * ukuran[0] / 1920:
            lain = min(((_jarak_garis(p, g)[0], m)
                        for m, g in garis.items() if m != n),
                       default=(d, n))
            salah.append("label %s berjarak %.0f px dari sungainya%s" % (
                l["teks"], d, " dan menempel di %s" % lain[1]
                if lain[0] < d else ""))
    return salah, belum


def tempat_sungai(n, bbox, dekat=None, ukuran=(1920, 1080), geser=26,
                  wilayah=None, kota=()):
    """(lonlat, sudut) label sungai n: sejajar garisnya, `geser` px di
    salah satu sisinya, dekat lonlat `dekat` (atau tengah layar), di
    tempat yang jauh dari ruas jalan dan kota."""
    g = [ke_px(lo, la, bbox, ukuran) for lo, la in
         data()["sungai"][n]["titik"]]
    mau = ke_px(*dekat, bbox, ukuran) if dekat else \
        (ukuran[0] / 2, ukuran[1] / 2)
    halang = [ke_px(*p, bbox, ukuran) for r in ruas(wilayah)
              for p in garis_ruas(r, 30)] \
        + [(x + dx, y) for x, y in (ke_px(*k, bbox, ukuran) for k in kota)
           for dx in (-130, -70, 0, 70, 130)]
    best = None
    for i, (gx, gy) in enumerate(g):
        if not (160 < gx < ukuran[0] - 160 and 120 < gy < ukuran[1] - 180):
            continue
        a, b = g[max(0, i - 8)], g[min(len(g) - 1, i + 8)]
        sudut = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        sudut = (sudut + 90) % 180 - 90
        r = math.radians(sudut)
        for sisi in (1, -1):
            x = gx + sisi * geser * math.sin(r)
            y = gy - sisi * geser * math.cos(r)
            bebas = min([math.hypot(x + t * math.cos(r) - hx,
                                    y + t * math.sin(r) - hy)
                         for hx, hy in halang
                         if abs(hx - x) < 160 and abs(hy - y) < 160
                         for t in (-60, 0, 60)] or [60])
            nilai = math.hypot(gx - mau[0], gy - mau[1]) / 6 \
                - 4 * min(bebas, 50) + abs(sudut) * 0.5
            if best is None or nilai < best[0]:
                best = (nilai, x, y, sudut)
    if best is None:
        return None
    return [round(v, 3) for v in ke_lonlat(best[1], best[2], bbox,
                                           ukuran)], round(best[3], 1)


# ------------------------------------------------------------- jalan
def ruas(wilayah, pita=None):
    w = data()["jalan"].get(wilayah) or {}
    return [r for p in ([pita] if pita else ("menengah", "luas", "dekat"))
            for r in w.get(p) or []]


def garis_ruas(r, n=80):
    """Titik lon/lat halus satu ruas, melewati `lewat` bila ada."""
    K = data()["kota"]
    t = [K[r["dari"]]["lonlat"]] + list(r.get("lewat") or []) \
        + [K[r["ke"]]["lonlat"]]
    if len(t) == 2:
        (x0, y0), (x1, y1) = t
        t = [t[0], [(x0 + x1) / 2 - (y1 - y0) * 0.035,
                    (y0 + y1) / 2 + (x1 - x0) * 0.035], t[1]]
    p = [t[0]] + t + [t[-1]]
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):   # Catmull-Rom
        for i in range(n):
            u = i / n
            out.append([0.5 * (2 * b[k] + (c[k] - a[k]) * u
                        + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * u ** 2
                        + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * u ** 3)
                        for k in (0, 1)])
    return out + [list(t[-1])]


def rute(wilayah, dari, ke, pita=None):
    """Titik lon/lat jalur terpendek antarkota lewat ruas yang ada."""
    import heapq
    G = {}
    for r in ruas(wilayah, pita):
        g = garis_ruas(r)
        L = sum(math.hypot(a[0] - b[0], a[1] - b[1])
                for a, b in zip(g, g[1:]))
        G.setdefault(r["dari"], []).append((L, r["ke"], g))
        G.setdefault(r["ke"], []).append((L, r["dari"], g[::-1]))
    H, beres = [(0.0, dari, [])], set()
    while H:
        c, u, jalur = heapq.heappop(H)
        if u == ke:
            return [p for g in jalur for p in g]
        if u in beres:
            continue
        beres.add(u)
        for L, v, g in G.get(u, ()):
            if v not in beres:
                heapq.heappush(H, (c + L, v, jalur + [g]))
    return None


def cek_jalan(labels, wilayah, pita, tahun):
    """Ujung ruas harus kota yang sah pada tahunnya. Kota tampil yang
    tidak tersambung dilaporkan pemanggil (cek_beat)."""
    salah = []
    R = ruas(wilayah, pita)
    if not R:
        return salah
    simpul = {n for r in R for n in (r["dari"], r["ke"])}
    for n in sorted(simpul):
        st = status_kota(n, tahun)[0]
        if st in DITOLAK:
            salah.append("jalan %s berujung di %s yang %s pada %d"
                         % (wilayah, n, st, tahun))
    return salah


def _berpindah(beat, k, tgl):
    """Beat yang menggambar perpindahannya: tanggal cerita = hari jatuh,
    wash pihak lama padam di kata VO, wash pihak baru sesudahnya."""
    w = {x.get("negara"): x for x in
         (beat.get("deklarasi_warna") or {}).get("wash") or []}
    lama, baru = w.get(k["dari"]) or {}, w.get(k["ke"]) or {}
    return tgl == k["tanggal"] and bool(lama.get("kata_pemicu_hilang")) \
        and (baru.get("penuh_detik") or 0) > (
            lama.get("hilang_mulai_detik") or float("inf"))


def cek_kekuasaan(beat):
    """Wilayah yang berpindah tangan di tengah cerita (`kekuasaan` di
    data). Wash dihitung dari poligon per tahun, jadi tahun yang sama
    bisa sebelum atau sesudah jatuh: beat menyatakan `tanggal_cerita`."""
    salah, belum = [], []
    tahun = beat.get("tahun_layar")
    tgl = str(beat.get("tanggal_cerita") or tahun)
    for mr in beat.get("mask_ref") or []:
        gab = {g.get("negara") for g in mr.get("gabung") or []}
        for k in data().get("kekuasaan") or []:
            if mr.get("negara") not in (k["dari"], k["ke"]) \
                    or not isinstance(tahun, int) \
                    or mr.get("tahun", tahun) > k["poligon_sampai"]:
                continue
            batas = k["tanggal"]
            if len(tgl) < 7 and tgl == batas[:4]:
                belum.append(
                    "wash %s %s: %s jatuh %s; tulis tanggal_cerita "
                    "beat ini (YYYY-MM atau YYYY-MM-DD)" % (
                        mr["negara"], tgl, k["kota"], batas))
                continue
            sesudah = tgl > batas[:len(tgl)]
            if _berpindah(beat, k, tgl):
                sesudah = mr["negara"] == k["ke"]
            if mr["negara"] == k["dari"] and sesudah:
                salah.append("wash %s pada %s: %s sudah jatuh ke %s "
                             "sejak %s" % (k["dari"], tgl, k["kota"],
                                           k["ke"], batas))
            if mr["negara"] == k["ke"] and sesudah != (
                    k["dari"] in gab):
                salah.append(
                    "wash %s pada %s %s" % (k["ke"], tgl, (
                        "belum memuat %s yang jatuh %s: tambahkan "
                        "mask_ref.gabung %s" if sesudah else
                        "sudah memuat %s padahal baru jatuh %s (%s)")
                        % (k["kota"], batas, k["dari"])))
    return salah, belum


def cek_beat(beat, geo=None):
    """Satu pintu gate 04/08 untuk beat peta zoom kontinu.
    -> (salah[], belum[]): salah = FAIL, belum = tertahan untuk final."""
    geo = geo or beat
    db = beat.get("data_blok") or {}
    labels = geo.get("labels") or []
    tahun = beat.get("tahun_layar")
    if not isinstance(tahun, int):
        return ["tahun_layar kosong: kota tidak bisa dicek"], []
    salah, belum = cek_kota(labels, tahun, beat.get("vo"))
    panel = [p for p in beat.get("panel") or [] if p.get("bbox")]
    ada = {nama_sungai(l["teks"]) for l in labels
           if l.get("kelas") == "sungai"}
    salah += ["narasi menyebut sungai %s tetapi labelnya tidak ada di "
              "peta" % n for n in sungai_disebut(beat.get("vo"))
              if n not in ada]
    s, b = cek_kekuasaan(beat)
    salah += s
    belum += b
    if panel:
        s, b = cek_sungai(labels, panel[-1]["bbox"])
        salah += s
        belum += b
    w = db.get("wilayah")
    resmi = (data()["jalan"].get(w) or {}).get("aset") or []
    for a in db.get("sumber_jalan") or []:
        if os.path.basename(str(a)) not in resmi:
            belum.append("jalan %s belum dicek (melewati laut atau berujung "
                         "di kota yang salah); yang sudah: %s" % (
                             a, ", ".join(resmi) or "belum ada"))
    salah += cek_jalan(labels, w, None, tahun)
    simpul = {n for r in ruas(w) for n in (r["dari"], r["ke"])}
    belum += ["kota %s tampil tanpa jalan ke kota lain" % n
              for n in nama_kota(labels)
              if simpul and (nama_baku(n) or n) not in simpul]
    if db.get("label_alam") is not True:
        belum.append("data_blok.label_alam belum true: nama laut, gurun, "
                     "pegunungan, dan wilayah tidak dijamin terbaca")
    return salah, belum


def peta_laut(panel_rgb):
    """Boolean laut dari warna isi laut panel palet v4."""
    import numpy as np
    from PIL import Image, ImageFilter
    a = np.asarray(panel_rgb.convert("RGB").filter(
        ImageFilter.GaussianBlur(2)), float)
    m = np.abs(a - np.array(WARNA_LAUT)).max(axis=2) < 14
    m = Image.fromarray((m * 255).astype("uint8"))
    import cv2  # sama dengan MinFilter(9) lalu MaxFilter(9), ~50x lebih cepat
    inti = np.ones((9, 9), np.uint8)
    return cv2.dilate(cv2.erode(np.asarray(m), inti), inti) > 0


def laut_di_ruas(r, panels, tepi=0.02):
    """Bagian ruas (0..1) yang jatuh di laut; panels [(bbox, laut)]."""
    g, kena, n = garis_ruas(r), 0, 0
    for lo, la in g[int(len(g) * tepi):len(g) - int(len(g) * tepi)]:
        for bbox, laut in panels:
            if bbox[0] < lo < bbox[2] and bbox[1] < la < bbox[3]:
                h, w = laut.shape
                x, y = ke_px(lo, la, bbox, (w, h))
                kena += bool(laut[min(h - 1, int(y)), min(w - 1, int(x))])
                n += 1
                break
    return kena / n if n else 0.0


def gambar_jalan(wilayah, pita, bbox, lebar=2560):
    """Layer RGBA putus-putus sepia, gaya road zoom kontinu (§1G)."""
    from PIL import Image, ImageDraw, ImageFilter
    import buat_sheet_font_pin_kecil as gaya
    h = round(lebar * (_merc(bbox[3]) - _merc(bbox[1]))
              / math.radians(bbox[2] - bbox[0]))
    k = lebar / gaya.PANEL_W
    if bbox[2] - bbox[0] > 30:  # pita lebar: kerapatan sama, bukan garis
        besar = (bbox[2] - bbox[0]) / 30  # yang ikut menebal saat dekat
        lebar, h = round(lebar * besar), round(h * besar)
    sorot, garis = (Image.new("RGBA", (lebar, h)) for _ in "ab")
    ds, dg = ImageDraw.Draw(sorot), ImageDraw.Draw(garis)
    for r in sorted(ruas(wilayah, pita), key=lambda r: r["kelas"] == "utama"):
        p = [ke_px(lo, la, bbox, (lebar, h)) for lo, la in garis_ruas(r)]
        utama = r["kelas"] == "utama"
        if utama:
            ds.line(p, fill=gaya.GLOW, width=round(22 * k), joint="curve")
        gaya.dashed(dg, p, dash=(17 if utama else 14) * k, gap=11 * k,
                    width=round((5 if utama else 4) * k),
                    fill=gaya.SEPIA if utama else gaya.SEPIA_SOFT)
    out = sorot.filter(ImageFilter.GaussianBlur(8 * k))
    out.alpha_composite(garis)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("perintah", choices=("jalan",))
    ap.add_argument("--wilayah", required=True)
    ap.add_argument("--pita", choices=("menengah", "luas", "dekat"), required=True)
    ap.add_argument("--bbox", required=True)
    ap.add_argument("--panel", action="append", required=True,
                    help="panel PNG ber-.meta.json (sumber laut)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    from PIL import Image
    bbox = [float(v) for v in a.bbox.split(",")]
    if not ruas(a.wilayah, a.pita):
        print("FAIL: wilayah %s belum punya data jalan pita %s di %s"
              % (a.wilayah, a.pita, os.path.basename(FILE)))
        return 2
    panels = []
    for p in a.panel:
        with open(p[:-4] + ".meta.json", encoding="utf-8") as f:
            panels.append((json.load(f)["bbox"], peta_laut(Image.open(p))))
    buruk = [(r, f) for r in ruas(a.wilayah, a.pita)
             for f in [laut_di_ruas(r, panels)] if f > 0]
    for r, f in buruk:
        print("FAIL: ruas %s-%s melewati laut %.0f%%"
              % (r["dari"], r["ke"], f * 100))
    if buruk:
        return 1
    gambar_jalan(a.wilayah, a.pita, bbox).save(a.out)
    print("tertulis:", a.out)
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
