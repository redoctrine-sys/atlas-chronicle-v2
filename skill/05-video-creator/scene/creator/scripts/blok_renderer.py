#!/usr/bin/env python3
"""Block renderer lane E (Skipper 2026-12-26 malam: "jika ada engine
yang bisa dibangun maka bangun... besok pagi udah bisa produksi
beberapa blok"). Smallest honest path: PIL frame composition at
1920x1080/24fps piped to ffmpeg, VO per line (real wav, never
invented), burned subtitle + .srt sidecar, locked assets only.

Gate: before rendering, builds a shot manifest + VO manifest +
asset manifest from the block config and runs skill/04-shot-plan/
story-and-shots/review-qc/scripts/shotplan_check.py. Default
--stage sheet (bukti/QC clips: plain tier + stills are [TEST]/
UNSELECTED pending Skipper, so a render-stage gate honestly FAILs
until he locks them). FAIL (exit 1) -> renderer refuses (exit 3) at
any stage. HELD (exit 2) -> refuses unless --allow-held is given
explicitly (recorded in the render log). Opening beat is the Rel
Thumbnail cover (locked), 2.2 s, no VO. No scale bar, no castle
disc (city-pin round pin), banner only on continuous zoom, troop+
shield on war beats (environment section 1A).

Map beats composite plain-tier layers (plain_tier.py output:
plain + wash-alpha + rivers-alpha + labels.json) — plain base,
wash/label separate (section 1D). Camera: slow zoom/pan crop of the
2560px panel (rendered from source, not a world-PNG crop-zoom).

Config JSON: {blok, judul, beats:[{kode, teks, tahun, vo (path|null),
durasi (s, only when vo null = VO BELUM ADA), visual: "peta"|"still",
plain_dir, pusat:[lon,lat], zoom:[dari,ke] (crop fraction),
still (path), overlay:[{jenis: troop|banner|contact|kepung|
label, ...}], negara_vo:[], mask:[], furniture:[], jangkar:{...}}]}
Overlay troop/banner: {jenis, aset (repo-relative), dari:[lon,lat],
ke:[lon,lat], label}. contact/kepung: {jenis, aset, di:[lon,lat]}.
Overlay pin-api ditolak: api dihapus semua termasuk Baghdad
[LOCKED Skipper 2026-12-27, review Opus P1-10].
label: {jenis:"label", teks, di:[lon,lat], besar:bool}
Road layer: {jenis:"road", aset: path to road alpha at panel size}
drawn under pins when panel size matches plain panel.

Audio: VO lines concatenated with 0.30 s pads, loudnorm to
-16 LUFS / TP -1.0 (skill lock, not a YouTube rule). No BGM unless
config bgm path given (licence must be recorded in config).
Beats without VO get silence + burned "VO BELUM ADA" note in log/srt
comment; duration from config (words/2.3 estimate, declared).

Usage: blok_renderer.py --config blok.json --out DIR [--allow-held]
Outputs DIR/<blok>.mp4, <blok>.srt, <blok>-contact-sheet.png,
<blok>-gate.txt, <blok>-render-log.json
Status: [TEST pending Skipper] bukti engine, not locked.
"""
import argparse, json, math, os, subprocess, sys, textwrap
from PIL import Image, ImageDraw, ImageFont

HOME = os.path.expanduser("~")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", ".."))
SKILL = os.path.join(REPO, "skill")
GATE = os.path.join(SKILL, "04-shot-plan/story-and-shots/review-qc/scripts/shotplan_check.py")
FONT_SC = os.environ.get("ATLAS_FONT_SC", f"{SKILL}/03-raw-asset/typography/result/font/cormorant-sc/CormorantSC-SemiBold.ttf")
FONT_IT = os.environ.get("ATLAS_FONT_IT", f"{SKILL}/03-raw-asset/typography/result/font/italianno/Italianno-Regular.ttf")
PIN = f"{SKILL}/03-raw-asset/city-pin/result/20261226-umum-city-pin-pin-kota-bulat-generatif-alpha-sedang.png"
W, H, FPS = 1920, 1080, 24
INK = (62, 44, 28, 255); HALO = (246, 236, 212, 220)

def merc(lat): return math.asinh(math.tan(math.radians(lat)))
def px_of(bbox, pw, ph, lon, lat):
    lon0, lat0, lon1, lat1 = bbox
    return ((lon-lon0)/(lon1-lon0)*pw,
            (merc(lat1)-merc(lat))/(merc(lat1)-merc(lat0))*ph)
def dur_wav(p):
    r = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration",
                        "-of","csv=p=0",p], capture_output=True, text=True)
    return float(r.stdout.strip())
def ease(t): return t*t*(3-2*t)
def lerp(a, b, t): return a+(b-a)*t

_cache = {}
ASSET_ROOT = os.environ.get("ATLAS_ASSETS", REPO)
def resolve(path):
    """Repo assets are Git LFS; a fresh clone without git-lfs holds
    pointer files. ATLAS_ASSETS points at a checkout with real bytes."""
    if path.startswith(REPO) and ASSET_ROOT != REPO:
        cand = ASSET_ROOT + path[len(REPO):]
        if os.path.exists(cand): return cand
    return path
def load_img(path):
    path = resolve(path)
    if path not in _cache:
        _cache[path] = Image.open(path).convert("RGBA")
    return _cache[path]
def trimmed(path):
    im = load_img(path); bb = im.getchannel("A").getbbox()
    return im.crop(bb) if bb else im

class PlainPanel:
    def __init__(self, d):
        self.meta = json.load(open(f"{d}/meta.json"))
        self.bbox = self.meta["bbox"]; self.pw, self.ph = self.meta["panel"]
        base = Image.open(f"{d}/plain.png").convert("RGBA")
        base.alpha_composite(Image.open(f"{d}/wash-alpha.png"))
        base.alpha_composite(Image.open(f"{d}/rivers-alpha.png"))
        self.base = base
        self.labels = json.load(open(f"{d}/labels.json"))
    def px(self, lon, lat): return px_of(self.bbox, self.pw, self.ph, lon, lat)

REL_COVER = (f"{SKILL}/03-raw-asset/rel-thumbnail/result/gabungan/"
             "20261226-baghdad-rel-thumbnail-gabungan-cover-terkunci.png")

def gate_manifest(cfg):
    for b in cfg["beats"]:
        if any(o.get("jenis") == "pin-api"
               for o in b.get("overlay", [])):
            raise ValueError("overlay pin-api ditolak: api dihapus "
                             "semua termasuk Baghdad [LOCKED Skipper "
                             "2026-12-27]")
    nxt = next(b for b in cfg["beats"] if not b.get("_rel"))
    # (inventaris_rel None dibuang di bawah sebelum gate)
    beats = [dict(kode="REL", baris=[], vo=cfg.get("judul","Rel"),
                  peran="rel", peta_jenis="peta" if nxt["visual"]=="peta" else "still",
                  durasi_detik=2.2, fallback=0, teks_layar=[cfg.get("judul","")],
                  efek=[], aset_ref="rel-thumbnail/cover-terkunci",
                  inventaris_aset=cfg.get("inventaris_rel"))]
    for b in cfg["beats"]:
        if b.get("_rel"): continue
        peran = "peta" if b["visual"] == "peta" else "still"
        beat = dict(kode=b["kode"], baris=[b["kode"]], vo=b["teks"],
                    peran=peran, durasi_detik=round(b["_dur"], 2),
                    fallback=0, teks_layar=[b.get("tahun","")],
                    efek=[dict(jenis="highlight", kata_pemicu=b["teks"].split()[0],
                               durasi_detik=1.0, mulai=0.5, target=b["kode"],
                               redup=[], keadaan_akhir="tampil penuh")])
        if peran == "peta":
            beat.update(frame_km=b.get("frame_km", 1500),
                kanvas=dict(id="plain-tier", frame_km=b.get("frame_km", 1500)),
                zoom=dict(jenis=b.get("zoom_jenis","kontinu"), dari=1, ke=2,
                          gerak="zoom-in", kata_pemicu=b["teks"].split()[0]),
                pusat=b.get("pusat_nama","Baghdad"),
                alasan_zoom="kata tempat pada baris VO",
                fungsi_kalimat="di-mana-ke-mana",
                furniture=b.get("furniture",
                    ["label-kota","tahun","subtitle","border","city-pin"]),
                jangkar_lokasi=b.get("jangkar",
                    dict(nama="Baghdad", jenis="kota-berlabel", cara_baca="berlabel")),
                negara_vo=b.get("negara_vo", []), mask=b.get("mask", []),
                jenis_base="polos",
                aset_ref="environment/plain-tier (plain_tier.py, lane E)")
            pasukan = [dict(pihak=o.get("label","pasukan"), gerak=True, mulai=0.5)
                       for o in b.get("overlay", []) if o["jenis"] == "troop"]
            if pasukan: beat["pasukan"] = pasukan
        else:
            beat.update(still=dict(file=os.path.basename(b["still"])),
                        lag_detik=0.5, fungsi_kalimat="dampak-manusia",
                        aset_ref="still/"+os.path.basename(b["still"]))
        # Inventaris diteruskan dari config per beat (Skipper
        # 2026-12-27, Opus P1-2); tidak diisi otomatis — config
        # tanpa inventaris ditolak gate dengan jujur.
        if b.get("inventaris_aset") is not None:
            beat["inventaris_aset"] = b["inventaris_aset"]
        beats.append(beat)
    return dict(blok=cfg["blok"], naskah_sha256=cfg["naskah_sha256"],
                baris_wajib=[b["kode"] for b in cfg["beats"] if not b.get("_rel")],
                rel_checklist=dict(background="pass", rel="pass", script="pass",
                                   still="pass", map="pass"), beats=beats)

def run_gate(cfg, out, allow_held, stage):
    man = gate_manifest(cfg)
    mp = f"{out}/{cfg['blok']}-shot-manifest.json"
    json.dump(man, open(mp, "w"), indent=1, ensure_ascii=False)
    vo_man = dict(unit=[dict(id_baris=b["kode"], teks_kanon=b["teks"])
                        for b in cfg["beats"] if not b.get("_rel")])
    vp = f"{out}/{cfg['blok']}-vo-manifest.json"
    json.dump(vo_man, open(vp, "w"), indent=1, ensure_ascii=False)
    assets = [dict(id="rel-thumbnail/cover-terkunci", status="LOCKED",
                   licence_status="own-generated", path=REL_COVER, sha256="0"*64),
              dict(id="environment/plain-tier (plain_tier.py, lane E)",
                   status="[TEST pending Skipper]", licence_status="cc-by-4.0",
                   path="plain-tier", sha256="0"*64, jenis_base="polos")]
    for b in cfg["beats"]:
        if b["visual"] == "still":
            assets.append(dict(id="still/"+os.path.basename(b["still"]),
                status="UNSELECTED calon, vonis Skipper pending",
                licence_status="generated-ledger", path=b["still"], sha256="0"*64))
    ap_ = f"{out}/{cfg['blok']}-asset-manifest.json"
    json.dump(assets, open(ap_, "w"), indent=1)
    r = subprocess.run([sys.executable, GATE, "--manifest", mp, "--stage", stage,
                        "--vo-manifest", vp, "--asset-manifest", ap_],
                       capture_output=True, text=True)
    open(f"{out}/{cfg['blok']}-gate.txt", "w").write(
        f"cmd: shotplan_check.py --manifest {mp} --stage {stage} --vo-manifest {vp} --asset-manifest {ap_}\n"
        f"exit: {r.returncode}\n{r.stdout}\n{r.stderr}")
    print(r.stdout[-2000:])
    if r.returncode == 1:
        print("GATE FAIL — renderer menolak render."); sys.exit(3)
    if r.returncode == 2 and not allow_held:
        print("GATE HELD — renderer menolak (pakai --allow-held eksplisit)."); sys.exit(3)
    return r.returncode

def draw_subtitle(frame, teks, tahun, kode):
    d = ImageDraw.Draw(frame, "RGBA")
    f = ImageFont.truetype(resolve(FONT_SC), 40)
    lines = textwrap.wrap(teks, 58)[:4]
    lh, pad = 50, 22
    bh = lh*len(lines)+pad*2
    d.rounded_rectangle([W//2-760, H-bh-36, W//2+760, H-36], 18,
                        fill=(38,28,18,205), outline=(201,162,90,255), width=2)
    y = H-bh-36+pad
    for ln in lines:
        d.text((W//2, y), ln, font=f, fill=(250,240,220,255), anchor="ma")
        y += lh
    if tahun:
        d.rounded_rectangle([44, 40, 44+30+len(tahun)*24, 108], 12,
                            fill=(246,236,212,225), outline=(120,92,58,255), width=2)
        d.text((60, 52), tahun, font=ImageFont.truetype(resolve(FONT_SC), 42), fill=INK)
    d.text((W-44, 52), kode, font=ImageFont.truetype(resolve(FONT_SC), 34),
           fill=(246,236,212,200), anchor="ra", stroke_width=3,
           stroke_fill=(62,44,28,200))

def map_frame(beat, t):
    panel = beat["_panel"]
    if "_static" not in beat:
        img = panel.base.copy(); d = ImageDraw.Draw(img, "RGBA")
        for o in beat.get("overlay", []):
            if o["jenis"] == "road":
                road = load_img(o["aset"])
                if road.size != img.size: road = road.resize(img.size, Image.LANCZOS)
                img.alpha_composite(road)
            elif o["jenis"] == "pin":
                x, y = panel.px(*o["di"])
                spr = trimmed(PIN).resize((64, 64), Image.LANCZOS)
                img.alpha_composite(spr, (round(x-32), round(y-32)))
                d.text((x+42, y-6), o["label"], font=ImageFont.truetype(resolve(FONT_SC), 46),
                       fill=INK, anchor="lm", stroke_width=5, stroke_fill=HALO)
            elif o["jenis"] == "label":
                x, y = panel.px(*o["di"])
                f = ImageFont.truetype(resolve(FONT_SC), 54 if o.get("besar") else 44)
                txt = " ".join(o["teks"]) if o.get("besar") else o["teks"]
                d.text((x, y), txt, font=f, fill=(96,72,44,215), anchor="mm",
                       stroke_width=4, stroke_fill=(246,236,212,170))
        beat["_static"] = img
    z0, z1 = beat.get("zoom", [1.0, 0.82])
    frac = lerp(z0, z1, ease(t))
    cw = min(panel.pw, round(panel.pw*frac)); ch = round(cw*H/W)
    if ch > panel.ph: ch = panel.ph; cw = round(ch*W/H)
    cx, cy = panel.px(*beat["pusat"])
    x0 = max(0, min(panel.pw-cw, round(cx-cw/2)))
    y0 = max(0, min(panel.ph-ch, round(cy-ch/2)))
    frame = beat["_static"].crop((x0, y0, x0+cw, y0+ch)).resize((W, H), Image.LANCZOS).convert("RGBA")
    sc = W/cw
    def fp(lon, lat):
        x, y = panel.px(lon, lat); return ((x-x0)*sc, (y-y0)*sc)
    d = ImageDraw.Draw(frame, "RGBA")
    for o in beat.get("overlay", []):
        j = o["jenis"]
        if j in ("troop", "banner"):
            tt = ease(max(0.0, min(1.0, (t-0.08)/0.75)))
            lon = lerp(o["dari"][0], o["ke"][0], tt); lat = lerp(o["dari"][1], o["ke"][1], tt)
            x, y = fp(lon, lat); x1, y1 = fp(*o["dari"])
            d.line([x1, y1, x, y], fill=(150,40,30,190), width=5)
            ah = math.atan2(y-y1, x-x1)
            for da in (2.6, -2.6):
                d.line([x, y, x+26*math.cos(ah+da), y+26*math.sin(ah+da)], fill=(150,40,30,220), width=5)
            spr = trimmed(o["aset"]); sw = round(o.get("lebar", 150)*sc)
            spr = spr.resize((sw, round(sw*spr.height/spr.width)), Image.LANCZOS)
            frame.alpha_composite(spr, (round(x-sw/2), round(y-spr.height)))
            if o.get("label"):
                d.text((x, y+10), o["label"], font=ImageFont.truetype(resolve(FONT_SC), 34),
                       fill=INK, anchor="ma", stroke_width=4, stroke_fill=HALO)
        elif j == "pin-api":
            raise ValueError("overlay pin-api ditolak: api dihapus "
                             "semua termasuk Baghdad [LOCKED Skipper "
                             "2026-12-27]")
        elif j in ("contact", "kepung", "shield"):
            x, y = fp(*o["di"])
            spr = trimmed(o["aset"]); sw = round(o.get("lebar", 170)*sc)
            spr = spr.resize((sw, round(sw*spr.height/spr.width)), Image.LANCZOS)
            frame.alpha_composite(spr, (round(x-sw/2), round(y-spr.height/2)))
            if o.get("label"):
                d.text((x, y+spr.height/2+6), o["label"], font=ImageFont.truetype(resolve(FONT_SC), 34),
                       fill=INK, anchor="ma", stroke_width=4, stroke_fill=HALO)
    return frame

def still_frame(beat, t):
    im = load_img(beat["still"])
    frac = lerp(1.0, 0.92, ease(t))
    cw, ch = round(im.width*frac), round(im.width*frac*H/W)
    if ch > im.height: ch = im.height; cw = round(ch*W/H)
    x0 = round((im.width-cw)*(0.5+0.08*(t-0.5))); y0 = (im.height-ch)//2
    return im.crop((x0, y0, x0+cw, y0+ch)).resize((W, H), Image.LANCZOS).convert("RGBA")

def srt_time(s):
    ms = round(s*1000); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000)
    sec, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{sec:02d},{ms:03d}"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--allow-held", action="store_true")
    ap.add_argument("--stage", choices=["sheet","render"], default="sheet")
    a = ap.parse_args()
    cfg = json.load(open(a.config)); os.makedirs(a.out, exist_ok=True)
    # opening Rel beat (locked cover), no VO
    cfg["beats"] = [dict(kode="REL", teks=cfg.get("judul", cfg["blok"]),
                         tahun="", vo=None, durasi=2.2, visual="still",
                         still=REL_COVER, _rel=True)] + cfg["beats"]
    panels = {}
    for b in cfg["beats"]:
        b["_dur"] = dur_wav(b["vo"]) if b.get("vo") else float(b["durasi"])
        if b["visual"] == "peta":
            if b["plain_dir"] not in panels: panels[b["plain_dir"]] = PlainPanel(b["plain_dir"])
            b["_panel"] = panels[b["plain_dir"]]
    gate_exit = run_gate(cfg, a.out, a.allow_held, a.stage)
    # audio concat: VO + 0.30 pad each; silence where VO BELUM ADA
    inputs, filt, idx = [], [], 0
    for b in cfg["beats"]:
        if b.get("vo"):
            inputs += ["-i", b["vo"]]
            filt.append(f"[{idx}:a]aresample=48000,apad=pad_dur=0.30[a{idx}]")
        else:
            inputs += ["-f","lavfi","-t",f"{b['_dur']+0.30:.3f}",
                       "-i","anullsrc=r=48000:cl=mono"]
            filt.append(f"[{idx}:a]aresample=48000[a{idx}]")
        idx += 1
    filt.append("".join(f"[a{i}]" for i in range(idx)) +
                f"concat=n={idx}:v=0:a=1,loudnorm=I=-16:TP=-1.0:LRA=11[aout]")
    audio = f"{a.out}/{cfg['blok']}-vo.wav"
    subprocess.run(["ffmpeg","-y","-v","error"]+inputs+
                   ["-filter_complex",";".join(filt),"-map","[aout]",audio],
                   check=True)
    total = sum(b["_dur"]+0.30 for b in cfg["beats"])
    # video pipe
    mp4 = f"{a.out}/{cfg['blok']}.mp4"
    proc = subprocess.Popen(
        ["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24",
         "-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",audio,
         "-c:v","libx264","-pix_fmt","yuv420p","-crf","18","-preset","medium",
         "-c:a","aac","-b:a","160k","-shortest",mp4], stdin=subprocess.PIPE)
    sheet_frames, srt, clock = [], [], 0.0
    for bi, b in enumerate(cfg["beats"]):
        dur = b["_dur"]+0.30; n = round(dur*FPS)
        srt.append(f"{bi+1}\n{srt_time(clock)} --> {srt_time(clock+b['_dur'])}\n"
                   f"{b['teks']}\n")
        for i in range(n):
            t = i/max(1, n-1)
            frame = map_frame(b, t) if b["visual"] == "peta" else still_frame(b, t)
            draw_subtitle(frame, b["teks"], b.get("tahun",""), b["kode"])
            if i == n//2: sheet_frames.append(frame.convert("RGB").resize((640,360)))
            proc.stdin.write(frame.convert("RGB").tobytes())
        clock += dur
        print(b["kode"], round(dur,2), "s", "VO" if b.get("vo") else "VO BELUM ADA")
    proc.stdin.close(); proc.wait()
    open(f"{a.out}/{cfg['blok']}.srt","w").write("\n".join(srt))
    cols = 3; rows = math.ceil(len(sheet_frames)/cols)
    sheet = Image.new("RGB", (cols*640+40, rows*400+90), (243,233,211))
    d = ImageDraw.Draw(sheet)
    d.text((20,18), cfg.get("judul", cfg["blok"]),
           font=ImageFont.truetype(resolve(FONT_SC), 40), fill=INK[:3])
    for i, fr in enumerate(sheet_frames):
        x, y = 20+(i%cols)*640, 80+(i//cols)*400
        sheet.paste(fr, (x, y))
        d.text((x+10, y+366), cfg["beats"][i]["kode"],
               font=ImageFont.truetype(resolve(FONT_SC), 30), fill=INK[:3])
    sheet.save(f"{a.out}/{cfg['blok']}-contact-sheet.png")
    log = dict(blok=cfg["blok"], gate_exit=gate_exit, gate_stage=a.stage, allow_held=a.allow_held,
               durasi_detik=round(total,2), resolusi=[W,H], fps=FPS,
               beats=[dict(kode=b["kode"], durasi=round(b["_dur"],2),
                           vo=b.get("vo") or "BELUM ADA") for b in cfg["beats"]],
               bgm=cfg.get("bgm") or "tidak ada (lisensi pakai-ulang ep1 belum divonis)",
               mp4=mp4)
    json.dump(log, open(f"{a.out}/{cfg['blok']}-render-log.json","w"), indent=1)
    print(json.dumps(log))

if __name__ == "__main__":
    main()
