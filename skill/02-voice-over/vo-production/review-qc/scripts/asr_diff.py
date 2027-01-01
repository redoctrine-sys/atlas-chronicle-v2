#!/usr/bin/env python3
"""asr_diff.py — transcript-vs-locked-script diff for the ASR gate [TEST
2026-12-25]. Consumes transcripts produced outside this repo (WhisperX +
Silero VAD, see ../support/asr-gate.md); downloads/installs nothing.

Input JSON: {"<id_baris>": {"text": "...", "words": [{"word": "...",
"start": 0.0, "end": 0.4}]}} — words optional. Mismatches become a
re-listen list (READ), never a pronunciation verdict: Skipper's ear
decides. A unit with no transcript is a FAIL (gate cannot run blind).
Each entry also carries "sha256" of the audio it was made from; missing or
different from the manifest = not measured / stale, FAIL. --naskah proves
every script line is in the manifest.
"""
import argparse, difflib, json, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "..", "creator", "scripts"))
from vo_manifest import parse_naskah  # noqa: E402

WORD = re.compile(r"[^\W_]+(?:['’\-][^\W_]+)*", re.UNICODE)


def tokens(text):
    return [t.lower() for t in WORD.findall(text or "")]


def main():
    ap = argparse.ArgumentParser(description="ASR transcript diff vs locked script (vo-production review-qc)")
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--transcripts", required=True, help="JSON {id_baris: {text, words[]}} from WhisperX/VAD run")
    ap.add_argument("--naskah", help="locked script; without it line coverage is not measured (FAIL)")
    ap.add_argument("--leksikon", help="lexicon-<series>.tsv; canonical entries get named in findings")
    ap.add_argument("--jeda-ambang", type=float, default=0.30,
                    help="inter-word gap (s) listed in the pace/gap audit (default 0.30)")
    a = ap.parse_args()

    m = json.load(open(a.manifest, encoding="utf-8"))
    units = m.get("unit") or []
    if not units:
        print("[FAIL] manifest tanpa unit[] (0 unit dibandingkan) — gerbang ASR tidak hijau atas nol unit; "
              "manifest skema lama baris[] ditulis ulang dengan vo_manifest.py")
        return 1
    tr = json.load(open(a.transcripts, encoding="utf-8"))
    model = tr.get("_model") or tr.get("model")
    if not model:
        print("[FAIL] transkrip tanpa identitas model (_model) — transkrip tanpa model bukan bukti (asr-gate)")
        return 1
    lexicon = []
    if a.leksikon:
        for line in open(a.leksikon, encoding="utf-8"):
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 2 and parts[0].strip():
                lexicon.append(parts[0].strip())

    gagal, read_items = [], []
    wajib = []
    if a.naskah:
        try:
            wajib = [r["id_baris"] for r in parse_naskah(a.naskah, 2.5)]
        except (Exception, SystemExit) as e:
            print(f"[FAIL] naskah tak terbaca: {e}")
    if not wajib:
        gagal.append("kelengkapan")
        print("[FAIL] kelengkapan baris TIDAK DIUKUR — berikan --naskah yang terbaca")
    ada = {u["id_baris"] for u in units}
    for i in wajib:
        if i not in ada:
            gagal.append(i)
            print(f"[FAIL] {i}: baris naskah tidak ada di manifest")
    for u in units:
        uid = u["id_baris"]
        entry = tr.get(uid)
        if entry is None:
            gagal.append(uid)
            print(f"[FAIL] {uid}: no transcript — ASR gate cannot run blind on this unit")
            continue
        if not entry.get("sha256") or not u.get("sha256"):
            gagal.append(uid)
            print(f"[FAIL] {uid}: TIDAK DIUKUR — transkrip/manifest tanpa sha256 audio")
            continue
        if entry["sha256"] != u["sha256"]:
            gagal.append(uid)
            print(f"[FAIL] {uid}: transkrip basi — dibuat dari audio lain")
            continue
        canon = tokens(u.get("teks_kanon", ""))
        heard = tokens(entry.get("text", ""))
        if canon and not heard:
            gagal.append(uid)
            print(f"[FAIL] {uid}: transkrip kosong untuk unit berteks — gerbang ASR tidak hijau atas kekosongan")
            continue
        sm = difflib.SequenceMatcher(a=canon, b=heard, autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal":
                continue
            nama = [e for e in lexicon
                    if set(tokens(e)) & set(canon[i1:i2]) and tokens(e)]
            label = f" lexicon name: {', '.join(nama)}" if nama else ""
            read_items.append(uid)
            print(f"[READ] {uid}: {tag} script {' '.join(canon[i1:i2]) or '∅'}"
                  f" vs heard {' '.join(heard[j1:j2]) or '∅'}{label} — re-listen")
        words_all = entry.get("words") or []
        words = [w for w in words_all if w.get("start") is not None and w.get("end") is not None]
        if len(words) < len(words_all):
            print(f"[READ] {uid}: {len(words_all) - len(words)} kata tanpa start/end dilewati dari audit pace/jeda")
        if words:
            span = words[-1]["end"] - words[0]["start"]
            pace = len(words) / span if span > 0 else 0
            gaps = [(words[k + 1]["start"] - words[k]["end"], words[k]["word"])
                    for k in range(len(words) - 1)]
            long_gaps = [f"after '{w}' {g:.2f}s" for g, w in gaps if g >= a.jeda_ambang]
            print(f"[READ] {uid}: word span {span:.2f}s, heard pace {pace:.2f} words/s"
                  + (f"; gaps ≥{a.jeda_ambang:.2f}s: {', '.join(long_gaps)}" if long_gaps else ""))
    print()
    if gagal:
        print(f"ASR diff: FAIL — {len(gagal)} item(s) not proven: {', '.join(gagal)}")
        return 1
    print(f"ASR diff [TEST]: {len(units)} units compared, "
          f"{len(set(read_items))} unit(s) on the re-listen list. "
          "Pronunciation verdict stays with Skipper's ear.")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
