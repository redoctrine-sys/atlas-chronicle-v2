"""Guard script family tree yang isinya terkunci untuk episode 2 (Mongol 1257).

Episode lain: tulis JSON silsilahnya sendiri, render dengan pohon_keluarga.py.
"""
import argparse
import json
import pathlib

EPISODE, EPISODE_ID = 2, "baghdad-1251-1264"


def tolak_episode_lain(argv=None):
    """SystemExit bila --episode/--plan menunjuk episode selain 2.
    Tanpa keduanya: jalan seperti dulu (episode 2)."""
    a = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    a.add_argument("--episode", help="nomor atau episode_id")
    a.add_argument("--plan", help="shot plan: episode dari headernya")
    a = a.parse_known_args(argv)[0]
    nilai = []
    if a.episode is not None:
        nilai.append(a.episode in (str(EPISODE), EPISODE_ID))
    if a.plan is not None:
        try:
            h = json.loads(pathlib.Path(a.plan).read_text(encoding="utf-8"))
            ada = [(h[k], v) for k, v in (("episode", EPISODE),
                                          ("episode_id", EPISODE_ID)) if k in h]
        except (OSError, ValueError, TypeError) as x:
            raise SystemExit("GAGAL: plan tidak terbaca: %s" % x)
        nilai.append(bool(ada) and all(x == v for x, v in ada))
    if not all(nilai):
        raise SystemExit(
            "GAGAL: script ini khusus episode 2 (silsilah Mongol 1257) dan "
            "tidak menulis apa pun untuk episode lain. Pakai "
            "pohon_keluarga.py DATA.json --keadaan NAMA --out pohon.png")
