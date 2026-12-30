#!/usr/bin/env python3
"""Gate CoA centered + margin >=8px [LOCKED Skipper 2026-12-27 19:23]."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(
    HERE, "..", "..", "creator", "scripts")))
from PIL import Image
from coa_placement import (check_coa_placement, coa_bbox_centered,
                           fit_coa_size, place_coa)

CLOTH = (100, 50, 252, 466)  # 152x416

def main():
    # centered + margin cukup = lolos
    assert check_coa_placement(CLOTH, coa_bbox_centered(CLOTH, (94, 120))) == []
    # beririsan border kiri (margin 0) = FAIL
    assert check_coa_placement(CLOTH, (100, 200, 200, 320))
    # margin 7px = FAIL, 8px = lolos (bila centered)
    w = 152 - 14
    assert check_coa_placement(CLOTH, coa_bbox_centered(CLOTH, (w, 100)))
    w = 152 - 16
    assert check_coa_placement(CLOTH, coa_bbox_centered(CLOTH, (w, 100))) == []
    # tidak centered = FAIL
    assert check_coa_placement(CLOTH, (120, 60, 214, 180))
    # CoA kegedean diperkecil sampai margin 8px, tetap centered
    size = fit_coa_size(CLOTH, (1000, 1000))
    assert check_coa_placement(CLOTH, coa_bbox_centered(CLOTH, size)) == []
    # place_coa nyata: bbox hasil lolos gate
    canvas = Image.new("RGBA", (400, 560), (0, 0, 0, 0))
    shield = Image.new("RGBA", (200, 260), (200, 40, 40, 255))
    placed = place_coa(canvas, CLOTH, shield)
    assert check_coa_placement(CLOTH, placed) == []
    print("test_coa_placement: PASS")

if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
