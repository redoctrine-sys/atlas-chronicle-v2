#!/usr/bin/env python3
"""Data Rel Timeline per episode (collage, arc, kartu, tata).

Satu rumah: ../support/data-episode/episode-*.json. Model tata letak v7 tetap
di rel_timeline_collage.py; file data hanya isi episode. Identitas
episode dicocokkan ke header plan (episode_id / episode /
tahun_episode) oleh cari(): episode tanpa data sendiri DITOLAK,
tidak pernah jatuh ke data episode lain.

REL_DATA=<file> hanya memilih data untuk CLI render collage;
gate, adapter, dan renderer selalu memilih lewat header.
"""
import json
import os
import pathlib

DATA_DIR = (pathlib.Path(__file__).resolve().parents[1]
            / "support" / "data-episode")
BAWAAN_CLI = "episode-02-baghdad-1251-1264.json"
WAJIB = ("episode_id", "episode", "tahun", "collage",
         "still_card_mengandung", "epilog_blok", "arcs", "cards",
         "kartu_prolog", "tahun_x_per_arc", "tahun_x_collage",
         "tahun_pemisah_fase", "tata")


def _kunci(k):
    return int(k) if str(k).isdigit() else str(k)


def muat(path):
    """-> dict data episode; ValueError bila struktur kurang."""
    d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    kurang = [k for k in WAJIB if k not in d]
    if kurang:
        raise ValueError("data episode %s kurang field %r"
                         % (path, kurang))
    th = d["tahun"]
    if not (isinstance(th, list) and len(th) == 2
            and all(type(x) is int for x in th) and th[0] <= th[1]):
        raise ValueError("data episode %s: tahun %r bukan "
                         "[awal, akhir]" % (path, th))
    d["tata"] = {_kunci(k): tuple(v) for k, v in d["tata"].items()}
    for k in ("tahun_x_per_arc", "tahun_x_collage"):
        d[k] = {int(t): x for t, x in d[k].items()}
    d["arcs"] = [(a, b, tuple(c), tuple(e)) for a, b, c, e in d["arcs"]]
    blok_arc = {b for a in d["arcs"] for b in a[3]}
    kartu = {c["blok"] for c in d["cards"]}
    for k, v in d["tata"].items():
        if k == "P":
            continue
        if k not in blok_arc or k not in kartu:
            raise ValueError("data episode %s: blok %r di tata tanpa "
                             "arc atau kartu" % (path, k))
        if len(v) > 5 and v[5] not in d["tata"]:
            raise ValueError("data episode %s: tata %r menumpang "
                             "blok %r yang tidak ada" % (path, k, v[5]))
    return d


def aktif():
    """Data untuk default modul render collage (CLI)."""
    return muat(os.environ.get("REL_DATA") or DATA_DIR / BAWAAN_CLI)


def pilih(data=None, plan=None, episode=None):
    """Pilihan CLI: file data, header plan, atau nomor/episode_id.
    Tanpa pilihan = aktif()."""
    if sum(x is not None for x in (data, plan, episode)) > 1:
        raise ValueError("pilih salah satu: --data, --plan, atau --episode")
    if data is not None:
        return muat(data)
    if plan is not None:
        header = json.loads(pathlib.Path(plan).read_text(encoding="utf-8"))
    elif episode is not None:
        header = ({"episode": int(episode)} if str(episode).isdigit()
                  else {"episode_id": episode})
    else:
        return aktif()
    d, galat = cari(header)
    if galat:
        raise ValueError("; ".join(galat))
    return d


def bawaan(d):
    """True bila d episode yang punya berkas bawaan CLI (Baghdad)."""
    return d["episode_id"] == muat(DATA_DIR / BAWAAN_CLI)["episode_id"]


def argumen(parser):
    parser.add_argument("--data", help="file data episode")
    parser.add_argument("--plan", help="shot plan: episode dari headernya")
    parser.add_argument("--episode", help="nomor atau episode_id")


def isi_bawaan(args, ep, wajib):
    """`wajib`: {atribut: bawaan Baghdad}. Episode lain tidak pernah
    memakai berkas Baghdad: yang tidak diberi = galat."""
    kurang = [k for k in wajib if getattr(args, k) is None]
    if kurang and not bawaan(ep):
        raise ValueError("episode %s: beri %s" % (ep["episode_id"], ", ".join(
            "--" + k.replace("_", "-") for k in kurang)))
    for k in kurang:
        setattr(args, k, wajib[k])


def semua():
    return [muat(p) for p in sorted(DATA_DIR.glob("episode-*.json"))]


def cari(header):
    """Header plan/beat -> (data, []) atau (None, [galat])."""
    h = header if isinstance(header, dict) else {}
    ep_id, nomor = h.get("episode_id"), h.get("episode")
    if ep_id is None and nomor is None:
        return None, ["header tanpa episode_id/episode: data Rel "
                      "Timeline tidak bisa dipilih (tidak ada "
                      "bawaan)"]
    daftar = semua()
    if ep_id is not None:
        cocok = [d for d in daftar if d["episode_id"] == ep_id]
    else:
        cocok = [d for d in daftar if d["episode"] == nomor]
    if len(cocok) != 1:
        return None, [
            "data Rel Timeline episode_id=%r episode=%r: %d file "
            "cocok di rel-timeline/creator/support/data-episode/ (wajib tepat 1). Buat data "
            "episode itu sendiri; jangan salin data episode lain"
            % (ep_id, nomor, len(cocok))]
    d = cocok[0]
    galat = []
    if nomor is not None and nomor != d["episode"]:
        galat.append("header episode %r != episode %r data %r"
                     % (nomor, d["episode"], d["episode_id"]))
    th = h.get("tahun_episode")
    if th is not None and list(th) != d["tahun"]:
        galat.append("header tahun_episode %r != tahun %r data %r "
                     "(plan episode lain memakai nomor/data episode "
                     "ini)" % (th, d["tahun"], d["episode_id"]))
    return (None, galat) if galat else (d, [])
