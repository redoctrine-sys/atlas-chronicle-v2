"""Plakat netral tanpa lambang (Skipper 2026-12-30: "A") untuk negara yang tidak ada di PARTIES."""
import pathlib
def sub(path, a, b):
    p = pathlib.Path(path); s = p.read_text(encoding="utf-8")
    assert s.count(a) == 1, (path, a)
    p.write_text(s.replace(a, b), encoding="utf-8", newline="\n")

G = "skill/04-shot-plan/story-and-shots/review-qc/scripts/shotplan_check.py"
sub(G, '        elif _bn is not None and (not isinstance(_bn, dict)\n',
       '        elif isinstance(_bn, dict) and _bn.get("tanpa_lambang") is True:\n'
       '            # plakat netral [Skipper 2026-12-30 "A"]: hanya pihak\n'
       '            # yang lambangnya tidak ada di PARTIES\n'
       '            _err = validasi_tanpa_lambang(_bn, _lab.get("teks"))\n'
       '            if _err:\n'
       '                fails.append(f"{k}: label negara {_lab.get(\'teks\')!r} {_err}")\n'
       '        elif _bn is not None and (not isinstance(_bn, dict)\n')

S = "skill/03-raw-asset/shield/creator/scripts/shield_flag_coa.py"
sub(S, 'def coa_id_sah(party):',
       'def validasi_tanpa_lambang(banner_nama, teks):\n'
       '    """None bila plakat netral sah. Pihak yang punya lambang\n'
       '    wajib memakainya; netral hanya untuk yang tidak ada."""\n'
       '    for nama in (banner_nama.get("party"), teks):\n'
       '        slug = str(nama or "").strip().lower().replace(" ", "-")\n'
       '        if slug in PARTIES:\n'
       '            return f"tanpa_lambang ditolak: {slug!r} punya lambang di PARTIES"\n'
       '    lebar = banner_nama.get("lebar_px")\n'
       '    if not isinstance(lebar, (int, float)) or lebar <= 0:\n'
       '        return "banner_nama tanpa_lambang wajib lebar_px > 0"\n'
       '    return None\n\n\n'
       'def coa_id_sah(party):')

R = "skill/05-video-creator/motion/creator/scripts/grammar_temporal_30s.py"
sub(R, '    bn = banner_nama or {}\n    party = bn.get("party")\n    if not party or',
       '    bn = banner_nama or {}\n    party = bn.get("party")\n'
       '    netral = bn.get("tanpa_lambang") is True\n'
       '    if netral:\n'
       '        _err = validasi_tanpa_lambang(bn, teks)\n'
       '        if _err:\n'
       '            raise ValueError("banner_nama label negara %r %s" % (teks, _err))\n'
       '        party = None\n'
       '    elif not party or')
sub(R, '    _err = validasi_coa_party(party, bn.get("coa_id"),\n', '    _err = None if netral else validasi_coa_party(party, bn.get("coa_id"),\n')
for path in (G, R):
    p = pathlib.Path(path); s = p.read_text(encoding="utf-8")
    import re
    m = re.search(r"from shield_flag_coa import ([^\n(]+)\n", s) or re.search(r"from shield_flag_coa import \(([^)]*)\)", s)
    assert m, path
    nama = m.group(1).rstrip().rstrip(",") + ", validasi_tanpa_lambang"
    p.write_text(s[:m.start(1)] + nama + s[m.end(1):], encoding="utf-8", newline="\n")
