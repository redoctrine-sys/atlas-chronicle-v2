#!/usr/bin/env python3
"""Validasi pemakaian blok troop (hanya beraksi) — dipakai gate
04 dan adapter. Aturan rumahnya ../troop-rules.md + 05
constraint-rules "Acting-troops law" [LOCKED 2026-12-24].

Tidak mengatur ukuran (dipegang lane paralel). Label vassal,
kontak terlihat sudah ditegakkan gate 04, tidak disalin."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]
                       / "kepung" / "creator" / "scripts"))
from kepung_pakai import kata_di_teks  # noqa: E402



def validasi_blok(pasukan, vo):
    """pasukan wujud blok: kata_pemicu aksinya ada di VO."""
    if kata_di_teks(pasukan.get("kata_pemicu"), vo):
        return []
    return ["pasukan %r blok kata_pemicu %r tidak ada di vo; blok "
            "hanya untuk pasukan yang aksinya dinarasikan"
            % (pasukan.get("pihak"), pasukan.get("kata_pemicu"))]


# --- menggambar blok troop terkunci di peta war/micro -------------
# Titik + badge digambar troop.wash_dot_block, resep yang sama dengan
# token terkunci result/; hanya warna pihak dan posisinya dari plan.
VARIAN = {"infanteri": (None, False), "leader": (None, True),
          "cav": ("cav", False), "arch": ("arch", False),
          "vassal": (None, True)}
UKURAN_BLOK = {"war": (36, 88, 1.0), "micro": (37.8, 92.4, 0.85)}


def kurang_blok(p, wash_rgb=None):
    """[pesan] data gambar blok yang belum ada di plan; tidak ada warna,
    varian, atau posisi yang dikarang."""
    nama, out = p.get("pihak"), []
    if p.get("varian") not in VARIAN:
        out.append("pasukan %r varian %r bukan salah satu %s" % (
            nama, p.get("varian"), "|".join(VARIAN)))
    if warna_blok(p, wash_rgb) is None:
        out.append("pasukan %r tanpa warna_rgb dan tanpa wash pihak itu"
                   % nama)
    pos = (p.get("posisi") or {}).get("lonlat")
    if not (isinstance(pos, (list, tuple)) and len(pos) == 2):
        out.append("pasukan %r posisi.lonlat kosong" % nama)
    if p.get("varian") == "vassal" and not p.get("label_asal"):
        out.append("pasukan %r vassal tanpa label_asal" % nama)
    return out


def warna_blok(p, wash_rgb=None):
    w = p.get("warna_rgb") or (wash_rgb or {}).get(p.get("pihak"))
    return tuple(w) if isinstance(w, (list, tuple)) and len(w) == 3 \
        else None


def gambar_blok(kanvas, items, level):
    """Gambar blok di kanvas RGBA -> [deklarasi]. item: {pihak, varian,
    warna_rgb, xy (tengah blok), skala?, label_asal?}."""
    import troop
    from PIL import ImageDraw, ImageFont
    k = kanvas.width / 1920
    w0, h0, logo = UKURAN_BLOK[level]
    out = []
    for it in items:
        unit, leader = VARIAN[it["varian"]]
        s = float(it.get("skala") or 1.0) * k
        troop.wajib_ukuran_troop(level, troop.ukuran_tampil(
            w0 * s, h0 * s, unit=unit, leader=leader, skala_logo=logo * s),
            troop.kastil_px(level, lebar_kanvas=kanvas.width))
        x, y = it["xy"]
        if not (0 <= x - w0 * s / 2 and x + w0 * s / 2 <= kanvas.width
                and 0 <= y - h0 * s / 2
                and y + h0 * s / 2 <= kanvas.height):
            raise ValueError("blok pasukan %r di luar frame (%d,%d)"
                             % (it["pihak"], x, y))
        kotak = troop.wash_dot_block(
            kanvas, x, y, it["warna_rgb"], unit=unit, leader=leader,
            bw=w0 * s, bh=h0 * s, seed=len(out) + 1, skala_logo=logo * s)
        if it.get("label_asal"):
            f = ImageFont.truetype(str(
                pathlib.Path(__file__).resolve().parents[3] / "typography"
                / "result" / "font" / "alegreya" / "Alegreya.ttf"),
                max(14, round(24 * k)))
            ImageDraw.Draw(kanvas).text(
                (x, kotak[3] + 4 * k), it["label_asal"], font=f,
                anchor="ma", fill=troop.INK + (255,),
                stroke_width=max(1, round(3 * k)),
                stroke_fill=troop.CREAM + (220,))
        out.append(dict(it, warna_tampil=troop.warna_titik_terbaca(
            it["warna_rgb"]), kotak=list(kotak)))
    return out
