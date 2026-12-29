"""Shared lint data for script-forge creator and review-qc lanes.

One home for declarative lint rules and internal-ID leak patterns, so
neither lane imports from the other. Findings flag for human decision;
they never auto-fail by themselves and never form a score. Internal-ID
leaks in viewer-facing VO text are checked as FAIL by script_stage.py
(creator/script-rules.md §2, viewer-facing text).
"""
import re

# Declarative lint rules [TEST 2026-12-25], Vale-style idea (MIT), not a
# dependency: each rule is data with level, origin, date, and fix.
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
                  r"sources say", r"some sources(?! say)", r"some accounts", r"reportedly"]},
    {"language": "en", "category": "unearned superlative (match the fact sheet)", "level": "suggestion",
     "origin": "enrichment integration #8, v1 remainder", "date": "2026-12-25",
     "fix": "name the comparison the card supports; counter-example that passes: 'the most famous of the three brothers' with the card naming all three",
     "patterns": [r"unknown", r"most famous"]},
    {"language": "en", "category": "default LLM pattern", "level": "suggestion",
     "origin": "enrichment integration #10, default LLM patterns", "date": "2026-12-25",
     "fix": "state the fact once, in scene order; drop the not-just frame",
     "patterns": [r"not just\b[^.!?]{0,60}\bbut\b", r"not only\b[^.!?]{0,60}\bbut also\b"]},
    {"language": "id", "category": "hollow attribution (READ)", "level": "suggestion",
     "origin": "enrichment review #9, attribution brake", "date": "2026-12-25",
     "fix": "name who says it, or state the fact with its card",
     "patterns": [r"konon", r"dikatakan bahwa", r"menurut sumber", r"banyak yang percaya"]},
]

LINT = {}
for _rule in LINT_RULES:
    LINT.setdefault(_rule["language"], {})[_rule["category"]] = _rule["patterns"]

# Internal IDs and working terms must not reach the viewer.
BOCOR_KODE = re.compile(
    r"\b(?:S|D|N|V|F|KF|SH|C)-?\d{1,3}[a-z]?\b|\bK[1-9]\b|\[T\]|\bTODO\b"
    r"|\b(?:B\d+-\d+[a-z]?|JN\d+|P\d{2})\b"
)
BOCOR_KATA = re.compile(
    r"\b(?:konflik terbuka|tabel konflik|perlakuan konflik|celah terbuka|celah riset|"
    r"lembar fakta|fact sheet|rakitan|rekon)\b",
    re.I,
)
