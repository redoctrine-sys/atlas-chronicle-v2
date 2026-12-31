#!/usr/bin/env python3
"""Fixtures for script_stage.py gates added 2026-12-26 (Opus review lane B).

Each case writes a small stage script (+ cards / shot plan) to a temp
dir and runs the real CLI. FAILURES 0 required.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGE = ROOT / "creator" / "scripts" / "script_stage.py"

GOOD = """# Script: The World When Test Fell (1251–1264)
STATUS: DRAFT
## PROLOG
- **P01** [TAHUN: 1251–1264] — This is the story of the years 1251 to 1264.
- **[NAPAS]**
## BABAK I — 1251 · Test
### Blok 1 — Family (1251)
- **B1-01** [TAHUN: 1251] — The king sent his army east, because he wanted the river.
- **JN1** [TAHUN: 1251] — So the army marched, and the city waited.
- **[NAPAS — hening 3 s]**
- **[QUOTE 7 s — Juwayni, Tarikh, p. 1: "verbatim words"]**
- **[Layar gelap]**
## Lampiran A
| Act | Block | Contents |
|---|---|---|
| Prolog | Prolog | P01 |
| I — 1251 · Test | 1 | B1-01 JN1 |
"""

CARDS = """| Code | Who → action → object → order | Source 1 | Source 2 | Status | Safe wording / note |
|---|---|---|---|---|---|
| P01 | frame | https://example.org/a | https://example.org/b | PASS | — |
| B1-01 | king → sends → army | https://example.org/a | https://example.org/b | PASS | — |
| JN1 | summary | — | — | NON-FACT | — |
"""

failures = []


def run(args, files):
    with tempfile.TemporaryDirectory() as td:
        paths = {}
        for name, content in files.items():
            p = Path(td) / name
            p.write_text(content, encoding="utf-8", newline="\n")
            paths[name] = str(p)
        cmd = [sys.executable, "-X", "utf8", "-I", str(STAGE)] + [paths.get(a, a) for a in args]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        return r.returncode, r.stdout + r.stderr


def case(name, args, files, want_exit, want_text=None):
    code, out = run(args, files)
    ok = code == want_exit and (want_text is None or want_text in out)
    print(f"[{'PASS' if ok else 'FAIL'}] {name} (exit {code})")
    if not ok:
        failures.append(name)
        print(out)


case("good script check passes", ["check", "s.md"], {"s.md": GOOD}, 0, "FAIL 0")
case("good script sources passes", ["sources", "s.md", "c.md"],
     {"s.md": GOOD, "c.md": CARDS}, 0, "FAIL 0")
two_blocks = GOOD.replace("## Lampiran A",
    "### Blok 2 — Other (1258)\n"
    "- **B2-01** [TAHUN: 1258] — The other city sent riders east.\n"
    "- **JN2** [TAHUN: 1258] — So both cities waited for news.\n"
    "## Lampiran A").replace("| I — 1251 · Test | 1 | B1-01 JN1 |",
    "| I — 1251 · Test | 1 | B1-01 JN1 |\n| I — 1251 · Test | 2 | B2-01 JN2 |")
case("missing JN in non-last block fails", ["check", "s.md"],
     {"s.md": two_blocks.replace("- **JN1** [TAHUN: 1251] — So the army marched, and the city waited.\n", "")
                        .replace("B1-01 JN1", "B1-01")}, 1, "no JN summary line")
case("last block without JN is READ not FAIL", ["check", "s.md"],
     {"s.md": GOOD.replace("- **JN1** [TAHUN: 1251] — So the army marched, and the city waited.\n", "")
                   .replace("B1-01 JN1", "B1-01")}, 0, "epilogue exception")
case("declared PENGECUALIAN JN is READ not FAIL", ["check", "s.md"],
     {"s.md": two_blocks.replace("STATUS: DRAFT",
               "STATUS: DRAFT\n> PENGECUALIAN JN: Blok 1 — vonis Skipper 2026-12-29, penutup pukulan.").replace("- **[Layar gelap]**\n", "").replace("- **JN1** [TAHUN: 1251] — So the army marched, and the city waited.\n", "")
                           .replace("B1-01 JN1", "B1-01")}, 0, "PENGECUALIAN JN")
case("unreadable title range fails, never skipped", ["check", "s.md"],
     {"s.md": GOOD.replace("# Script: The World When Test Fell (1251–1264)", "# NASKAH KANDIDAT")},
     1, "title year range unreadable")
case("bracket marker inside VO fails", ["check", "s.md"],
     {"s.md": GOOD.replace("So the army marched", "[JEDA NAPAS] So the army marched")},
     1, "bracket marker inside VO")
case("four sentences in one line fails", ["check", "s.md"],
     {"s.md": GOOD.replace("The king sent his army east, because he wanted the river.",
                           "The king sent his army east. He wanted the river. The city waited. It was late.")},
     1, "more than 3 sentences")
case("line over 40 words fails", ["check", "s.md"],
     {"s.md": GOOD.replace("because he wanted the river.",
                           "because he wanted the river" + " and the river" * 12 + ".")},
     1, "more than 40 words")
case("do-not-show quote fails", ["check", "s.md"],
     {"s.md": GOOD.replace('QUOTE 7 s — Juwayni, Tarikh, p. 1: "verbatim words"',
                           'QUOTE LAYAR — JANGAN TAMPILKAN')},
     1, "quote marker incomplete")
unv = GOOD.replace("because he wanted the river.",
                   "because he wanted the river, the chronicle claims. [UNVERIFIED]")
cards_unv = CARDS.replace("| B1-01 | king → sends → army | https://example.org/a | https://example.org/b | PASS | — |",
                          "| B1-01 | king → sends → army | — | — | UNVERIFIED | — |")
case("UNVERIFIED card + marked line = READ, exit 0", ["sources", "s.md", "c.md"],
     {"s.md": unv, "c.md": cards_unv}, 0, "UNVERIFIED card, line marked")
case("UNVERIFIED card + unmarked line fails", ["sources", "s.md", "c.md"],
     {"s.md": GOOD, "c.md": cards_unv}, 1, "not marked [UNVERIFIED]")
beats = {"beats": [{"kode": "BT1", "baris": ["B1-01", "JN1"],
                    "vo": "The king sent his army east, because he wanted the river. "
                          "So the army marched, and the city waited."}]}
case("sync beats shape passes", ["sync", "s.md", "plan.json"],
     {"s.md": GOOD, "plan.json": json.dumps(beats)}, 0, "FAIL 0")
bad = {"beats": [{"kode": "BT1", "baris": ["B1-01"], "vo": "Different text."}]}
case("sync beats text mismatch fails", ["sync", "s.md", "plan.json"],
     {"s.md": GOOD, "plan.json": json.dumps(bad)}, 1, "vo text ≠ joined script text")

case("two trailing flags both read (UNVERIFIED not lost)", ["sources", "s.md", "c.md"],
     {"s.md": unv.replace("[UNVERIFIED]", "[UNVERIFIED] [CHECK-PRONUNCIATION]"),
      "c.md": cards_unv}, 0, "UNVERIFIED card, line marked")
case("sync empty beats fails", ["sync", "s.md", "plan.json"],
     {"s.md": GOOD, "plan.json": json.dumps({"beats": []})}, 1, "covers no VO lines")
partial = {"beats": [{"kode": "BT1", "baris": ["B1-01"],
                      "vo": "The king sent his army east, because he wanted the river."}]}
case("sync incomplete block fails", ["sync", "s.md", "plan.json"],
     {"s.md": GOOD, "plan.json": json.dumps(partial)}, 1, "must cover its whole block")
case("quote with trailing do-not-show fails", ["check", "s.md"],
     {"s.md": GOOD.replace('**[QUOTE 7 s — Juwayni, Tarikh, p. 1: "verbatim words"]**',
                           '**[QUOTE 7 s — Juwayni, Tarikh, p. 1: "verbatim words"]** JANGAN TAMPILKAN')},
     1, "quote marker incomplete")
case("quote duration other than 7s fails", ["check", "s.md"],
     {"s.md": GOOD.replace("QUOTE 7 s", "QUOTE 3 s")}, 1, "quote marker incomplete")



def quiet(name, script, unwanted):
    """The check passes and does NOT print `unwanted`."""
    code, out = run(["check", "s.md"], {"s.md": script})
    ok = code == 0 and unwanted not in out
    print(f"[{'PASS' if ok else 'FAIL'}] {name} (exit {code})")
    if not ok:
        failures.append(name)
        print(out)


# Name repetition (pair to the no-ambiguity rule), 2026-12-29. Names are
# invented on purpose: the checker must take them from the script.
VO = "The king sent his army east, because he wanted the river."
case("name twice in one line is READ, exit 0", ["check", "s.md"],
     {"s.md": GOOD.replace(VO, "Orvane took the ford. Orvane's riders burned it.")}, 0, "B1-01 Orvane 2x")
quiet("pronoun instead of the name is silent",
      GOOD.replace(VO, "Orvane took the ford. He burned it."), "name repeated")
quiet("one full name is not two repeats",
      GOOD.replace(VO, "Tarik al-Venn took the ford, and Jia Sorel burned it."), "name repeated")
run4 = "".join(f"- **B1-0{i}** [TAHUN: 1251] \u2014 {t}\n" for i, t in enumerate(
    ["Orvane took the ford.", "Then Orvane slept.", "At dawn Orvane rode on.", "The city feared Orvane."], 2))
long = GOOD.replace("- **JN1**", run4 + "- **JN1**").replace("B1-01 JN1", "B1-01 B1-02 B1-03 B1-04 B1-05 JN1")
case("same name in 4 lines in a row is READ", ["check", "s.md"], {"s.md": long}, 0, "B1-02\u2192B1-05 Orvane")
quiet("same name in 3 lines in a row is silent",
      long.replace("The city feared Orvane.", "The city feared him."), "same name in 4+")
case("year twice in one line is READ", ["check", "s.md"],
     {"s.md": GOOD.replace(VO, "In 1251 the king rode. In June 1251 he won.")}, 0, "year 1251 spoken 2 times")
hit = "## Lampiran A\n- Hitungan mesin: baris VO {} \u00b7 kata 29 \u00b7 blok 1 \u00b7 napas 2 (hening besar 1)\n"
case("stale appendix counts are READ", ["check", "s.md"],
     {"s.md": GOOD.replace("## Lampiran A\n", hit.format(4))}, 0, "VO lines written 4, body 3")
quiet("matching appendix counts are silent",
      GOOD.replace("## Lampiran A\n", hit.format(3)), "appendix counts stale")
case("locked script with UNVERIFIED line is READ", ["check", "s.md"],
     {"s.md": unv.replace("STATUS: DRAFT", "STATUS: LOCKED BY SKIPPER 2026-12-29")}, 0, "script is locked with 1")

case("time going back without a marker is READ", ["check", "s.md"],
     {"s.md": GOOD.replace("- **JN1**", "- **B1-02** [TAHUN: 1248] \u2014 The king had lost a ford.\n- **JN1**").replace("B1-01 JN1", "B1-01 B1-02 JN1")},
     0, "time goes back")
quiet("a spoken year marks the backward jump",
      GOOD.replace("- **JN1**", "- **B1-02** [TAHUN: 1248] \u2014 In 1248, the king lost a ford.\n- **JN1**").replace("B1-01 JN1", "B1-01 B1-02 JN1"),
      "time goes back")
case("Remember 3 times is READ", ["check", "s.md"],
     {"s.md": GOOD.replace(VO, "Remember the ford. Remember the king, and Remember the hill.")}, 0, "3x (max 2)")

case("modern country name is READ", ["check", "s.md"],
     {"s.md": GOOD.replace(VO, "A ship came from Germany.")}, 0, "modern country name")
quiet("what is now is silent",
      GOOD.replace(VO, "A ship came to what is now Vietnam."), "modern country name")

OUT = ("| Block | Why we move here | What changes | Picture plan |\n|---|---|---|---|\n"
       "| 1 | answers the prologue question | the khan is crowned | map, feast still |\n")
case("filled story path passes", ["outline", "o.md"], {"o.md": OUT}, 0, "outline rows 1")
case("empty reason fails", ["outline", "o.md"],
     {"o.md": OUT.replace("answers the prologue question", "")}, 1, "is empty")
case("same year is not a reason", ["outline", "o.md"],
     {"o.md": OUT.replace("answers the prologue question", "Same year.")}, 1, "not a reason to move")
case("outline without the table fails", ["outline", "o.md"], {"o.md": "# Outline\n"}, 1, "no outline table")
case("READY TO LOCK with UNVERIFIED line fails", ["check", "s.md"],
     {"s.md": unv.replace("STATUS: DRAFT", "STATUS: READY TO LOCK")}, 1, "READY TO LOCK with 1")

print(f"\nFAILURES {len(failures)}")
sys.exit(1 if failures else 0)
