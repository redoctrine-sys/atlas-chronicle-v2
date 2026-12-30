"""Tes fetch_data_luar: TANPA jaringan (opener dummy lokal).

Jalan: python3 test_fetch_data_luar.py
Cakupan: dry-run, penolakan tanpa --izinkan-unduh, tile hanya set
eksplisit, provenance/sha256 file dummy, konversi NE land
shapefile->GeoJSON (hole), traversal zip ditolak, road BELUM ADA.
"""
import hashlib
import io
import json
import os
import struct
import subprocess
import sys
import tempfile
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.abspath(os.path.join(HERE, "..", "..", "creator",
                                       "scripts"))
sys.path.insert(0, SCRIPTS)
import fetch_data_luar as F

SCRIPT = os.path.join(SCRIPTS, "fetch_data_luar.py")
NOW = "2026-12-28T12:41:40Z"


def buat_zip(member):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        for nama, data in member.items():
            zf.writestr(nama, data)
    return buf.getvalue()


def buat_shp_poligon(rings_list):
    """Shapefile poligon minimal: rings_list = [[ring, ...], ...]."""
    records = b""
    for i, rings in enumerate(rings_list):
        pts = [p for ring in rings for p in ring]
        parts, s = [], 0
        for ring in rings:
            parts.append(s)
            s += len(ring)
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        body = struct.pack("<i", 5)
        body += struct.pack("<4d", min(xs), min(ys), max(xs), max(ys))
        body += struct.pack("<2i", len(rings), len(pts))
        body += struct.pack(f"<{len(parts)}i", *parts)
        for x, y in pts:
            body += struct.pack("<2d", x, y)
        records += struct.pack(">2i", i + 1, len(body) // 2) + body
    header = bytearray(100)
    struct.pack_into(">i", header, 0, 9994)
    struct.pack_into(">i", header, 24, (100 + len(records)) // 2)
    struct.pack_into("<i", header, 28, 1000)
    struct.pack_into("<i", header, 32, 5)
    return bytes(header) + records


def buat_dbf(baris):
    fields = [("scalerank", "N", 4, 0), ("featurecla", "C", 12, 0)]
    hlen = 32 + 32 * len(fields) + 1
    rlen = 1 + sum(f[2] for f in fields)
    out = bytearray(32)
    out[0] = 0x03
    struct.pack_into("<I", out, 4, len(baris))
    struct.pack_into("<H", out, 8, hlen)
    struct.pack_into("<H", out, 10, rlen)
    for nama, tipe, ln, des in fields:
        fd = bytearray(32)
        fd[:len(nama)] = nama.encode()
        fd[11] = ord(tipe)
        fd[16] = ln
        fd[17] = des
        out += fd
    out += b"\x0d"
    for rank, cla in baris:
        out += b" " + f"{rank:4d}".encode() + cla.encode().ljust(12)
    return bytes(out) + b"\x1a"


def ring(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]


# NE land dummy: daratan + hole (model Kaspia) + pulau di dalam hole.
SHP_NE = buat_shp_poligon([[ring(0, 0, 10, 10), ring(2, 2, 4, 4),
                            ring(2.5, 2.5, 3.5, 3.5)]])
DBF_NE = buat_dbf([(1, "Land")])
ZIP_NE = buat_zip({"ne_110m_land.shp": SHP_NE,
                   "ne_110m_land.dbf": DBF_NE})
ZIP_RIVERS = buat_zip({
    "ne_10m_rivers_lake_centerlines.shp": b"dummy-shp",
    "ne_10m_rivers_lake_centerlines.dbf": b"dummy-dbf"})
GEO_CLIO = json.dumps({
    "type": "FeatureCollection",
    "features": [{"type": "Feature", "properties": {"Name": "X"},
                  "geometry": None}]}).encode()
ZIP_CLIO = buat_zip({"cliopatria.geojson": GEO_CLIO})
PNG_DUMMY = F.PNG_MAGIC + b"dummy-tile"


def opener_dummy(peta):
    def buka(url):
        assert url in peta, f"URL tak terduga (jaringan?): {url}"
        return io.BytesIO(peta[url])
    return buka


def argumen_tujuan(tmp):
    return ["--tiles-dir", os.path.join(tmp, "terrarium"),
            "--ne-land", os.path.join(tmp, "peta", "ne_110m_land.geojson"),
            "--rivers-zip", os.path.join(
                tmp, "regional", "ne_10m_rivers_lake_centerlines.zip"),
            "--cliopatria", os.path.join(tmp, "peta2",
                                         "cliopatria.geojson")]


def baca_provenance(tujuan):
    with open(F.path_provenance(tujuan), encoding="utf-8") as f:
        return json.load(f)


# ------------------------------------------------------------- parse tile
assert F.parse_tile(["4/0-1/2"], 2000) == [(4, 0, 2), (4, 1, 2)]
assert F.parse_tile(["4/0/2", "4/0/2"], 2000) == [(4, 0, 2)]
for buruk in (["4/0-16/2"], ["16/0/0"], ["4/2-0/2"], ["semua"],
              ["4/0"]):
    try:
        F.parse_tile(buruk, 2000)
        raise AssertionError(f"tile buruk lolos: {buruk}")
    except F.FetchError:
        pass
try:
    F.parse_tile(["10/0-99/0-99"], 2000)
    raise AssertionError("set tile raksasa lolos batas")
except F.FetchError:
    pass

# ------------------------------------------- CLI: dry-run + penolakan flag
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ)
    hasil = subprocess.run(
        [sys.executable, "-X", "utf8", SCRIPT, "--rencana"] + argumen_tujuan(tmp),
        capture_output=True, text=True, env=env, encoding="utf-8")
    assert hasil.returncode == 0, hasil.stderr
    assert "BELUM ADA" in hasil.stdout and "road" in hasil.stdout
    assert "TIDAK DIMINTA" in hasil.stdout  # tile tanpa --tile
    assert os.listdir(tmp) == [], "dry-run menulis file"

    hasil = subprocess.run(
        [sys.executable, "-X", "utf8", SCRIPT] + argumen_tujuan(tmp),
        capture_output=True, text=True, env=env, encoding="utf-8")
    assert hasil.returncode == 2, (hasil.returncode, hasil.stdout)
    assert "--izinkan-unduh" in hasil.stderr
    assert os.listdir(tmp) == [], "tanpa flag tetap menulis file"

    # road saja + flag: tetap ditolak, tidak ada sumber dikarang.
    hasil = subprocess.run(
        [sys.executable, "-X", "utf8", SCRIPT, "--izinkan-unduh", "--hanya", "road"]
        + argumen_tujuan(tmp), capture_output=True, text=True, env=env, encoding="utf-8")
    assert hasil.returncode == 2 and "BELUM ADA" in hasil.stderr
    assert os.listdir(tmp) == []

    # terrarium tanpa set eksplisit + flag: ditolak.
    hasil = subprocess.run(
        [sys.executable, "-X", "utf8", SCRIPT, "--izinkan-unduh", "--hanya",
         "terrarium"] + argumen_tujuan(tmp),
        capture_output=True, text=True, env=env, encoding="utf-8")
    assert hasil.returncode == 2 and "eksplisit" in hasil.stderr
    assert os.listdir(tmp) == []

# --------------------------------- fetch dummy penuh + provenance/sha256
with tempfile.TemporaryDirectory() as tmp:
    peta = {
        F.URL_TERRARIUM.format(z=4, x=0, y=2): PNG_DUMMY,
        F.URL_TERRARIUM.format(z=4, x=1, y=2): PNG_DUMMY + b"2",
        F.URL_NE_LAND: ZIP_NE,
        F.URL_NE_RIVERS: ZIP_RIVERS,
        F.URL_CLIOPATRIA: ZIP_CLIO,
    }
    rc = F.main(["--izinkan-unduh", "--tile", "4/0-1/2"]
                + argumen_tujuan(tmp),
                opener=opener_dummy(peta), now=NOW)
    assert rc == 0

    tile = os.path.join(tmp, "terrarium", "4", "0", "2.png")
    assert open(tile, "rb").read() == PNG_DUMMY
    # Provenance tile di root TERRARIUM_TILES_DIR, bukan folder z/x.
    prov = baca_provenance(os.path.join(
        tmp, "terrarium", "provenance-data-luar.json"))["entri"]
    assert not os.path.exists(os.path.join(
        tmp, "terrarium", "4", "0", "provenance-data-luar.json"))
    entri = prov["terrarium:4/0/2"]
    assert entri["sha256"] == hashlib.sha256(PNG_DUMMY).hexdigest()
    assert entri["atribusi"] == F.ATRIBUSI_TERRARIUM
    assert entri["dicatat_pada"] == NOW and entri["status"] == "diunduh"
    gabungan = prov["terrarium:set:z4/x0-1/y2-2"]["sha256_gabungan"]
    h = hashlib.sha256()
    for x, data in ((0, PNG_DUMMY), (1, PNG_DUMMY + b"2")):
        h.update(f"4/{x}/2.png\0".encode())
        h.update(data)
    assert gabungan == h.hexdigest()

    ne = os.path.join(tmp, "peta", "ne_110m_land.geojson")
    geo = json.load(open(ne, encoding="utf-8"))
    feat = geo["features"][0]
    assert feat["properties"] == {"scalerank": 1, "featurecla": "Land"}
    # outer+hole = poligon 1, pulau dalam hole = poligon 2.
    assert feat["geometry"]["type"] == "MultiPolygon"
    polys = feat["geometry"]["coordinates"]
    assert len(polys) == 2 and len(polys[0]) == 2 and len(polys[1]) == 1
    prov_ne = baca_provenance(ne)["entri"]["ne-land"]
    assert prov_ne["sha256_zip_sumber"] == \
        hashlib.sha256(ZIP_NE).hexdigest()
    assert prov_ne["sha256"] == F.sha256_file(ne)
    assert "Public domain" in prov_ne["lisensi"]
    assert os.path.isfile(os.path.join(tmp, "peta", "ne_110m_land.zip"))

    rivers = os.path.join(tmp, "regional",
                          "ne_10m_rivers_lake_centerlines.zip")
    assert open(rivers, "rb").read() == ZIP_RIVERS
    assert baca_provenance(rivers)["entri"]["ne-rivers"]["sha256"] == \
        hashlib.sha256(ZIP_RIVERS).hexdigest()

    clio = os.path.join(tmp, "peta2", "cliopatria.geojson")
    assert open(clio, "rb").read() == GEO_CLIO
    prov_clio = baca_provenance(clio)["entri"]["cliopatria"]
    assert prov_clio["sha256"] == hashlib.sha256(GEO_CLIO).hexdigest()
    assert prov_clio["sha256_zip_sumber"] == \
        hashlib.sha256(ZIP_CLIO).hexdigest()
    assert prov_clio["lisensi"] == "CC BY 4.0"
    assert prov_clio["atribusi"] == F.ATRIBUSI_CLIOPATRIA

    # Jalan kedua tanpa --timpa: semua dilewati, opener meledak bila
    # dipanggil (bukti nol jaringan), provenance jujur soal file lama.
    def opener_terlarang(url):
        raise AssertionError(f"jaringan disentuh: {url}")
    rc = F.main(["--izinkan-unduh", "--tile", "4/0-1/2"]
                + argumen_tujuan(tmp),
                opener=opener_terlarang, now=NOW)
    assert rc == 0
    entri = baca_provenance(clio)["entri"]["cliopatria"]
    assert entri["status"] == "sudah-ada-dilewati"
    assert "tidak diklaim" in entri["catatan"]

# ------------------------------------------------------- traversal zip
with tempfile.TemporaryDirectory() as tmp:
    jahat = buat_zip({"../cliopatria.geojson": GEO_CLIO})
    rc = F.main(["--izinkan-unduh", "--hanya", "cliopatria"]
                + argumen_tujuan(tmp),
                opener=opener_dummy({F.URL_CLIOPATRIA: jahat}),
                now=NOW)
    assert rc == 1
    assert not os.path.exists(os.path.join(tmp, "cliopatria.geojson"))
    assert not os.path.exists(os.path.join(
        tmp, "peta2", "cliopatria.geojson"))

    for nama in ("../evil", "/abs/evil", "a/../../evil", "a\\..\\evil"):
        zpath = os.path.join(tmp, "jahat.zip")
        with open(zpath, "wb") as f:
            f.write(buat_zip({nama: b"x"}))
        try:
            F.buka_zip_aman(zpath, 1 << 20)
            raise AssertionError(f"traversal lolos: {nama}")
        except F.FetchError:
            pass

    # Symlink member ditolak.
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        info = zipfile.ZipInfo("cliopatria.geojson")
        info.external_attr = 0o120777 << 16
        zf.writestr(info, GEO_CLIO)
    zpath = os.path.join(tmp, "symlink.zip")
    with open(zpath, "wb") as f:
        f.write(buf.getvalue())
    try:
        F.buka_zip_aman(zpath, 1 << 20)
        raise AssertionError("symlink zip lolos")
    except F.FetchError:
        pass

# ---------------------------------------------- magic salah tidak dipasang
with tempfile.TemporaryDirectory() as tmp:
    rc = F.main(["--izinkan-unduh", "--tile", "4/0/2"]
                + argumen_tujuan(tmp),
                opener=opener_dummy({
                    F.URL_TERRARIUM.format(z=4, x=0, y=2):
                    b"<html>bukan png</html>"}),
                now=NOW)
    assert rc == 1
    assert not os.path.exists(
        os.path.join(tmp, "terrarium", "4", "0", "2.png"))

print("OK test_fetch_data_luar: dry-run, penolakan tanpa flag, "
      "tile eksplisit, provenance/sha dummy, NE shp->geojson+hole, "
      "traversal+symlink ditolak, road BELUM ADA")
