#!/usr/bin/env python3
"""Measure reference text: structure, sentence lengths, language patterns. Stdlib only."""
import argparse, json, re, statistics, sys, collections

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("text")
    a = ap.parse_args()
    t = open(a.text, encoding="utf-8", errors="replace").read()
    if not t.strip(): print(json.dumps({"mode":"text","status":"NOT MEASURED","reason":"empty"})); return 2
    paras = [p for p in re.split(r"\n\s*\n", t) if p.strip()]
    # tables, code fences and list items are not sentences; count separately
    prose_lines, excluded = [], 0
    in_fence = False
    for ln in t.splitlines():
        s = ln.strip()
        if s.startswith("```"):
            in_fence = not in_fence; excluded += 1; continue
        if in_fence or s.startswith("|") or re.match(r"^([-*+]|\d+[.)])\s", s):
            excluded += 1; continue
        prose_lines.append(ln)
    sents = [s for s in re.split(r"(?<=[.!?])\s+", " ".join(prose_lines)) if s.strip()]
    words = re.findall(r"[A-Za-zÀ-ÿ']+", t.lower())
    sw = [len(re.findall(r"\S+", s)) for s in sents]
    heads = re.findall(r"^#{1,6}\s+(.+)$", t, re.M)
    print(json.dumps({"mode":"text","file":a.text,"chars":len(t),"words":len(words),
      "paragraphs":len(paras),"sentences":len(sents),"headings":heads[:30],
      "sentence_words":{"mean":round(statistics.mean(sw),2) if sw else None,
        "median":statistics.median(sw) if sw else None,"max":max(sw) if sw else None},
      "question_share":round(sum(s.strip().endswith("?") for s in sents)/len(sents),4) if sents else None,
      "excluded_non_prose_lines":excluded,
      "not_measured":["second-tool extraction (trafilatura/Readability not run)",
        "transition/hedging rates","register markers","readability formulas (descriptive only, not run)"],
      "top_words":[w for w,_ in collections.Counter(w for w in words if len(w)>3).most_common(15)]}, indent=2))
    return 0
if __name__ == "__main__": sys.exit(main())
