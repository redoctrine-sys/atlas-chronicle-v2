#!/usr/bin/env python3
"""Fixtures for engine_check.py: a real temp git repo standing in
for the pinned v1 engine repo (same shape: engines/<entry>.py
committed, pin naming path + full commit + entrypoints). Good path
PASSes; each probe breaks exactly one thing and must FAIL."""
import json, pathlib, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
CHECK = HERE.parent / "review-qc" / "scripts" / "engine_check.py"
FAILURES = []
COUNT = [0]


def check(name, cond, detail=""):
    COUNT[0] += 1
    print(("PASS" if cond else "FAIL"), name, detail if not cond else "")
    if not cond:
        FAILURES.append(name)


def git(repo, *args):
    r = subprocess.run(["git", "-C", str(repo), *args],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise RuntimeError(f"git {args}: {r.stdout}{r.stderr}")
    return r.stdout.strip()


def run_check(pin_path, engine_dir=None):
    cmd = [sys.executable, "-X", "utf8", "-I", str(CHECK), "--pin", str(pin_path)]
    if engine_dir:
        cmd += ["--engine-dir", str(engine_dir)]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def main():
    with tempfile.TemporaryDirectory() as td_s:
        td = pathlib.Path(td_s)
        repo = td / "engine-v1"
        (repo / "engines").mkdir(parents=True)
        (repo / "engines" / "block_engine.py").write_text("# engine\n", encoding="utf-8", newline="\n")
        git(repo, "init", "-q")
        git(repo, "config", "user.name", "fixture")
        git(repo, "config", "user.email", "fixture@example.invalid")
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", "engine fixture")
        commit = git(repo, "rev-parse", "HEAD")
        pin = {"schema": "atlas-engine-pin/1",
               "engine_repo": str(repo), "commit": commit,
               "entrypoints": ["engines/block_engine.py"]}
        pin_path = td / "engine-pin.json"

        def probe(name, pin_obj, expect, needle=None, engine_dir=None):
            pin_path.write_text(json.dumps(pin_obj), encoding="utf-8", newline="\n")
            code, out = run_check(pin_path, engine_dir)
            check(name, code == expect
                  and (needle is None or needle in out),
                  f"exit {code} want {expect}\n{out}")

        probe("pinned engine present + clean PASS", pin, 0,
              "RESULT PASS")
        probe("missing engine repo FAIL",
              dict(pin, engine_repo=str(td / "nope")), 1, "not found")
        probe("HEAD != pinned commit FAIL",
              dict(pin, commit="0" * 40), 1, "!= pinned commit")
        probe("entrypoint not in pinned tree FAIL",
              dict(pin, entrypoints=["engines/ghost.py"]), 1,
              "entrypoint")
        # dirty engine: modified entrypoint, HEAD still pinned
        (repo / "engines" / "block_engine.py").write_text("# changed\n", encoding="utf-8", newline="\n")
        probe("dirty engines/ tree FAIL (not the pinned version)",
              pin, 1, "dirty")
        git(repo, "checkout", "--", "engines/block_engine.py")
        (repo / "engines" / "new_engine.py").write_text("# new\n", encoding="utf-8", newline="\n")
        probe("untracked engine file FAIL", pin, 1, "dirty")
        (repo / "engines" / "new_engine.py").unlink()
        probe("clean again PASS", pin, 0, "RESULT PASS")
        # unreadable pin = cannot run, never PASS
        pin_path.write_text("{not json", encoding="utf-8", newline="\n")
        code, out = run_check(pin_path)
        check("unreadable pin exit 2", code == 2, out)
    if FAILURES:
        print(f"FAIL engine fixtures ({COUNT[0]} checks):",
              ", ".join(FAILURES))
        return 1
    print(f"PASS engine fixtures ({COUNT[0]} checks)")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
