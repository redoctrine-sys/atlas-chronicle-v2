#!/usr/bin/env python3
"""Measure a reference video: shots (ffmpeg scdet), pacing, loudness, contact sheet.
Pattern synthesised from Reverse-any-video (MIT) probe->cuts->keyframes flow;
no code copied. Tools: ffmpeg/ffprobe (external, LGPL/GPL build-dependent)."""
import argparse, json, re, subprocess, sys, statistics

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("video")
    ap.add_argument("--threshold", type=float, default=10.0)
    ap.add_argument("--contact-sheet", default="")
    a = ap.parse_args()
    probe = run(["ffprobe","-v","quiet","-print_format","json","-show_format","-show_streams",a.video])
    if probe.returncode: print(json.dumps({"error":"ffprobe failed"})); return 2
    info = json.loads(probe.stdout); dur = float(info["format"]["duration"])
    vs = next((s for s in info["streams"] if s["codec_type"]=="video"), {})
    if not vs: print(json.dumps({"mode":"video","status":"NOT MEASURED","reason":"no video stream"})); return 2
    sc = run(["ffmpeg","-xerror","-i",a.video,"-filter:v",f"scdet=t={a.threshold}","-f","null","-"])
    if sc.returncode: print(json.dumps({"mode":"video","status":"NOT MEASURED","reason":"scdet failed"})); return 2
    cuts = sorted({round(float(m),3) for m in re.findall(r"lavfi\.scd\.time: ([\d.]+)", sc.stderr)})
    bounds = [0.0]+[c for c in cuts if 0 < c < dur]+[round(dur,3)]
    shots = [round(bounds[i+1]-bounds[i],3) for i in range(len(bounds)-1)]
    loud = run(["ffmpeg","-i",a.video,"-af","loudnorm=print_format=json","-f","null","-"])
    m = re.search(r'\{\s*"input_i".*?\}', loud.stderr, re.S)
    loudness = json.loads(m.group(0)) if m else {"status":"NOT MEASURED"}
    out = {"mode":"video","file":a.video,"duration_s":round(dur,3),
      "width":vs.get("width"),"height":vs.get("height"),"fps":vs.get("r_frame_rate"),
      "scdet_threshold":a.threshold,"cuts_s":cuts,"shot_count":len(shots),
      "shot_durations_s":shots,
      "pacing":{"mean_s":round(statistics.mean(shots),3) if shots else None,
        "median_s":round(statistics.median(shots),3) if shots else None,
        "min_s":min(shots) if shots else None,"max_s":max(shots) if shots else None,
        "cuts_per_min":round(len(cuts)/dur*60,2) if dur else None},
      "loudness":loudness}
    if a.contact_sheet and shots:
        n = min(len(shots), 12)
        r = run(["ffmpeg","-y","-i",a.video,"-vf",f"fps={n/dur:.4f},scale=320:-1,tile=4x3","-frames:v","1",a.contact_sheet])
        out["contact_sheet"] = a.contact_sheet if r.returncode==0 else "FAILED"
    print(json.dumps(out, indent=2)); return 0
if __name__ == "__main__": sys.exit(main())
