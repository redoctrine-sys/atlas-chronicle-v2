"""Cek preventif cacat klip bukti Blok 5 v1 (vonis Skipper 2026-12-29
07:27 "Klip blok 5 perlu diperbaiki dulu").

Kasus negatif = nilai v1 yang lolos QC: subtitle 42px, beat peta
1-2 label, wash pihak disebut VO tidak tergambar, still gabungan
scroll bermask oval, kartu sempit di bidang kosong.
"""
import re


def cek_subtitle_px(ass_text, maks=28):
    m = re.search(r"Style:Sub,[^,]+,(\d+),", ass_text)
    if not m:
        return ["subtitle: ukuran font tidak terbaca"]
    return [] if int(m.group(1)) <= maks else [
        f"subtitle {m.group(1)}px > {maks}px model prolog terkunci"]


def cek_label_peta(jumlah_label, minimum=13):
    return [] if jumlah_label >= minimum else [
        f"label peta {jumlah_label} < {minimum} (kurva kaya klip 30 detik)"]


def cek_wash(tergambar):
    return [] if tergambar else [
        "wash pihak yang disebut VO tidak tergambar"]


def cek_mask_oval(oval):
    return ["mask/vignette oval dilarang (vonis Skipper 2026-12-29)"] if oval else []


def cek_kartu(fraksi_lebar_frame, minimum=0.5):
    """Kartu + latarnya wajib memenuhi frame, bukan sempit di bidang kosong."""
    return [] if fraksi_lebar_frame >= minimum else [
        f"kartu hanya {fraksi_lebar_frame:.2f} lebar frame, bidang kosong dominan"]


def test_kasus_negatif_v1_gagal():
    assert cek_subtitle_px("Style:Sub,DejaVuSerif,42,")
    assert cek_label_peta(1)
    assert cek_wash(False)
    assert cek_mask_oval(True)
    assert cek_kartu(0.16)


def test_v2_lolos():
    assert not cek_subtitle_px("Style:Sub,DejaVuSerif,28,")
    assert not cek_label_peta(20)
    assert not cek_wash(True)
    assert not cek_mask_oval(False)
    assert not cek_kartu(1.0)
