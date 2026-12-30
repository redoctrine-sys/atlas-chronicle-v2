#!/usr/bin/env python3
"""Adapter 04->05 fixtures: real 04 fixture shapes in, 05 checker
shapes out. Undeclared geometry/flags are NOT MEASURED (exit 2),
never invented; a fully declared plan passes every 05 checker except sync, which
is INCOMPLETE (exit 3) until rendered onsets exist — planned
onsets are NOT MEASURED, never PASS.
Each probe breaks exactly one thing."""
import copy
import json
import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]  # skill/
ADAPTER = HERE.parent / "creator" / "scripts" / "adapter_04_05.py"
PLAN = ROOT / "04-shot-plan/story-and-shots/review-qc/tests/fixture-good.json"
VO = ROOT / "04-shot-plan/story-and-shots/review-qc/tests/fixture-vo-manifest.json"
ASSETS = ROOT / "04-shot-plan/story-and-shots/review-qc/tests/fixture-asset-manifest.json"
CHECKS = {
    "states.json": ("05-video-creator/effects/review-qc/scripts/state_check.py", "--states"),
    "effects.json": ("05-video-creator/motion/review-qc/scripts/effect_check.py", "--effects"),
    "shots.json": ("05-video-creator/motion/review-qc/scripts/constraint_check.py", "--shots"),
    "sync.json": ("05-video-creator/sync/review-qc/scripts/sync_check.py", "--sync"),
    "rects.json": ("05-video-creator/scene/review-qc/scripts/layout_check.py", "--rects"),
}
fails = []


def cek(name, cond, detail=""):
    print(f"[{'PASS' if cond else 'FAIL'}] {name}"
          + (f" -- {detail}" if detail and not cond else ""))
    if not cond:
        fails.append(name)


def adapt(td, plan):
    p = td / "plan.json"
    p.write_text(json.dumps(plan), encoding="utf-8", newline="\n")
    r = subprocess.run([sys.executable, "-X", "utf8", "-I", str(ADAPTER),
                        "--shot-plan", str(p), "--vo-manifest", str(VO),
                        "--asset-manifest", str(ASSETS),
                        "--out-dir", str(td / "out")],
                       capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr, td / "out"


def declared_plan():
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    b = plan["beats"][1]
    b["efek"] = [{"jenis": "wash-reveal", "kata_pemicu": "Baghdad",
                  "durasi_detik": 1.6,
                  "data": {"mask": "baghdad-wash", "dose": 1}}]
    b["rects"] = [{"id": "label-baghdad", "kind": "label",
                   "x": 200, "y": 200, "w": 300, "h": 40},
                  {"id": "legend", "kind": "legend",
                   "x": 1500, "y": 800, "w": 272, "h": 160}]
    w = plan["beats"][2]
    w.update({"legend": ["Kitbuqa"], "siege": False,
              "encircled": False, "contact_shot": False,
              "contact_visible": False, "route": True,
              "route_source": "schematic crossing",
              "schematic": True})
    w["pasukan"] = [{"pihak": "Kitbuqa", "gerak": True,
                     "kontak": False, "garrison": False,
                     "vassal": False, "vo_named": True,
                     "labelled": True, "exits_castle": False,
                     "script_exit": False}]
    return plan


def main():
    with tempfile.TemporaryDirectory() as t:
        td = pathlib.Path(t)
        # Real 04 fixture as-is: zoom effect + missing rects/flags
        # must be reported, not invented.
        plan = json.loads(PLAN.read_text(encoding="utf-8"))
        rc, out, odir = adapt(td, plan)
        cek("undeclared geometry/flags exit 2 NOT MEASURED",
            rc == 2 and "NOT_MEASURED" in out and "rects" in out, out)
        plan = json.loads(PLAN.read_text(encoding="utf-8"))
        plan["beats"][1]["efek"] = [{"jenis": "zoom-ajaib",
                                     "kata_pemicu": "Baghdad"}]
        rc, out, odir = adapt(td, plan)
        cek("unknown effect kind unmapped, not renamed",
            rc == 2 and "UNMAPPED" in out and "zoom-ajaib" in out, out)
        cek("no rects.json fabricated", not (odir / "rects.json").exists())
        combined = json.loads((odir / "combined-manifest.json")
                              .read_text(encoding="utf-8"))
        cek("combined manifest units carry text+images+fallback",
            combined["schema"] == "combined-per-unit/1"
            and len(combined["units"]) == 4
            and all(u["fallback_tier"] == 0 for u in combined["units"])
            and combined["units"][1]["images"][0]["file"] == "maps/world.png",
            json.dumps(combined)[:400])

        # Fully declared plan: adapter PASS; 05 checkers PASS except
        # sync INCOMPLETE (planned onsets NOT MEASURED).
        rc, out, odir = adapt(td, declared_plan())
        cek("declared plan adapter PASS", rc == 0, out)
        for name, (script, flag) in CHECKS.items():
            r = subprocess.run([sys.executable, "-X", "utf8", "-I", str(ROOT / script),
                                flag, str(odir / name)],
                               capture_output=True, text=True, encoding="utf-8")
            if name == "sync.json":
                cek("05 sync INCOMPLETE on planned onsets (not PASS)",
                    r.returncode == 3 and "INCOMPLETE" in r.stdout,
                    r.stdout + r.stderr)
            else:
                cek(f"05 checker passes adapter {name}",
                    r.returncode == 0 and "PASS" in r.stdout,
                    r.stdout + r.stderr)

        # Probes: break exactly one thing.
        plan = declared_plan()
        plan["beats"][1]["efek"][0]["kata_pemicu"] = "Damascus"
        rc, out, _ = adapt(td, plan)
        cek("trigger absent from VO unmapped, no binding invented",
            rc == 2 and "Damascus" in out, out)

        plan = declared_plan()
        del plan["beats"][2]["pasukan"][0]["labelled"]
        rc, out, odir = adapt(td, plan)
        r = subprocess.run([sys.executable, "-X", "utf8", "-I",
                            str(ROOT / CHECKS["shots.json"][0]),
                            "--shots", str(odir / "shots.json")],
                           capture_output=True, text=True, encoding="utf-8")
        cek("undeclared party flag FAILs constraint checker",
            rc == 2 and r.returncode == 1 and "NOT MEASURED" in r.stdout,
            out + r.stdout)

        plan = declared_plan()
        plan["beats"][3]["aset_ref"] = "still/missing"
        rc, out, _ = adapt(td, plan)
        cek("aset_ref absent from 03 manifest unmapped",
            rc == 2 and "still/missing" in out, out)

        plan = declared_plan()
        plan["beats"][3]["gambar"] = [{"aset_ref": "env/world-vox"}]
        rc, out, _ = adapt(td, plan)
        cek("duplicate image sha across units warned",
            "duplicate image sha256" in out, out)

    print("FAILURES", len(fails))
    return 1 if fails else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
