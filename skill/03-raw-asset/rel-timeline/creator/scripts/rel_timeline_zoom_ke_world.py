#!/usr/bin/env python3
"""RIWAYAT: pembuat klip bukti 2026-12-27, tidak dipakai produksi.
Collage v1.5.0 dan peta Robinson yang dipakainya sudah digantikan
v1.6.0 + world Mercator; transisi prolog sah dirender
motion/render_frame_peta.py (lihat rel-timeline-rules.md). Angka di
bawah catatan asal klip itu, bukan acuan.

KHUSUS EPISODE 2 (Baghdad): aset, subtitle, chip tahun tertanam. Dengan
--data/--plan/--episode episode lain, script menolak jalan.

Transisi prolog: zoom in kontinu Rel Timeline tile prolog
world map -> world map full palet v4 non-wash (Skipper
2026-12-27 16:02-16:03 WIB). Klip bukti pendek, label UJI,
tanpa api, bukan prolog full.

Teknik match-zoom dua layer satu kamera: layer Rel Timeline
collage v1.5.0 dan layer world map palet v4 (sumber tile yang
sama, environment/result/base-map) ditempatkan persis di rect
tile prolog, lalu keduanya diskalakan kamera yang sama
(log-linear, ease in-out). Di akhir rect tile memenuhi frame
dan layer world hi-res menjadi world full — geometri kontinu,
bukan dissolve antar skala, bukan crop-zoom PNG tile.
Tile prolog rect (koordinat collage 2048x1152, dari
rel_timeline_collage.susun()): still (284,665,408,820);
world contain-fit 124x70 di y 665+42=707.
"""
import sys
if __name__ == "__main__" and "--riwayat" not in sys.argv:
    sys.exit("RIWAYAT: script klip bukti lama, collage v1.5.0 sudah "
             "dihapus. Transisi prolog sah: 05 motion "
             "render_frame_peta.py")
if __name__ == "__main__":
    import argparse
    import episode_data
    _a = argparse.ArgumentParser()
    episode_data.argumen(_a)
    _a = _a.parse_known_args()[0]
    try:
        _ep = episode_data.pilih(_a.data, _a.plan, _a.episode)
    except (ValueError, OSError) as x:
        sys.exit(f"GAGAL: {x}")
    if not episode_data.bawaan(_ep):
        sys.exit("GAGAL: script riwayat ini khusus episode 2 (Baghdad), "
                 "bukan untuk %s" % _ep["episode_id"])
import json, math, os, subprocess
from PIL import Image, ImageDraw, ImageFont

HOME = os.path.expanduser("~")
YF = f"{HOME}/workspace/your_files"
REPO = f"{HOME}/workspace/atlas-v2-clone-bersih"
RAW = f"{REPO}/skill/03-raw-asset"
W, H, FPS = 1920, 1080, 24
INK = (62, 44, 28); CHIP_RED = (179, 38, 30)
ALEG_B = f"{HOME}/workspace/produksi-1258/assets-ep2-20261223/peta/fonts/AlegreyaSans-Bold.ttf"
OUT_MP4 = f"{YF}/20261227-prolog-zoom-rel-timeline-ke-world-UJI.mp4"
OUT_SHEET = f"{YF}/20261227-prolog-zoom-rel-timeline-ke-world-UJI-contact-sheet.png"
OUT_JSON = f"{YF}/20261227-prolog-zoom-rel-timeline-ke-world-UJI-asal-aset.json"

# rect tile prolog dalam koordinat frame 1920x1080
# (collage 2048x1152 diskala 0,9375)
K = W / 2048
TILE = (284*K, 665*K, 408*K, 820*K)          # tile utuh
MAP = (284*K, 707*K, 408*K, 777*K)           # world contain-fit di tile
TC = ((MAP[0]+MAP[2])/2, (MAP[1]+MAP[3])/2)  # pusat tile map
SMAX = W / (MAP[2]-MAP[0])                   # tile map memenuhi lebar frame

rel = Image.open(f"{RAW}/rel-timeline/result/collage/"
                 "20261227-baghdad-rel-timeline-collage-gabungan-v1.5.0.png"
                 ).convert("RGB").resize((W, H), Image.LANCZOS)
world = Image.open(f"{RAW}/environment/result/base-map/"
                   "20261227-baghdad-environment-base-map-palet-v4-world.png"
                   ).convert("RGB")
assert world.size == (W, H)

def ease(t):  # smoothstep in-out
    return t*t*(3-2*t)

def frame_zoom(t):
    """t 0..1: kamera dari frame penuh ke rect tile map."""
    e = ease(t)
    s = math.exp(e * math.log(SMAX))
    # pusat tile bergerak mulus dari posisi awalnya ke pusat frame;
    # c diturunkan dari jangkar itu supaya tile tidak lari keluar frame
    px = TC[0] + (W/2-TC[0])*e
    py = TC[1] + (H/2-TC[1])*e
    cx = TC[0] - (px-W/2)/s
    cy = TC[1] - (py-H/2)/s
    # layer rel: screen = (p-c)*s + pusat  ->  p = (screen-pusat)/s + c
    a = 1.0/s
    im = rel.transform((W, H), Image.AFFINE,
                       (a, 0, cx - W/2*a, 0, a, cy - H/2*a),
                       resample=Image.BICUBIC)
    # layer world hi-res di rect tile, transform kamera sama
    x0 = (MAP[0]-cx)*s + W/2; y0 = (MAP[1]-cy)*s + H/2
    x1 = (MAP[2]-cx)*s + W/2; y1 = (MAP[3]-cy)*s + H/2
    ww, hh = max(1, round(x1-x0)), max(1, round(y1-y0))
    layer = world.resize((ww, hh), Image.LANCZOS)
    im.paste(layer, (round(x0), round(y0)))
    # border tile ikut kamera, memudar sesudah zoom jauh
    if s < 6:
        d = ImageDraw.Draw(im, "RGBA")
        bx0 = (TILE[0]-cx)*s + W/2; by0 = (TILE[1]-cy)*s + H/2
        bx1 = (TILE[2]-cx)*s + W/2; by1 = (TILE[3]-cy)*s + H/2
        alpha = int(255 * max(0.0, 1 - max(0.0, s-2.5)/3.5))
        d.rectangle([bx0, by0, bx1, by1], outline=(*INK, alpha),
                    width=max(1, round(s*0.94)))
    return im

def overlay(im, sub=None, sub_alpha=1.0, chip=None, chip_red=False):
    im = im.convert("RGBA")
    d = ImageDraw.Draw(im, "RGBA")
    f_uji = ImageFont.truetype(ALEG_B, 30)
    d.rounded_rectangle([W-150, 24, W-24, 74], 10, fill=(179,38,30,235))
    d.text((W-87, 49), "UJI", font=f_uji, fill=(248,235,203,255), anchor="mm")
    if chip:
        f = ImageFont.truetype(ALEG_B, 34)
        bg = (*CHIP_RED, 255) if chip_red else (248,235,203,235)
        fg = (248,235,203,255) if chip_red else (*INK, 255)
        d.rounded_rectangle([36, 30, 176, 86], 12, fill=bg,
                            outline=(*INK, 160), width=2)
        d.text((106, 58), chip, font=f, fill=fg, anchor="mm")
    if sub:
        f = ImageFont.truetype(ALEG_B, 36)
        tw = d.textlength(sub, font=f)
        x0, y0 = (W-tw)/2-26, H-104
        a = int(235*sub_alpha)
        d.rounded_rectangle([x0, y0, x0+tw+52, y0+64], 14,
                            fill=(248,235,203,a), outline=(*INK, int(140*sub_alpha)), width=2)
        d.text((W/2, y0+32), sub, font=f, fill=(*INK, int(255*sub_alpha)), anchor="mm")
    return im.convert("RGB")

SUB_REL = "This is the story of the years 1251 to 1264."
SUB_WORLD = "One marker of that age is the fall of Baghdad."

frames = []
def hold(im, sec): frames.extend([im]*round(sec*FPS))

# 1) Rel Timeline diam
hold(overlay(frame_zoom(0.0), SUB_REL), 1.2)
# 2) zoom in kontinu 3,2 dtk ke tile prolog
zoom_n = round(3.2*FPS); picks = {}
for i in range(zoom_n):
    t = i/(zoom_n-1)
    fr = frame_zoom(t)
    if t < 0.55:
        fr = overlay(fr, SUB_REL, sub_alpha=max(0.0, 1-max(0.0, t-0.35)/0.2))
    elif t > 0.8:
        fr = overlay(fr, SUB_WORLD, sub_alpha=min(1.0, (t-0.8)/0.2),
                     chip="1258", chip_red=(t > 0.97))
    else:
        fr = overlay(fr)
    for key, tt in (("z25",.25),("z50",.5),("z75",.75)):
        if key not in picks and t >= tt: picks[key] = fr.copy()
    frames.append(fr)
# 3) world non-wash diam; chip merah pop 0,5 dtk lalu parchment
world_fr = frame_zoom(1.0)
hold(overlay(world_fr, SUB_WORLD, chip="1258", chip_red=True), 0.5)
hold(overlay(world_fr, SUB_WORLD, chip="1258", chip_red=False), 1.6)

proc = subprocess.Popen(
    ["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24",
     "-s",f"{W}x{H}","-framerate",str(FPS),"-i","-",
     "-f","lavfi","-i","anullsrc=channel_layout=stereo:sample_rate=48000",
     "-c:v","libx264","-pix_fmt","yuv420p","-crf","17",
     "-preset","medium","-c:a","aac","-shortest",OUT_MP4],
    stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
for fr in frames:
    proc.stdin.write(fr.tobytes())
proc.stdin.close(); proc.wait()
assert proc.returncode == 0, proc.returncode
print("klip", OUT_MP4, "frames", len(frames), "durasi", round(len(frames)/FPS,2))

panels = [
    (frames[0], "1 Rel Timeline v1.5.0 — tile prolog world map kiri bawah"),
    (picks["z25"], "2 Zoom in 25% ke tile prolog — kamera log-linear"),
    (picks["z50"], "3 Zoom 50% — tile membesar, geometri kontinu"),
    (picks["z75"], "4 Zoom 75% — world hi-res mengambil alih tile"),
    (overlay(world_fr, SUB_WORLD, chip="1258", chip_red=True),
     "5 World full palet v4 non-wash — chip 1258 pop merah"),
    (frames[-1], "6 World diam — subtitle light, tanpa api"),
]
cw, ch, cap = 960, 540, 44
sheet = Image.new("RGB", (cw*2, (ch+cap)*3), (238,226,198))
d = ImageDraw.Draw(sheet)
for i, (im, lab) in enumerate(panels):
    x, y = (i % 2)*cw, (i//2)*(ch+cap)
    sheet.paste(im.resize((cw, ch), Image.LANCZOS), (x, y))
    d.text((x+20, y+ch+8), lab, font=ImageFont.truetype(ALEG_B, 21), fill=INK)
sheet.save(OUT_SHEET)
print("contact sheet", OUT_SHEET, sheet.size)

json.dump({
  "klip": OUT_MP4, "status": "UJI berlabel, menunggu vonis Skipper",
  "tanpa_api": True, "prolog_full": False,
  "transisi": "zoom in kontinu match-zoom dua layer satu kamera, "
              "Rel Timeline tile prolog world map -> world full palet v4 non-wash",
  "tile_rect_collage_2048": [284, 665, 408, 820],
  "map_rect_frame_1920": [round(v,1) for v in MAP],
  "skala_zoom_maks": round(SMAX, 2),
  "aset": [
    {"aset": "rel-timeline/result/collage/20261227-baghdad-rel-timeline-collage-gabungan-v1.5.0.png",
     "status": "terkunci v7, tile prolog world map"},
    {"aset": "environment/result/base-map/20261227-baghdad-environment-base-map-palet-v4-world.png",
     "status": "terkunci palet v4 §1L Skipper 2026-12-27 15:03 WIB, sumber tile yang sama"},
  ],
  "perbedaan_dari_acuan": "subtitle light + label UJI + chip 1258 di atas frame; "
                          "perifer Rel memudar keluar frame oleh zoom, bukan dissolve",
}, open(OUT_JSON, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("asal aset", OUT_JSON)
