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
