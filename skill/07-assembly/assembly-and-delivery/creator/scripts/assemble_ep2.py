#!/usr/bin/env python3
"""Assembly ep2+ satu jalur: manifest input render tunggal.

Paket 1 Lane C 2026-12-28 (rencana
20261228-rencana-paket1-engine-prolog.md Komponen C). Jalur ini
menggantikan penolakan tanpa syarat ep>=2 di
assemble_full_episode.py; ep1 legacy tetap jalur lama terpisah
(720p, config eksplisit). Di sini TIDAK ada shot_plan.json,
--assets/--render-dir/--config: semua dari assembly-manifest.json
(segments[], acts/lines, audio beds/room_tone/cues, subtitles,
format_file, font_dir), path relatif terhadap folder manifest.

Hold render full [LOCKED 2026-12-25 "Jangan render full dulu"]:
output FINAL atau cakupan "episode-penuh" (default bila cakupan
tidak dinyatakan) wajib file perintah tertulis Skipper
--skipper-order. Bentuk file [keputusan Skipper tertunda,
format sederhana terdokumentasi di manifest-and-ffmpeg.md]:
JSON {"tanggal": "YYYY-MM-DD", "kutipan": "<kata Skipper>",
"episode": 2}. Tanggal+kutipan+sha256 file dicatat di report;
perintah TIDAK mem-bypass gate mana pun. Klip ANIMATIC/UJI
cakupan "klip-uji"/"sebagian" boleh tanpa perintah, output
berlabel _ANIMATIC/_UJI + label terlihat di frame.

Urutan: manifest_check (gate, --final bila FINAL) -> assert
segmen probe 1920x1080@24 yuv420p FINAL (ANIMATIC = output
manifest) -> jembatan cue_sfx 05 -> sfx_cues 06 + cue_check
--onsets -> build_subtitles (kartu detik tetap) -> concat
demuxer segmen -> burn-in ass=+fontsdir preset medium di 07
(vonis 3) -> stem VO/bed/room/SFX -> premaster -> ukur VO stem
+ premaster, satu gain episode, retry stem SFX maks 3x ->
master -> mux dari burned -> assembly_qc -> report+render log
verbatim. Room tone dari file manifest, bukan anullsrc.

Nilai existing repo yang dipakai sambil keputusan tertunda
(dicatat di report, bukan dikunci): AAC 320k (manifest-and-
ffmpeg urutan final; kode ep1 192k — konflik dicatat), crf 17
(renderer 05 + assembler ep1), preset medium [LOCKED §1O].
Aset TEST/UJI blokir FINAL saja, ANIMATIC/UJI berlabel boleh
[usulan rencana paket 1, keputusan Skipper tertunda].

Exit: 0 FINAL lulus QC, 3 ANIMATIC/UJI lulus QC, 1 FAIL gate/QC,
2 tidak bisa jalan / hold tanpa perintah.
"""
import argparse, hashlib, json, math, pathlib, re, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
SKILL = HERE.parents[1]
# Konstanta terpusat model_30s.py (dipindah integrasi paket 1
# 2026-12-28, TODO Lane C selesai); fps juga dari sana lewat
# manifest_check/jembatan, tidak disalin.
sys.path.insert(0, str(HERE.parents[3] / "03-raw-asset"
                       / "environment" / "creator" / "scripts"))
from model_30s import (  # noqa: E402
    ASSEMBLY_AAC_BITRATE_EXISTING as AAC_BITRATE_EXISTING,
    ASSEMBLY_CRF_EXISTING as CRF_EXISTING,
    ASSEMBLY_LIMITER as LIMITER, ASSEMBLY_PRESET as PRESET,
    ASSEMBLY_SAMPLE_RATE as SAMPLE_RATE,
    ASSEMBLY_SFX_RETRY_MAX as SFX_RETRY_MAX,
    ASSEMBLY_TARGET_LUFS as TARGET_LUFS,
    ASSEMBLY_TP_PRE_ENCODE as TP_PRE_ENCODE)


class Gagal(Exception):
    def __init__(self, pesan, kode=1):
        super().__init__(pesan)
        self.kode = kode


# Volume bawaan terhadap suara, dB [TEST]; audio.json boleh menulis lain.
MUSIK_DB, RUANG_DB = -18.0, -36.0
# Batas QC keras suara (assembly_qc TOL_I, LOCKED), LU; koreksi gain
# paling banyak segini kali [TEST].
LOUDNESS_TOLERANSI, LOUDNESS_ULANG_MAX = 0.5, 4


def sha256_file(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


class Jalur:
    def __init__(self, out):
        self.out = pathlib.Path(out)
        self.out.mkdir(parents=True, exist_ok=True)
        self.log = []

    def run(self, cmd, wajib=True):
        cmd = [str(c) for c in cmd]
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        self.log.append("$ " + " ".join(cmd)
                        + f"\n[exit {r.returncode}]\n"
                        + (r.stdout or "") + (r.stderr or ""))
        if wajib and r.returncode != 0:
            raise Gagal(f"perintah gagal exit {r.returncode}: "
                        f"{' '.join(cmd)}\n"
                        f"{(r.stdout + r.stderr)[-1500:]}")
        return r

    def tulis_log(self):
        (self.out / "render-log.txt").write_text(
            "\n".join(self.log), encoding="utf-8")


def jalur_filter(p):
    """Path di dalam filtergraph ffmpeg: garis miring + titik dua di-escape (Windows)."""
    return "'" + pathlib.Path(p).as_posix().replace(":", "\\:") + "'"


def probe(jalur, path):
    r = jalur.run(["ffprobe", "-v", "error", "-show_streams",
                   "-show_format", "-of", "json", path])
    return json.loads(r.stdout)


def ukur_loudness(jalur, path):
    r = jalur.run(["ffmpeg", "-nostdin", "-i", path, "-vn", "-af",
                   "ebur128=peak=true", "-f", "null", "-"])
    tail = r.stderr[r.stderr.rfind("Summary:"):]
    i = re.search(r"I:\s*(-?(?:[\d.]+|inf)) LUFS", tail)
    tp = re.search(r"Peak:\s*(-?(?:[\d.]+|inf)) dBFS", tail)
    if not i or not tp:
        raise Gagal(f"loudness tidak terbaca: {path}")
    return float(i.group(1)), float(tp.group(1))


def cek_perintah_skipper(path, episode):
    """File perintah tertulis: {tanggal, kutipan, episode?}."""
    p = pathlib.Path(path)
    if not p.exists():
        raise Gagal(f"RENDER DITAHAN ep>=2 [LOCKED]: file "
                    f"perintah Skipper tidak ada: {path}", 2)
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except Exception as e:
        raise Gagal(f"RENDER DITAHAN: file perintah bukan JSON "
                    f"{{tanggal,kutipan}}: {e}", 2)
    tanggal = str(data.get("tanggal") or "")
    kutipan = str(data.get("kutipan") or "").strip()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", tanggal) or not kutipan:
        raise Gagal("RENDER DITAHAN: file perintah wajib "
                    "{tanggal: YYYY-MM-DD, kutipan: kata Skipper} "
                    "[bentuk file keputusan tertunda, format "
                    "sederhana terdokumentasi]", 2)
    if data.get("episode") != episode:
        raise Gagal(f"RENDER DITAHAN: perintah untuk episode "
                    f"{data.get('episode')!r}, bukan {episode}", 2)
    return {"tanggal": tanggal, "kutipan": kutipan,
            "sha256": sha256_file(p), "file": str(p)}


def seluruh_naskah(man, script):
    """True bila manifest memuat semua baris atau semua judul blok naskah,
    False bila tidak, None bila tidak bisa diukur."""
    sys.path.insert(0, str(SKILL / "review-qc" / "scripts"))
    import manifest_check as mc
    try:
        rows = mc.parse_locked_rows(pathlib.Path(script), 1.0)
        segmen, _ = mc.script_segments(script, rows)
        blok = [b for a in man.get("acts") or []
                for b in a.get("blocks") or [] if b.get("lines")]
        ada = {x.get("id") for b in blok for x in b["lines"]}
        judul = {re.sub(r"\s+", " ", str(b.get("heading", ""))).strip()
                 for b in blok}
    except (Exception, SystemExit):
        return None
    if not rows:
        return None
    if {r["id_baris"] for r in rows} <= ada:
        return True
    return bool(segmen) and {s["heading"] for s in segmen} <= judul


def nama_keluaran(nama, kind, cakupan):
    """Nama video: _UJI / _ANIMATIC untuk non-FINAL, _BLOK untuk FINAL
    blok (satu-satunya yang diterima 05 kunci_blok.py)."""
    if kind != "FINAL":
        akhiran = "_UJI" if cakupan == "klip-uji" else "_ANIMATIC"
    elif cakupan == "blok":
        akhiran, nama = "_BLOK", re.sub(r"\.mp4$", "", nama, flags=re.I)
    else:
        return nama
    return nama if nama.endswith(akhiran) else nama + akhiran


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True,
                    help="assembly-manifest.json (input tunggal)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--episode", type=int,
                    help="default dari manifest episode/episode_nomor")
    ap.add_argument("--script", help="naskah terkunci (atau "
                    "manifest script_file)")
    ap.add_argument("--vo-manifest", help="02 vo-manifest "
                    "(atau manifest vo_manifest)")
    ap.add_argument("--skipper-order",
                    help="file perintah tertulis Skipper JSON "
                         "{tanggal,kutipan,episode}")
    ap.add_argument("--wajib-final", action="store_true",
                    help="ANIMATIC/UJI jadi FAIL")
    a = ap.parse_args(argv)
    mpath = pathlib.Path(a.manifest)
    if not mpath.exists():
        print(f"cannot run: manifest tidak ada: {a.manifest}")
        return 2
    try:
        man = json.loads(mpath.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"cannot run: manifest unreadable: {e}")
        return 2
    base = mpath.resolve().parent

    def resolve(rel):
        q = pathlib.Path(rel)
        return q if q.is_absolute() else base / q

    episode = a.episode
    if episode is None:
        for k in ("episode", "episode_nomor"):
            if isinstance(man.get(k), int):
                episode = man[k]
                break
    if episode is None or episode < 2:
        print("cannot run: jalur ini ep2+ saja; ep1 legacy "
              "terpisah di assemble_full_episode.py --episode 1")
        return 2
    out_cfg = man.get("output") or {}
    kind = out_cfg.get("kind")
    if kind not in ("FINAL", "ANIMATIC"):
        print(f"cannot run: output.kind {kind!r} bukan "
              "FINAL/ANIMATIC")
        return 2
    if a.wajib_final and kind != "FINAL":
        print("FAIL --wajib-final tapi output.kind ANIMATIC")
        return 1
    cakupan = man.get("cakupan") or "episode-penuh"
    if kind == "FINAL":
        # penanda _BLOK hanya milik FINAL blok (dibaca kunci_blok.py)
        dasar = re.sub(r"\.mp4$", "", str(out_cfg.get("nama_file") or ""),
                       flags=re.I).lower()
        if cakupan == "blok" and ("uji" in dasar or "animatic" in dasar):
            print(f"FAIL FINAL blok: output.nama_file {dasar!r} memuat "
                  "uji/animatic")
            return 1
        if cakupan != "blok" and dasar.endswith("_blok"):
            print('FAIL nama berakhiran _BLOK hanya untuk cakupan "blok"')
            return 1
    perintah = None
    if kind == "FINAL" or cakupan == "episode-penuh":
        if not a.skipper_order:
            print("RENDER DITAHAN ep>=2 [LOCKED]: render "
                  f"{kind}/{cakupan} menunggu file perintah "
                  "tertulis Skipper --skipper-order "
                  "{tanggal,kutipan} (hold 2026-12-25; klip "
                  "ANIMATIC/UJI cakupan klip-uji boleh tanpa "
                  "perintah, berlabel)")
            return 2
        try:
            perintah = cek_perintah_skipper(a.skipper_order, episode)
        except Gagal as e:
            print(e)
            return e.kode
    elif a.skipper_order:
        try:
            perintah = cek_perintah_skipper(a.skipper_order, episode)
        except Gagal as e:
            print(e)
            return e.kode
    # path dari manifest relatif ke folder manifest, bukan folder kerja
    script = a.script or (str(resolve(man["script_file"]))
                          if man.get("script_file") else None)
    if not script:
        print("cannot run: --script / manifest script_file wajib "
              "(manifest_check tanpa naskah = NOT MEASURED)")
        return 2
    if not man.get("segments"):
        print("FAIL segments[] missing: manifest ep2+ adalah "
              "input render tunggal, segmen renderer wajib "
              "dideklarasikan (bukan shot_plan.json/render-dir)")
        return 1
    if perintah is None:
        # label klip-uji bukan bukti klip: isi manifest yang diukur
        penuh = seluruh_naskah(man, script)
        if penuh is not False:
            sebab = ("memuat seluruh naskah" if penuh else
                     "cakupan terhadap naskah TIDAK DIUKUR (naskah tak "
                     "terbaca)")
            print(f"RENDER DITAHAN ep>=2 [LOCKED]: manifest {cakupan} "
                  f"{sebab}; wajib --skipper-order")
            return 2

    jalur = Jalur(a.out)
    report = {
        "episode": episode, "kind": kind, "cakupan": cakupan,
        "manifest": str(mpath), "manifest_sha256": sha256_file(mpath),
        "perintah_skipper": perintah,
        "keputusan_tertunda": [
            "AAC 320k existing manifest-and-ffmpeg (kode ep1 "
            "192k) — vonis Skipper tertunda",
            f"crf {CRF_EXISTING} existing renderer/assembler — "
            "vonis Skipper tertunda",
            "aset TEST/UJI blokir FINAL saja, ANIMATIC/UJI "
            "berlabel boleh — usulan rencana paket 1, tertunda",
            "bentuk file perintah {tanggal,kutipan} — tertunda",
        ],
    }
    try:
        # 1. gate manifest_check (perintah tidak mem-bypass)
        mc = [sys.executable, "-X", "utf8", "-I", "-X", "utf8",
              SKILL / "review-qc" / "scripts" / "manifest_check.py",
              "--manifest", mpath, "--script", script]
        vo_rel = a.vo_manifest or man.get("vo_manifest")
        if vo_rel:
            mc += ["--vo-manifest", resolve(vo_rel)]
        if kind == "FINAL":
            mc.append("--final")
        r = jalur.run(mc, wajib=False)
        print(r.stdout, end="")
        if r.returncode != 0:
            raise Gagal(f"manifest_check exit {r.returncode}: "
                        "render ditahan (FAIL/INCOMPLETE bukan "
                        "PASS; perintah Skipper tidak mem-bypass "
                        "gate)")
        # 2. assert segmen probe vs deklarasi manifest
        segs = man["segments"]
        total_frames = 0
        for seg in segs:
            info = probe(jalur, resolve(seg["file"]))
            v = next((s for s in info["streams"]
                      if s["codec_type"] == "video"), None)
            if v is None:
                raise Gagal(f"segment {seg['id']}: no video stream")
            num, den = (v.get("r_frame_rate", "0/1").split("/")
                        + ["1"])[:2]
            fps_probe = float(num) / float(den or 1)
            frames = seg.get("frames")
            if frames is None:
                frames = int(round(float(seg["durasi_s"])
                                   * seg["fps"]))
            cek = [
                (v["width"] == seg["width"]
                 and v["height"] == seg["height"],
                 f"{v['width']}x{v['height']} != manifest "
                 f"{seg['width']}x{seg['height']}"),
                (abs(fps_probe - seg["fps"]) < 0.01,
                 f"fps probe {fps_probe} != manifest {seg['fps']}"),
                (v.get("pix_fmt") == "yuv420p",
                 f"pix_fmt {v.get('pix_fmt')} != yuv420p"),
            ]
            if kind == "FINAL":
                cek.append(((v["width"], v["height"], seg["fps"])
                            == (1920, 1080, 24),
                            "FINAL ep2+ wajib 1920x1080@24"))
            for ok, pesan in cek:
                if not ok:
                    raise Gagal(f"segment {seg['id']}: {pesan}")
            dur_probe = float(info["format"]["duration"])
            if abs(dur_probe - frames / seg["fps"]) > \
                    1.5 / seg["fps"]:
                raise Gagal(
                    f"segment {seg['id']}: durasi probe "
                    f"{dur_probe:.3f}s != manifest "
                    f"{frames / seg['fps']:.3f}s (durasi segmen "
                    "!= manifest ditolak)")
            seg["_frames"] = int(frames)
            total_frames += int(frames)
        fps = segs[0]["fps"]
        total_s = total_frames / fps
        if isinstance(out_cfg.get("durasi_s"), (int, float)) and \
                abs(total_s - out_cfg["durasi_s"]) > 1.5 / fps:
            raise Gagal(f"durasi gabungan segmen {total_s:.3f}s "
                        f"!= output.durasi_s {out_cfg['durasi_s']}")
        report["segments"] = [
            {k: s.get(k) for k in ("id", "file", "sha256", "width",
                                   "height", "fps", "onset_s",
                                   "status")}
            | {"frames": s["_frames"]} for s in segs]
        report["durasi_total_s"] = total_s
        # 3. jembatan cue_sfx 05 -> sfx_cues 06 + cue_check
        audio = man.get("audio") or {}
        sfx_cues = {"fps": fps, "cues": []}
        ada_cue_sfx = any(s.get("deklarasi") for s in segs)
        if ada_cue_sfx and audio.get("cues"):
            sys.path.insert(0, str(HERE))
            from jembatan_cue_sfx import bangun_sfx_cues
            try:
                sfx_cues, merged = bangun_sfx_cues(man, base)
            except ValueError as e:
                raise Gagal(f"jembatan cue_sfx: {e}")
            report["sfx_merged"] = merged
            sfx_path = jalur.out / "sfx_cues.json"
            sfx_path.write_text(json.dumps(sfx_cues, indent=1), encoding="utf-8")
            cue_check = (SKILL.parents[1] / "06-audio"
                         / "bgm-sfx-creator" / "creator" / "scripts"
                         / "cue_check.py")
            r = jalur.run([sys.executable, "-X", "utf8", "-I", cue_check,
                           "--cues", resolve(audio["cues"]),
                           "--onsets", sfx_path], wajib=False)
            print(r.stdout, end="")
            if r.returncode != 0:
                raise Gagal("cue_check --onsets menolak sfx_cues "
                            "hasil jembatan")
        elif audio.get("sfx_cues"):
            sfx_cues = json.loads(
                resolve(audio["sfx_cues"]).read_text(encoding="utf-8"))
        report["sfx_cues"] = sfx_cues
        # 4. subtitle kartu detik tetap -> ASS+SRT
        ass, srt = jalur.out / "subs.ass", jalur.out / "subs.srt"
        jalur.run([sys.executable, "-X", "utf8", "-I",
                   HERE / "build_subtitles.py", "--manifest",
                   mpath, "--ass", ass, "--srt", srt])
        # 5. concat demuxer -> burn-in 07 preset medium
        concat = jalur.out / "concat.txt"
        concat.write_text("".join(
            "file '%s'\n" % str(resolve(s["file"]).resolve()).replace("'", "'\\''")
            for s in segs), encoding="utf-8")
        joined = jalur.out / "joined.mp4"
        jalur.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0",
                   "-i", concat, "-c", "copy", joined])
        font_dir = resolve(man["font_dir"])
        vf = f"ass={jalur_filter(ass)}:fontsdir={jalur_filter(font_dir)}"
        if kind != "FINAL":
            label = "UJI" if cakupan == "klip-uji" else "ANIMATIC"
            fonts = sorted(font_dir.rglob("*.ttf")) + \
                sorted(font_dir.rglob("*.otf"))
            if not fonts:
                raise Gagal("font_dir tanpa font untuk label UJI")
            vf += (f",drawtext=fontfile={jalur_filter(fonts[0])}:text='{label}'"
                   ":fontsize=42:fontcolor=red:x=w-tw-24:y=24:"
                   "box=1:boxcolor=white@0.85:boxborderw=8")
            report["label_frame"] = label
        vf += (",setparams=color_primaries=bt709:"
               "color_trc=bt709:colorspace=bt709")
        burned = jalur.out / "burned.mp4"
        jalur.run(["ffmpeg", "-y", "-i", joined, "-vf", vf,
                   "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                   "-crf", CRF_EXISTING, "-preset", PRESET,
                   "-color_primaries", "bt709", "-color_trc",
                   "bt709", "-colorspace", "bt709",
                   "-r", fps, burned])
        # 6. stem audio
        lines = [l for act in man.get("acts", [])
                 for b in act.get("blocks", [])
                 for l in b.get("lines", [])]
        line_by_id = {l["id"]: l for l in lines}
        nsamp = total_frames * (SAMPLE_RATE // fps)

        def stem(nama, events):
            """events: [(file, onset_s, volume_db, loop)]"""
            out_wav = jalur.out / f"{nama}.wav"
            if not events:
                jalur.run(["ffmpeg", "-y", "-f", "lavfi", "-i",
                           f"anullsrc=r={SAMPLE_RATE}:cl=stereo",
                           "-af", f"atrim=end_sample={nsamp}",
                           out_wav])
                return out_wav
            inputs, filt, labels = [], [], []
            for i, (f, onset, vol_db, loop, span) in \
                    enumerate(events):
                inputs += ["-i", f]
                chain = f"aresample={SAMPLE_RATE}"
                if loop:
                    chain += ",aloop=loop=-1:size=2147483647"
                # mono diduplikasi, stereo BGM dipertahankan
                # channel-for-channel (assembly-rules)
                info_f = probe(jalur, f)
                ch = next((x.get("channels", 1)
                           for x in info_f["streams"]
                           if x["codec_type"] == "audio"), 1)
                chain += (",pan=stereo|c0=c0|c1=c0" if ch == 1
                          else ",aformat=channel_layouts=stereo")
                if span:
                    mulai, selesai, fi, fo = span
                    chain += (f",atrim=0:{selesai - mulai:.3f}"
                              ",asetpts=PTS-STARTPTS")
                    if fi:
                        chain += f",afade=t=in:st=0:d={fi}"
                    if fo:
                        chain += (f",afade=t=out:st="
                                  f"{max(0.0, selesai - mulai - fo):.3f}"
                                  f":d={fo}")
                chain += (f",volume={vol_db}dB"
                          f",adelay={int(round(onset * 1000))}:all=1")
                filt.append(f"[{i}:a]{chain}[a{i}]")
                labels.append(f"[a{i}]")
            mix = ("".join(labels)
                   + f"amix=inputs={len(labels)}:duration=longest"
                   f":normalize=0,apad=whole_len={nsamp}"
                   f",atrim=end_sample={nsamp}[a]")
            jalur.run(["ffmpeg", "-y"] + inputs
                      + ["-filter_complex", ";".join(filt + [mix]),
                         "-map", "[a]", "-ar", SAMPLE_RATE,
                         "-ac", 2, out_wav])
            return out_wav

        vo_stem = stem("vo_stem", [
            (resolve(l["vo_file"]), float(l["onset_s"]), 0.0,
             False, None) for l in lines])
        # bed(s): anchor line id / mulai_s-selesai_s / act span
        act_span, cursor = {}, 0.0
        acts = man.get("acts", [])
        for i, act in enumerate(acts):
            mulai = min((b.get("onset_s", 0.0)
                         for b in act.get("blocks", [])), default=0.0)
            selesai = (min((b.get("onset_s", total_s)
                            for b in acts[i + 1].get("blocks", [])),
                           default=total_s)
                       if i + 1 < len(acts) else total_s)
            act_span[act.get("id")] = (float(mulai), float(selesai))
        # audio.peta_suara [TEST 2026-12-29]: musik per emosi adegan,
        # dicampur campur_suara.py; tanpa itu jalur beds[] lama dipakai.
        campur = None
        if audio.get("peta_suara"):
            sys.path.insert(0, str(HERE))
            import campur_suara
            vm = json.loads(resolve(vo_rel).read_text(encoding="utf-8")) \
                if vo_rel else None
            if not vm:
                raise Gagal("audio.peta_suara butuh vo_manifest (waktu kata)")
            try:
                campur = campur_suara.bangun(
                    json.loads(resolve(audio["peta_suara"]).read_text(
                        encoding="utf-8")), vm["unit"],
                    {l["id"]: float(l["onset_s"]) for l in lines},
                    {l["id"]: resolve(l["vo_file"]) for l in lines},
                    json.loads(resolve(audio["katalog"]).read_text(
                        encoding="utf-8"))["assets"],
                    resolve(audio.get("assets_dir") or "."), total_s,
                    jalur.out)
            except campur_suara.Tolak as e:
                raise Gagal(f"campur_suara: {e}")
            report["campur_suara"] = {
                k: campur[k] for k in ("cue", "hening", "aset_dipakai")}
        bed_events = []
        beds = audio.get("beds") or (
            [audio["bed"]] if audio.get("bed") else [])
        for b in beds:
            if isinstance(b, str):
                b = {"file": b}
            mulai = b.get("mulai_s")
            if mulai is None and b.get("anchor") in line_by_id:
                mulai = float(line_by_id[b["anchor"]]["onset_s"])
            selesai = b.get("selesai_s")
            if selesai is None and b.get("anchor_selesai") in \
                    line_by_id:
                l = line_by_id[b["anchor_selesai"]]
                selesai = float(l["onset_s"] + l["duration_s"])
            if mulai is None or selesai is None:
                span_act = act_span.get(b.get("act"), (0.0, total_s))
                mulai = span_act[0] if mulai is None else mulai
                selesai = span_act[1] if selesai is None else selesai
            bed_events.append((
                resolve(b["file"]), float(mulai),
                float(b.get("volume_db", MUSIK_DB)), True,
                (float(mulai), float(selesai),
                 float(b.get("fade_in_s", 0.0)),
                 float(b.get("fade_out_s", 0.0)))))
        if campur:
            bed_stem = jalur.out / "bed_stem.wav"
            peta_sfx = jalur.out / "peta_sfx_stem.wav"
            (jalur.out / "sfx_stem.wav").replace(peta_sfx)
        else:
            bed_stem = stem("bed_stem", bed_events)
        room_vol = float(audio.get("room_tone_volume_db", RUANG_DB))
        room_stem = stem("ruang_stem" if campur else "room_stem", (
            [(resolve(audio["room_tone"]), 0.0, room_vol, True,
              (0.0, total_s, 0.0, 0.0))]
            if audio.get("room_tone") else [])
            + ([(jalur.out / "room_stem.wav", 0.0, 0.0, False, None)]
               if campur else []))
        # SFX file: cue file / cues.json file / credits catatan
        cues06 = {}
        if audio.get("cues"):
            for c in json.loads(resolve(audio["cues"]).read_text(encoding="utf-8")):
                if isinstance(c, dict) and c.get("id"):
                    cues06[c["id"]] = c
        credits_file = {}
        if audio.get("credits_manifest"):
            cred = json.loads(
                resolve(audio["credits_manifest"]).read_text(encoding="utf-8"))
            assets_dir = resolve(audio.get("assets_dir")
                                 or ".")
            for e in cred.get("aset", []) if isinstance(
                    cred, dict) else []:
                m = re.search(r"\bfile\s*[:=]\s*(\S+)",
                              str(e.get("catatan", "")))
                if e.get("id") and m:
                    credits_file[e["id"]] = \
                        assets_dir / m.group(1).strip(";,")
            for e in cred.get("assets", []) if isinstance(
                    cred, dict) else []:
                if e.get("id") and e.get("local_file"):
                    credits_file[e["id"]] = resolve(e["local_file"])

        def sfx_events(red_db):
            ev = []
            for c in sfx_cues.get("cues", []):
                f = c.get("file") or cues06.get(
                    c["id"], {}).get("file") or credits_file.get(
                    c.get("asset_id") or cues06.get(
                        c["id"], {}).get("asset_id"))
                if not f:
                    raise Gagal(
                        f"sfx cue {c['id']}: file aset tidak "
                        "teresolusi (cues.json file / credits "
                        "catatan file=)")
                detik = c.get("detik")
                if detik is None:
                    detik = c["frame"] / sfx_cues["fps"]
                ev.append((resolve(f) if not pathlib.Path(
                    f).is_absolute() else f, float(detik),
                           float(c.get("gain_db", -16.0)) + red_db,
                           False, None))
            if campur:
                ev.append((peta_sfx, 0.0, red_db, False, None))
            return ev

        # 7. loudness satu gain: ukur VO + premaster, apply, retry
        vo_ref, vo_tp = ukur_loudness(jalur, vo_stem)
        if not math.isfinite(vo_ref):
            raise Gagal("VO stem senyap: vo_ref_lufs -inf")
        gain = TARGET_LUFS - vo_ref
        report["loudness"] = {
            "vo_ref_lufs_ukur": vo_ref,
            "vo_ref_lufs_manifest": audio.get("vo_ref_lufs"),
            "gain_db": round(gain, 3)}
        red, retries = 0.0, 0
        while True:
            sfx_stem = stem("sfx_stem", sfx_events(red))
            premaster = jalur.out / "premaster.wav"
            jalur.run(["ffmpeg", "-y", "-i", vo_stem, "-i",
                       bed_stem, "-i", room_stem, "-i", sfx_stem,
                       "-filter_complex",
                       "[0:a][1:a][2:a][3:a]amix=inputs=4:"
                       "duration=first:normalize=0,"
                       f"apad=whole_len={nsamp},"
                       f"atrim=end_sample={nsamp}[a]",
                       "-map", "[a]", "-ar", SAMPLE_RATE, "-ac", 2,
                       premaster])
            pre_i, pre_tp = ukur_loudness(jalur, premaster)
            master = jalur.out / "master.wav"
            # Rumus gain terkunci dipakai lebih dulu. Limiter bisa
            # membuat hasilnya lebih pelan dari batas QC (suara blok 5:
            # -17,0); hanya saat itu gain yang satu ini dikoreksi dari
            # master terukur [TEST], tetap sama untuk semua segmen.
            for _ulang in range(LOUDNESS_ULANG_MAX):
                jalur.run(["ffmpeg", "-y", "-i", premaster, "-af",
                           f"volume={gain:.3f}dB,"
                           "aresample=192000,"  # puncak sejati, bukan
                           # puncak sampel: tanpa ini lolos sampai -0,6
                           f"alimiter=limit={LIMITER}:level=false,"
                           f"aresample={SAMPLE_RATE}",
                           "-ar", SAMPLE_RATE, "-ac", 2, master])
                mas_i, mas_tp = ukur_loudness(jalur, master)
                if not math.isfinite(mas_i) or \
                        abs(TARGET_LUFS - mas_i) <= LOUDNESS_TOLERANSI:
                    break
                gain += TARGET_LUFS - mas_i
            report["loudness"]["gain_db_akhir"] = round(gain, 3)
            if mas_tp <= TP_PRE_ENCODE + 0.05 or \
                    retries >= SFX_RETRY_MAX:
                break
            red -= (mas_tp - TP_PRE_ENCODE) + 0.3
            retries += 1
        report["loudness"].update({
            "premaster_lufs": pre_i, "premaster_tp": pre_tp,
            "master_lufs": mas_i, "master_tp": mas_tp,
            "sfx_retry": retries, "sfx_reduksi_db": round(red, 3)})
        # 8. mux dari burned + assembly_qc
        nama = out_cfg.get("nama_file") or \
            f"atlas-ep{episode}-assembly"
        nama = nama_keluaran(nama, kind, cakupan)
        final = jalur.out / (nama if nama.endswith(".mp4")
                             else nama + ".mp4")
        jalur.run(["ffmpeg", "-y", "-i", burned, "-i", master,
                   "-map", "0:v", "-map", "1:a", "-af", "apad",
                   "-t", f"{total_s:.3f}", "-c:v", "copy",
                   "-c:a", "aac", "-b:a", AAC_BITRATE_EXISTING,
                   "-ar", SAMPLE_RATE, final])
        report["output_file"] = str(final)
        report["output_sha256"] = sha256_file(final)
        if campur:  # batas keras narator, sama seperti campur_suara.py
            (jalur.out / "ruang_stem.wav").replace(
                jalur.out / "room_stem.wav")
            keras = campur_suara.periksa(
                final, jalur.out, resolve(audio["peta_suara"]))
            if keras is None:
                raise Gagal("suara_check TIDAK DIUKUR (tanpa laporan)", 3)
            if keras:
                raise Gagal("suara_check: " + "; ".join(keras[:3]))
        # bukti plaque dari file final: satu frame per blok
        evidence = jalur.out / "evidence"
        evidence.mkdir(exist_ok=True)
        sys.path.insert(0, str(SKILL / "review-qc" / "scripts"))
        from assembly_qc import waktu_bukti
        for act in acts:
            for b in act.get("blocks", []):
                t = waktu_bukti(b)
                if t is None:
                    continue  # assembly_qc melaporkan NOT MEASURED
                jalur.run(["ffmpeg", "-y", "-ss", f"{t:.3f}", "-i",
                           final, "-frames:v", 1,
                           evidence / f"{b['id']}.png"])
        seg_json = jalur.out / "segments.json"
        seg_json.write_text(json.dumps([
            {"id": s["id"], "path": str(resolve(s["file"])),
             "subtitle_terbakar": bool(s.get("subtitle_terbakar")),
             "mode_uji": bool(s.get("mode_uji"))}
            for s in segs]), encoding="utf-8")
        qc = [sys.executable, "-X", "utf8", "-I", "-X", "utf8",
              SKILL / "review-qc" / "scripts" / "assembly_qc.py",
              "--file", final, "--detect", "--srt", srt,
              "--ass", ass, "--manifest", mpath, "--script", script,
              "--segments", seg_json, "--burnin-evidence",
              evidence, "--report",
              jalur.out / "assembly-qc-report.txt"]
        r = jalur.run(qc, wajib=False)
        print(r.stdout, end="")
        report["assembly_qc_exit"] = r.returncode
        if r.returncode != 0:
            raise Gagal(f"assembly_qc exit {r.returncode} "
                        "(laporan assembly-qc-report.txt)")
    except Gagal as e:
        report["gagal"] = str(e)
        (jalur.out / "assembly-report.json").write_text(
            json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")
        jalur.tulis_log()
        print(f"FAIL assemble_ep2: {e}")
        return e.kode
    (jalur.out / "assembly-report.json").write_text(
        json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")
    jalur.tulis_log()
    print(f"{'FINAL' if kind == 'FINAL' else kind} "
          f"{report['output_file']} sha256 "
          f"{report['output_sha256'][:12]} gain "
          f"{report['loudness']['gain_db_akhir']}dB qc PASS")
    return 0 if kind == "FINAL" else 3


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
