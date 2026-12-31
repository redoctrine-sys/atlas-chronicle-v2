"""Penghubung nama paket lama `mapstyle`.

Di repo lama semua modul berada dalam satu paket `mapstyle`; di repo ini
tiap modul pindah ke `skill/<tahap>/<skill>/creator/scripts/`. Paket ini
membuat `from mapstyle.X import ...` menemukan X di rumah barunya, dan
menaruh rumah-rumah itu di sys.path untuk impor antarmodul (`import engine`).
"""
import sys
from pathlib import Path

_RUMAH = sorted(str(d) for d in Path(__file__).resolve().parents[5].glob('*/*/creator/scripts'))
__path__ = list(__path__) + _RUMAH
# di belakang: folder skrip yang sedang jalan tetap menang
sys.path.extend(d for d in _RUMAH if d not in sys.path)
