#!/usr/bin/env python3
"""Aturan cek khusus satu episode: kunci "cek" di profil episode
(../../result/episode/*.json). Aturan umum tetap di checker."""
import json
import sys
from pathlib import Path

PROFIL = Path(__file__).resolve().parents[2] / "result" / "episode"


def profil_episode(plan):
    """Profil episode plan ini; {} bila tidak ada. Plan tanpa
    "episode" dinilai episode 2 (perilaku lama)."""
    ep = plan.get("episode") if isinstance(plan, dict) else None
    if ep is None:
        ep = 2
    cocok = []
    for f in sorted(PROFIL.glob("*.json")):
        data = json.loads(f.read_text(encoding="utf-8"))
        if data.get("episode") == ep:
            cocok.append((f.name, data))
    if len(cocok) > 1:
        raise ValueError("episode %r punya lebih dari satu profil: %s"
                         % (ep, ", ".join(n for n, _ in cocok)))
    if not cocok:
        print("WARN: episode %r tanpa profil di %s; cek khusus episode TIDAK "
              "DIUKUR" % (ep, PROFIL), file=sys.stderr)
        return {}
    return cocok[0][1]


def aturan_episode(plan):
    """"cek" milik episode plan ini; {} bila tidak menyebut."""
    return profil_episode(plan).get("cek") or {}


sys.path.insert(0, str(Path(__file__).resolve().parents[4]
                       / "03-raw-asset/flag/creator/scripts"))
# kosakata tag baris VO (shot-rules "Beat grammar", [TEST])
TAG_VO = ("MANUSIA", "MASSAL", "WILAYAH", "TITIK", "GERAK", "TEMPUR",
          "GLOBAL", "ANGKA", "KEMBALI", "NAPAS")


def cek_tag_vo(beats):
    """WARN tag baris VO (field `tag_vo`, teks atau daftar). Aturannya
    [TEST], jadi tidak pernah FAIL; tanpa tag = tidak diperiksa."""
    out, tanpa = [], 0
    for b in beats:
        tag = b.get("tag_vo")
        if not tag:
            tanpa += 1
            continue
        for t in tag if isinstance(tag, list) else [tag]:
            if t not in TAG_VO:
                out.append("%s: tag_vo %r di luar daftar %s"
                           % (b.get("kode"), t, "/".join(TAG_VO)))
    if tanpa:
        out.append("tag_vo: %d dari %d beat tanpa tag; tag baris VO TIDAK "
                   "DIUKUR di beat itu" % (tanpa, len(beats)))
    return out


def flag_tak_terukur(beat, plan):
    """Alasan flag anakronistik tidak terukur di beat ini, atau None:
    daftar tolak hanya sahih sampai BATAS_DAFTAR, jadi ref flag di beat
    sesudah tahun itu tidak diperiksa siapa pun (bukan lulus)."""
    import flag_periode as fp
    if not fp._kumpul_ref(beat):
        return None
    tahun = fp._tahun_beat(beat)
    if tahun is None:
        header = dict(plan or {})
        th = profil_episode(header).get("tahun_episode")
        if th:
            header.setdefault("tahun_episode", th)
        rentang = fp.rentang_episode(beat, header)
        tahun = rentang[1] if rentang else None
    if tahun is None or tahun <= fp.BATAS_DAFTAR:
        return None
    return ("flag anakronistik TIDAK DIUKUR: tahun %d di luar daftar "
            "tolak (sahih sampai %d)" % (tahun, fp.BATAS_DAFTAR))
