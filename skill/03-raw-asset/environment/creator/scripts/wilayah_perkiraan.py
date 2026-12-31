#!/usr/bin/env python3
"""Luas perkiraan pihak yang tidak punya poligon Cliopatria.

Keputusan pengguna 2026-12-31: wilayah yang batasnya tidak pasti tetap
di-wash, dengan perkiraan lokasi (mengganti "jangan karang mask").
Tiap pihak dinyatakan sebagai cincin jangkar bernama (kota, sungai,
laut) urut keliling, tahun berlakunya, dan rujukan untuk dicek. Ini
PERKIRAAN, bukan batas negara: mask-nya ditandai `perkiraan`, dipotong
ke darat, tepinya lembut, dan digambar tint saja tanpa border.

Jangkar boleh punya tahun (dari, sampai). Riset 2026-12-31:
dari-muse/riset-wilayah/jangkar-riset.tsv (repo titipan); putusannya atas
"armenia" menilai Armenia Kilikia, padahal di sini Armenia Raya (Kilikia
bernama "cilicia" dan memakai poligon Cliopatria), jadi titiknya tetap.
Riset kedua (jangkar-riset-2.tsv) menilainya sebagai Armenia Raya: tak
ada yang TIDAK; 7 titik Kilikia-nya YA.
Status jangkar (dicek 2026-12-31 ke Wikipedia bahasa Inggris, bukan ke
atlas): sebagian titik terkonfirmasi, sebagian hanya sewilayah atau
belum terkonfirmasi; tiap titik tetap PERKIRAAN. Pihak yang punya poligon Cliopatria pada tahun itu
selalu memakai poligonnya, bukan tabel ini.

Datanya per episode di ../support/wilayah/episode-*.json, bukan di kode.
Header plan (episode_id / episode) memilih file episodenya; episode tanpa
file tidak meminjam luas episode lain. Tanpa header semua file dibaca,
dan pihak+tahun yang berbeda di dua file = galat.
"""
import json
import pathlib

DATA_DIR = pathlib.Path(__file__).resolve().parents[1] / "support" / "wilayah"


def muat(path):
    """-> data satu episode; ValueError bila struktur kurang."""
    d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    kurang = [k for k in ("episode_id", "episode", "perkiraan") if k not in d]
    kurang += ["perkiraan.%s.%s" % (c, k)
               for c, e in (d.get("perkiraan") or {}).items()
               for k in ("tahun", "rujukan", "cincin") if not e.get(k)]
    if kurang:
        raise ValueError("data wilayah %s kurang field %s" % (path, kurang))
    return d


def semua():
    return [muat(p) for p in sorted(DATA_DIR.glob("episode-*.json"))]


def pilih(header=None, berkas=None):
    """Data untuk satu pemakaian: `berkas`, atau file episode header
    plan; header tanpa identitas = semua file."""
    if berkas:
        return [muat(berkas)]
    h = header if isinstance(header, dict) else {}
    ep_id, nomor = h.get("episode_id"), h.get("episode")
    if ep_id is not None:
        return [d for d in semua() if d["episode_id"] == ep_id]
    if nomor is not None:
        return [d for d in semua() if d["episode"] == nomor]
    return semua()


def potong(cid, tahun, data=None):
    """Titik (lon, lat) pemotong mask pihak+tahun, atau None."""
    for d in semua() if data is None else data:
        t = (d.get("potong") or {}).get("%s:%d" % (cid, tahun))
        if t:
            return tuple(t)
    return None


def tambahan(kunci):
    """[(file, isi)] bagian opsional `kunci` semua episode."""
    return [(d["episode_id"], d[kunci]) for d in semua() if d.get(kunci)]


# tampilan gabungan untuk pemeriksa; pemilihan per episode lewat fitur()
PERKIRAAN = {c: e for d in semua() for c, e in d["perkiraan"].items()}


def fitur(cid, tahun, data=None):
    """Fitur GeoJSON perkiraan untuk pihak+tahun; None bila tidak ada."""
    cocok = []
    for d in semua() if data is None else data:
        e = d["perkiraan"].get(cid)
        if e and e["tahun"][0] <= tahun <= e["tahun"][1] and e not in cocok:
            cocok.append(e)
    if not cocok:
        return None
    if len(cocok) > 1:
        raise ValueError("%s %d: luas perkiraan berbeda di %d file episode; "
                         "pilih lewat header plan" % (cid, tahun, len(cocok)))
    e = cocok[0]
    cincin = [[j for j in c if len(j) < 4 or j[3][0] <= tahun <= j[3][1]]
              for c in e["cincin"]]
    cincin = [c for c in cincin if len(c) >= 3]
    ring = [[[[j[1], j[2]] for j in c] + [[c[0][1], c[0][2]]]]
            for c in cincin]
    return {"type": "Feature",
            "properties": {
                "Name": "perkiraan " + cid, "Type": "POLITY",
                "FromYear": e["tahun"][0], "ToYear": e["tahun"][1],
                "perkiraan": True, "rujukan": e["rujukan"],
                "jangkar": [j[0] for c in cincin for j in c]},
            "geometry": {"type": "MultiPolygon", "coordinates": ring}}
