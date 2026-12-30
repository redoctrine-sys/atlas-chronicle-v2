#!/usr/bin/env python3
"""Fetch data di luar repo (MANIFEST-DATA-LUAR.md di root repo).

Satu perintah untuk mengambil data yang tidak ada di repo:
tile DEM Terrarium (hanya set z/x/y yang diminta eksplisit),
Natural Earth land 110m (zip shapefile -> GeoJSON), Natural Earth
rivers 10m (zip apa adanya, konsumen membaca zip), dan Cliopatria
(zip -> cliopatria.geojson). Road TIDAK diunduh: builder dan sumber
datanya BELUM ADA (manifest §5), dilaporkan apa adanya.

URL terverifikasi pencarian web 2026-12-28:
  Terrarium  https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png
             (endpoint yang sama sudah dipakai render_panel_dem.py)
  NE land    https://naciscdn.org/naturalearth/110m/physical/ne_110m_land.zip
  NE rivers  https://naciscdn.org/naturalearth/10m/physical/ne_10m_rivers_lake_centerlines.zip
  Cliopatria https://raw.githubusercontent.com/Seshat-Global-History-Databank/cliopatria/HEAD/cliopatria.geojson.zip
             (HEAD = default branch repo; ref belum dipin ke
             tag/commit — pin lewat --cliopatria-url bila perlu.
             Sha256 hasil fetch dicatat, jadi drift terlihat.)

Keamanan unduh (aturan manifest + izin tile):
  - Tanpa --izinkan-unduh: TIDAK mengunduh apa pun. Rencana dicetak
    lalu exit 2 (penolakan jelas). --rencana/--dry-run mencetak
    rencana yang sama dengan exit 0, tetap nol unduhan, nol file.
  - Tile DEM hanya set yang disebut --tile z/x/y atau
    z/x0-x1/y0-y1 (boleh diulang); tanpa --tile tidak ada tile
    yang diambil, dan total tile dibatasi --maks-tile.
  - File tujuan yang sudah ada dilewati (cache), kecuali --timpa.
  - Zip divalidasi sebelum dipasang: nama member traversal
    (../, absolut, backslash, symlink) ditolak; ukuran unduhan dan
    hasil ekstrak dibatasi --maks-unduh-mb.
  - Setiap hasil fetch mencatat sha256 (file terpasang + zip
    sumber bila ada), URL, lisensi, dan atribusi ke
    provenance-data-luar.json di folder tujuan masing-masing.
    File lama yang dilewati dicatat statusnya apa adanya; asal
    file lama TIDAK diklaim berasal dari URL ini.

Tujuan mengikuti env/argumen yang sudah dipakai repo:
  TERRARIUM_TILES_DIR      (render_panel_dem.py)
  NATURAL_EARTH_RIVERS_ZIP (render_panel_dem.py / plain_tier.py)
  CLIOPATRIA_GEOJSON       (buat_mask_wilayah.py / plain_tier.py)
  NE land: --ne-land / env NE_LAND_GEOJSON / $NATURAL_EARTH_DIR/
           ne_110m_land.geojson / path NE_LAND base_map_palet_v4.py

Contoh:
  fetch_data_luar.py --rencana
  fetch_data_luar.py --izinkan-unduh
  fetch_data_luar.py --izinkan-unduh --tile 4/0-15/2-11
  fetch_data_luar.py --izinkan-unduh --hanya cliopatria,ne-land

Dependensi: stdlib saja.
"""
import argparse
import datetime
import hashlib
import io
import json
import os
import struct
import sys
import tempfile
import urllib.request
import zipfile

HOME = os.path.expanduser("~")

URL_TERRARIUM = ("https://s3.amazonaws.com/elevation-tiles-prod/"
                 "terrarium/{z}/{x}/{y}.png")
URL_NE_LAND = ("https://naciscdn.org/naturalearth/110m/physical/"
               "ne_110m_land.zip")
URL_NE_RIVERS = ("https://naciscdn.org/naturalearth/10m/physical/"
                 "ne_10m_rivers_lake_centerlines.zip")
URL_CLIOPATRIA = ("https://raw.githubusercontent.com/"
                  "Seshat-Global-History-Databank/cliopatria/HEAD/"
                  "cliopatria.geojson.zip")

ATRIBUSI_TERRARIUM = (
    "Mapzen; Europe terrain data produced using Copernicus data and "
    "information funded by the European Union — EU-DEM layers; United "
    "States 3DEP and global GMTED2010 and SRTM terrain data courtesy "
    "of the U.S. Geological Survey; Global ETOPO1 terrain data U.S. "
    "National Oceanic and Atmospheric Administration.")
ATRIBUSI_NE = "Natural Earth"
ATRIBUSI_CLIOPATRIA = ("Map data: Cliopatria (Seshat Global History "
                       "Databank), CC BY 4.0 — borders approximate")

NAMA_PROVENANCE = "provenance-data-luar.json"
SKEMA_PROVENANCE = "fetch-data-luar/1"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
ZIP_MAGIC = b"PK\x03\x04"


class FetchError(RuntimeError):
    """Kegagalan fetch yang dilaporkan apa adanya (exit 1)."""


# ---------------------------------------------------------------- tujuan

def tujuan_dari_env(env=None):
    env = os.environ if env is None else env
    ne_land = env.get("NE_LAND_GEOJSON")
    if not ne_land and env.get("NATURAL_EARTH_DIR"):
        ne_land = os.path.join(env["NATURAL_EARTH_DIR"],
                               "ne_110m_land.geojson")
    if not ne_land:
        ne_land = (f"{HOME}/workspace/produksi-1204/peta/"
                   "ne_110m_land.geojson")
    return {
        "tiles_dir": env.get(
            "TERRARIUM_TILES_DIR",
            f"{HOME}/workspace/produksi-1258/assets-ep2-20261223/"
            "terrarium"),
        "rivers_zip": env.get(
            "NATURAL_EARTH_RIVERS_ZIP",
            f"{HOME}/workspace/produksi-1204/peta/regional/"
            "ne_10m_rivers_lake_centerlines.zip"),
        "cliopatria": env.get(
            "CLIOPATRIA_GEOJSON",
            f"{HOME}/workspace/produksi-1258/assets-ep2-20261223/"
            "peta/cliopatria.geojson"),
        "ne_land": ne_land,
    }


# ------------------------------------------------------------------ tile

def _rentang(s, nama, z):
    if "-" in s:
        a, b = s.split("-", 1)
        lo, hi = int(a), int(b)
    else:
        lo = hi = int(s)
    n = 2 ** z
    if not (0 <= lo <= hi < n):
        raise FetchError(
            f"--tile {nama} {s} di luar 0..{n - 1} untuk z{z}")
    return lo, hi


def parse_tile(specs, maks_tile):
    """--tile z/x/y | z/x0-x1/y0-y1 (diulang) -> [(z, x, y)] unik urut.

    Hanya set eksplisit ini yang pernah diunduh; tidak ada set
    bawaan/diam-diam."""
    tiles = []
    for spec in specs or []:
        bagian = spec.split("/")
        if len(bagian) != 3:
            raise FetchError(
                f"--tile {spec!r} bukan bentuk z/x/y atau "
                "z/x0-x1/y0-y1")
        try:
            z = int(bagian[0])
            x0, x1 = _rentang(bagian[1], "x", z)
            y0, y1 = _rentang(bagian[2], "y", z)
        except ValueError:
            raise FetchError(f"--tile {spec!r} bukan angka/range sah")
        if not (0 <= z <= 15):
            raise FetchError(f"--tile z{z} di luar 0..15 (Terrarium)")
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                tiles.append((z, x, y))
    tiles = sorted(set(tiles))
    if len(tiles) > maks_tile:
        raise FetchError(
            f"set tile diminta {len(tiles)} tile > --maks-tile "
            f"{maks_tile}; persempit range atau naikkan batas "
            "dengan sadar")
    return tiles


# ---------------------------------------------------------------- rencana

def bangun_rencana(args, env=None):
    """Daftar item rencana; murni membaca keadaan file, nol jaringan."""
    t = tujuan_dari_env(env)
    tiles_dir = args.tiles_dir or t["tiles_dir"]
    ne_land = args.ne_land or t["ne_land"]
    rivers = args.rivers_zip or t["rivers_zip"]
    clio = args.cliopatria or t["cliopatria"]
    tiles = parse_tile(args.tile, args.maks_tile)
    hanya = set(args.hanya) if args.hanya else None

    def mau(item_id):
        return hanya is None or item_id in hanya

    rencana = []
    if mau("terrarium"):
        if tiles:
            for z, x, y in tiles:
                tujuan = os.path.join(tiles_dir, str(z), str(x),
                                      f"{y}.png")
                rencana.append({
                    "id": f"terrarium:{z}/{x}/{y}", "jenis": "tile",
                    "z": z, "x": x, "y": y,
                    "url": URL_TERRARIUM.format(z=z, x=x, y=y),
                    "tujuan": tujuan,
                    "lisensi": "per-constituent (lihat atribusi)",
                    "atribusi": ATRIBUSI_TERRARIUM,
                    "sudah_ada": _ada(tujuan),
                    "dir_provenance": tiles_dir,
                })
        else:
            rencana.append({
                "id": "terrarium", "jenis": "tile-tidak-diminta",
                "url": URL_TERRARIUM, "tujuan": tiles_dir,
                "lisensi": "per-constituent (lihat atribusi)",
                "atribusi": ATRIBUSI_TERRARIUM, "sudah_ada": False,
                "catatan": ("TIDAK DIMINTA: tile hanya diambil untuk "
                            "set eksplisit --tile z/x0-x1/y0-y1, "
                            "mis. --tile 4/0-15/2-11 (world panel)"),
            })
    if mau("ne-land"):
        rencana.append({
            "id": "ne-land", "jenis": "ne-land", "url": URL_NE_LAND,
            "tujuan": ne_land,
            "lisensi": "Public domain (Natural Earth)",
            "atribusi": ATRIBUSI_NE, "sudah_ada": _ada(ne_land),
            "dir_provenance": os.path.dirname(os.path.abspath(ne_land)),
            "catatan": ("zip shapefile dikonversi ke GeoJSON "
                        "(hole poligon dipertahankan); zip sumber "
                        "disimpan di samping tujuan"),
        })
    if mau("ne-rivers"):
        rencana.append({
            "id": "ne-rivers", "jenis": "ne-rivers",
            "url": URL_NE_RIVERS, "tujuan": rivers,
            "lisensi": "Public domain (Natural Earth)",
            "atribusi": ATRIBUSI_NE, "sudah_ada": _ada(rivers),
            "dir_provenance": os.path.dirname(os.path.abspath(rivers)),
            "catatan": "zip dipasang apa adanya (konsumen membaca zip)",
        })
    if mau("cliopatria"):
        rencana.append({
            "id": "cliopatria", "jenis": "cliopatria",
            "url": args.cliopatria_url or URL_CLIOPATRIA,
            "tujuan": clio, "lisensi": "CC BY 4.0",
            "atribusi": ATRIBUSI_CLIOPATRIA,
            "sudah_ada": _ada(clio),
            "dir_provenance": os.path.dirname(os.path.abspath(clio)),
            "catatan": ("cliopatria.geojson diekstrak dari zip; ref "
                        "HEAD belum dipin, sha dicatat saat fetch"),
        })
    if mau("road"):
        rencana.append({
            "id": "road", "jenis": "road", "url": None,
            "tujuan": None, "lisensi": None, "atribusi": None,
            "sudah_ada": False,
            "catatan": ("BELUM ADA: builder road dan sumber data "
                        "jalan belum ada di repo (manifest §5); "
                        "tidak diunduh, tidak dikarang"),
        })
    return rencana


def _ada(path):
    return os.path.isfile(path) and os.path.getsize(path) > 0


def cetak_rencana(rencana, out=sys.stdout):
    tiles = [it for it in rencana if it["jenis"] == "tile"]
    ringkas_tile = False
    for it in rencana:
        if it["jenis"] == "tile":
            if ringkas_tile:
                continue
            ringkas_tile = True
            ada = sum(1 for t in tiles if t["sudah_ada"])
            print(f"- terrarium: {len(tiles)} tile diminta "
                  f"eksplisit ({ada} sudah ada, "
                  f"{len(tiles) - ada} belum)", file=out)
            print(f"    contoh : {tiles[0]['id']} "
                  f"{tiles[0]['url']}", file=out)
            print(f"    tujuan : {tiles[0]['dir_provenance']}"
                  "/{z}/{x}/{y}.png", file=out)
            print(f"    lisensi: {tiles[0]['lisensi']}", file=out)
            continue
        status = "SUDAH ADA" if it["sudah_ada"] else "belum ada"
        print(f"- {it['id']}: {status}", file=out)
        if it["url"]:
            print(f"    url    : {it['url']}", file=out)
        if it["tujuan"]:
            print(f"    tujuan : {it['tujuan']}", file=out)
        if it.get("lisensi"):
            print(f"    lisensi: {it['lisensi']}", file=out)
        if it.get("catatan"):
            print(f"    catatan: {it['catatan']}", file=out)


# ------------------------------------------------------------- provenance

def path_provenance(tujuan):
    return os.path.join(os.path.dirname(os.path.abspath(tujuan)),
                        NAMA_PROVENANCE)


def baca_provenance(path):
    if not os.path.exists(path):
        return {"skema": SKEMA_PROVENANCE, "entri": {}}
    try:
        data = json.load(open(path, encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise FetchError(
            f"provenance {path} tidak terbaca ({e}); perbaiki/"
            "pindahkan dulu, tidak ditimpa diam-diam")
    if not isinstance(data, dict) or not isinstance(
            data.get("entri"), dict):
        raise FetchError(
            f"provenance {path} bukan skema {SKEMA_PROVENANCE}; "
            "tidak ditimpa diam-diam")
    return data


def tulis_provenance(dir_tujuan, kunci, entri):
    path = os.path.join(os.path.abspath(dir_tujuan),
                        NAMA_PROVENANCE)
    data = baca_provenance(path)
    data["skema"] = SKEMA_PROVENANCE
    data["entri"][kunci] = entri
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path),
                               prefix=".provenance-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2,
                      sort_keys=True)
            f.write("\n")
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    return path


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blok in iter(lambda: f.read(1 << 20), b""):
            h.update(blok)
    return h.hexdigest()


def _sekarang(now=None):
    if now is not None:
        return now
    return datetime.datetime.now(datetime.timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%SZ")


# ------------------------------------------------------------------ unduh

def _opener_bawaan(url):
    if not url.startswith("https://"):
        raise FetchError(f"URL bukan https, ditolak: {url}")
    req = urllib.request.Request(
        url, headers={"User-Agent": "atlas-fetch-data-luar"})
    return urllib.request.urlopen(req, timeout=60)


def unduh_ke_temp(url, dir_tujuan, maks_bytes, opener=None):
    """Unduh streaming ke file temp di folder tujuan.

    Balikan (path_temp, sha256, ukuran). Pemanggil wajib memindahkan
    atau menghapus temp. Ukuran > maks_bytes = gagal, temp dihapus."""
    opener = opener or _opener_bawaan
    os.makedirs(dir_tujuan, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=dir_tujuan, prefix=".fetch-",
                               suffix=".tmp")
    h = hashlib.sha256()
    ukuran = 0
    try:
        sumber = opener(url)
        if isinstance(sumber, (bytes, bytearray)):
            sumber = io.BytesIO(bytes(sumber))
        with sumber, os.fdopen(fd, "wb") as f:
            while True:
                blok = sumber.read(1 << 20)
                if not blok:
                    break
                ukuran += len(blok)
                if ukuran > maks_bytes:
                    raise FetchError(
                        f"unduhan {url} melebihi batas "
                        f"{maks_bytes} byte; dihentikan")
                h.update(blok)
                f.write(blok)
    except BaseException:
        try:
            os.close(fd)
        except OSError:
            pass
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    if ukuran == 0:
        os.unlink(tmp)
        raise FetchError(f"unduhan {url} kosong (0 byte)")
    return tmp, h.hexdigest(), ukuran


def _pasang_atomik(tmp, tujuan):
    os.makedirs(os.path.dirname(os.path.abspath(tujuan)),
                exist_ok=True)
    os.replace(tmp, tujuan)


def _cek_magic(path, magic, apa):
    with open(path, "rb") as f:
        awal = f.read(len(magic))
    if awal != magic:
        raise FetchError(
            f"{apa} bukan format yang diharapkan (magic "
            f"{awal!r} != {magic!r}); tidak dipasang")


# -------------------------------------------------------------- zip aman

def cek_member_aman(info):
    """Tolak traversal/absolut/backslash/symlink pada member zip."""
    nama = info.filename
    if not nama or nama.endswith("/"):
        return  # entri folder; tidak diekstrak sebagai file
    if "\\" in nama:
        raise FetchError(f"member zip backslash ditolak: {nama!r}")
    if nama.startswith("/") or (len(nama) > 1 and nama[1] == ":"):
        raise FetchError(f"member zip absolut ditolak: {nama!r}")
    if any(bagian == ".." for bagian in nama.split("/")):
        raise FetchError(f"member zip traversal ditolak: {nama!r}")
    mode = (info.external_attr >> 16) & 0o170000
    if mode == 0o120000:
        raise FetchError(f"member zip symlink ditolak: {nama!r}")


def buka_zip_aman(path, maks_bytes):
    """ZipFile yang semua membernya lolos cek + total ekstrak wajar."""
    _cek_magic(path, ZIP_MAGIC, "unduhan zip")
    try:
        zf = zipfile.ZipFile(path)
    except zipfile.BadZipFile as e:
        raise FetchError(f"zip tidak sah: {e}")
    total = 0
    for info in zf.infolist():
        cek_member_aman(info)
        total += info.file_size
        if total > maks_bytes:
            zf.close()
            raise FetchError(
                f"total ekstrak zip {total} byte melebihi batas "
                f"{maks_bytes} byte; ditolak (dugaan zip bomb)")
    return zf


def ekstrak_member_aman(zf, info, tujuan, maks_bytes):
    """Ekstrak satu member ke path tujuan persis; balikan (sha, ukuran)."""
    cek_member_aman(info)
    dir_tujuan = os.path.dirname(os.path.abspath(tujuan))
    os.makedirs(dir_tujuan, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=dir_tujuan, prefix=".fetch-",
                               suffix=".tmp")
    h = hashlib.sha256()
    ukuran = 0
    try:
        with zf.open(info) as sumber, os.fdopen(fd, "wb") as f:
            while True:
                blok = sumber.read(1 << 20)
                if not blok:
                    break
                ukuran += len(blok)
                if ukuran > maks_bytes:
                    raise FetchError(
                        f"ekstrak {info.filename} melebihi batas "
                        f"{maks_bytes} byte; dihentikan")
                h.update(blok)
                f.write(blok)
        os.replace(tmp, tujuan)
    except BaseException:
        try:
            os.close(fd)
        except OSError:
            pass
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    return h.hexdigest(), ukuran


def _pilih_member(zf, nama_diharapkan, akhiran, apa):
    file_member = [i for i in zf.infolist()
                   if not i.filename.endswith("/")]
    persis = [i for i in file_member
              if os.path.basename(i.filename) == nama_diharapkan]
    if len(persis) == 1:
        return persis[0]
    if len(persis) > 1:
        raise FetchError(
            f"zip {apa} memuat {len(persis)} member bernama "
            f"{nama_diharapkan}; ambigu, ditolak")
    cocok = [i for i in file_member
             if i.filename.lower().endswith(akhiran)]
    if len(cocok) == 1:
        return cocok[0]
    raise FetchError(
        f"zip {apa} tidak memuat member {nama_diharapkan} yang "
        f"jelas (member: {[i.filename for i in file_member]}); "
        "tidak ditebak")


# ------------------------------------------------- NE land: shp -> geojson

def _baca_dbf(data):
    """DBF III sederhana -> [dict properti] (stdlib, tanpa pyshp)."""
    if len(data) < 33:
        return []
    nrec = struct.unpack("<I", data[4:8])[0]
    hlen = struct.unpack("<H", data[8:10])[0]
    rlen = struct.unpack("<H", data[10:12])[0]
    fields, off = [], 32
    while off < len(data) and data[off] != 0x0D:
        nama = data[off:off + 11].split(b"\0")[0].decode(
            "ascii", "replace")
        fields.append((nama, chr(data[off + 11]), data[off + 16],
                       data[off + 17]))
        off += 32
    baris = []
    for i in range(nrec):
        r = data[hlen + i * rlen: hlen + (i + 1) * rlen]
        if len(r) < rlen:
            break
        props, o = {}, 1
        for nama, tipe, ln, _des in fields:
            mentah = r[o:o + ln].decode("utf-8", "replace").strip()
            o += ln
            if tipe in "NF" and mentah not in ("", "*"):
                try:
                    nilai = float(mentah)
                    props[nama] = int(nilai) if nilai.is_integer() \
                        and tipe == "N" else nilai
                    continue
                except ValueError:
                    pass
            props[nama] = mentah if mentah else None
        baris.append(props)
    return baris


def _titik_dalam_ring(titik, ring):
    x, y = titik
    dalam = False
    for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
        if (y1 > y) != (y2 > y):
            x_potong = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
            if x < x_potong:
                dalam = not dalam
    return dalam


def _luas_ring(ring):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2)
                   in zip(ring, ring[1:] + ring[:1]))) / 2


def _kelompok_ring(rings):
    """Ring shapefile -> [poligon [outer, hole, ...]].

    Kedalaman sarang menentukan outer (genap) vs hole (ganjil),
    bukan arah winding, jadi hole seperti Kaspia tetap hole dan
    pulau di dalam danau tetap outer. Hole ditempel ke outer
    terkecil yang memuatnya."""
    rings = [r for r in rings if len(r) >= 4]
    kedalaman = []
    for i, ring in enumerate(rings):
        d = sum(1 for j, lain in enumerate(rings)
                if i != j and _titik_dalam_ring(ring[0], lain))
        kedalaman.append(d)
    poligon = {}  # indeks outer -> [outer, hole...]
    for i, ring in enumerate(rings):
        if kedalaman[i] % 2 == 0:
            poligon[i] = [ring]
    for i, ring in enumerate(rings):
        if kedalaman[i] % 2 == 1:
            induk = [j for j in poligon
                     if kedalaman[j] == kedalaman[i] - 1
                     and _titik_dalam_ring(ring[0], rings[j])]
            if not induk:
                raise FetchError(
                    "hole shapefile tanpa poligon induk; konversi "
                    "ditolak daripada mengarang geometri")
            poligon[min(induk, key=lambda j: _luas_ring(rings[j]))] \
                .append(ring)
    return list(poligon.values())


def shapefile_poligon_ke_geojson(shp, dbf=None):
    """Bytes .shp poligon (tipe 5) + .dbf opsional -> dict GeoJSON."""
    if len(shp) < 100:
        raise FetchError("shapefile terlalu pendek")
    tipe = struct.unpack("<i", shp[32:36])[0]
    if tipe != 5:
        raise FetchError(
            f"shapefile tipe {tipe} bukan poligon (5); ditolak")
    props_list = _baca_dbf(dbf) if dbf else []
    features, pos, idx = [], 100, 0
    while pos + 8 <= len(shp):
        rec_len = struct.unpack(">I", shp[pos + 4:pos + 8])[0] * 2
        body = shp[pos + 8: pos + 8 + rec_len]
        pos += 8 + rec_len
        if len(body) < 4:
            idx += 1
            continue
        tipe_rec = struct.unpack("<i", body[0:4])[0]
        if tipe_rec == 0:  # null shape
            idx += 1
            continue
        if tipe_rec != 5 or len(body) < 44:
            raise FetchError(
                f"record shapefile tipe {tipe_rec} bukan poligon")
        nparts, npts = struct.unpack("<2i", body[36:44])
        parts = struct.unpack(f"<{nparts}i",
                              body[44:44 + 4 * nparts])
        poff = 44 + 4 * nparts
        if poff + 16 * npts > len(body):
            raise FetchError("record shapefile terpotong")
        pts = [list(struct.unpack("<2d",
                                  body[poff + 16 * i:
                                       poff + 16 * i + 16]))
               for i in range(npts)]
        rings = []
        for j, s in enumerate(parts):
            e = parts[j + 1] if j + 1 < nparts else npts
            ring = pts[s:e]
            if ring and ring[0] != ring[-1]:
                ring = ring + [ring[0]]
            rings.append(ring)
        poligon = _kelompok_ring(rings)
        if not poligon:
            idx += 1
            continue
        geom = ({"type": "Polygon", "coordinates": poligon[0]}
                if len(poligon) == 1 else
                {"type": "MultiPolygon", "coordinates": poligon})
        features.append({
            "type": "Feature",
            "properties": props_list[idx] if idx < len(props_list)
            else {},
            "geometry": geom,
        })
        idx += 1
    if not features:
        raise FetchError("shapefile tidak memuat poligon")
    return {"type": "FeatureCollection", "features": features}


# ------------------------------------------------------------- pasang item

def _entri_dasar(item, now):
    return {
        "id": item["id"], "url": item["url"],
        "tujuan": item["tujuan"], "lisensi": item["lisensi"],
        "atribusi": item["atribusi"], "dicatat_pada": _sekarang(now),
    }


def _catat_lewati(item, now):
    entri = _entri_dasar(item, now)
    entri.update({
        "status": "sudah-ada-dilewati",
        "sha256": sha256_file(item["tujuan"]),
        "ukuran_byte": os.path.getsize(item["tujuan"]),
        "catatan": ("file lama dilewati (--timpa untuk mengambil "
                    "ulang); asal file lama tidak diverifikasi dan "
                    "tidak diklaim dari URL ini"),
    })
    tulis_provenance(item["dir_provenance"], item["id"], entri)
    print(f"SUDAH ADA (dilewati): {item['id']} -> {item['tujuan']}")
    return entri


def proses_item(item, maks_bytes, opener=None, now=None):
    """Unduh + pasang satu item; balikan entri provenance."""
    tujuan = item["tujuan"]
    dir_tujuan = os.path.dirname(os.path.abspath(tujuan))
    tmp, sha_unduh, ukuran_unduh = unduh_ke_temp(
        item["url"], dir_tujuan, maks_bytes, opener)
    entri = _entri_dasar(item, now)
    entri["status"] = "diunduh"
    try:
        if item["jenis"] == "tile":
            _cek_magic(tmp, PNG_MAGIC, f"tile {item['id']}")
            _pasang_atomik(tmp, tujuan)
            tmp = None
            entri.update(sha256=sha_unduh, ukuran_byte=ukuran_unduh)
        elif item["jenis"] == "ne-rivers":
            with buka_zip_aman(tmp, maks_bytes) as zf:
                _pilih_member(zf, "ne_10m_rivers_lake_centerlines.shp",
                              ".shp", "NE rivers")
            _pasang_atomik(tmp, tujuan)
            tmp = None
            entri.update(sha256=sha_unduh, ukuran_byte=ukuran_unduh)
        elif item["jenis"] == "cliopatria":
            with buka_zip_aman(tmp, maks_bytes) as zf:
                info = _pilih_member(zf, "cliopatria.geojson",
                                     ".geojson", "Cliopatria")
                sha, ukuran = ekstrak_member_aman(
                    zf, info, tujuan, maks_bytes)
                nama_member = info.filename
            # Validasi JSON penuh: halaman error HTML tidak boleh
            # lolos sebagai dataset.
            try:
                data = json.load(open(tujuan, encoding="utf-8"))
            except ValueError as e:
                os.unlink(tujuan)
                raise FetchError(
                    f"cliopatria.geojson hasil ekstrak bukan JSON "
                    f"sah ({e}); file dihapus, tidak dipasang")
            if data.get("type") != "FeatureCollection" or not \
                    isinstance(data.get("features"), list):
                os.unlink(tujuan)
                raise FetchError(
                    "cliopatria.geojson bukan FeatureCollection; "
                    "file dihapus, tidak dipasang")
            entri.update(
                sha256=sha, ukuran_byte=ukuran,
                sha256_zip_sumber=sha_unduh,
                ukuran_zip_sumber_byte=ukuran_unduh,
                member_zip=nama_member,
                jumlah_feature=len(data["features"]))
        elif item["jenis"] == "ne-land":
            with buka_zip_aman(tmp, maks_bytes) as zf:
                info_shp = _pilih_member(zf, "ne_110m_land.shp",
                                         ".shp", "NE land")
                shp = zf.read(info_shp)
                nama_dbf = info_shp.filename[:-4] + ".dbf"
                dbf = zf.read(nama_dbf) \
                    if nama_dbf in zf.namelist() else None
            geojson = shapefile_poligon_ke_geojson(shp, dbf)
            # Zip sumber disimpan di samping tujuan (bukti bahan
            # konversi), GeoJSON hasil konversi dipasang atomik.
            zip_tujuan = os.path.join(
                dir_tujuan, "ne_110m_land.zip")
            _pasang_atomik(tmp, zip_tujuan)
            tmp = None
            fd, tmp_geo = tempfile.mkstemp(
                dir=dir_tujuan, prefix=".fetch-", suffix=".tmp")
            try:
                with os.fdopen(fd, "w", encoding="utf-8") as f:
                    json.dump(geojson, f, ensure_ascii=False,
                              separators=(",", ":"))
                    f.write("\n")
                os.replace(tmp_geo, tujuan)
            except BaseException:
                if os.path.exists(tmp_geo):
                    os.unlink(tmp_geo)
                raise
            entri.update(
                sha256=sha256_file(tujuan),
                ukuran_byte=os.path.getsize(tujuan),
                sha256_zip_sumber=sha_unduh,
                ukuran_zip_sumber_byte=ukuran_unduh,
                zip_sumber=zip_tujuan,
                jumlah_feature=len(geojson["features"]),
                konversi=("shapefile poligon -> GeoJSON oleh script "
                          "ini (hole dipertahankan via kedalaman "
                          "sarang ring)"))
        else:  # pragma: no cover - rencana hanya jenis di atas
            raise FetchError(f"jenis item tidak dikenal: "
                             f"{item['jenis']}")
    finally:
        if tmp and os.path.exists(tmp):
            os.unlink(tmp)
    path_prov = tulis_provenance(item["dir_provenance"],
                                 item["id"], entri)
    print(f"OK: {item['id']} -> {tujuan} "
          f"sha256={entri['sha256']} provenance={path_prov}")
    return entri


def _catat_set_tile(rencana, now):
    """Sha gabungan set tile diminta, rumus sama render_panel_dem
    baca_mosaic: urut (y, x), update 'z/x/y.png\\0' + bytes tile."""
    tiles = [it for it in rencana if it["jenis"] == "tile"]
    if not tiles or not all(_ada(it["tujuan"]) for it in tiles):
        return
    h = hashlib.sha256()
    for it in sorted(tiles, key=lambda t: (t["z"], t["y"], t["x"])):
        h.update(f"{it['z']}/{it['x']}/{it['y']}.png\0".encode())
        with open(it["tujuan"], "rb") as f:
            h.update(f.read())
    zs = sorted({it["z"] for it in tiles})
    kunci = "terrarium:set:" + ",".join(
        f"z{z}/x{min(i['x'] for i in tiles if i['z'] == z)}-"
        f"{max(i['x'] for i in tiles if i['z'] == z)}/"
        f"y{min(i['y'] for i in tiles if i['z'] == z)}-"
        f"{max(i['y'] for i in tiles if i['z'] == z)}" for z in zs)
    entri = {
        "id": kunci, "url": URL_TERRARIUM,
        "tujuan": os.path.dirname(os.path.dirname(os.path.dirname(
            os.path.abspath(tiles[0]["tujuan"])))),
        "lisensi": "per-constituent (lihat atribusi)",
        "atribusi": ATRIBUSI_TERRARIUM,
        "dicatat_pada": _sekarang(now), "status": "set-tile",
        "jumlah_tile": len(tiles),
        "sha256_gabungan": h.hexdigest(),
        "catatan": ("rumus sama render_panel_dem.baca_mosaic; "
                    "tile yang sudah ada sebelum fetch ikut "
                    "terhitung apa adanya"),
    }
    tulis_provenance(tiles[0]["dir_provenance"], kunci, entri)
    print(f"OK: {kunci} jumlah={len(tiles)} "
          f"sha256_gabungan={h.hexdigest()}")


# -------------------------------------------------------------------- CLI

def buat_parser():
    ap = argparse.ArgumentParser(
        description="Fetch data luar repo (lihat "
                    "MANIFEST-DATA-LUAR.md). Tanpa "
                    "--izinkan-unduh tidak mengunduh apa pun.")
    ap.add_argument("--izinkan-unduh", action="store_true",
                    help="izin eksplisit mengunduh dari URL rencana")
    ap.add_argument("--rencana", "--dry-run", dest="rencana",
                    action="store_true",
                    help="cetak rencana saja, exit 0, nol unduhan")
    ap.add_argument("--json", action="store_true",
                    help="rencana sebagai JSON (dengan --rencana/"
                         "penolakan tanpa flag)")
    ap.add_argument("--hanya", action="append", default=[],
                    metavar="ITEM[,ITEM]",
                    help="batasi item: terrarium, ne-land, "
                         "ne-rivers, cliopatria, road")
    ap.add_argument("--tile", action="append", default=[],
                    metavar="Z/X0-X1/Y0-Y1",
                    help="set tile DEM eksplisit, boleh diulang; "
                         "tanpa ini tidak ada tile diambil")
    ap.add_argument("--maks-tile", type=int, default=2000,
                    help="batas total tile per jalan (default 2000)")
    ap.add_argument("--maks-unduh-mb", type=int, default=1024,
                    help="batas ukuran per unduhan/ekstrak MiB "
                         "(default 1024)")
    ap.add_argument("--timpa", action="store_true",
                    help="unduh ulang menimpa file tujuan yang ada")
    ap.add_argument("--tiles-dir", help="tujuan tile "
                    "(default env TERRARIUM_TILES_DIR)")
    ap.add_argument("--ne-land", help="tujuan ne_110m_land.geojson "
                    "(default env NE_LAND_GEOJSON/"
                    "NATURAL_EARTH_DIR/path repo)")
    ap.add_argument("--rivers-zip", help="tujuan zip rivers "
                    "(default env NATURAL_EARTH_RIVERS_ZIP)")
    ap.add_argument("--cliopatria", help="tujuan cliopatria.geojson "
                    "(default env CLIOPATRIA_GEOJSON)")
    ap.add_argument("--cliopatria-url",
                    help="pin URL Cliopatria (tag/commit) mengganti "
                         "ref HEAD bawaan")
    return ap


def main(argv=None, opener=None, env=None, now=None):
    args = buat_parser().parse_args(argv)
    hanya = []
    for bagian in args.hanya:
        hanya += [s.strip() for s in bagian.split(",") if s.strip()]
    sah = {"terrarium", "ne-land", "ne-rivers", "cliopatria", "road"}
    tidak_sah = [s for s in hanya if s not in sah]
    if tidak_sah:
        print(f"DITOLAK: --hanya tidak dikenal {tidak_sah}; "
              f"pilihan {sorted(sah)}", file=sys.stderr)
        return 2
    args.hanya = hanya
    if args.izinkan_unduh and args.rencana:
        print("DITOLAK: --izinkan-unduh dan --rencana bersamaan; "
              "pilih satu", file=sys.stderr)
        return 2
    try:
        rencana = bangun_rencana(args, env)
    except FetchError as e:
        print(f"DITOLAK: {e}", file=sys.stderr)
        return 2

    if not args.izinkan_unduh:
        if args.json:
            print(json.dumps(rencana, ensure_ascii=False, indent=2))
        else:
            print("RENCANA fetch data luar (nol unduhan):")
            cetak_rencana(rencana)
        if args.rencana:
            print("Mode rencana: tidak ada yang diunduh/ditulis.")
            return 0
        print("DITOLAK: tidak mengunduh tanpa --izinkan-unduh "
              "eksplisit. Tambahkan --izinkan-unduh untuk fetch, "
              "atau --rencana untuk rencana saja.",
              file=sys.stderr)
        return 2

    # Permintaan yang tidak bisa dipenuhi sama sekali ditolak
    # sebelum jaringan disentuh.
    bisa = [it for it in rencana
            if it["jenis"] not in ("road", "tile-tidak-diminta")]
    for it in rencana:
        if it["jenis"] == "road":
            print(f"road: {it['catatan']}",
                  file=sys.stderr)
        elif it["jenis"] == "tile-tidak-diminta":
            print(f"Tile DEM: {it['catatan']}")
    if not bisa:
        print("DITOLAK: tidak ada item yang bisa diunduh dari "
              "permintaan ini (road BELUM ADA / tile belum "
              "diminta eksplisit).", file=sys.stderr)
        return 2

    maks_bytes = args.maks_unduh_mb * 1024 * 1024
    try:
        # Preflight provenance: file rusak ketahuan sebelum unduh.
        for path in {os.path.join(it["dir_provenance"],
                                   NAMA_PROVENANCE) for it in bisa}:
            baca_provenance(path)
        for it in bisa:
            if it["sudah_ada"] and not args.timpa:
                _catat_lewati(it, now)
            else:
                proses_item(it, maks_bytes, opener, now)
        _catat_set_tile(rencana, now)
    except FetchError as e:
        print(f"GAGAL: {e}", file=sys.stderr)
        return 1
    except OSError as e:
        print(f"GAGAL: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(0)
