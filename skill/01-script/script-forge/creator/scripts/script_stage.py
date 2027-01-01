#!/usr/bin/env python3
"""script_stage.py — machine check for stage-format scripts (Atlas Chronicle).

Format read (creator/support/templates.md, stage format):
  ### Blok 7 — England–France I (1199–1203)
  - **PA05a** — exact VO text [trailing bracket notes are dropped]
  - **[NAPAS]** / **[NAPAS — hening 3 s]** / **[TIRAI]** / **[Layar gelap]**
  - **[QUOTE 7 s — author, edition, page: "verbatim"]** (act boundary or heaviest punch only)
The script body stops at the first `## Lampiran`.

Subcommands:
  check     <script.md> [--old old-version.md]        machine gate: counts, breaths, length, references, appendix
  diff-pack <new.md> <old.md>                         DIFF review pack: changed lines + 2 neighbouring lines
  sources   <script.md> <cards.md> [--only-new old.md]  every VO line has a passing fact card
  names     <script.md>                                name appearances per block + last position
  appendix  <script.md>                                print a fresh Appendix A (never type it by hand)
  sync      <script.md> <shot_plan.json>               codes/order/text + subtitles; run ONCE after locking

Output: FAIL = must fix (exit 1); READ = points a human/agent must read, not a verdict.
The script does not judge facts, irony, or feel; it only keeps the reviewer from spending rounds on
things that can be counted. Stdlib only. Run: python3 -I creator/scripts/script_stage.py …
"""
import argparse
import importlib.util
import json
import re
import signal
import sys
from collections import Counter, OrderedDict
from pathlib import Path

sys.dont_write_bytecode = True

KATA = re.compile(r"[^\W_]+(?:['’\-][^\W_]+)*")
BARIS = re.compile(r"^\s*[-*]\s+\*\*([A-Z]{1,4}\d+[a-z]*(?:[-·]\d+[a-z]*)?)\*\*\s*(?:\[TAHUN:\s*([^\]]+)\]\s*)?[—–-]+\s*(.+)$")
TANDA = re.compile(r"^\s*[-*]\s+\*\*\[([^\]]+)\]\*\*(.*)$")
EKOR = re.compile(r"(?:\s*\[[^\]]*\])+\s*$")
TAHUN = re.compile(r"\b(1\d{3}|20\d{2}|[5-9]\d{2})\b")
REL = re.compile(r"\b(that (?:same )?(?:year|spring|summer|autumn|winter|month|night|august|november)|the same year|"
                 r"(?:the )?next year|one year later|\w+ years (?:later|earlier|before)|before (?:he|she|they) \w+|"
                 r"tahun itu|tahun yang sama|setahun kemudian)\b", re.I)
GANTI = re.compile(r"^(He|She|They|It|His|Her|Their|Its|That|This|Those|These|Ia|Dia|Mereka|Itu)\b")
MATI = re.compile(r"\b(?:was (?:killed|murdered|executed|poisoned)|were killed|(?:he|she|[A-Z]\w+) died|had (?:him|her) "
                  r"(?:killed|executed)|had \w+ (?:own )?[\w-]+ executed|threw him|is dead|was dead|tewas|dibunuh|wafat)\b")
TURUNAN = re.compile(r"wikipedia|wikiwand|epoch-institute|bordersoftime|atlasforatlas|fandom|dbpedia|alchetron|"
                     r"everybodywiki|kiddle|military-history\.fandom|britannica\.com/summary", re.I)
BULAN = {"January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November",
         "December", "Sunday", "Some", "Christian", "The", "Third", "First", "North", "South", "East", "West"}
BESAR = re.compile(r"\b[A-Z][\w’'\-]*[a-zà-ÿ](?:[\w’'\-]*)")


def kata(t):
    return KATA.findall(t)


def kalimat(t):
    return [s for s in re.split(r"(?<=[.!?…])\s+", t.strip()) if kata(s)]


def baca(path):
    """Return the ordered element list: {j: vo|napas|hening|tirai|besar|layar|kutipan|asing, kode, teks, blok, nama, no}."""
    out, blok, nama, babak = [], None, "", ""
    with open(path, encoding="utf-8") as f:
        isi = f.read().splitlines()
    for no, ln in enumerate(isi, 1):
        if re.match(r"^##\s+Lampiran", ln):
            break
        m = re.match(r"^##\s+PROLOG(?:UE)?\b(.*)", ln, re.I)
        if m:
            blok, nama, babak = "Prolog", m.group(1).strip(" —"), "Prolog"
            continue
        m = re.match(r"^##\s+BABAK\s+(\S+.*)$", ln, re.I)
        if m:
            babak = m.group(1).strip()
            continue
        m = re.match(r"^###\s+Blok\s+(\d+)\s*[—–-]*\s*(.*)", ln)
        if m:
            blok, nama = m.group(1), m.group(2).strip()
            continue
        u = {"blok": blok, "nama": nama, "babak": babak, "no": no, "kode": None, "teks": "", "bendera": []}
        m = BARIS.match(ln)
        if m:
            ekor_m = EKOR.search(m.group(3))
            ekor = re.findall(r"\[([^\]]*)\]", ekor_m.group(0)) if ekor_m else []
            u.update(j="vo", kode=m.group(1), tahun_layar=m.group(2),
                     teks=EKOR.sub("", m.group(3)).strip(),
                     bendera=[e.strip().upper() for e in ekor])
            out.append(u)
            continue
        m = TANDA.match(ln)
        if m:
            t = m.group(1).upper()
            j = ("hening" if "HENING" in t else "napas") if t.startswith("NAPAS") else \
                "tirai" if t.startswith("TIRAI") else "besar" if t.startswith("ADEGAN BESAR") else \
                "layar" if t.startswith("LAYAR") else "kutipan" if t.startswith("QUOTE") else None
            if j:
                u.update(j=j, teks=m.group(1), ekor=m.group(2).strip())
                out.append(u)
                continue
        longgar = re.match(r"^\s*(?:\d+[.)]\s*)?(?:[-*]\s+)?(?:\*\*)?[A-Z]{1,4}\d+[a-z]*(?:[-·]\d+[a-z]*)?(?:\*\*)?\s*\[TAHUN", ln)
        tanda = re.match(r"^\s*\*\*\[", ln)
        judul = re.match(r"^(?:#{1,2}|#{4,})\s*Blok\b", ln, re.I)
        if longgar or tanda or judul or (blok is not None and re.match(r"^\s*(?:[-*]|\d+[.)])\s+\S|^###\s", ln)):
            u.update(j="asing", teks=ln.strip())
            out.append(u)
    return out, isi


def vo(u):
    return [x for x in u if x["j"] == "vo"]


def vo_map(u):
    return OrderedDict((x["kode"], x) for x in vo(u))


def dtk(x, a):
    return len(kata(x["teks"])) / a.tempo + a.line_gap


def rentang(u, a):
    """Consecutive VO spans without breath/silence/curtain. A block change with no marker does NOT break a span."""
    hasil, cur = [], []
    for x in u:
        if x["j"] == "vo":
            cur.append(x)
        elif x["j"] in ("napas", "hening", "tirai", "layar", "kutipan") and cur:
            hasil.append(cur)
            cur = []
    if cur:
        hasil.append(cur)
    return [(sum(dtk(x, a) for x in r), r) for r in hasil]


def lampiran_a(isi):
    """Codes per block from the written Appendix A table (block -> code order)."""
    out, di = {}, False
    for ln in isi:
        if ln.startswith("## "):
            di = ln.startswith("## Lampiran A")
        if di and ln.startswith("|"):
            c = [s.strip() for s in ln.strip().strip("|").split("|")]
            if len(c) >= 3 and c[1].isdigit():
                out[c[1]] = re.findall(r"(?<![\w.])[A-Z]{1,4}\d+[a-z]*(?:[-·]\d+[a-z]*)?(?![\w.])", re.sub(r"\[[^\]]*\]", "", c[2]))
    return out


def muat_lint_rules():
    """Load shared lint data from the script-forge root (neither lane owns it)."""
    path = Path(__file__).resolve().parents[2] / "lint_rules.py"
    spec = importlib.util.spec_from_file_location("lint_rules", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def lint_kata(v, bahasa):
    """Declarative lint rules from shared lint_rules.py; flagged for reading, not auto-fail."""
    lr = muat_lint_rules()
    hasil = []
    for rule in lr.LINT_RULES:
        if rule["language"] != bahasa:
            continue
        kena = [f"{x['kode']} \u201c{m.group(0)}\u201d" for x in v for p in rule["patterns"]
                for m in re.finditer(r"(?<!\w)(?:" + p + r")(?!\w)", x["teks"], re.I)]
        if kena:
            hasil.append(f"lint [{rule['level']}] {rule['category']}: {', '.join(kena)}"
                         f" — fix: {rule['fix']}")
    return hasil

def nama_dalam(teks, umum):
    """Capitalised names in one VO text, possessive stripped, in spoken order.

    The list comes from the script itself, never from an episode: a word is a
    name when it is capitalised and never appears in lower case (`umum`).
    Neighbouring capitals count once, by their last word ("Jia Sidao" →
    Sidao, "Rukn al-Din" → Din), so a full name is not two repeats.
    """
    hasil, akhir = [], None
    for m in BESAR.finditer(teks):
        w = re.sub(r"['’]s?$", "", m.group(0))
        if len(w) < 3 or w in BULAN or umum[w.lower()]:
            continue
        if hasil and teks[akhir:m.start()] in (" ", " al-"):
            hasil[-1] = w
        else:
            hasil.append(w)
        akhir = m.end()
    return hasil


def nama_berulang(v):
    """Pair check for the no-ambiguity rule: names the ear hears too often.

    Returns (same name twice in one line, same name in 4+ lines in a row).
    READ only: a contrast or two people with one name can earn the repeat.
    """
    umum = Counter(w.lower() for x in v for w in kata(x["teks"]) if w.islower())
    per_baris = [(x, Counter(nama_dalam(x["teks"], umum))) for x in v]
    satu = [f"{x['kode']} {w} {n}x" for x, c in per_baris for w, n in c.items() if n > 1]
    runtun, jalan = [], {}
    for x, c in per_baris + [(None, {})]:
        for w in [w for w in jalan if x is None or w not in c or x["blok"] != jalan[w][-1]["blok"]]:
            r = jalan.pop(w)
            if len(r) >= 4:
                runtun.append(f"{r[0]['kode']}→{r[-1]['kode']} {w}")
        for w in c:
            jalan.setdefault(w, []).append(x)
    return satu, runtun


HITUNGAN_LAMPIRAN = (
    ("VO lines", r"(?:baris VO|VO lines)\s*:?\s*(\d+)|(\d+) VO lines"),
    ("words", r"\bkata (\d+)|(\d+) words"),
    ("blocks", r"\bblok (\d+)|(\d+) blocks"),
    ("breaths", r"\bnapas (\d+)|(\d+) \[NAPAS\]"),
    ("silences", r"hening besar (\d+)|(\d+) silences"),
)


def hitungan_lampiran(isi, nyata):
    """Counts written in the appendix that differ from the body: [(name, written, real)]."""
    di, beda = False, []
    for ln in isi:
        if ln.startswith("## "):
            di = ln.startswith("## Lampiran")
        # only a line that declares itself a count; prose may mention numbers
        if not di or not re.search(r"Hitungan mesin|Counts \(made by", ln):
            continue
        for nama, pola in HITUNGAN_LAMPIRAN:
            m = re.search(pola, ln)
            if m:
                tulis = int(next(g for g in m.groups() if g))
                if tulis != nyata[nama]:
                    beda.append((nama, tulis, nyata[nama]))
    return beda


MUNDUR = re.compile(r"\b1\d{3}\b|\b(?:years?|months?|generations?|decades?|winters?)"
                    r" (?:earlier|before|ago)\b|\bback in\b", re.I)


MODERN = re.compile(r"\b(Germany|Vietnam|Turkey|Indonesia|Malaysia|Thailand|Myanmar|Pakistan|"
                    r"Uzbekistan|Kazakhstan|Ukraine|Belarus|Belgium|Switzerland|Netherlands|Saudi Arabia)\b")


def orientasi(v):
    """Time order and bridge variety (Skipper 2026-12-30). READ only: a
    standing state or an epilogue can legitimately look back."""
    hasil, lalu, blok = [], None, object()
    for x in v:
        if x["blok"] != blok:
            blok, lalu = x["blok"], None
        t = re.search(r"\d{4}", x.get("tahun_layar") or "")
        if not t or str(x["kode"]).startswith("JN") or not str(x["blok"]).isdigit():
            continue
        th = int(t.group(0))
        if lalu and th < lalu[1] and not MUNDUR.search(x["teks"]):
            hasil.append(f"{x['kode']}: time goes back {lalu[1]} → {th} without a spoken marker")
        lalu = (x["kode"], th)
    n_blok = len({x["blok"] for x in v})
    n = sum(len(re.findall(r"\bMeanwhile\b", x["teks"])) for x in v)
    if n > max(1, n_blok // 3):
        hasil.append(f"“Meanwhile” {n}x in {n_blok} blocks (aim: at most a third) — vary the bridge")
    n = sum(len(re.findall(r"\bRemember\b", x["teks"])) for x in v)
    if n > 2:
        hasil.append(f"“Remember” {n}x (max 2) — vary the reminder")
    for x in v:
        m = MODERN.search(x["teks"])
        if m and not re.search(r"today['’]s|what is now|modern", x["teks"], re.I):
            hasil.append(f"{x['kode']}: modern country name “{m.group(0)}” — use the name of the time"
                         " or a narrower region/city, or say “what is now …”")
    return hasil


def cmd_cek(a):
    u, isi = baca(a.files[0])
    v, gagal, lihat = vo(u), [], []
    if not v:
        print("FAIL  0 VO lines read — not stage format (see creator/support/templates.md)")
        return 1
    n_kata = sum(len(kata(x["teks"])) for x in v)
    c = Counter(x["j"] for x in u)
    hen = c["hening"]
    nap = c["napas"] + hen
    jeda = c["napas"] * 2.5 + hen * 3 + c["tirai"] * 4 + c["kutipan"] * 7
    blk = []
    for x in u:
        if x["blok"] not in blk:
            blk.append(x["blok"])
    bicara = n_kata / a.tempo + len(v) * a.line_gap
    total = bicara + jeda
    print(f"VO lines {len(v)} · words {n_kata} · blocks {len([b for b in blk if b and b.isdigit()])} · breaths {nap} (silences {hen})")
    print(f"rough duration estimate ±{total/60:.1f} min (tempo {a.tempo} words/sec, line gap {a.line_gap} s; "
          f"not a target — pace belongs to the voice-over stage)")
    # per block
    print("\nblock | lines | words | sec | breaths | longest span without breath")
    rt = rentang(u, a)
    for b in blk:
        bv = [x for x in v if x["blok"] == b]
        if not bv:
            continue
        rb = max((d for d, r in rt if any(x["blok"] == b for x in r)), default=0)
        print(f"{b} | {len(bv)} | {sum(len(kata(x['teks'])) for x in bv)} | {sum(dtk(x, a) for x in bv):.0f} | "
              f"{sum(1 for x in u if x['blok'] == b and x['j'] in ('napas', 'hening'))} | {rb:.0f}")
    # family share diagnostic [TEST 2026-12-25]: info only, no threshold,
    # no pace dependence. Family is read from the block heading name,
    # trailing years and visit numerals stripped.
    fam = {}
    for x in v:
        nama = re.sub(r"\s*\([^)]*\)\s*$", "", x["nama"] or x["blok"] or "?")
        nama = re.sub(r"\s*·\s*(?:I{1,3}|IV)$", "", nama).strip() or "?"
        f = fam.setdefault(nama, [0, 0])
        f[0] += 1
        f[1] += len(kata(x["teks"]))
    print("\nfamily | lines | line share | words | word share (diagnostic, no threshold)")
    for nama, (nl, nw) in sorted(fam.items(), key=lambda kv: -kv[1][1]):
        print(f"{nama} | {nl} | {nl/len(v):.0%} | {nw} | {nw/n_kata:.0%}")
    # hard FAIL
    for x in u:
        if x["j"] == "asing":
            gagal.append(f"L{x['no']}: unrecognised line, not counted and not card-checked: {x['teks'][:60]}")
    lr = muat_lint_rules()
    for x in v:
        for rx in (lr.BOCOR_KODE, lr.BOCOR_KATA):
            for m in rx.finditer(x["teks"]):
                gagal.append(f"{x['kode']}: internal ID/working term in VO text: \u201c{m.group(0)}\u201d"
                             " (creator/script-rules.md \u00a72, viewer-facing text)")
    for k, n in Counter(x["kode"] for x in v).items():
        if n > 1:
            gagal.append(f"{k}: code used {n} times")
    for d, r in rt:
        if d > a.max_span:
            gagal.append(f"{r[0]['kode']}–{r[-1]['kode']} (block {r[0]['blok']}): {d:.0f} s / {len(r)} lines without breath (> {a.max_span:.0f})")
    for i, x in enumerate(u):
        if x["j"] == "layar" and any(y["j"] == "vo" for y in u[i + 1:]):
            gagal.append(f"VO line after the dark screen (L{x['no']}) — hard ending violated")
    for x in v:
        if not x.get("tahun_layar"):
            gagal.append(f"{x['kode']}: no [TAHUN: …] marker")
        for s in kalimat(x["teks"]):
            if len(kata(s)) > 30:
                lihat.append(f"{x['kode']}: sentence of {len(kata(s))} words (> 30) [TEST aim]")
        if len(kalimat(x["teks"])) > 3:
            gagal.append(f"{x['kode']}: more than 3 sentences in one VO line"
                         " (creator/script-rules.md \u00a72, one VO line is 1\u20133 sentences)")
        if len(kata(x["teks"])) > 40:
            gagal.append(f"{x['kode']}: more than 40 words in one VO line"
                         " (creator/script-rules.md \u00a72)")
        if "[" in x["teks"] or "]" in x["teks"]:
            gagal.append(f"{x['kode']}: bracket marker inside VO text — it would be spoken"
                         f" (\u201c{x['teks'][:60]}\u201d)")
    la = lampiran_a(isi)
    for b, kode in la.items():
        badan = [x["kode"] for x in v if x["blok"] == b]
        if set(kode) != set(badan):
            gagal.append(f"Appendix A block {b} stale: missing {sorted(set(badan)-set(kode))} · extra {sorted(set(kode)-set(badan))} → run `appendix`")
        elif kode != badan:
            lihat.append(f"Appendix A block {b}: code order differs from body → run `appendix`")
    beda = hitungan_lampiran(isi, {"VO lines": len(v), "words": n_kata, "breaths": nap, "silences": hen,
                                   "blocks": len([b for b in blk if b and b.isdigit()])})
    if beda:
        lihat.append("appendix counts stale: " + ", ".join(f"{n} written {t}, body {r}" for n, t, r in beda)
                     + " → run `appendix` after the last edit")
    if a.silences is not None and hen != a.silences:
        lihat.append(f"silences {hen}, expected {a.silences}")
    numeric_blk = [b for b in blk if b and b.isdigit()]
    # Declared punch-close exception (Skipper verdict 2026-12-29, block 24
    # Baghdad v2.10): script header declares "> PENGECUALIAN JN: Blok N — ...";
    # that block's missing JN is READ, not FAIL. Undeclared stays FAIL.
    jn_except = set(re.findall(r"PENGECUALIAN JN:\s*Blok\s+(\d+)", "\n".join(isi)))
    for b in numeric_blk:
        if not any(x["blok"] == b and str(x["kode"]).startswith("JN") for x in v):
            if b in jn_except:
                lihat.append(f"block {b}: no JN summary line — declared "
                             "PENGECUALIAN JN in script header (Skipper verdict; READ, not FAIL)")
            elif b == numeric_blk[-1]:
                lihat.append(f"block {b} (last): no JN summary line — epilogue exception?"
                             " (no line after the final punch; READ, not FAIL)")
            else:
                gagal.append(f"block {b}: no JN summary line (creator/script-rules.md \u00a72,"
                             " JN at every block boundary, spoken in VO)")
    for x in u:
        if x["j"] == "kutipan":
            q = x["teks"]
            if "JANGAN TAMPIL" in (q + " " + x.get("ekor", "")).upper() or x.get("ekor") \
                    or not re.match(r"QUOTE\s+7(?:\.0)?\s*s\b", q, re.I) \
                    or len(re.findall(r"[,;:]", q)) < 2 \
                    or not re.search(r"\bp{1,2}\.\s*\d|\bhlm\.?\s*\d|§\s*\d", q, re.I):
                gagal.append(f"L{x['no']}: quote marker incomplete (need duration, author, edition,"
                             f" page; no do-not-show quotes): {q[:70]}")
            elif x.get("babak") in ("", "Prolog"):
                lihat.append(f"L{x['no']}: quote outside an act — act boundary or heaviest punch?")
    fam_visits = {}
    for b in numeric_blk:
        nama_b = next((x["nama"] for x in v if x["blok"] == b), b)
        fam = re.sub(r"\s*\([^)]*\)\s*$", "", nama_b or b)
        fam = re.sub(r"\s*·\s*(?:I{1,3}|IV)$", "", fam).strip()
        fam_visits.setdefault(fam, []).append(b)
    for fam, bs in fam_visits.items():
        if len(bs) > 3:
            lihat.append(f"family {fam}: {len(bs)} visits (blocks {', '.join(bs)}) — over 3,"
                         " act spine 4 declared?")
    for flag in ("UNVERIFIED", "CHECK-PRONUNCIATION"):
        kena = [x["kode"] for x in v if any(flag in b for b in x.get("bendera", []))]
        if kena:
            lihat.append(f"[{flag}] on {len(kena)} line(s): {', '.join(kena)}")
            if flag == "UNVERIFIED" and re.search(r"^STATUS:\s*(?:TERKUNCI|LOCKED)", "\n".join(isi), re.M):
                gagal.append(f"script is locked with {len(kena)} [UNVERIFIED] line(s) \u2014 open their sources"
                             " before VO is recorded (creator/script-rules.md \u00a72)")
            if flag == "UNVERIFIED" and re.search(r"^STATUS:\s*READY TO LOCK", "\n".join(isi), re.M):
                gagal.append(f"READY TO LOCK with {len(kena)} [UNVERIFIED] line(s): {', '.join(kena)}")
    judul = next((ln for ln in isi if ln.startswith("# Script:")), "")
    rentang_judul = re.search(r"\((\d{3,4})\s*[\u2013\u2014-]\s*(\d{3,4})\)", judul)
    if not rentang_judul:
        gagal.append("title year range unreadable (need '# Script: … (YYYY–YYYY)') —"
                     " the outside-range year check cannot run and is never skipped silently")
    if rentang_judul:
        awal, akhir_judul = int(rentang_judul.group(1)), int(rentang_judul.group(2))
        for x in v:
            for th in sorted(set(TAHUN.findall(x["teks"]))):
                if awal >= 1000 and int(th) < 1000:
                    continue
                if not awal <= int(th) <= akhir_judul:
                    lihat.append(f"{x['kode']}: year {th} spoken outside title range {awal}\u2013{akhir_judul}"
                                 " — use relative wording (creator/script-rules.md \u00a72)")
    # READ
    lama = vo_map(baca(a.old)[0]) if a.old else None
    baru = {x["kode"] for x in v if lama is None or x["kode"] not in lama or lama[x["kode"]]["teks"] != x["teks"]}
    pjg = [f"{x['kode']} {len(kata(x['teks']))}" for x in v if len(kata(x["teks"])) > 25 and x["kode"] in baru]
    if pjg:
        lihat.append(f"{len(pjg)} lines > 25 words — split or justify: {', '.join(pjg)}")
    lihat += lint_kata([x for x in v if x["kode"] in baru], a.language)
    for p, q in zip(v, v[1:]):
        tp, tq = TAHUN.findall(p["teks"]), TAHUN.findall(q["teks"])
        if (p["kode"] in baru or q["kode"] in baru) and set(tp) & set(tq) and p["blok"] == q["blok"]:
            lihat.append(f"{p['kode']}→{q['kode']}: year {sorted(set(tp) & set(tq))[0]} spoken twice in a row")
    for x in v:
        for th, n in Counter(TAHUN.findall(x["teks"])).items():
            if n > 1:
                lihat.append(f"{x['kode']}: year {th} spoken {n} times in one line")
    lihat += orientasi(v)
    satu, runtun = nama_berulang(v)
    if satu:
        lihat.append(f"name repeated inside one line on {len({s.split()[0] for s in satu})} line(s) — read aloud;"
                     f" pronoun or role if the owner is clear (creator/script-rules.md §2): {', '.join(satu)}")
    if runtun:
        lihat.append(f"same name in 4+ lines in a row, {len(runtun)} run(s) — read aloud: {', '.join(runtun)}")
    akhir = None
    for i, x in enumerate(v):
        dekat = lama is None or any(y["kode"] in baru for y in v[max(0, i - 1):i + 1])
        m = REL.search(x["teks"])
        if m and dekat and i:
            lihat.append(f"{x['kode']}: “{m.group(0)}” → last spoken year {akhir or '—'} (match?)")
        if lama is not None and dekat and i and GANTI.match(x["teks"]) and not (m and m.start() < 5):
            lihat.append(f"{x['kode']}: opens with “{GANTI.match(x['teks']).group(0)}” after {v[i-1]['kode']} “…{' '.join(v[i-1]['teks'].split()[-7:])}” — pointing at whom?")
        t = TAHUN.findall(x["teks"])
        akhir = t[-1] if t else akhir
    for b in blk:
        mt = [x for x in v if x["blok"] == b and MATI.search(x["teks"])]
        if len(mt) > 1 and any(x["kode"] in baru for x in mt):
            lihat.append(f"block {b}: {len(mt)} death lines {[x['kode'] for x in mt]} — same person twice / leaked before its scene?")
        tt = [x["kode"] for x in v if x["blok"] == b and re.search(r":\s+(?:the )?[A-Z]\w+(?: \w+){0,3}\.$", x["teks"])]
        if len(tt) > 1:
            lihat.append(f"block {b}: “: Name.” pattern {len(tt)}x {tt} (max 1)")
    if lama is not None:
        tambah = [k for k in vo_map(u) if k not in lama]
        ul = baca(a.old)[0]
        dn = nap - sum(1 for x in ul if x["j"] in ("napas", "hening"))
        perlu = max(0, len(tambah) - len([k for k in lama if k not in vo_map(u)])) // 5
        print(f"\nvs old: +{len(tambah)} lines · −{len([k for k in lama if k not in vo_map(u)])} · changed "
              f"{len(baru) - len(tambah)} · breaths {dn:+d}")
        if dn < perlu:
            lihat.append(f"breaths added {dn}, inserted {len(tambah)} lines \u2014 consider \u2265 {perlu}"
                         " (diagnostic only; no written breath quota)")
    print(f"\n== FAIL {len(gagal)} ==")
    for g in gagal:
        print("FAIL  " + g)
    print(f"== READ {len(lihat)} ==")
    for g in lihat:
        print("READ   " + g)
    return 1 if gagal else 0


def cmd_paket(a):
    nb, nl = a.files
    U, L = baca(nb)[0], baca(nl)[0]
    b, l = vo_map(U), vo_map(L)
    kb, kl = list(b), list(l)
    tanda = {}
    for k in kb:
        if k not in l:
            tanda[k] = "NEW"
        elif b[k]["teks"] != l[k]["teks"]:
            tanda[k] = "CHANGED"
    # moved: same code, same text, but predecessor (among codes present in both versions) differs
    ada = set(kb) & set(kl)
    sb, sl = [k for k in kb if k in ada], [k for k in kl if k in ada]
    if sb != sl:
        import difflib
        tetap = set()
        for m in difflib.SequenceMatcher(None, sl, sb, autojunk=False).get_matching_blocks():
            tetap |= set(sl[m.a:m.a + m.size])
        for k in sb:
            if k not in tetap:
                tanda[k] = (tanda.get(k, "") + "+MOVED").lstrip("+")
    hilang = [k for k in kl if k not in b]
    urut = [x for x in U if x["j"] in ("vo", "napas", "hening", "tirai", "besar", "layar", "kutipan")]
    idx = {x["kode"]: i for i, x in enumerate(b.values())}
    sentuh = {idx[k] for k in tanda}
    for k in hilang:                       # neighbours of dropped lines are read too
        i = kl.index(k)
        for j in range(i - 1, -1, -1):
            if kl[j] in b:
                sentuh.add(idx[kl[j]])
                break
    tampil = set()
    for i in sentuh:
        tampil |= set(range(max(0, i - 2), min(len(kb), i + 3)))
    print(f"# Diff review pack\n\nNew: `{nb}` · Old: `{nl}`\n")
    s = Counter(t for t in tanda.values())
    print(f"Changed: {dict(s)} · dropped: {hilang or '—'} · shown: {len(tampil)} of {len(kb)} lines\n")
    print("Reviewer scope: ONLY marked lines and their joins. Unmarked lines = context, already passed.\n")
    blok, celah, i = None, False, -1
    for x in urut:
        if x["j"] == "vo":
            i += 1
            if i not in tampil:
                celah = True
                continue
            if x["blok"] != blok:
                blok = x["blok"]
                print(f"\n### Block {blok} — {x['nama']}\n" if blok != "Prolog" else "\n### Prologue\n")
            elif celah:
                print("- …")
            celah = False
            t = tanda.get(x["kode"])
            print(f"- {'**' + t + '** ' if t else ''}`{x['kode']}` {x['teks']}")
            if t and "CHANGED" in t:
                print(f"  - old: {l[x['kode']]['teks']}")
        elif i in tampil and not celah:
            print(f"- [{x['teks']}]")
    if hilang:
        print("\n### Dropped\n")
        for k in hilang:
            print(f"- `{k}` (block {l[k]['blok']}) {l[k]['teks']}")
    return 0


def cmd_sumber(a):
    u_sumber = baca(a.files[0])[0]
    v = vo_map(u_sumber)
    if a.only_new:
        l = vo_map(baca(a.only_new)[0])
        v = OrderedDict((k, x) for k, x in v.items() if k not in l or l[k]["teks"] != x["teks"])
    kartu, kol = {}, None
    with open(a.files[1], encoding="utf-8") as f:
        for ln in f:
            if not ln.startswith("|"):
                kol = None
                continue
            c = [s.strip() for s in ln.strip().strip("|").split("|")]
            if c[0].lower() in ("kode", "code"):
                alias = {"code": "kode", "source 1": "sumber 1", "source 2": "sumber 2",
                         "who → action → object → order": "siapa → tindakan → objek → urutan"}
                kol = [alias.get(s.lower(), s.lower()) for s in c]
                continue
            if kol is None or set(c[0]) <= set("-: "):
                continue
            r = dict(zip(kol, c))
            for k in re.split(r"[,\s]+", r["kode"].strip("`* ")):
                kartu.setdefault(k, []).append(r)
    gagal, lihat_s = [f"L{x['no']}: unrecognised line, not counted and not card-checked: {x['teks'][:60]}"
             for x in u_sumber if x["j"] == "asing"], []
    if not vo(u_sumber):
        gagal.append("no VO lines read from the script — wrong format? (0 lines checked)")
    for k, x in v.items():
        if k not in kartu:
            gagal.append(f"{k}: no card — “{x['teks'][:60]}”")
            continue
        rows = [r for r in kartu[k] if r.get("status", "").upper() != "BACKUP"]
        if not rows:
            gagal.append(f"{k}: only BACKUP cards")
        for r in rows:
            st = r.get("status", "").upper()
            if st.startswith(("LOLOS", "PASS")) and any("UNVERIFIED" in b for b in x.get("bendera", [])):
                lihat_s.append(f"{k}: PASS card but line marked [UNVERIFIED] — card or mark is stale")
            if st.startswith(("NONFAKTA", "NON-FACT")):
                if TAHUN.search(x["teks"]) or re.search(r"\d", x["teks"]):
                    lihat_s.append(f"{k}: NON-FACT card but line carries a number/year — fact in disguise?")
                continue
            if st.startswith("UNVERIFIED"):
                if any("UNVERIFIED" in b for b in x.get("bendera", [])):
                    lihat_s.append(f"{k}: UNVERIFIED card, line marked [UNVERIFIED] — attribution in VO? verify before lock")
                else:
                    gagal.append(f"{k}: UNVERIFIED card but line not marked [UNVERIFIED]")
                continue
            if not st.startswith(("LOLOS", "PASS")):
                gagal.append(f"{k}: status “{r.get('status', '')}” — not allowed into the script yet")
                continue
            s1, s2 = r.get("sumber 1", ""), r.get("sumber 2", "")
            satu = "SATU SUMBER" in st or "SINGLE SOURCE" in st
            for nm, s in (("source 1", s1), ("source 2", s2)):
                if nm == "source 2" and satu:
                    continue
                if not s or s in "—-":
                    gagal.append(f"{k}: {nm} empty")
                elif not re.search(r"https?://|\bh(?:lm|al)?\.\s*\d|\bp{1,2}\.\s*\d|\blf:|direktori#|bab\s*\d", s, re.I):
                    gagal.append(f"{k}: {nm} without URL/page (“{s[:40]}”)")
                elif TURUNAN.search(s):
                    gagal.append(f"{k}: {nm} is a summary/Wikipedia-derivative site — not a source (“{s[:50]}”)")
            if s1 and s1 == s2:
                gagal.append(f"{k}: source 1 = source 2 (one chain)")
            tier = (r.get("tier") or "").strip()
            if tier and not re.search(r"[12]", tier):
                lihat_s.append(f"{k}: no tier 1–2 source recorded (tier column: {tier})")
            if not r.get("siapa → tindakan → objek → urutan", r.get("klaim", "")):
                gagal.append(f"{k}: who → action → object → order column empty")
    print(f"lines checked {len(v)} · with cards {sum(1 for k in v if k in kartu)} · FAIL {len(gagal)} · READ {len(lihat_s)}")
    for g in gagal:
        print("FAIL  " + g)
    for g in lihat_s:
        print("READ   " + g)
    print("# The script only checks card completeness. Claim truth is still checked by opening the source (creator/script-rules.md §2).")
    return 1 if gagal else 0


def cmd_tokoh(a):
    v = vo(baca(a.files[0])[0])
    nama = OrderedDict()
    umum = Counter(w.lower() for x in v for w in kata(x["teks"]) if w.islower())
    for x in v:
        for s in kalimat(x["teks"]):
            for m in BESAR.finditer(s):
                w = re.sub(r"['\u2019]s?$", "", m.group(0))
                if len(w) < 3 or w in BULAN or umum[w.lower()] or (m.start() == 0 and w.lower() in umum):
                    continue
                nama.setdefault(w, []).append(x)
    total_vo = len(v)
    for w, xs in nama.items():
        first_idx = v.index(xs[0]) if xs[0] in v else 0
        if total_vo and first_idx > 0.6 * total_vo:
            print(f"READ   {w}: first appears at VO line {first_idx + 1}/{total_vo} (>60%)"
                  " — new figure late: justify, plant earlier, or demote to a role (warning, not a ban)")
    print("name | blocks | first → last appearance | last sentence before returning")
    for w, xs in nama.items():
        bl = list(OrderedDict.fromkeys(x["blok"] for x in xs))
        if len(bl) < 2:
            continue
        kembali = next((xs[i - 1] for i in range(1, len(xs)) if xs[i]["blok"] != xs[i - 1]["blok"]), xs[0])
        print(f"{w} | {', '.join(bl)} | {xs[0]['kode']} → {xs[-1]['kode']} | {kembali['kode']}: {kembali['teks'][-90:]}")
    print("# Eye check: two people with the same name? a figure returning with a different side/state unnamed? (creator/script-rules.md §2)")
    return 0


def cmd_lampiran(a):
    u, _ = baca(a.files[0])
    v = vo(u)
    nap = sum(1 for x in u if x["j"] in ("napas", "hening"))
    k = sum(len(kata(x["teks"])) for x in v)
    print(f"**Counts (made by `script_stage.py appendix`): {len(v)} VO lines, {k} words, {nap} [NAPAS] markers, "
          f"{sum(1 for x in u if x['j'] == 'hening')} silences, "
          f"{len({x['blok'] for x in v if (x['blok'] or '').isdigit()})} blocks.**"
          f"\n\n| Act | Block | Contents (line codes, display order) |\n|---|---|---|")
    g = OrderedDict()
    for x in v:
        g.setdefault((x.get("babak") or x["nama"], x["blok"]), []).append(x["kode"])
    for (n, b), ks in g.items():
        print(f"| {n} | {b} | {', '.join(ks)} |")
    return 0


def cmd_sinkron(a):
    v = vo(baca(a.files[0])[0])
    with open(a.files[1], encoding="utf-8") as f:
        d = json.load(f)
    gagal = []
    if "beats" in d and "baris" not in d:
        tmap = {x["kode"]: x["teks"] for x in v}
        rapat0 = lambda s: re.sub(r"\s+", " ", s or "").strip()
        covered = [c for beat in d["beats"] for c in beat.get("baris", [])]
        script_codes = [x["kode"] for x in v]
        ok_slice = bool(covered) and covered[0] in script_codes and \
            covered == script_codes[script_codes.index(covered[0]):script_codes.index(covered[0]) + len(covered)]
        if not covered:
            gagal.append("beats plan covers no VO lines — empty plan never syncs green")
        if covered and not ok_slice:
            gagal.append(f"beats codes not an in-order slice of script: {covered}")
        touched = {x["blok"] for x in v if x["kode"] in set(covered)}
        for b in touched:
            want_codes = [x["kode"] for x in v if x["blok"] == b]
            got_codes = [c for c in covered if c in want_codes]
            if got_codes != want_codes:
                gagal.append(f"block {b}: plan covers {got_codes}, script block is {want_codes}"
                             " — a per-block plan must cover its whole block")
        for beat in d["beats"]:
            want = rapat0(" ".join(tmap.get(c, "") for c in beat.get("baris", [])))
            if rapat0(beat.get("vo")) != want:
                gagal.append(f"beat {beat.get('kode')}: vo text ≠ joined script text for {beat.get('baris')}")
        print(f"script {len(v)} lines · beats {len(d['beats'])} · covered {len(covered)} · FAIL {len(gagal)}")
        for g in gagal:
            print("FAIL  " + g)
        return 1 if gagal else 0
    R = d["baris"]
    A, B = [x["kode"] for x in v], [r["kode"] for r in R]
    if A != B:
        gagal.append(f"codes/order differ: script only {[k for k in A if k not in B]} · shot plan only {[k for k in B if k not in A]}"
                     + (" · order differs" if set(A) == set(B) else ""))
    t = {x["kode"]: x["teks"] for x in v}
    rapat = lambda s: re.sub(r"\s+", " ", s).strip()
    tirai = Counter()
    panel = {p.get("panel_id") for p in d.get("panel_registry", [])}
    for r in R:
        k, mt = r["kode"], r.get("mt") or {}
        if k in t and rapat(r["teks"]) != rapat(t[k]):
            gagal.append(f"{k}: shot plan text ≠ script")
        s = r.get("subtitle") or mt.get("subtitle") or {}
        cue = s.get("cue") or []
        # subtitle visibility is owned downstream (05/07; quote cards
        # may hide it) — sync checks text/cues only when shown
        if s.get("tampil", True):
            if not cue:
                gagal.append(f"{k}: no subtitle cue")
            elif rapat(" ".join(c.get("teks", "") for c in cue)) != rapat(r["teks"]):
                gagal.append(f"{k}: joined cues ≠ text — “{rapat(' '.join(c.get('teks', '') for c in cue))[:60]}”")
            akhir = None
            for c in cue:
                bs = c.get("baris")
                if bs is not None:
                    if rapat(" ".join(bs)) != rapat(c.get("teks", "")):
                        gagal.append(f"{k}: joined lines ≠ cue (word cut)")
                    if len(bs) > 2 or any(len(z) > 42 for z in bs):
                        gagal.append(f"{k}: cue > 2 lines or > 42 characters")
                mulai = next((c[q] for q in ("mulai_relatif_dtk", "mulai_dtk", "mulai") if q in c), None)
                if akhir is not None and mulai is not None and mulai < akhir - 1e-3:
                    gagal.append(f"{k}: overlapping cues ({mulai} < {akhir})")
                akhir = mulai + c["durasi_dtk"] if mulai is not None and "durasi_dtk" in c else c.get("selesai_dtk", akhir)
        for j in r.get("rincian_jeda") or []:
            if "tirai" in str(j.get("jenis", "")).lower():
                tirai[r.get("babak")] += 1
        pa = mt.get("panel_aktif")
        for p in pa if isinstance(pa, list) else [pa]:
            p = p.get("panel_id") if isinstance(p, dict) else p
            if isinstance(p, str) and re.fullmatch(r"PN\d+[a-z]?", p) and panel and p not in panel:
                gagal.append(f"{k}: panel_aktif {p} not in registry")
    for b, n in tirai.items():
        if n > 1:
            gagal.append(f"curtain {n} times in {b} — pause/curtain copied when a line was split?")
    print(f"script {len(A)} lines · shot plan {len(B)} lines · FAIL {len(gagal)}")
    for g in gagal:
        print("FAIL  " + g)
    return 1 if gagal else 0


def cmd_jalan(a):
    """Story path: every block row says why we move there, what
    changes and which pictures it needs (creator/script-rules.md)."""
    wajib = ("Why we move here", "What changes", "Picture plan")
    kolom, baris, gagal = None, 0, []
    with open(a.files[0], encoding="utf-8") as fh:
        for ln in fh:
            sel = [c.strip() for c in ln.strip().strip("|").split("|")]
            if not ln.lstrip().startswith("|"):
                kolom = None
            elif all(w in sel for w in wajib):
                kolom = sel
            elif kolom and not set(ln.strip()) <= set("|-: "):
                baris += 1
                isi = dict(zip(kolom, sel))
                blok = isi.get("Block") or f"row {baris}"
                for w in wajib:
                    v = isi.get(w, "").strip(" .").lower()
                    if v in ("", "-", "\u2014", "tbd", "?"):
                        gagal.append(f"block {blok}: '{w}' is empty")
                    elif w == wajib[0] and re.fullmatch(
                            r"(in )?(the )?same (year|time)|meanwhile|tahun (yang )?sama|sementara itu", v):
                        gagal.append(f"block {blok}: '{v}' is not a reason to move")
    if not baris:
        gagal.append("no outline table with columns " + ", ".join(wajib))
    for g in gagal:
        print("FAIL:", g)
    print(f"outline rows {baris} \u00b7 FAIL {len(gagal)}")
    return 1 if gagal else 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["check", "outline", "diff-pack", "sources", "names", "appendix", "sync"])
    p.add_argument("files", nargs="+")
    p.add_argument("--old", help="comparison version for `check`")
    p.add_argument("--only-new", help="`sources`: check only new/changed lines against this version")
    p.add_argument("--tempo", type=float, default=2.20, help="words/sec candidate pace (Helio speed 88, not final-locked)")
    p.add_argument("--line-gap", type=float, default=0.5)
    p.add_argument("--max-span", type=float, default=140, help="sec of VO without breath (creator/script-rules.md §2)")
    p.add_argument("--language", choices=["id", "en"], default="en", help="lint word list")
    p.add_argument("--silences", type=int, default=None, help="expected silence count; checked only when given")
    a = p.parse_args()
    if a.command in ("diff-pack", "sources", "sync") and len(a.files) != 2:
        p.error(f"{a.command} needs two files")
    return {"check": cmd_cek, "diff-pack": cmd_paket, "sources": cmd_sumber, "names": cmd_tokoh,
            "appendix": cmd_lampiran, "sync": cmd_sinkron, "outline": cmd_jalan}[a.command](a)


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    sys.exit(main())
