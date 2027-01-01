#!/usr/bin/env python3
"""Mask wilayah Web-Mercator untuk panel peta (R-14).

buat_mask_wilayah.py menghasilkan mask Robinson satu dunia; mask
itu meleset kalau dipakai di panel Mercator. Skrip ini merasterkan
poligon yang sama langsung ke bbox panel, tanpa mengarang poligon.

Sumber poligon (salah satu):
  --poligon   GeoJSON hasil buat_mask_wilayah.py (bawaan: subset
              Baghdad 1258/1264 di result/mask/), atau
  --cliopatria dataset utuh Cliopatria, untuk pihak/tahun lain;
              nama dataset lewat --pihak id="Name".
Bbox (salah satu):
  --panel-meta <panel>.meta.json dari render_panel_dem.py (boleh
              berulang; satu mask per panel), atau
  --bbox=lon0,lat0,lon1,lat1 --ukuran 2560x1440 (pakai = supaya
              bujur negatif terbaca)

Contoh:
  python3 buat_mask_panel.py --pihak abbasid --tahun 1258 \\
      --panel-meta ../../result/base-map/...span24-uji.meta.json \\
      --out-dir /tmp/mask
  python3 buat_mask_panel.py --cliopatria cliopatria.geojson \\
      --pihak "latin=Latin Empire" --tahun 1204 \\
      --bbox=16,34.5,40,46.2 --ukuran 2560x1440 --out-dir /tmp/mask \\
      --episode konstantinopel

  # semua mask yang diminta satu shot plan (blok mana pun):
  python3 buat_mask_panel.py --plan plan.json --out-dir ../../result/mask \
      --masuk-manifest --out-plan plan-baru.json --siapa "..." \
      --diminta "..." --diperiksa "..."

--plan membaca `mask_ref[]{negara,tahun}` dan `panel[]` tiap beat,
membuat mask yang belum ada, dan menulis plan baru yang ref-nya
sudah Mercator. Panel yang tidak disentuh wilayahnya = null.
Pihak yang tidak punya poligon Cliopatria pada tahun itu memakai luas
perkiraan dari ../support/wilayah/ (keputusan pengguna 2026-12-31):
dipotong ke darat panel, tepi lembut, ditandai `perkiraan`. Pihak yang
tidak ada di keduanya = galat bernama.

Keluaran per panel: PNG mode L + .meta.json. Field `entri_manifest`
di meta siap disalin ke MANIFEST environment: memuat proyeksi+bbox
yang diwajibkan gate 04/adapter/renderer. Status selalu TEST: mask
belum dikunci (vonis 5 Skipper 2026-12-28).

Butuh numpy + PIL. Tepi mask = tepi poligon sumber (tanpa goyangan
cat air skala dunia); renderer sendiri yang menghaluskannya.
"""
import argparse
import datetime
import hashlib
import json
import math
import os
import pathlib
import sys

import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from buat_mask_wilayah import (KOREKSI, LICENCE, PETA_NAMA,  # noqa: E402
                               PREFIX, fill_part, ll_parts)
from mask_geo import _bbox_sah, _merc  # noqa: E402
import wilayah_perkiraan  # noqa: E402
sys.path.append(str(pathlib.Path(__file__).resolve().parents[3]))
import asset_manifest  # noqa: E402  catatan kerja

RESULT = pathlib.Path(__file__).resolve().parents[2] / "result" / "mask"
CATATAN_KERJA = {}      # diisi main(): perintah ini sendiri
POLIGON = RESULT / f"{PREFIX}-poligon-sumber.geojson"
SS = 2
LAT_MAKS = 85.05


def _tulis_manifest(p, isi):
    """Akhir baris manifest yang ada dipertahankan."""
    akhir = b"\r\n" if b"\r\n" in p.read_bytes() else b"\n"
    teks = json.dumps(isi, indent=2, ensure_ascii=False) + "\n"
    p.write_bytes(teks.encode("utf-8").replace(b"\n", akhir))


def pilih_fitur(features, cid, nama, tahun):
    """Satu fitur untuk pihak+tahun. `nama` boleh tuple (nama berganti
    zaman, dicoba berurutan). Tahun persis tidak ada snapshotnya:
    snapshot terdekat berjarak <=5 tahun dipakai DAN dicatat di
    properties["snapshot_terdekat"] (masuk meta mask), tidak diam-diam
    — mis. Latin/Nicaea 1205 memakai snapshot 1206-1209 karena
    Cliopatria mulai 1206 walau pihaknya berdiri 1204. Lebih jauh
    dari 5 tahun = galat, poligon tidak dikarang."""
    nama_list = nama if isinstance(nama, (tuple, list)) else (nama,)
    def punya(p):
        if p.get("id_kanonik") is not None:  # subset repo
            return p["id_kanonik"] == cid and p["tahun_irisan"] == tahun
        return (p.get("Name") in nama_list and p.get("Type") == "POLITY"
                and p["FromYear"] <= tahun <= p["ToYear"])
    cocok = [f for f in features if punya(f["properties"])]
    # nama lebih awal di tuple menang bila dua-duanya cocok
    cocok.sort(key=lambda f: nama_list.index(f["properties"].get("Name"))
               if f["properties"].get("Name") in nama_list else 99)
    if cocok:
        return cocok[0]
    calon = []
    for f in features:
        p = f["properties"]
        if p.get("Name") in nama_list and p.get("Type") == "POLITY":
            jarak = min(abs(tahun - p["FromYear"]), abs(tahun - p["ToYear"]))
            if jarak <= 5:
                calon.append((jarak, nama_list.index(p["Name"]), f))
    if calon:
        jarak, _, f = min(calon, key=lambda x: (x[0], x[1]))
        p = dict(f["properties"])
        p["snapshot_terdekat"] = {
            "tahun_diminta": tahun, "from_year": p["FromYear"],
            "to_year": p["ToYear"], "jarak_tahun": jarak,
            "catatan": "snapshot Cliopatria terdekat; tahun persis "
                       "tidak ada snapshotnya, batas bukan klaim "
                       "persis tahun diminta"}
        return dict(f, properties=p)
    ada = sorted({
        "%s %s" % (p.get("id_kanonik"), p.get("tahun_irisan"))
        if p.get("id_kanonik") is not None else
        "%s-%s" % (p["FromYear"], p["ToYear"])
        for p in (f["properties"] for f in features)
        if p.get("id_kanonik") == cid or p.get("Name") in nama_list})
    raise ValueError(
        "%s %d: %d poligon cocok di sumber (tersedia: %s); "
        "poligon tidak dikarang" % (cid, tahun, len(cocok),
                                    ", ".join(ada) or "tidak ada"))


# Lubang poligon yang di layar lebih kecil dari ini (bagian lebar
# frame, 24 px pada 1920) habis tertutup garis border dua sisi dan
# tampil sebagai bercak, bukan enklave; diisi dan dicatat di meta.
LUBANG_MIN_FRAK = 24 / 1920.0


def raster(geometri, bbox, ukuran, potong=None, catatan=None):
    """Poligon lon/lat -> mask L Mercator bbox pada `ukuran`."""
    w, h = ukuran[0] * SS, ukuran[1] * SS
    atas, bawah = _merc(bbox[3]), _merc(bbox[1])

    def px(titik, geser):
        lat = np.clip(titik[:, 1], -LAT_MAKS, LAT_MAKS)
        return np.column_stack([
            (titik[:, 0] + geser - bbox[0]) / (bbox[2] - bbox[0]) * w,
            (atas - np.arcsinh(np.tan(np.radians(lat))))
            / (atas - bawah) * h])

    kanvas = Image.new("L", (w, h), 0)
    for luar, lubang in ll_parts(geometri):
        # poligon yang melewati 180 derajat digambar ulang tergeser
        for geser in (-360.0, 0.0, 360.0):
            if luar[:, 0].max() + geser < bbox[0] \
                    or luar[:, 0].min() + geser > bbox[2]:
                continue
            dalam = [px(x, geser) for x in lubang]
            besar = [x for x in dalam
                     if np.ptp(x, axis=0).max() >= LUBANG_MIN_FRAK * w]
            if catatan is not None:
                catatan["lubang_kecil_diisi"] = catatan.get(
                    "lubang_kecil_diisi", 0) + len(dalam) - len(besar)
            fill_part(kanvas, px(luar, geser), besar)
    if potong:
        lon, lat = potong
        x, y = px(np.array([[lon, lat]], float), 0.0)[0]
        if x < w and y > 0:
            kanvas.paste(0, (max(0, round(x)), 0, w,
                             min(h, max(0, round(y)))))
    return kanvas.resize(ukuran, Image.BOX)


def panel_dari_meta(path):
    m = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    return m["bbox"], tuple(m["panel_px"]), m.get("nama") or \
        pathlib.Path(path).name.split(".")[0]


# tepi lembut luas perkiraan, sebagai bagian lebar panel
LEMBUT_PERKIRAAN = 0.008


def pilih_atau_perkiraan(features, cid, nama, tahun, data=None):
    """Poligon sumber untuk pihak+tahun; bila sumber tidak punya, luas
    perkiraan. Tidak ada di keduanya = galat pilih_fitur."""
    try:
        return pilih_fitur(features, cid, nama, tahun)
    except ValueError:
        f = wilayah_perkiraan.fitur(cid, tahun, data)
        if f is None:
            raise
        return f


def lembutkan_ke_darat(im, dasar):
    """Mask perkiraan: tepi dikaburkan lalu laut/danau panel dibuang."""
    from fakta_peta import peta_laut
    im = im.filter(ImageFilter.GaussianBlur(LEMBUT_PERKIRAAN * im.width))
    laut = peta_laut(Image.open(dasar).convert("RGB").resize(im.size))
    a = np.array(im)
    a[laut] = 0
    return Image.fromarray(a)


def gabung_fitur(features, cid, tahun, gabung, data=None):
    """Poligon pihak + poligon pihak yang sudah ia taklukkan sesudah
    tanggal tertentu. Batasnya tetap batas Cliopatria kedua poligon;
    dasar sejarahnya `kekuasaan` di data fakta peta."""
    f = pilih_atau_perkiraan(features, cid, PETA_NAMA.get(cid), tahun,
                             data)
    if not gabung:
        return f, ""
    luar, nama = list(ll_koordinat(f["geometry"])), []
    for g in gabung:
        h = pilih_fitur(features, g["negara"],
                        PETA_NAMA.get(g["negara"]), g["tahun"])
        luar += ll_koordinat(h["geometry"])
        nama.append(g["negara"])
    return dict(f, geometry={"type": "MultiPolygon",
                             "coordinates": luar}), \
        "-sesudah-" + "-".join(nama)


def ll_koordinat(geometri):
    return geometri["coordinates"] \
        if geometri["type"] == "MultiPolygon" \
        else [geometri["coordinates"]]


def buat(fitur, cid, tahun, bbox, ukuran, label, out_dir, episode,
         tanggal, sumber, akhiran="", dasar=None, data_wilayah=None):
    # potongan dari data episode (Suriah dilepas dari mamluk 1258,
    # sama dengan mask Robinson)
    potong = wilayah_perkiraan.potong(cid, tahun, data_wilayah)
    catatan = {}
    im = raster(fitur["geometry"], bbox, ukuran, potong, catatan)
    p = fitur["properties"]
    perkiraan = bool(p.get("perkiraan"))
    if perkiraan:
        if dasar is None or not pathlib.Path(dasar).is_file():
            raise ValueError("%s %d: luas perkiraan butuh gambar panel "
                             "dasar untuk dipotong ke darat" % (cid, tahun))
        im = lembutkan_ke_darat(im, dasar)
        akhiran += "-perkiraan"
    isi = np.asarray(im) > 127
    if not isi.any():
        raise ValueError("%s %d tidak menyentuh panel %s"
                         % (cid, tahun, label))
    nama = "%s-%s-environment-mask-%s-%d%s-mercator-%s.png" % (
        tanggal, episode, cid, tahun, akhiran, label)
    path = pathlib.Path(out_dir) / nama
    im.save(path, optimize=True)
    data = path.read_bytes()
    entri = {
        "name": "mask/" + nama, "size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "licence": LICENCE,
        "status": "[TEST pending Skipper] mask Mercator per panel; "
                  "belum vonis mata, belum dikunci",
        "status_kunci": "TEST",
        "source": "creator/scripts/buat_mask_panel.py dari " + sumber,
        "proyeksi": "mercator", "bbox": [float(x) for x in bbox],
        "catatan_kerja": dict(CATATAN_KERJA)}
    if perkiraan:
        entri["perkiraan"] = True
        entri["licence"] = ("Luas perkiraan buatan repo "
                            "(wilayah_perkiraan.py), bukan Cliopatria")
        entri["source"] = ("creator/scripts/wilayah_perkiraan.py; "
                           "rujukan untuk dicek: " + p["rujukan"])
        entri["status"] = ("[TEST] luas PERKIRAAN, jangkar belum "
                           "diverifikasi; bukan batas negara")
    meta = {
        "id_kanonik": cid, "tahun_irisan": tahun,
        "nama_cliopatria": p.get("nama_cliopatria") or p.get("Name"),
        "from_year": p.get("from_year", p.get("FromYear")),
        "to_year": p.get("to_year", p.get("ToYear")),
        "koreksi": KOREKSI.get((cid, tahun), ""),
        "ukuran_px": list(ukuran), "panel": label,
        "px_penuh": int(isi.sum()), **catatan,
        **({"snapshot_terdekat": p["snapshot_terdekat"]}
           if p.get("snapshot_terdekat") else {}),
        **({"perkiraan": True, "jangkar": p["jangkar"],
            "rujukan": p["rujukan"]} if perkiraan else {}),
        "entri_manifest": entri}
    path.with_suffix(".meta.json").write_text(json.dumps(
        meta, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return path


def _mask_cocok(nama, bbox, ukuran):
    """Mask lama hanya dipakai ulang bila bbox dan ukurannya sama;
    nama panel yang sama bisa berarti bidang lain di episode lain."""
    meta = RESULT.parent / (nama[:-4] + ".meta.json")
    if not meta.is_file():
        return False
    m = json.loads(meta.read_text(encoding="utf-8"))
    lama = (m.get("entri_manifest") or {}).get("bbox")
    return bool(lama) and list(m.get("ukuran_px") or []) == list(ukuran) \
        and all(abs(float(a) - float(b)) < 1e-6
                for a, b in zip(lama, bbox))


def dari_plan(plan, fitur, out_dir, episode, tanggal, sumber,
              masuk_manifest, data_wilayah=None):
    """Buat mask semua beat plan; -> (plan baru, daftar entri)."""
    base = {e["name"]: e for e in json.loads(
        (RESULT.parent / "MANIFEST.json").read_text(encoding="utf-8"))}
    jadi, baru = {}, []

    def satu(cid, tahun, ref, gabung=()):
        kunci = (cid, tahun, ref, tuple(
            (g["negara"], g["tahun"]) for g in gabung))
        if kunci in jadi:
            return jadi[kunci]
        meta = RESULT.parent / (ref[:-4] + ".meta.json")
        if ref not in base or not meta.is_file():
            raise ValueError("panel %r tidak ada di MANIFEST atau tanpa "
                             ".meta.json" % ref)
        bbox, uk, label = panel_dari_meta(meta)
        f, ekor = gabung_fitur(fitur, cid, tahun, gabung, data_wilayah)
        tanda = "-perkiraan" if f["properties"].get("perkiraan") else ""
        akhir = "-mask-%s-%d%s%s-mercator-%s.png" % (
            cid, tahun, ekor, tanda, label)
        ada = [n for n in base if n.endswith(akhir)
               and _mask_cocok(n, bbox, uk)]
        if ada:
            jadi[kunci] = ada[0]
            return ada[0]
        try:
            path = buat(f, cid, tahun, bbox, uk, label, out_dir,
                        episode, tanggal, sumber, ekor,
                        RESULT.parent / ref, data_wilayah)
        except ValueError as e:
            if "tidak menyentuh panel" not in str(e):
                raise
            jadi[kunci] = None
            return None
        entri = json.loads(path.with_suffix(".meta.json").read_text(
            encoding="utf-8"))["entri_manifest"]
        baru.append(entri)
        jadi[kunci] = entri["name"]
        print("TEST", path)
        return entri["name"]

    for b in plan.get("beats") or []:
        panel = [p.get("base_ref") for p in b.get("panel") or []]
        for mr in b.get("mask_ref") or []:
            if not panel:
                raise ValueError("%s: mask_ref tanpa panel"
                                 % b.get("kode"))
            lama = {mr.get("ref"), *(mr.get("mask_panel_ref") or [])}
            refs = [satu(mr["negara"], mr["tahun"], p,
                         mr.get("gabung") or ()) for p in panel]
            if refs[-1] is None:
                raise ValueError(
                    "%s: %s %s tidak terlihat di panel akhir %s"
                    % (b.get("kode"), mr["negara"], mr["tahun"],
                       panel[-1]))
            mr["ref"], mr["mask_panel_ref"] = refs[-1], refs
            ar = b.get("aset_ref")
            if isinstance(ar, list):
                b["aset_ref"] = [x for x in ar if x not in lama] \
                    + [refs[-1]]
    if masuk_manifest and baru:
        p = RESULT.parent / "MANIFEST.json"
        isi = json.loads(p.read_text(encoding="utf-8")) + baru
        _tulis_manifest(p, isi)
    return plan, baru


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--plan", help="shot plan: buat semua mask yang "
                                   "dimintanya")
    ap.add_argument("--out-plan", help="plan dengan ref mask baru")
    ap.add_argument("--masuk-manifest", action="store_true",
                    help="tambahkan entri ke MANIFEST environment "
                         "(out-dir wajib result/mask)")
    ap.add_argument("--pihak", action="append", default=[],
                    help='id kanonik, atau id="Name" Cliopatria')
    ap.add_argument("--tahun", type=int)
    ap.add_argument("--poligon", default=str(POLIGON))
    ap.add_argument("--cliopatria")
    ap.add_argument("--gabung", action="append", default=[],
                    metavar="PIHAK:TAHUN",
                    help="tambah wilayah yang sudah ditaklukkan --pihak")
    ap.add_argument("--panel-meta", action="append", default=[])
    ap.add_argument("--bbox")
    ap.add_argument("--ukuran", default="2560x1440")
    ap.add_argument("--episode", help="nama episode di nama file; bawaan "
                                      "slug data wilayah")
    ap.add_argument("--perkiraan", help="data wilayah episode (JSON); "
                                        "bawaan dipilih dari header plan")
    ap.add_argument("--tanggal", default=None,
                    help="YYYYMMDD nama file; bawaan hari ini")
    ap.add_argument("--out-dir", required=True)
    for k in ("siapa", "diminta", "diperiksa"):
        ap.add_argument("--" + k, default="",
                        help="catatan_kerja: " + asset_manifest.CATATAN[k])
    a = ap.parse_args()
    catatan = asset_manifest.catatan_skrip(a.siapa, a.diminta, a.diperiksa)
    CATATAN_KERJA.clear()
    CATATAN_KERJA.update(catatan)
    try:
        sumber = a.cliopatria or a.poligon
        fitur = json.loads(pathlib.Path(sumber).read_text(
            encoding="utf-8"))["features"]
        tanggal = a.tanggal or datetime.date.today().strftime("%Y%m%d")
        if a.masuk_manifest and pathlib.Path(a.out_dir).resolve() \
                != RESULT.resolve():
            raise ValueError("--masuk-manifest hanya untuk --out-dir "
                             "%s" % RESULT)
        kurang = asset_manifest.kurang_catatan(catatan)
        if a.masuk_manifest and kurang:
            raise ValueError("; ".join(kurang) + " -> isi --siapa "
                             "--diminta --diperiksa")
        isi_plan = json.loads(pathlib.Path(a.plan).read_text(
            encoding="utf-8")) if a.plan else None
        wilayah = wilayah_perkiraan.pilih(isi_plan, a.perkiraan)
        episode = a.episode or (wilayah[0].get("slug")
                                if len(wilayah) == 1 else None)
        if not episode:
            raise ValueError("data wilayah episode ini tidak tunggal: beri "
                             "--episode (dan --perkiraan)")
        if a.plan:
            os.makedirs(a.out_dir, exist_ok=True)
            plan, baru = dari_plan(
                isi_plan, fitur, a.out_dir, episode, tanggal,
                pathlib.Path(sumber).name, a.masuk_manifest, wilayah)
            if a.out_plan:
                pathlib.Path(a.out_plan).write_text(json.dumps(
                    plan, indent=1, ensure_ascii=False) + "\n",
                    encoding="utf-8")
            print("mask baru:", len(baru))
            return 0
        if not a.pihak or a.tahun is None:
            raise ValueError("beri --plan, atau --pihak dan --tahun")
        panel = [panel_dari_meta(m) for m in a.panel_meta]
        dasar = {p[2]: m.replace(".meta.json", ".png")
                 for p, m in zip(panel, a.panel_meta)}
        if a.bbox:
            b = [float(x) for x in a.bbox.split(",")]
            uk = tuple(int(x) for x in a.ukuran.lower().split("x"))
            panel.append((b, uk, "bbox-%d" % round(b[2] - b[0])))
        if not panel:
            raise ValueError("beri --panel-meta atau --bbox")
        for b, uk, label in panel:
            if not _bbox_sah(b) or len(uk) != 2 or min(uk) < 16:
                raise ValueError("panel %s bbox/ukuran tidak sah: "
                                 "%r %r" % (label, b, uk))
        os.makedirs(a.out_dir, exist_ok=True)
        baru = []
        for ph in a.pihak:
            cid, _, nama = ph.partition("=")
            f = pilih_atau_perkiraan(fitur, cid,
                                     nama or PETA_NAMA.get(cid), a.tahun,
                                     wilayah)
            ekor = ""
            if a.gabung:
                f, ekor = gabung_fitur(fitur, cid, a.tahun, [
                    {"negara": x.partition(":")[0],
                     "tahun": int(x.partition(":")[2])} for x in a.gabung],
                    wilayah)
            for b, uk, label in panel:
                path = buat(f, cid, a.tahun, b, uk, label,
                            a.out_dir, episode, tanggal,
                            pathlib.Path(sumber).name, ekor,
                            dasar.get(label), wilayah)
                print("TEST", path)
                baru.append(json.loads(path.with_suffix(
                    ".meta.json").read_text(encoding="utf-8"))
                    ["entri_manifest"])
        if a.masuk_manifest:
            p = RESULT.parent / "MANIFEST.json"
            nama = {e["name"] for e in baru}
            isi = [e for e in json.loads(p.read_text(encoding="utf-8"))
                   if e["name"] not in nama] + baru
            _tulis_manifest(p, isi)
    except (ValueError, OSError, KeyError) as e:
        print("FAIL buat_mask_panel:", e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
