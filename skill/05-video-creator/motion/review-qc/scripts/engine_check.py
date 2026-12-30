#!/usr/bin/env python3
"""Engine pin checker: the v1 engine, called from v2, at the pinned
version — or not at all.

The engine code stays in the v1 repository (engine-executor.md); v2
pins it in creator/support/engine-pin.json (repo path + full
commit + entrypoints). Before any render call from v2 this checker
must PASS:

- the pinned repo path exists and is a git worktree;
- its HEAD equals the pinned commit exactly;
- every pinned entrypoint exists in the worktree and in the pinned
  commit's tree;
- the engines/ tree is clean (no modified or untracked engine
  files): a dirty engine is not the pinned version, however close
  HEAD looks, and calling it would render unrecorded code.

Exit 0 PASS, 1 FAIL (do not call the engine), 2 cannot run
(pin unreadable / git unavailable). NOT MEASURED is never PASS.
"""
import argparse, json, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve()
DEFAULT_PIN = (HERE.parents[2] / "creator" / "support"
               / "engine-pin.json")


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args],
                          capture_output=True, text=True, encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--pin", default=str(DEFAULT_PIN),
                    help="engine-pin.json (default: the v2 pin)")
    ap.add_argument("--engine-dir",
                    help="override the pinned repo path (fixtures / "
                         "a relocated checkout of the same repo)")
    a = ap.parse_args()
    try:
        pin = json.loads(pathlib.Path(a.pin).read_text(encoding="utf-8"))
    except Exception as e:
        print(f"cannot run: pin unreadable: {e}")
        return 2
    if pin.get("schema") != "atlas-engine-pin/1" or \
            not pin.get("commit") or not pin.get("entrypoints"):
        print("cannot run: pin lacks schema/commit/entrypoints: "
              f"{a.pin}")
        return 2
    repo = pathlib.Path(a.engine_dir or pin.get("engine_repo") or "") \
        .expanduser()
    fails = []

    def fail(msg):
        fails.append(msg)
        print("FAIL", msg)

    if not repo.is_dir():
        fail(f"engine repo not found: {repo} (pinned path; the "
             "engine is not copied into v2)")
        print("RESULT FAIL engine_check — do not call the engine")
        return 1
    try:
        head = git(repo, "rev-parse", "HEAD")
    except FileNotFoundError:
        print("cannot run: git unavailable")
        return 2
    if head.returncode != 0:
        fail(f"{repo} is not a git worktree: "
             f"{(head.stdout + head.stderr).strip()[:200]}")
    elif head.stdout.strip() != pin["commit"]:
        fail(f"engine HEAD {head.stdout.strip()} != pinned commit "
             f"{pin['commit']} (bump the pin deliberately in v2, "
             "or check out the pinned commit in v1)")
    for entry in pin["entrypoints"]:
        if not (repo / entry).is_file():
            fail(f"entrypoint missing in worktree: {entry}")
        r = git(repo, "cat-file", "-e", f"{pin['commit']}:{entry}")
        if r.returncode != 0:
            fail(f"entrypoint not in pinned commit tree: {entry}")
    status = git(repo, "status", "--porcelain", "--", "engines/")
    if status.returncode != 0:
        fail(f"git status failed: "
             f"{(status.stdout + status.stderr).strip()[:200]}")
    elif status.stdout.strip():
        dirty = status.stdout.strip().splitlines()
        fail(f"engines/ tree dirty ({len(dirty)} path(s), first: "
             f"{dirty[0].strip()}); the worktree engine is not the "
             "pinned version — commit or set aside the v1 engine "
             "changes, or bump the pin to a commit containing them")
    if fails:
        print(f"RESULT FAIL engine_check ({len(fails)} item(s)) — "
              "do not call the engine")
        return 1
    print(f"engine {repo} @ {pin['commit']} "
          f"({len(pin['entrypoints'])} entrypoints, engines/ clean)")
    print("RESULT PASS engine_check")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
