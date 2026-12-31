"""Script family tree tertanam Mongol menolak episode lain, tanpa menulis."""
import json
import os
import pathlib
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
S = pathlib.Path(__file__).resolve().parents[2] / "creator/scripts"
sys.path.insert(0, str(S))
from khusus_episode2 import tolak_episode_lain  # noqa: E402


def ditolak(argv):
    try:
        tolak_episode_lain(argv)
    except SystemExit:
        return True
    return False


assert not ditolak([]) and not ditolak(["--episode", "2", "--timpa"])
assert not ditolak(["--episode", "baghdad-1251-1264"])
assert ditolak(["--episode", "3"])
with tempfile.TemporaryDirectory() as d:
    plan = pathlib.Path(d) / "plan.json"
    for isi, tolak in (({"episode": 2}, False), ({"episode": 3}, True), ({}, True),
                       ({"episode": 2, "episode_id": "lain"}, True)):
        plan.write_text(json.dumps(isi), encoding="utf-8")
        assert ditolak(["--plan", str(plan)]) is tolak, isi
    # ujung ke ujung; sumber aset dikosongkan supaya tidak mungkin menulis
    env = dict(os.environ, ATLAS_FAMILY_TREE_SRC=d)
    for skrip in ("buat_family_tree_layer.py", "buat_family_tree_base_parch.py"):
        p = subprocess.run([sys.executable, "-B", str(S / skrip), "--episode", "3"],
                           env=env, capture_output=True, encoding="utf-8",
                           errors="replace")
        assert p.returncode and "khusus episode 2" in p.stderr, p.stderr
print("PASS test_khusus_episode2")
