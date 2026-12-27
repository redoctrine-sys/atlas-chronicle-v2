"""Shared subtitle cue constants — single home for builder and QC.

Numbers point to creator/assembly-rules.md (Subtitles, [LOCKED
2026-12-08]); this module only carries them into code so
build_subtitles.py and assembly_qc.py can never drift apart.
"""
import re

MAX_CHARS = 42        # characters per line
MAX_LINES = 2         # lines per cue
MAX_CPS = 20.0        # characters per second
MIN_DUR = 1.0         # seconds per cue, minimum
MAX_DUR = 7.0         # seconds per cue, maximum
GAP_FRAMES = 2        # frames between cues
MIN_WORDS_LINE = 2    # no line under 2 words


def norm_text(t):
    """Normalise for text equality: whitespace, em dash -> comma,
    space before punctuation. Case is NOT folded — lost capitals are
    a defect, not a match."""
    t = t.replace("—", ",")
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"\s+([,.;:!?])", r"\1", t)
    return t.strip()


# Subtitle light [LOCKED Skipper 2026-12-27]: plaque krem terang,
# teks tinta gelap di atasnya. Plaque hitam/gelap (fill lama
# 38,28,18) ditolak builder DAN manifest_check dari rumah ini.
PLAQUE_LUM_MIN = 0.50   # luminansi relatif plaque wajib terang
TEXT_LUM_MAX = 0.35     # teks wajib gelap di atas plaque light


def _rgb_hex(nilai):
    m = re.fullmatch(r"#?([0-9A-Fa-f]{6})", str(nilai or "").strip())
    if not m:
        return None
    h = m.group(1)
    return tuple(int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))


def luminansi(rgb):
    """Luminansi relatif sRGB 0..1 dari tuple 0..1."""
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def masalah_warna_subtitle(style):
    """Daftar masalah warna subtitle; kosong = light sah.

    plaque_color wajib #RRGGBB terang (lum>=0.50), text_color wajib
    #RRGGBB gelap (lum<=0.35). Hitam/gelap apa pun ditolak, bukan
    hanya hex persis fill lama.
    """
    masalah = []
    plaque = _rgb_hex((style or {}).get("plaque_color"))
    if plaque is None:
        masalah.append("plaque_color %r bukan #RRGGBB"
                       % (style or {}).get("plaque_color"))
    elif luminansi(plaque) < PLAQUE_LUM_MIN:
        masalah.append(
            "plaque_color %s gelap/hitam (luminansi %.3f < %.2f): "
            "subtitle wajib light, plaque krem terang "
            "[LOCKED Skipper 2026-12-27]"
            % (style.get("plaque_color"), luminansi(plaque),
               PLAQUE_LUM_MIN))
    teks = _rgb_hex((style or {}).get("text_color"))
    if teks is None:
        masalah.append("text_color %r bukan #RRGGBB"
                       % (style or {}).get("text_color"))
    elif luminansi(teks) > TEXT_LUM_MAX:
        masalah.append(
            "text_color %s terlalu terang (luminansi %.3f > %.2f) "
            "untuk plaque light; teks wajib tinta gelap"
            % (style.get("text_color"), luminansi(teks), TEXT_LUM_MAX))
    return masalah
