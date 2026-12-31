#!/usr/bin/env python3
"""Aturan cek khusus satu episode: kunci "cek" di profil episode
(../../result/episode/*.json). Aturan umum tetap di checker."""
import json
from pathlib import Path

PROFIL = Path(__file__).resolve().parents[2] / "result" / "episode"


def profil_episode(plan):
    """Profil episode plan ini; {} bila tidak ada. Plan tanpa
    "episode" dinilai episode 2 (perilaku lama)."""
    ep = plan.get("episode") if isinstance(plan, dict) else None
    if ep is None:
        ep = 2
    for f in sorted(PROFIL.glob("*.json")):
        data = json.loads(f.read_text(encoding="utf-8"))
        if data.get("episode") == ep:
            return data
    return {}


def aturan_episode(plan):
    """"cek" milik episode plan ini; {} bila tidak menyebut."""
    return profil_episode(plan).get("cek") or {}
