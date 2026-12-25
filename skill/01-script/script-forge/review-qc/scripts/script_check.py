#!/usr/bin/env python3
"""script_check.py — lint, measure, and contrast test for script-forge v2 scripts.

Subcommands:
  lint     <script.md> [--language id|en]          flag words for human decision (word boundaries, not auto-fail)
  measure  <script.md> [--language id|en] [--tempo N] [--mode DOCUMENTARY|DRAMATIC]
  contrast <A.md> <B.md> [--language id|en]        mode contrast test
  --show-list  (global) print the lint word list
The `bocor-internal` category (fix C1/A2, 2026-12-03): lint also scans viewer-facing text
(`## Label dan deskripsi` + card/label/title text in the visual-intent column) for internal IDs and working terms.
Valid exception (a proper name that happens to match): write `bocor-ok` on the same line with the reason.

Stdlib only. Reads the line table (columns `ID | Bab | Narasi / Dialog | Catatan sutradara | ...`)
and the `## Naskah bersih untuk TTS` section (lines `S01 | text`). Headers and other tables are not linted.
Run with `python3 -I review-qc/scripts/script_check.py ...`.
"""
import argparse
import re
import sys

WORD = re.compile(r"[^\W_]+(?:['’\-][^\W_]+)*", re.UNICODE)
ID_RE = re.compile(r"^[SDNV]\d{2,3}[a-z]?$")   # ID contract §10 item 3 (rev. 2026-12-10: + N/V, insert suffix)
LOOK = re.compile(r"\(\?[<!=][^)]*\)")

# Declarative lint rules [TEST 2026-12-25], Vale-style idea (MIT), not a
# dependency: each rule is data with level, origin, date, and fix. One gate
# only — findings flag for human decision, never auto-fail, never a score.
LINT_RULES = [
    {"language": "id", "category": "formal/AI connectives", "level": "warning",
     "origin": "v1 script-forge lint", "date": "2026-12-25",
     "fix": "say it plainly, in scene order",
     "patterns": [r"merupakan", r"dengan demikian", r"hal ini menunjukkan", r"selain itu",
                  r"tak hanya itu", r"sejatinya", r"perlu diketahui bahwa"]},
    {"language": "id", "category": "judgement as conclusion", "level": "warning",
     "origin": "v1 script-forge lint", "date": "2026-12-25",
     "fix": "show the fact that earns the judgement, or cut it",
     "patterns": [r"mahal", r"berharga", r"menyakitkan", r"luar biasa",
                  r"menginspirasi", r"tak ternilai", r"mengharukan", r"(?<!rumah )sakit(?! hati)"]},
    {"language": "id", "category": "totality/negation (match the fact sheet)", "level": "suggestion",
     "origin": "v1 script-forge lint", "date": "2026-12-25",
     "fix": "check the card: absolute words need absolute evidence",
     "patterns": [r"selalu", r"tidak pernah", r"semua", r"satu-satunya",
                  r"pertama kali", r"seluruh"]},
    {"language": "en", "category": "formal/AI connectives", "level": "warning",
     "origin": "v1 script-forge lint", "date": "2026-12-25",
     "fix": "say it plainly, in scene order",
     "patterns": [r"moreover", r"furthermore", r"it is worth noting", r"in conclusion", r"delve",
                  r"tapestry", r"testament to"]},
    {"language": "en", "category": "judgement as conclusion", "level": "warning",
     "origin": "v1 script-forge lint", "date": "2026-12-25",
     "fix": "show the fact that earns the judgement, or cut it",
     "patterns": [r"heartbreaking", r"incredible", r"unbelievable", r"inspiring",
                  r"priceless", r"tragic"]},
    {"language": "en", "category": "totality/negation (match the fact sheet)", "level": "suggestion",
     "origin": "v1 script-forge lint", "date": "2026-12-25",
     "fix": "check the card: absolute words need absolute evidence",
     "patterns": [r"always", r"never", r"everyone", r"nobody",
                  r"the only", r"first ever"]},
    {"language": "en", "category": "hollow attribution (READ)", "level": "suggestion",
     "origin": "enrichment review #9, attribution brake", "date": "2026-12-25",
     "fix": "name who says it, or state the fact with its card",
     "patterns": [r"it is said", r"some say", r"many believe", r"historians say",
                  r"sources say", r"reportedly"]},
    {"language": "id", "category": "hollow attribution (READ)", "level": "suggestion",
     "origin": "enrichment review #9, attribution brake", "date": "2026-12-25",
     "fix": "name who says it, or state the fact with its card",
     "patterns": [r"konon", r"dikatakan bahwa", r"menurut sumber", r"banyak yang percaya"]},
]
LINT = {}
for _rule in LINT_RULES:
    LINT.setdefault(_rule["language"], {})[_rule["category"]] = _rule["patterns"]

ATRIB = {
    "id": r"(?<!\w)(menurut|tercatat|dicatat|mencatat|catatan|kata (?:penyelidik|ibunya|ayahnya|sumber|dia|ia)|disebut|"
          r"menyebut|menyimpulkan|dituturkan|penuturan|menulis|mengaku|riwayat|laporan|sumber|diyakini|dugaan|"
          r"menduga|konon|versi)(?!\w)",
    "en": r"(?<!\w)(according to|says|said|wrote|writes|recalled|recalls|reported|records show|accounts?|"
          r"by her own|by his own|investigators|concluded|believed|claims?|claimed|sources?|testimony|memoir)(?!\w)",
}
PAST_ID = r"(?<!\w)(sudah|telah|pernah|waktu itu|kala itu|dulu|saat itu)(?!\w)"
PAST_EN = r"(?<!\w)(was|were|had|did|went|came|fell|saw|heard|felt)(?!\w)"
IMAJIN = {"id": r"(?<!\w)bayangkan(?!\w)", "en": r"(?<!\w)imagine(?!\w)"}


SENSORIK = {
    "id": r"cahaya|putih|gelap|hening|sunyi|bunyi|suara|angin|menderu|menetes|hujan|bersahutan|berputar|memburam|dingin|basah|lumpur|"
          r"menjerit|menangis|berhamburan|berguncang|berkedip|kilat|menjulang|gemetar|napas|langkah|kabut",
    "en": r"light|white|dark|silence|silent|sound|voice|wind|roars?|drips?|rain|hum|spins?|blurs?|cold|wet|mud|scream|cry|"
          r"tumble|shake|flickers?|towers?|tremb|breath|footsteps|fog",
}
TANGGAL = r"\b(1[89]\d\d|20\d\d)\b|\b\d{1,2} (?:Januari|Februari|Maret|April|Mei|Juni|Juli|Agustus|September|Oktober|November|Desember)\b|" \
          r"\b(?:January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}\b|\b\d{1,2} (?:January|December)\b|" \
          r"\b(?:January|December) (?:third|twenty-fourth)\b"


# bocor-internal (fix C1/A2, 2026-12-03): internal IDs & working terms must not reach the viewer.
BOCOR_KODE = re.compile(r"\b(?:S|D|N|V|F|KF|SH|C)-?\d{1,3}[a-z]?\b|\bK[1-9]\b|\[T\]|\bTODO\b")
BOCOR_KATA = re.compile(r"\b(?:konflik terbuka|tabel konflik|perlakuan konflik|celah terbuka|celah riset|lembar fakta|rakitan|rekon)\b", re.I)  # working phrases, not the common words "konflik"/"celah" (Opus review correction C1)
VISUAL_PENANDA = re.compile(r"(?:kartu|label|teks layar|judul|keterangan|caption|lower-third)\b[^:\"“]*[:\"“]?(.*)$", re.I)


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


def metrics(path, bahasa, tempo):
    rows, clean = parse(path)
    pairs = texts(rows, clean)
    n = len(pairs)
    allw = sum(len(words(t)) for _, t in pairs)
    sents = [s for _, t in pairs for s in sentences(t)]
    sl = [len(words(s)) for s in sents]
    frag = sum(1 for x in sl if x <= 4)
    tag = lambda r, k: r["tags"].get(k, "")
    narr = [(r, t) for r, t in pairs]
    n_pres = sum(1 for r, _ in narr if tag(r, "kala") == "PRESEN")
    n_adeg = sum(1 for r, _ in narr if tag(r, "jenis") == "ADEGAN")
    n_cliff = sum(1 for r, _ in narr if tag(r, "kait") == "CLIFF")
    n_jel = sum(1 for r, _ in narr if tag(r, "jelaskan") == "YA")
    n_dlg = sum(1 for r, _ in narr if r["id"].startswith("D"))
    n_rekon12 = sum(1 for r, _ in narr if tag(r, "rekon") in ("LINGKUNGAN", "TINDAKAN"))
    n_rekon3 = sum(1 for r, _ in narr if tag(r, "rekon") == "BATIN-SENDIRI")
    attr = sum(len(re.findall(ATRIB[bahasa], t, re.I)) for _, t in narr)
    babs = []
    for r, _ in narr:
        if r["bab"] not in babs:
            babs.append(r["bab"])
    first3 = narr[:3]
    cold = (len(first3) == 3 and all(tag(r, "jenis") == "ADEGAN" and tag(r, "kala") == "PRESEN" for r, _ in first3)
            and any(tag(r, "putar") == "YA" for r, _ in narr[3:]))
    # max loop gap (fix C2/A1-A3, 2026-12-03): longest distance between hooked lines (CLIFF/PERTANYAAN)
    gap_max, cur = 0, 0
    for r, t in narr:
        cur += len(words(t))
        if tag(r, "kait") in ("CLIFF", "PERTANYAAN"):
            gap_max, cur = max(gap_max, cur), 0
    gap_max = max(gap_max, cur)
    jeda = 0.0
    for r, _ in narr:
        try:
            jeda += float(r["tags"].get("jeda", "0").replace(",", "."))
        except ValueError:
            pass
    sens = sum(len(re.findall(r"(?<!\w)(?:" + SENSORIK[bahasa] + r")", t, re.I)) for _, t in narr)
    tgl = sum(len(re.findall(TANGGAL, t, re.I)) for _, t in narr)
    long_lines = [(r["id"], len(words(t))) for r, t in pairs if len(words(t)) > 25]
    dur_bicara = allw / tempo if tempo else 0
    pct = lambda a: 100.0 * a / n if n else 0.0
    return {
        "lines": n, "words": allw, "sentences": len(sents),
        "words/sentence": (sum(sl) / len(sl)) if sl else 0.0,
        "fragments<=4 (%)": 100.0 * frag / len(sl) if sl else 0.0,
        "lines>25 words": long_lines,
        "speech duration (sec)": dur_bicara, "written pauses (sec)": jeda, "inter-act breaths (sec)": 1.5 * max(len(babs) - 1, 0), "total duration (min)": (dur_bicara + jeda + 1.5 * max(len(babs) - 1, 0)) / 60,
        "K1 present-tense (%)": pct(n_pres), "K2 scene (%)": pct(n_adeg), "K3 cold open": cold,
        "K4 attribution/100 words": 100.0 * attr / allw if allw else 0.0,
        "max loop gap (words)": gap_max, "max loop gap (sec)": gap_max / tempo if tempo else 0.0,
        "K5 cliffhanger": n_cliff, "K6 explainer (%)": pct(n_jel), "K7 dialogue D lines": n_dlg,
        "info: sensory/100 words (lexicon [T], tag-free)": 100.0 * sens / allw if allw else 0.0,
        "info: year/date/100 words (tag-free)": 100.0 * tgl / allw if allw else 0.0,
        "reconstruction layer 1-2 unsourced (%)": pct(n_rekon12), "reconstruction layer 3 inner-self (%)": pct(n_rekon3), "acts": len(babs),
        "_pairs": pairs, "_rows": rows, "_clean": clean,
    }


def lint(path, bahasa):
    rows, clean = parse(path)
    pairs = texts(rows, clean)
    found = 0
    if not rows and any(re.match(r"^###\s+Blok\s+\d+", ln) for ln in read(path)):
        print("# 0 table lines: this is a stage-format script — use `script_stage.py check`, not this script")
        return
    for r, t in pairs:
        for kat, pats in LINT[bahasa].items():
            for p in pats:
                if re.search(r"(?<!\w)" + p + r"(?!\w)", t, re.I):
                    shown = LOOK.sub("", p)
                    rule = next(x for x in LINT_RULES if x["language"] == bahasa and x["category"] == kat)
                    print(f"{r['id']}\t[{rule['level']}: {kat}]\t{shown}\t{t[:80]}\tfix: {rule['fix']}")
                    found += 1
        if re.search(r"\([^)]*\)", t) or re.search(r"\[[^\]]*\]", t) or re.search(r"\*[^*]+\*", t):
            print(f"{r['id']}\t[stage direction in line text]\t-\t{t[:80]}")
            found += 1
        for q in re.findall(r"[\"“]([^\"”]+)[\"”]", t):
            if len(words(q)) >= 15:
                print(f"{r['id']}\t[quote >=15 words]\t-\t{q[:80]}")
                found += 1
        if len(sentences(t)) > 2:
            print(f"{r['id']}\t[line >2 sentences]\t{len(sentences(t))}\t{t[:80]}")
            found += 1
        if len(words(t)) > 25:
            print(f"{r['id']}\t[line >25 words]\t{len(words(t))}\t{t[:80]}")
            found += 1
    n_im = sum(len(re.findall(IMAJIN[bahasa], t, re.I)) for _, t in pairs)
    if n_im > 1:
        print(f"-\t[imagine more than 1x]\t{n_im}\t-")
        found += 1
    if clean:
        for r in rows:
            if r["id"] in clean and clean[r["id"]] != r["teks"]:
                print(f"{r['id']}\t[clean script not identical to narration column]\t-\t-")
                found += 1
    else:
        print("-\t[section '## Naskah bersih untuk TTS' not found]\t-\t-")
        found += 1
    for no, src, pola, cup in bocor_internal(path):
        print(f"line {no}\t[bocor-internal: {src}]\t{pola}\t{cup}")
        found += 1
    print(f"# findings: {found} (flagged for human decision, not auto-fail; internal-ID leak = creator/script-rules.md §2 violation)")


def pita(m, mode):
    if mode == "DOCUMENTARY":
        return {"K1 present-tense (%)": m["K1 present-tense (%)"] <= 10, "K2 scene (%)": m["K2 scene (%)"] <= 25,
                "K3 cold open": not m["K3 cold open"], "K4 attribution/100 words": m["K4 attribution/100 words"] >= 4.0,
                "K5 cliffhanger": m["K5 cliffhanger"] <= 1, "K6 explainer (%)": m["K6 explainer (%)"] >= 12,
                "K7 dialogue D lines": m["K7 dialogue D lines"] == 0}
    return {"K1 present-tense (%)": m["K1 present-tense (%)"] >= 45, "K2 scene (%)": m["K2 scene (%)"] >= 55,
            "K3 cold open": m["K3 cold open"], "K4 attribution/100 words": m["K4 attribution/100 words"] <= 2.5,
            "K5 cliffhanger": m["K5 cliffhanger"] >= 3 and m["K5 cliffhanger"] >= m["acts"] - 1,
            "K6 explainer (%)": m["K6 explainer (%)"] <= 4, "K7 dialogue D lines": m["K7 dialogue D lines"] >= 2,
            "reconstruction layer 1-2 (<=15%)": m["reconstruction layer 1-2 unsourced (%)"] <= 15}


def ngrams(m, n=5):
    s = set()
    for r, t in m["_pairs"]:
        if r["id"].startswith("D") or r["tags"].get("jenis") == "KUTIPAN":
            continue
        w = [x.lower() for x in words(t)]
        for i in range(len(w) - n + 1):
            s.add(tuple(w[i:i + n]))
    return s


def fmt(v):
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, float):
        return f"{v:.2f}"
    return str(v)


def cmd_ukur(a):
    m = metrics(a.files[0], a.language, a.tempo)
    for k, v in m.items():
        if not k.startswith("_"):
            print(f"{k}: {fmt(v)}")
    if a.mode:
        print(f"-- band {a.mode} --")
        for k, ok in pita(m, a.mode).items():
            print(f"{k}: {'in band' if ok else 'OUT OF BAND'}")


def cmd_kontras(a):
    A = metrics(a.files[0], a.language, a.tempo)
    B = metrics(a.files[1], a.language, a.tempo)
    pa, pb = pita(A, "DOCUMENTARY"), pita(B, "DRAMATIC")
    ga, gb = ngrams(A), ngrams(B)
    ov = max(len(ga & gb) / len(ga) if ga else 0, len(ga & gb) / len(gb) if gb else 0) * 100
    thr = {"K1 present-tense (%)": 35, "K2 scene (%)": 30, "K4 attribution/100 words": 1.5, "K5 cliffhanger": 3,
           "K6 explainer (%)": 8, "K7 dialogue D lines": 2}
    print("| Metric | A (DOCUMENTARY) | B (DRAMATIC) | difference | threshold | band A | band B | pass |")
    print("|---|---|---|---|---|---|---|---|")
    lolos = 0
    for k in ["K1 present-tense (%)", "K2 scene (%)", "K3 cold open", "K4 attribution/100 words", "K5 cliffhanger",
              "K6 explainer (%)", "K7 dialogue D lines"]:
        if k == "K3 cold open":
            ok = A[k] != B[k]
            sel, amb = "different" if ok else "same", "different"
        else:
            d = abs(B[k] - A[k])
            sel, amb = f"{d:.2f}", f">= {thr[k]}"
            ok = d >= thr[k]
        ok = ok and pa[k] and pb[k]
        lolos += ok
        print(f"| {k} | {fmt(A[k])} | {fmt(B[k])} | {sel} | {amb} | {'ya' if pa[k] else 'tidak'} | {'ya' if pb[k] else 'tidak'} | {'YES' if ok else 'no'} |")
    for k in ["info: sensory/100 words (lexicon [T], tag-free)", "info: year/date/100 words (tag-free)", "words/sentence", "fragments<=4 (%)"]:
        print(f"| {k} | {fmt(A[k])} | {fmt(B[k])} | {abs(B[k]-A[k]):.2f} | information | - | - | - |")
    print(f"| K8 5-gram overlap (max both ways, %) | - | - | {ov:.1f} | <= 20 | - | - | {'YES' if ov <= 20 else 'no'} |")
    verdict = lolos >= 5 and ov <= 20
    print(f"\nK1-K7 pass: {lolos}/7 · K8: {ov:.1f}% · CONTRAST: {'PASS' if verdict else 'FAIL'}")
    print(f"Words A={A['words']} B={B['words']} · duration A={A['total duration (min)']:.1f} min B={B['total duration (min)']:.1f} min")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["lint", "measure", "contrast"], nargs="?")
    p.add_argument("files", nargs="*")
    p.add_argument("--language", choices=["id", "en"], default="id")
    p.add_argument("--tempo", type=float, default=2.3, help="words/sec (ID 2.3; EN 2.5 [T])")
    p.add_argument("--mode", choices=["DOCUMENTARY", "DRAMATIC"])
    p.add_argument("--show-list", action="store_true")
    a = p.parse_args()
    if a.show_list:
        for b, d in LINT.items():
            print(b, d)
        return 0
    if not a.command or not a.files:
        p.print_help()
        return 2
    if a.command == "lint":
        lint(a.files[0], a.language)
    elif a.command == "measure":
        cmd_ukur(a)
    else:
        if len(a.files) != 2:
            print("contrast needs two files")
            return 2
        cmd_kontras(a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
