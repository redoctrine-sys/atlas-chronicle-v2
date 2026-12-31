#!/usr/bin/env python3
"""Fetch memasang sungai Natural Earth sebagai ZIP; river_route harus
bisa membacanya tanpa berkas GeoJSON buatan tangan."""
import struct
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'creator/scripts'))
import river_route  # noqa: E402

PTS = [(43.0, 36.0), (44.4, 33.3), (47.4, 31.0)]


def tulis_zip(folder):
    """Shapefile satu polyline bernama Tigris, format minimal."""
    badan = struct.pack('<i4d2i', 3, 43.0, 31.0, 47.4, 36.0, 1, len(PTS)) + struct.pack('<i', 0)
    badan += b''.join(struct.pack('<2d', *p) for p in PTS)
    shp = bytes(100) + struct.pack('>2i', 1, len(badan) // 2) + badan
    kolom = [('name', 20), ('scalerank', 4)]
    desk = b''.join(n.encode().ljust(11, b'\0') + b'C' + bytes(4) + bytes([w]) + bytes(15) for n, w in kolom)
    kepala = bytes(4) + struct.pack('<IHH', 1, 32 + len(desk) + 1, 1 + sum(w for _, w in kolom)) + bytes(20)
    dbf = kepala + desk + b'\r' + b' ' + b'Tigris'.ljust(20) + b'3'.ljust(4)
    jalur = Path(folder) / 'ne_10m_rivers_lake_centerlines.zip'
    with zipfile.ZipFile(jalur, 'w') as z:
        z.writestr('ne_10m_rivers_lake_centerlines.shp', shp)
        z.writestr('ne_10m_rivers_lake_centerlines.dbf', dbf)


class SungaiZip(unittest.TestCase):
    def test_zip_terbaca_tanpa_geojson(self):
        with tempfile.TemporaryDirectory() as d:
            tulis_zip(d)
            hasil = river_route.pilih_sungai((40, 30, 50, 38), d, level='region')
            self.assertEqual([h['teks'] for h in hasil], ['Tigris R.'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
