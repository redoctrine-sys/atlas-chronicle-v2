#!/usr/bin/env python3
"""Break-one-thing fixtures for check_ownership.py.

Builds a minimal valid repo in a temp dir, then breaks one thing
at a time; each break must FAIL, the intact repo must PASS.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CHECKER = Path(__file__).resolve().parent.parent / "check_ownership.py"
RULE = ("Troop blocks are drawn only when the force acts or moves; "
        "an idle garrison that makes no contact is never drawn.")


def build(root: Path):
    for stage, skill in (("01-script", "script-forge"),
                         ("03-raw-asset", "still"),
                         ("05-video-creator", "scene")):
        d = root / "skill" / stage / skill
        (d / "creator").mkdir(parents=True)
        (d / "result" / "pop-up").mkdir(parents=True)
        (d / "SKILL.md").write_text("# skill\n", encoding="utf-8", newline="\n")
        (d / "VERSION").write_text("0.1.0\n", encoding="utf-8", newline="\n")
        (d / "CHANGELOG.md").write_text("# changelog\n", encoding="utf-8", newline="\n")
        (d / "README.md").write_text("# readme\n", encoding="utf-8", newline="\n")
    (root / "skill/01-script/script-forge/creator/script-rules.md").write_text(RULE + "\n", encoding="utf-8", newline="\n")
    (root / "skill/03-raw-asset/still/result/pop-up/a.png").write_bytes(b"\x89PNG")
    (root / "reference/episode/umum/raw/script").mkdir(parents=True)
    (root / "reference/episode/umum/result/script").mkdir(parents=True)
    (root / "reference/skill").mkdir(parents=True)


def run(root: Path) -> int:
    return subprocess.run([sys.executable, "-X", "utf8", str(CHECKER), str(root)],
                          capture_output=True, text=True, encoding="utf-8").returncode


def main() -> int:
    cases = []

    def case(name, mutate, expect):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            build(root)
            if mutate:
                mutate(root)
            got = run(root)
            ok = got == expect
            cases.append(ok)
            print(f"{'ok' if ok else 'FAIL'}: {name} (exit {got}, want {expect})")

    case("intact repo passes", None, 0)
    case("duplicate rule in second home fails", lambda r: (
        r / "skill/05-video-creator/scene/creator/layout-rules.md"
    ).write_text(RULE + "\n", encoding="utf-8", newline="\n"), 1)
    case("duplicate rule re-wrapped in second home fails", lambda r: (
        r / "skill/05-video-creator/scene/creator/layout-rules.md"
    ).write_text("- Troop blocks are drawn only when the force\n"
                 "  acts or moves; an idle garrison that makes\n"
                 "  no contact is never drawn.\n", encoding="utf-8", newline="\n"), 1)
    case("shared header boilerplate in two homes passes", lambda r: (
        (r / "skill/01-script/script-forge/creator/script-rules.md")
        .write_text("[LOCKED Skipper 2026-12-25] Newer wins only "
                    "between [LOCKED] rules; [TEST] and [PROPOSAL] "
                    "never override [LOCKED].\n", encoding="utf-8", newline="\n"),
        (r / "skill/05-video-creator/scene/creator/layout-rules.md")
        .write_text("[LOCKED Skipper 2026-12-25] Newer wins only "
                    "between [LOCKED] rules; [TEST] and [PROPOSAL] "
                    "never override [LOCKED].\n", encoding="utf-8", newline="\n")), 0)
    case("binary outside raw-asset fails", lambda r: (
        r / "skill/05-video-creator/scene/b.png").write_bytes(b"\x89PNG"), 1)
    case("assets folder in raw-asset skill fails", lambda r: (
        r / "skill/03-raw-asset/still/assets").mkdir(), 1)
    case("calon folder in raw-asset result fails", lambda r: (
        r / "skill/03-raw-asset/still/result/calon-20261225").mkdir(), 1)
    case("status folder in raw-asset result fails", lambda r: (
        r / "skill/03-raw-asset/still/result/locked").mkdir(), 1)
    case("episode folder in raw-asset result fails", lambda r: (
        r / "skill/03-raw-asset/still/result/episode-1258").mkdir(), 1)
    case("loose file in raw-asset result root fails", lambda r: (
        r / "skill/03-raw-asset/still/result/x.md").write_text("# x\n", encoding="utf-8", newline="\n"), 1)
    case("type folder in raw-asset result passes", lambda r: (
        r / "skill/03-raw-asset/still/result/rel-still").mkdir(), 0)
    case("unknown skill folder fails", lambda r: (
        r / "skill/05-video-creator/bogus").mkdir(), 1)
    case("rules file outside creator fails", lambda r: (
        r / "skill/01-script/script-forge/extra-rules.md").write_text("# x\n", encoding="utf-8", newline="\n"), 1)
    case("findings outside result shelf fails", lambda r: (
        r / "reference/episode/umum/raw/script/x-findings.md").write_text("# x\n", encoding="utf-8", newline="\n"), 1)
    case("missing VERSION fails", lambda r: (
        r / "skill/01-script/script-forge/VERSION").unlink(), 1)
    case("unknown top-level fails", lambda r: (r / "junk").mkdir(), 1)
    case("references folder inside skill fails", lambda r: (
        r / "skill/01-script/script-forge/creator/references").mkdir(), 1)

    print(f"{sum(cases)}/{len(cases)} fixtures pass")
    return 0 if all(cases) else 1


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
