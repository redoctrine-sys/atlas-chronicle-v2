#!/usr/bin/env python3
"""script_check.py — declarative lint for script-forge v2 scripts (review-qc lane).

Subcommand:
  lint  <script.md> [--language id|en]   flag words for human decision
  --show-list                            print the lint word list

Reads stage-format scripts (`- **CODE** [TAHUN: …] — VO text`) and the
older line table (columns `ID | Bab | Narasi / Dialog | …`) plus its
`## Naskah bersih untuk TTS` section. Lint rules and internal-ID leak
patterns live in the shared `lint_rules.py` at the script-forge root;
neither lane imports from the other. Findings flag for human decision,
never auto-fail and never form a score. The machine gate for stage
scripts is `creator/scripts/script_stage.py check`.

Stdlib only. Run from the repository root:
  python3 -I skill/01-script/script-forge/review-qc/scripts/script_check.py lint script.md
"""
import argparse
import importlib.util
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True

WORD = re.compile(r"[^\W_]+(?:['’\-][^\W_]+)*", re.UNICODE)
ID_RE = re.compile(r"^[SDNV]\d{2,3}[a-z]?$")
LOOK = re.compile(r"\(\?[<!=][^)]*\)")
IMAJIN = {"id": r"(?<!\w)bayangkan(?!\w)", "en": r"(?<!\w)imagine(?!\w)"}
VISUAL_PENANDA = re.compile(r"(?:kartu|label|teks layar|judul|keterangan|caption|lower-third)\b[^:\"“]*[:\"“]?(.*)$", re.I)
STAGE_LINE = re.compile(
    r"^\s*[-*]\s+\*\*([A-Z]{1,4}\d+[a-z]*(?:[-·]\d+[a-z]*)?)\*\*\s*"
    r"(?:\[TAHUN:\s*[^\]]+\]\s*)?[—–-]+\s*(.+)$"
)
TRAILING_NOTES = re.compile(r"(?:\s*\[[^\]]*\])+\s*$")


def muat_lint_rules():
    """Load shared lint data from the script-forge root (neither lane owns it)."""
    path = Path(__file__).resolve().parents[2] / "lint_rules.py"
    spec = importlib.util.spec_from_file_location("lint_rules", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_LR = muat_lint_rules()
LINT_RULES = _LR.LINT_RULES
LINT = _LR.LINT
BOCOR_KODE = _LR.BOCOR_KODE
BOCOR_KATA = _LR.BOCOR_KATA


def bocor_internal(path):
    """Scan viewer-facing sections; return a list of (line_no, source, pattern, snippet)."""
    lines = read(path)
    hits, in_label, cols = [], False, None
    for no, ln in enumerate(lines, 1):
        s = ln.strip()
        if s.startswith("## "):
            in_label = s.lower().startswith("## label dan deskripsi")
            cols = None
            continue
        targets = []
        if in_label:
            targets.append(("label/deskripsi", s))
        elif s.startswith("|"):
            cells = split_row(s)
            if cells and cells[0] == "ID" and "Niat visual" in cells:
                cols = cells.index("Niat visual")
            elif cols is not None and cells and ID_RE.match(cells[0]) and cols < len(cells):
                cell = cells[cols]
                parts = re.findall(r"[\"“]([^\"”]+)[\"”]", cell)
                m = VISUAL_PENANDA.search(cell)
                if m:
                    parts.append(m.group(1))
                targets += [("niat visual", t) for t in parts]
        if "bocor-ok" in s:
            continue
        for src, t in targets:
            for rx in (BOCOR_KODE, BOCOR_KATA):
                for m in rx.finditer(t):
                    if not any(h[0] == no and h[2] == m.group(0) for h in hits):
                        hits.append((no, src, m.group(0), t.strip()[:80]))
    return hits


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read().splitlines()


def split_row(line):
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    return cells


def parse(path):
    """Return (rows, clean). rows: list of dict(id, bab, teks, cat, tags). clean: dict id->text."""
    lines = read(path)
    rows, clean = [], {}
    cols = None
    in_clean = False
    for ln in lines:
        s = ln.strip()
        if s.startswith("## "):
            in_clean = s.lower().startswith("## naskah bersih untuk tts")
            cols = None
            continue
        if in_clean:
            m = re.match(r"^([SDNV]\d{2,3}[a-z]?)\s*\|\s*(.+)$", s)
            if m:
                clean[m.group(1)] = m.group(2).strip()
            continue
        if s.startswith("|"):
            cells = split_row(s)
            if cells and cells[0] == "ID" and "Narasi / Dialog" in cells:
                cols = {name: i for i, name in enumerate(cells)}
                continue
            if cols and cells and ID_RE.match(cells[0]):
                def g(name):
                    i = cols.get(name)
                    return cells[i] if i is not None and i < len(cells) else ""
                teks = g("Narasi / Dialog").strip().replace("\\|", "|")
                if len(teks) > 1 and teks[0] in '"“' and teks[-1] in '"”':
                    teks = teks[1:-1]
                cat = g("Catatan sutradara")
                rows.append({"id": cells[0], "bab": g("Bab"), "teks": teks, "cat": cat, "tags": tags_of(cat)})
    return rows, clean


def tags_of(cat):
    m = re.match(r"^\s*\[([^\]]*)\]", cat)
    out = {}
    if m:
        for part in m.group(1).split(";"):
            if "=" in part:
                k, v = part.split("=", 1)
                out[k.strip().lower()] = v.strip().upper() if k.strip().lower() != "jeda" else v.strip()
    return out


def words(t):
    return WORD.findall(t)


def sentences(t):
    parts = re.split(r"(?<=[.!?…])\s+", t.strip())
    return [p for p in parts if words(p)]


def texts(rows, clean):
    """Measurement base text: clean script when present and complete, else the narration column."""
    if clean and all(r["id"] in clean for r in rows):
        return [(r, clean[r["id"]]) for r in rows]
    return [(r, r["teks"]) for r in rows]



def parse_stage(path):
    """Stage-format VO lines as (code, text); [] when not stage format."""
    out = []
    for ln in read(path):
        if re.match(r"^##\s+Lampiran", ln):
            break
        m = STAGE_LINE.match(ln)
        if m:
            out.append((m.group(1), TRAILING_NOTES.sub("", m.group(2)).strip()))
    return out


def lint_pairs(pairs, bahasa, stage=False):
    """Lint (code, text) pairs; return finding count."""
    found = 0
    for kode, t in pairs:
        for rule in LINT_RULES:
            if rule["language"] != bahasa:
                continue
            for p in rule["patterns"]:
                if re.search(r"(?<!\w)" + p + r"(?!\w)", t, re.I):
                    shown = LOOK.sub("", p)
                    print(f"{kode}\t[{rule['level']}: {rule['category']}]\t{shown}\t{t[:80]}\tfix: {rule['fix']}")
                    found += 1
        if stage:
            for rx in (BOCOR_KODE, BOCOR_KATA):
                for m in rx.finditer(t):
                    print(f"{kode}\t[internal-ID leak]\t{m.group(0)}\t{t[:80]}"
                          "\tfix: remove the internal ID/working term from VO text")
                    found += 1
        if re.search(r"\([^)]*\)", t) or re.search(r"\[[^\]]*\]", t) or re.search(r"\*[^*]+\*", t):
            print(f"{kode}\t[stage direction in line text]\t-\t{t[:80]}")
            found += 1
        for q in re.findall(r"[\"“]([^\"”]+)[\"”]", t):
            if len(words(q)) >= 15:
                print(f"{kode}\t[quote >=15 words]\t-\t{q[:80]}")
                found += 1
        if len(sentences(t)) > 2:
            print(f"{kode}\t[line >2 sentences]\t{len(sentences(t))}\t{t[:80]}")
            found += 1
        if len(words(t)) > 25:
            print(f"{kode}\t[line >25 words]\t{len(words(t))}\t{t[:80]}")
            found += 1
    n_im = sum(len(re.findall(IMAJIN[bahasa], t, re.I)) for _, t in pairs)
    if n_im > 1:
        print(f"-\t[imagine more than 1x]\t{n_im}\t-")
        found += 1
    return found


def lint(path, bahasa):
    stage = parse_stage(path)
    if stage:
        found = lint_pairs(stage, bahasa, stage=True)
        print(f"# findings: {found} (flagged for human decision, not auto-fail; "
              "internal-ID leak = creator/script-rules.md §2 violation)")
        return 0
    rows, clean = parse(path)
    if not rows:
        print("FAIL  no lines read — wrong format? (0 lines linted)")
        return 1
    pairs = [(r["id"], t) for r, t in texts(rows, clean)]
    found = lint_pairs(pairs, bahasa)
    if clean:
        for r in rows:
            if r["id"] in clean and clean[r["id"]] != r["teks"]:
                print(f"{r['id']}\t[clean script not identical to narration column]\t-\t-")
                found += 1
    elif rows:
        print("-\t[section '## Naskah bersih untuk TTS' not found]\t-\t-")
        found += 1
    for no, src, pola, cup in bocor_internal(path):
        print(f"line {no}\t[bocor-internal: {src}]\t{pola}\t{cup}")
        found += 1
    print(f"# findings: {found} (flagged for human decision, not auto-fail; "
          "internal-ID leak = creator/script-rules.md §2 violation)")
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["lint"], nargs="?")
    p.add_argument("files", nargs="*")
    p.add_argument("--language", choices=["id", "en"], default="en")
    p.add_argument("--show-list", action="store_true")
    a = p.parse_args()
    if a.show_list:
        for b, d in LINT.items():
            print(b, d)
        return 0
    if not a.command or not a.files:
        p.print_help()
        return 2
    return lint(a.files[0], a.language)


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
