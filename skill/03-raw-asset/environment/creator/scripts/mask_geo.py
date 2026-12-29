"""Georeferensi mask wilayah: mask ditempel menurut koordinatnya,
bukan diregangkan ke ukuran panel (R-14).

Mask sah = raster Web-Mercator dengan `bbox [lon0,lat0,lon1,lat1]`
yang tercatat di entri manifest 03 (`proyeksi: mercator`, `bbox`).
Bbox mask boleh beda dari bbox panel: mask di-warp affine ke panel.
Mask Robinson world (24 mask 20261226) tidak bisa dipakai di panel
Mercator; buat versi Mercator dengan buat_mask_panel.py.
"""
import math

from PIL import Image


def _merc(lat):
    return math.asinh(math.tan(math.radians(lat)))


def _bbox_sah(b):
    return (isinstance(b, (list, tuple)) and len(b) == 4
            and all(isinstance(x, (int, float))
                    and not isinstance(x, bool) for x in b)
            and -180 <= b[0] < b[2] <= 180
            and -85.06 < b[1] < b[3] < 85.06)


def geo_dari_entri(entri):
    """Field georeferensi apa adanya dari entri manifest 03."""
    entri = entri if isinstance(entri, dict) else {}
    return {"proyeksi": entri.get("proyeksi"),
            "bbox": entri.get("bbox")}


def cek_geo(geo, nama):
    """[pesan FAIL] mask tidak bisa ditempatkan di panel Mercator."""
    geo = geo if isinstance(geo, dict) else {}
    if geo.get("proyeksi") != "mercator":
        return ["mask %s proyeksi %r bukan 'mercator': diregangkan "
                "ke panel akan meleset (Baghdad ~285 px di span 24); "
                "buat mask Mercator dengan environment/creator/"
                "scripts/buat_mask_panel.py dan catat proyeksi+bbox "
                "di manifest 03" % (nama, geo.get("proyeksi"))]
    if not _bbox_sah(geo.get("bbox")):
        return ["mask %s bbox %r tidak sah; wajib [lon0,lat0,lon1,"
                "lat1] raster mask" % (nama, geo.get("bbox"))]
    return []


def cek_bbox_plan(bbox_plan, entri, nama, wajib=False):
    """[pesan FAIL] bbox di plan beda dari bbox aset di manifest 03
    (label/pin/jalan akan bergeser terhadap gambar). Entri tanpa
    bbox tidak bisa dibandingkan; `wajib` menolaknya (aset jalan:
    bbox plan yang ditebak dari panel menggeser simpul dari pin
    kota), selain itu tidak dinilai di sini."""
    b = (entri or {}).get("bbox")
    if wajib and entri and not _bbox_sah(b):
        return ["%s: manifest 03 tidak mencatat bbox asetnya, jadi "
                "letaknya tidak bisa diperiksa; isi bbox aset di "
                "MANIFEST environment" % nama]
    if not (_bbox_sah(b) and _bbox_sah(bbox_plan)):
        return []
    tol = 0.002 * (b[2] - b[0])
    if max(abs(x - y) for x, y in zip(b, bbox_plan)) <= tol:
        return []
    return ["%s bbox plan %r beda dari bbox aset %r di manifest 03; "
            "pakai bbox aset" % (nama, list(bbox_plan), list(b))]


def warp_mask(im, bbox_mask, bbox_panel, ukuran, nama="mask"):
    """Mask L berbbox_mask -> kanvas L `ukuran` untuk bbox_panel.

    Lon linear, lat Mercator. Di luar mask = 0; kalau isi mask
    menyentuh tepi yang masih di dalam panel, wash akan terpotong
    lurus, jadi ditolak."""
    im = im.convert("L")
    w, h = ukuran
    # koordinat tepi panel dalam piksel mask
    sx = im.width / (bbox_mask[2] - bbox_mask[0])
    atas = _merc(bbox_mask[3])
    sy = im.height / (atas - _merc(bbox_mask[1]))
    kiri = (bbox_panel[0] - bbox_mask[0]) * sx
    kanan = (bbox_panel[2] - bbox_mask[0]) * sx
    puncak = (atas - _merc(bbox_panel[3])) * sy
    dasar = (atas - _merc(bbox_panel[1])) * sy
    luar = 0.005 * (kanan - kiri)
    terpotong = [s for s, lewat, tepi in (
        ("barat", -kiri, (0, 0, 1, im.height)),
        ("timur", kanan - im.width,
         (im.width - 1, 0, im.width, im.height)),
        ("utara", -puncak, (0, 0, im.width, 1)),
        ("selatan", dasar - im.height,
         (0, im.height - 1, im.width, im.height)))
        if lewat > luar and im.crop(tepi).getextrema()[1] > 127]
    if terpotong:
        raise ValueError(
            "%s terpotong di sisi %s: bbox mask %r lebih sempit dari "
            "panel %r padahal wilayahnya berlanjut; buat mask yang "
            "menutup panel" % (nama, "/".join(terpotong),
                               list(bbox_mask), list(bbox_panel)))
    x0, x1 = max(0.0, kiri), min(float(im.width), kanan)
    y0, y1 = max(0.0, puncak), min(float(im.height), dasar)
    hasil = Image.new("L", (w, h), 0)
    if x1 <= x0 or y1 <= y0:
        return hasil
    px = w / (kanan - kiri)
    py = h / (dasar - puncak)
    dx0, dx1 = round((x0 - kiri) * px), round((x1 - kiri) * px)
    dy0, dy1 = round((y0 - puncak) * py), round((y1 - puncak) * py)
    if dx1 > dx0 and dy1 > dy0:
        hasil.paste(im.resize((dx1 - dx0, dy1 - dy0), Image.LANCZOS,
                              box=(x0, y0, x1, y1)), (dx0, dy0))
    return hasil
