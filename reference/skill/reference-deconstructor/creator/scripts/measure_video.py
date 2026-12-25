#!/usr/bin/env python3
"""Measure a reference video: shots (ffmpeg scdet), pacing, loudness, contact sheet.
Pattern synthesised from Reverse-any-video (MIT) probe->cuts->keyframes flow;
no code copied. Tools: ffmpeg/ffprobe (external, LGPL/GPL build-dependent);
OpenCV (Apache-2.0) optical flow + ImageHash (BSD-2-Clause) frame
similarity when installed, else NOT MEASURED. Run with the visual venv
python where installed (see skill/00-tools)."""
import argparse, json, re, subprocess, sys, statistics

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def visual_motion(path, dur, samples):
    """Optical-flow camera-motion proxy + perceptual-hash frame similarity."""
    try:
        import cv2, numpy as np
    except ImportError:
        return {"status": "NOT MEASURED", "reason": "opencv not installed"}
    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        return {"status": "NOT MEASURED", "reason": "opencv could not open video"}
    # pairs 0.5 s apart: flow measures camera/object motion, not cuts
    times = [dur * (i + 0.5) / samples for i in range(samples)]
    frames, pair_frames = [], []
    for t in times:
        pair = []
        for dt in (0.0, 0.5):
            cap.set(cv2.CAP_PROP_POS_MSEC, min(dur - 0.1, t + dt) * 1000)
            ok, fr = cap.read()
            if ok:
                g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
                pair.append(cv2.resize(g, (320, max(1, int(320 * g.shape[0] / g.shape[1])))))
        if len(pair) == 2:
            pair_frames.append(pair); frames.append(pair[0])
    cap.release()
    if len(frames) < 2:
        return {"status": "NOT MEASURED", "reason": "fewer than 2 frames decoded"}
    mags, coh = [], []
    for a, b in pair_frames:
        flow = cv2.calcOpticalFlowFarneback(a, b, None, 0.5, 3, 15, 3, 5, 1.2, 0)
        mag, ang = cv2.cartToPolar(flow[..., 0], flow[..., 1])
        mags.append(float(mag.mean()))
        # direction coherence: 1 = all flow one way (camera pan), 0 = scattered
        coh.append(float(abs(np.exp(1j * ang).mean())))
    out = {"status": "MEASURED", "opencv_version": cv2.__version__,
      "sampled_pairs": len(pair_frames), "pair_gap_s": 0.5,
      "optical_flow_mean_magnitude_px": round(statistics.mean(mags), 4),
      "optical_flow_median_magnitude_px": round(statistics.median(mags), 4),
      "flow_direction_coherence": round(statistics.mean(coh), 4)}
    try:
        import imagehash
        from PIL import Image
        dists = [int(imagehash.phash(Image.fromarray(a)) - imagehash.phash(Image.fromarray(b))) for a, b in pair_frames]
        out["phash_pair_distance_0p5s"] = {
          "mean": round(statistics.mean(dists), 2),
          "median": statistics.median(dists), "max": max(dists)}
    except ImportError:
        out["phash_pair_distance_0p5s"] = {"status": "NOT MEASURED",
          "reason": "imagehash not installed"}
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("video")
    ap.add_argument("--threshold", type=float, default=10.0)
    ap.add_argument("--contact-sheet", default="")
    ap.add_argument("--flow-samples", type=int, default=12)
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
      "loudness":loudness,
      "visual_motion":visual_motion(a.video, dur, max(2, a.flow_samples))}
    if a.contact_sheet and shots:
        n = min(len(shots), 12)
        r = run(["ffmpeg","-y","-i",a.video,"-vf",f"fps={n/dur:.4f},scale=320:-1,tile=4x3","-frames:v","1",a.contact_sheet])
        out["contact_sheet"] = a.contact_sheet if r.returncode==0 else "FAILED"
    print(json.dumps(out, indent=2)); return 0
if __name__ == "__main__": sys.exit(main())
