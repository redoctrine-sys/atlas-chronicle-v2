#!/usr/bin/env python3
"""Pre-assembly validator: refuse to start on a bad assembly manifest.

Step 2 of the procedure (SKILL.md; step 1 builds the manifest).
Checks, per creator/assembly-rules.md (Inputs and refusal, Rel five
inputs, FINAL/ANIMATIC gate):

- schema, FINAL format 1920x1080@24 (fps ep2+ terkunci 24
  [LOCKED Skipper 2026-12-28 07:03 "Kunci kelimanya sesuai
  saranmu" vonis 1], konstanta tunggal model_30s.FPS_KANONIK),
  lima vonis di manifest: jalur_renderer ep2+
  "render_frame_peta.py" (engine v1 riwayat/ep1 saja),
  subtitle_dibakar_di "07-assembly" (burn-in pemilik assembly
  07), segmen masuk 05 subtitle_terbakar:false kecuali
  mode_uji:true (pratinjau UJI), status_kunci mask TEST /
  banner UJI belum dikunci (klaim terkunci FAIL) — satu cek
  bersama model_30s.cek_lima_vonis, locked format file with complete
  subtitle style, font dir present with font files, output kind;
- locked script (--script) parsed by the ONE official parser
  (02-voice-over vo_manifest parse_naskah): script_sha256, per-line
  text, line order by listing and by onset, directed pauses
  (gap to next onset >= script jeda and >= pause_after_s; a mapped
  pause of 0 s against a directed jeda FAILs), tagged words
  (kata_aksen) carrying kata_ts, and the block list equalling the
  script headings (## PROLOG / ### Blok n segments, heading text and
  line membership) so blocks cannot be merged to skip a Rel;
- kata_ts per the 02 contract: entries {kata,i,mulai_s,selesai_s,
  ts_sumber}; ts_sumber is per word, never a line field. FINAL
  rejects estimated, empty/unknown ts_sumber, and missing kata_ts on
  a tagged line;
- VO binding (--vo-manifest or manifest vo_manifest, required for
  FINAL): per line berkas basename, sha256 of the WAV, teks_kanon,
  durasi_dtk and jeda_sesudah_rancang against the 02 manifest unit;
- Rel five inputs per block transition (first block exempt), or a
  segment whose render declaration proves the `rel_blok` opener at
  the block's onset (ep2+; one definition with 04/05),
  peta_jenis recorded (data-sheet/still opening = WARN [TEST
  pending Skipper], never a silent decision), timed fase inside the
  block's time span, silence fase 3.0 s / quote fase 7.0 s, silence
  fase never overlapping VO, quote fase text equalling a script
  [QUOTE ...] entry (a fake quote fase FAILs), burn_in:false only
  on a line whose interval overlaps that quote fase. The JN summary
  keeps its script membership as the last line of the finished block
  (01 template) while the destination block's rel_in.jn_line_id
  points back at it and its jn/gerak fase covers the JN interval —
  JN spoken over rail movement [LOCKED 2026-12-23] and heading
  equality hold at once; the destination onset is the transition
  start, at or before the JN onset. Sequential act-boundary markers
  (hening 3 s then quote 7 s) are judged per marker from the 02
  penanda_jeda_rinci, each sub-gap covered by its own fase in order,
  never as one 10 s silence;
- images present (JN rail line exempt), fallback_tier present and 0,
  potong_kata or written reason on multi-image lines, no duplicate
  image content (sha256) across line contexts, Rel still unique
  per block;
- audio: unknown audio keys FAIL; room_tone optional (silent WAV
  needs no licence, a real recording does); a bed
  (audio.bed, or audio.beds[] per act) required unless a written
  Gate 0 decision (audio.gate0_decision) says no bed; every used
  non-VO audio file (beds, room_tone, SFX cue files) and every SFX
  cue asset_id (sfx_cues.json id -> cues.json asset_id -> credits
  entry id, the 06 output contract) must have a credits entry;
- segments[] (jalur ep2+ paket 1 2026-12-28): manifest adalah
  input render tunggal; tiap segmen {id,file,sha256,width,height,
  fps,frames/durasi_s,onset_s,subtitle_bersih,deklarasi+
  deklarasi_sha256,status} divalidasi terhadap file+deklarasi
  05 (sha, 1920x1080@24 FINAL ep2+, onset berurutan tanpa celah,
  durasi gabungan = manifest, segmen dinyatakan bersih tapi
  deklarasi subtitle_terbakar ditolak, status TEST/UJI dan aset
  TEST/UJI yang tampil menolak FINAL saja — output
  ANIMATIC/UJI berlabel boleh [usulan rencana paket 1,
  keputusan Skipper tertunda, dicatat bukan dikunci]);
  sfx_cues.fps wajib == output.fps (24 ep2+), frame konsisten
  detik, id ada di cues.json, gain band -18..-14 dB (WARN);
  beds[] anchor/fade/volume + room_tone + vo_ref_lufs;
- upstream gates: FINAL runs every REQUIRED_GATES checker itself
  on inputs the manifest names (gate_inputs; cue_check from
  audio.cues) and writes <manifest>.gate-results.json; a hand-written
  gates[] is not evidence. Missing inputs or a checker that cannot
  run = "belum lengkap" (NOT MEASURED, exit 3), never PASS.
  ANIMATIC still reads gates[] as declared;
- credits gate judged by 06's own ledger_check.py in both shapes:
  the real ledger (credits-manifest/1 aset[]) directly, and the 06
  asset catalog (assets[] kind BGM/SFX) by converting the USED
  entries to ledger shape and running the same judge — no second,
  looser licence judge lives here. Catalog status must be exactly
  "verified-provenance" to become ledger "jelas" (e.g.
  "verified-provenance; ear verdict pending" and "verified-nothing"
  FAIL FINAL); attribution_required is never trusted, the licence
  itself decides via ledger_check; attribution placement is checked
  in code with --description + --credit-card (or audio.description /
  audio.credit_card), required for FINAL.

[LOCKED] rules FAIL; [TEST pending] items WARN and never hold the
gate. NOT MEASURED is never PASS.
Relative paths resolve against the manifest's directory.
audio.assets_dir names the folder ledger file= paths resolve under
(default: the credits manifest's directory).
Exit 0 pass, 1 validation failure (refuse, return to owner stage),
2 cannot run, 3 incomplete (NOT MEASURED items; gate not passed).
"""
import wave
import argparse, datetime, hashlib, importlib.util, json, math, pathlib, re
import subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve()
SKILL_ROOT = HERE.parents[4]  # skill/
sys.path.insert(0, str(HERE.parents[2] / "creator" / "scripts"))
from cue_rules import masalah_warna_subtitle, norm_text

REQUIRED_GATES = ("shotplan_check", "constraint_check", "state_check",
                  "sync_check", "layout_check", "effect_check",
                  "cue_check", "manifest_audit")
# Skrip pemeriksa tiap gate (relatif skill/) dan flag inputnya.
# shotplan_check dan cue_check punya argumen sendiri di perintah_gate.
GATE_SCRIPTS = {
    "shotplan_check": "04-shot-plan/story-and-shots/review-qc/scripts/shotplan_check.py",
    "constraint_check": "05-video-creator/motion/review-qc/scripts/constraint_check.py",
    "state_check": "05-video-creator/effects/review-qc/scripts/state_check.py",
    "sync_check": "05-video-creator/sync/review-qc/scripts/sync_check.py",
    "layout_check": "05-video-creator/scene/review-qc/scripts/layout_check.py",
    "effect_check": "05-video-creator/motion/review-qc/scripts/effect_check.py",
    "cue_check": "06-audio/bgm-sfx-creator/creator/scripts/cue_check.py",
    "manifest_audit": "08-qc/continuity-review/review-qc/scripts/manifest_audit.py",
}
GATE_FLAG = {"constraint_check": "--shots", "state_check": "--states",
             "sync_check": "--sync", "layout_check": "--rects",
             "effect_check": "--effects", "manifest_audit": "--manifest"}
GATE_INPUT_KEYS = (set(GATE_FLAG) | {"shotplan_check", "asset_manifest"})
GATE_TIMEOUT_S = 900
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4]
                       / "03-raw-asset/environment/creator/scripts"))
from model_30s import cek_format_subtitle  # noqa: E402
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4]
                       / "03-raw-asset" / "rel-timeline" / "creator"
                       / "scripts"))
import rel_blok  # noqa: E402  satu definisi pembuka blok 04/05/07
sys.path.insert(0, str(SKILL_ROOT / "02-voice-over" / "vo-production"
                       / "creator" / "scripts"))
import audio_vo  # noqa: E402  WAV/MP3 sumber VO, satu definisi 02/07

STYLE_KEYS = ("font", "font_size", "text_color", "plaque_color",
              "outline_px", "margin_lr_px", "margin_v_px", "alignment")
REL_FILES = ("background", "rel", "still", "map")
FASE_JENIS = {"gerak", "jn", "silence", "quote", "zoom", "dip"}
FASE_DUR = {"silence": 3.0, "quote": 7.0}
TS_SUMBER = {"asr", "listened", "estimated"}
AUDIO_KEYS = {"vo_ref_lufs", "bed", "beds", "sfx_cues", "cues",
              "room_tone", "room_tone_volume_db", "assets_dir",
              "credits_manifest", "gate0_decision", "description",
              "credit_card", "peta_suara", "katalog"}
TOL = 0.05


def _muat_model_30s():
    """Modul cek bersama lima vonis (environment model_30s.py,
    lane B): FPS_KANONIK + cek_lima_vonis satu definisi untuk
    gate 04/07/08 — jangan salin angka/logikanya di sini."""
    scripts = (SKILL_ROOT / "03-raw-asset" / "environment"
               / "creator" / "scripts")
    if str(scripts) not in sys.path:
        sys.path.insert(0, str(scripts))
    spec = importlib.util.spec_from_file_location(
        "model_30s_07", scripts / "model_30s.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


try:
    _MODEL_30S = _muat_model_30s()
    FPS_KANONIK = _MODEL_30S.FPS_KANONIK
    _SEG_W, _SEG_H = _MODEL_30S.UKURAN_FRAME
    _SFX_GAIN_BAND_DB = _MODEL_30S.SFX_GAIN_BAND_DB
    _STATUS_BLOKIR_FINAL = _MODEL_30S.STATUS_BLOKIR_FINAL
    _cek_lima_vonis = _MODEL_30S.cek_lima_vonis
except Exception:  # gagal tertutup, bukan lolos diam
    FPS_KANONIK = None
    _SEG_W, _SEG_H = 1920, 1080
    _SFX_GAIN_BAND_DB = (-18.0, -14.0)
    _STATUS_BLOKIR_FINAL = {"TEST", "UJI"}

    def _cek_lima_vonis(deklarasi, episode=2, mask_tampil=False,
                        banner_tampil=False):
        return ["model_30s.cek_lima_vonis tidak tersedia; lima "
                "vonis terkunci 2026-12-28 NOT MEASURED, manifest "
                "tidak lolos tanpa cek bersama"]


def masalah_lima_vonis(man):
    """Pesan FAIL lima vonis [LOCKED Skipper 2026-12-28 07:03]
    untuk assembly manifest, dinilai cek bersama
    model_30s.cek_lima_vonis. Deklarasi manifest: output.fps,
    jalur_renderer, subtitle_dibakar_di (atau
    subtitles.subtitle_dibakar_di), subtitle_terbakar +
    mode_uji segmen masuk 05 (top-level, dan per entri
    segments[]/segmen[] / images owner 05 yang
    menyatakannya), status_kunci{mask,banner} bila dinyatakan.
    episode int <2 = riwayat/ep1 (fps/jalur bebas vonis);
    tanpa episode int manifest ini dinilai ep2+."""
    man = man if isinstance(man, dict) else {}
    out = man.get("output") or {}
    subs = man.get("subtitles") or {}
    episode = man.get("episode")
    if not (isinstance(episode, int)
            and not isinstance(episode, bool)):
        episode = man.get("episode_nomor")
    episode = episode if isinstance(episode, int) and \
        not isinstance(episode, bool) else 2
    base = {
        "fps": out.get("fps"),
        "jalur_renderer": man.get("jalur_renderer",
                                  out.get("jalur_renderer")),
        "subtitle_dibakar_di": man.get(
            "subtitle_dibakar_di", subs.get("subtitle_dibakar_di")),
        "subtitle_terbakar": man.get("subtitle_terbakar"),
        "mode_uji": man.get("mode_uji"),
    }
    sk = man.get("status_kunci")
    if isinstance(sk, dict):
        if "mask" in sk:
            base["mask_status_kunci"] = sk["mask"]
        if "banner" in sk:
            base["banner_status_kunci"] = sk["banner"]
    pesan = list(_cek_lima_vonis(base, episode=episode))
    segmen = []
    for kunci in ("segments", "segmen"):
        if isinstance(man.get(kunci), list):
            segmen += [(str(e.get("id") or kunci), e)
                       for e in man[kunci] if isinstance(e, dict)]
    for act in man.get("acts", []) if isinstance(
            man.get("acts"), list) else []:
        for blok in (act.get("blocks", []) if isinstance(
                act, dict) else []):
            for line in (blok.get("lines", []) if isinstance(
                    blok, dict) else []):
                for img in (line.get("images", []) if isinstance(
                        line, dict) else []):
                    if isinstance(img, dict) and \
                            "subtitle_terbakar" in img:
                        segmen.append(
                            (str(line.get("id") or "image"), img))
    for nama, entri in segmen:
        if "subtitle_terbakar" not in entri and \
                "jalur_renderer" not in entri and \
                "fps" not in entri:
            continue
        dek = dict(base)
        for k in ("fps", "jalur_renderer", "subtitle_dibakar_di",
                  "subtitle_terbakar", "mode_uji"):
            if k in entri:
                dek[k] = entri[k]
        for m in _cek_lima_vonis(dek, episode=episode):
            if m not in pesan:
                pesan.append(f"segmen {nama}: {m}")
    return pesan


def ada_alegreya(folder):
    """True bila folder memuat font yang nama keluarganya Alegreya."""
    try:
        from PIL import ImageFont
    except ImportError:
        return False
    for p in folder.rglob("*"):
        if p.suffix.lower() in (".ttf", ".otf"):
            try:
                if ImageFont.truetype(str(p), 20).getname()[0] == "Alegreya":
                    return True
            except OSError:
                pass
    return False


def load_parse_naskah():
    """The one official script parser, owned by 02-voice-over."""
    path = (SKILL_ROOT / "02-voice-over" / "vo-production" / "creator"
            / "scripts" / "vo_manifest.py")
    spec = importlib.util.spec_from_file_location("vo_manifest_02", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.parse_naskah


def parse_locked_rows(script_path, napas_dtk=2.5):
    """Full 02 parser rows, in script order. Raises SystemExit."""
    return load_parse_naskah()(str(script_path), napas_dtk)


def napas_manifest(man, base, vo_rel=None):
    """Durasi [NAPAS] polos yang ditetapkan vo-manifest 02
    (napas_dtk.nilai). Penggaris waktunya milik 02; angka 2,5 dtk hanya
    warisan episode 1 dan dipakai bila manifest tidak menyebutnya."""
    rel = vo_rel or (man or {}).get("vo_manifest")
    if not rel:
        return 2.5
    p = pathlib.Path(rel)
    # vo_rel = argumen baris perintah; path manifest relatif ke manifest
    if not p.is_absolute() and not (vo_rel and p.exists()):
        p = pathlib.Path(base) / p
    try:
        n = json.loads(p.read_text(encoding="utf-8")).get("napas_dtk")
    except (OSError, ValueError, AttributeError):
        return 2.5
    n = n.get("nilai") if isinstance(n, dict) else n
    return float(n) if finite(n) and n > 0 else 2.5


def parse_locked_script(script_path, napas_dtk=2.5):
    """-> {id_baris: teks_kanon} (kept for assembly_qc)."""
    return {r["id_baris"]: r["teks_kanon"]
            for r in parse_locked_rows(script_path, napas_dtk)}


def script_segments(script_path, rows):
    """Block segments from script headings: ## PROLOG / ## EPILOG /
    ### Blok n start a segment; body stops at ## Lampiran. VO text,
    order and jeda still come from parse_naskah — this only reads
    headings and line codes to assign each parsed row to a segment,
    and cross-checks the code sequence against the parser rows.
    Returns (segments, error); segments None when the script carries
    no Blok headings (block/Rel mapping then NOT MEASURED)."""
    seg_head = re.compile(r"^##\s+(PROLOG|EPILOG)\b\s*(.*)$", re.I)
    blok_head = re.compile(r"^###\s+(Blok\s+\d+\b.*)$")
    code = re.compile(r"^[-*]\s+\*\*([A-Z]{1,4}\d+[a-z]*"
                      r"(?:[-·]\d+[a-z]*)?)\*\*")
    segments, seen_codes, current = [], [], None
    for raw in pathlib.Path(script_path).read_text(
            encoding="utf-8").splitlines():
        s = raw.strip()
        if re.match(r"^##\s+Lampiran", s):
            break
        m = blok_head.match(s)
        if m:
            current = {"heading": re.sub(r"\s+", " ", m.group(1)).strip(),
                       "line_ids": []}
            segments.append(current)
            continue
        m = seg_head.match(s)
        if m:
            current = {"heading": m.group(1).upper(), "line_ids": []}
            segments.append(current)
            continue
        m = code.match(s)
        if m:
            seen_codes.append(m.group(1))
            if current is None:
                current = {"heading": None, "line_ids": []}
                segments.append(current)
            current["line_ids"].append(m.group(1))
    if not any(s["heading"] and s["heading"].lower().startswith("blok")
               for s in segments):
        return None, None
    want = [r["id_baris"] for r in rows]
    if seen_codes != want:
        return None, (f"script heading scan codes {seen_codes} != "
                      f"02 parser rows {want}; block mapping cannot "
                      "be trusted")
    return [s for s in segments if s["line_ids"]], None


JN_AKHIR = re.compile(r"JN\d+[a-z]*")


def cakupan_naskah(man, segments, rows):
    """-> (segments, rows) yang wajib ada di manifest ini.

    Episode penuh = seluruh naskah. Klip satu atau beberapa blok
    (cakupan klip-uji/sebagian, bukan FINAL) dinilai penuh untuk blok
    yang disebutnya saja; baris yang hilang di dalam blok tetap FAIL.
    Blok pertama boleh hanya berisi JN penutup blok sebelumnya, karena
    JN itu diucapkan di atas pembuka blok sesudahnya.
    cakupan "blok" (FINAL blok, satu blok lengkap) disaring sama."""
    if man.get("cakupan") != "blok" and (
            man.get("cakupan") not in ("klip-uji", "sebagian")
            or (man.get("output") or {}).get("kind") == "FINAL") \
            or not segments:
        return segments, rows
    blok = [b for a in man.get("acts") or [] for b in a.get("blocks") or []]
    isi = {re.sub(r"\s+", " ", str(b.get("heading", ""))).strip():
           [x.get("id") for x in b.get("lines") or []] for b in blok}
    urut = list(isi)
    hasil = []
    for seg in segments:
        if seg["heading"] not in isi:
            continue
        ids = seg["line_ids"]
        if seg["heading"] == urut[0] and len(urut) > 1 \
                and isi[urut[0]] == ids[-1:] and JN_AKHIR.fullmatch(ids[-1]):
            ids = ids[-1:]
        hasil.append({"heading": seg["heading"], "line_ids": ids})
    mau = {i for seg in hasil for i in seg["line_ids"]}
    # JN penutup blok terakhir milik pembuka blok berikutnya; klip yang
    # berhenti sebelum pembuka itu boleh tidak memuatnya
    if hasil and JN_AKHIR.fullmatch(hasil[-1]["line_ids"][-1]) \
            and hasil[-1]["line_ids"][-1] not in isi[hasil[-1]["heading"]] \
            and len(hasil[-1]["line_ids"]) > 1:
        mau.discard(hasil[-1]["line_ids"][-1])
        hasil[-1] = dict(hasil[-1], line_ids=hasil[-1]["line_ids"][:-1])
    return hasil, [r for r in rows if r["id_baris"] in mau]


def script_quotes(rows):
    """Verbatim quote texts from [QUOTE ...] markers in the script."""
    out = []
    for r in rows:
        for m in re.finditer(r"\[QUOTE[^\]]*?[\"“]([^\"”]+)[\"”]\]",
                             r.get("penanda_jeda") or ""):
            out.append(m.group(1).strip())
    return out


def finite(x):
    return isinstance(x, (int, float)) and math.isfinite(x)


def sha256_file(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


# --- segments[] jalur ep2+ (paket 1 Lane C 2026-12-28) -------------
# Konstanta terpusat model_30s.py (UKURAN_FRAME/SFX_GAIN_BAND_DB/
# STATUS_BLOKIR_FINAL), dimuat di atas (dipindah integrasi paket 1
# 2026-12-28, TODO Lane C selesai); fallback hanya bila model_30s
# tidak terbaca, gate fps tetap FAIL di jalur itu.
SEG_W, SEG_H = _SEG_W, _SEG_H
SFX_GAIN_BAND_DB = _SFX_GAIN_BAND_DB
STATUS_BLOKIR_FINAL = _STATUS_BLOKIR_FINAL


def episode_nomor(man):
    """Nomor episode int dari episode/episode_nomor, else None."""
    for k in ("episode", "episode_nomor"):
        v = (man or {}).get(k)
        if isinstance(v, int) and not isinstance(v, bool):
            return v
    return None


def pembuka_rel_blok(man, base):
    """{blok: (onset_s, selesai_s)} segmen pembuka Rel Timeline yang terbukti dari
    deklarasi render 05 (rel_blok.py, satu definisi 04/05/07; R-25).
    Klaim di manifest saja tidak dihitung."""
    out = {}
    for seg in man.get("segments") or []:
        if not isinstance(seg, dict) or not seg.get("deklarasi") \
                or not finite(seg.get("onset_s")):
            continue
        q = pathlib.Path(seg["deklarasi"])
        try:
            dek = json.loads((q if q.is_absolute() else base / q)
                             .read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(dek, dict) and rel_blok.urutan_sah(
                dek.get("urutan_blok")) and dek.get("blok"):
            mulai = float(seg["onset_s"])
            out[_kunci_blok(dek["blok"])] = (
                mulai, mulai + float(seg.get("durasi_s") or 0.0))
    return out


def fase_jeda_segmen(man, base):
    """[{jenis,start,end,quote}] hening/kutipan yang terbukti dari
    deklarasi render kartu quote 05 (detik episode)."""
    out = []
    for seg in man.get("segments") or []:
        if not isinstance(seg, dict) or not seg.get("deklarasi") \
                or not finite(seg.get("onset_s")):
            continue
        q = pathlib.Path(seg["deklarasi"])
        try:
            dek = json.loads((q if q.is_absolute() else base / q)
                             .read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for f in (dek.get("fase_jeda") or []) \
                if isinstance(dek, dict) else []:
            out.append({"jenis": f["jenis"], "quote": f.get("quote"),
                        "start": seg["onset_s"] + f["mulai_detik"],
                        "end": seg["onset_s"] + f["selesai_detik"]})
    return out


def memuat_still_ai(man, base):
    """True bila ada segmen still atau pembuka blok (still generatif)
    menurut deklarasi render 05."""
    for seg in man.get("segments") or []:
        if not isinstance(seg, dict) or not seg.get("deklarasi"):
            continue
        q = pathlib.Path(seg["deklarasi"])
        try:
            dek = json.loads((q if q.is_absolute() else base / q)
                             .read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(dek, dict) and (dek.get("mode_still") or dek.get("mode_data")
                                      or dek.get("urutan_blok")):
            return True
    return False


def cek_label_ai(man, base, placement):
    """Label AI ada di kartu kredit dan deskripsi (keputusan Skipper
    2026-12-29 10:37 WIB: tidak digambar di frame)."""
    if not (placement and placement[0]) \
            or not memuat_still_ai(man, base):
        return []
    return ["%s tidak menyebut gambar AI: tulis kalimat berisi kata "
            "'AI' (label AI hanya di kredit dan deskripsi)" % nama
            for nama, p in zip(("description", "credit_card"), placement)
            if not re.search(r"\bAI\b", pathlib.Path(p).read_text(
                encoding="utf-8"))]


def masalah_blok_final(man, segments):
    """cakupan "blok" [Skipper 2027-01-01]: FINAL satu blok naskah yang
    lengkap. Selain blok itu hanya boleh ada JN penutup blok sebelumnya
    (diucapkan di atas pembukanya). -> daftar masalah."""
    masalah = []
    if (man.get("output") or {}).get("kind") != "FINAL":
        masalah.append('cakupan "blok" hanya untuk output.kind FINAL '
                       '(klip uji pakai "klip-uji")')
    rapi = lambda h: re.sub(r"\s+", " ", str(h)).strip()
    urut = [s["heading"] for s in segments]
    blok = [(rapi(b.get("heading", "")),
             [x.get("id") for x in b.get("lines") or []])
            for a in man.get("acts") or [] for b in a.get("blocks") or []]
    asing = [h for h, _ in blok if h not in urut]
    if asing:
        return masalah + [f'cakupan "blok": judul tidak ada di naskah {asing}']
    if len(blok) == 2:
        i = urut.index(blok[1][0])
        jn = segments[i - 1]["line_ids"][-1]
        if i and blok[0] == (urut[i - 1], [jn]) and JN_AKHIR.fullmatch(jn):
            blok = blok[1:]
    if len(blok) != 1:
        masalah.append(f'cakupan "blok" harus tepat satu blok naskah, '
                       f'manifest memuat {[h for h, _ in blok]}')
    elif blok[0][0] == urut[-1] \
            and blok[0][1] != segments[-1]["line_ids"]:
        masalah.append('cakupan "blok": blok penutup naskah wajib memuat '
                       'semua barisnya')
    return masalah


def _kunci_blok(b):
    n = rel_blok.nomor_blok(b)
    return str(b).strip().lower() if n is None else n


def masalah_segments(man, base, want_final):
    """Validasi segments[] manifest ep2+ terhadap file+deklarasi.

    Returns (fails, warns, info) — info: {durasi_total_s, ids}.
    Segmen masuk 05 wajib bersih subtitle (vonis 3); deklarasi
    05 adalah bukti, klaim subtitle_bersih di manifest yang
    bertentangan dengan deklarasi FAIL. Status TEST/UJI (segmen
    atau aset yang tampil) menolak FINAL saja; ANIMATIC/UJI
    berlabel boleh [usulan rencana paket 1, keputusan Skipper
    tertunda — dicatat, bukan dikunci]."""
    fails, warns = [], []
    segs = man.get("segments")
    ep = episode_nomor(man)
    if segs is None:
        if want_final and ep is not None and ep >= 2:
            fails.append("segments[] missing (manifest ep2+ FINAL "
                         "adalah input render tunggal; segmen "
                         "renderer wajib dideklarasikan)")
        return fails, warns, {}
    if not isinstance(segs, list) or not segs:
        return ["segments[] must be a non-empty list"], warns, {}

    def resolve(rel):
        q = pathlib.Path(rel)
        return q if q.is_absolute() else base / q

    out = man.get("output") or {}
    fps_out = out.get("fps")
    ids, total, cursor = [], 0.0, None
    for i, seg in enumerate(segs):
        tag = f"segments[{i}]"
        if not isinstance(seg, dict):
            fails.append(f"{tag}: not an object")
            continue
        sid = seg.get("id")
        if not sid:
            fails.append(f"{tag}: id missing")
        elif sid in ids:
            fails.append(f"{tag}: duplicate segment id {sid!r}")
        ids.append(sid)
        tag = f"segment {sid or i}"
        for k in ("file", "sha256", "width", "height", "fps",
                  "onset_s", "status"):
            if seg.get(k) is None:
                fails.append(f"{tag}: {k} missing (skema segments[] "
                             "paket 1)")
        if not finite(seg.get("frames")) and \
                not finite(seg.get("durasi_s")):
            fails.append(f"{tag}: frames/durasi_s missing")
        dur = None
        if finite(seg.get("frames")) and finite(seg.get("fps")) \
                and seg["fps"]:
            dur = float(seg["frames"]) / float(seg["fps"])
            if finite(seg.get("durasi_s")) and \
                    abs(dur - float(seg["durasi_s"])) > TOL:
                fails.append(f"{tag}: frames/fps {dur:.3f}s != "
                             f"durasi_s {seg['durasi_s']}")
        elif finite(seg.get("durasi_s")):
            dur = float(seg["durasi_s"])
        if dur is not None and dur <= 0:
            fails.append(f"{tag}: durasi {dur} <= 0")
            dur = None
        onset = seg.get("onset_s")
        if finite(onset):
            if cursor is None:
                if abs(float(onset)) > TOL:
                    fails.append(f"{tag}: onset_s {onset} != 0 "
                                 "(segmen pertama mulai 0)")
            elif abs(float(onset) - cursor) > TOL:
                fails.append(f"{tag}: onset_s {onset} != ujung "
                             f"segmen sebelumnya {cursor:.3f} "
                             "(celah/tumpang tindih segmen)")
            if dur is not None:
                cursor = float(onset) + dur
                total += dur
        # format: FINAL ep2+ 1920x1080@24; ANIMATIC/UJI tetap
        # dinilai terhadap output manifest (tidak diturunkan diam)
        if want_final and ep is not None and ep >= 2:
            if (seg.get("width"), seg.get("height")) != (SEG_W, SEG_H):
                fails.append(f"{tag}: {seg.get('width')}x"
                             f"{seg.get('height')} != 1920x1080 "
                             "FINAL ep2+")
            if seg.get("fps") != FPS_KANONIK:
                fails.append(f"{tag}: fps {seg.get('fps')!r} != "
                             f"{FPS_KANONIK} (fps ep2+ terkunci 24 "
                             "vonis 1; segmen 30fps ditolak)")
        elif finite(fps_out) and seg.get("fps") != fps_out:
            fails.append(f"{tag}: fps {seg.get('fps')!r} != "
                         f"output.fps {fps_out!r}")
        if seg.get("file"):
            f = resolve(seg["file"])
            if not f.exists():
                fails.append(f"{tag}: file not found: {seg['file']}")
            elif seg.get("sha256") and \
                    sha256_file(f) != str(seg["sha256"]).lower():
                fails.append(f"{tag}: sha256 != file (segmen "
                             "diganti/basi)")
        # subtitle bersih: klaim manifest vs deklarasi 05
        bersih = seg.get("subtitle_bersih")
        terbakar = seg.get("subtitle_terbakar")
        if bersih is None and terbakar is None:
            fails.append(f"{tag}: subtitle_bersih/subtitle_terbakar "
                         "missing (segmen 05 wajib dinyatakan "
                         "bersih, vonis 3)")
        if bersih is not None and terbakar is not None and \
                bool(bersih) == bool(terbakar):
            fails.append(f"{tag}: subtitle_bersih {bersih!r} "
                         f"bertentangan subtitle_terbakar "
                         f"{terbakar!r}")
        klaim_bersih = bersih is True or terbakar is False
        dek = None
        if seg.get("deklarasi"):
            dpath = resolve(seg["deklarasi"])
            if not dpath.exists():
                fails.append(f"{tag}: deklarasi not found: "
                             f"{seg['deklarasi']}")
            else:
                if seg.get("deklarasi_sha256") and sha256_file(
                        dpath) != str(
                        seg["deklarasi_sha256"]).lower():
                    fails.append(f"{tag}: deklarasi_sha256 != file")
                elif want_final and not seg.get("deklarasi_sha256"):
                    fails.append(f"{tag}: deklarasi_sha256 missing (deklarasi "
                                 "tidak terverifikasi, tidak lolos FINAL)")
                try:
                    dek = json.loads(dpath.read_text(encoding="utf-8"))
                except Exception as e:
                    fails.append(f"{tag}: deklarasi unreadable: {e}")
        elif want_final or klaim_bersih:
            fails.append(f"{tag}: deklarasi 05 missing (klaim "
                         "bersih/FINAL tanpa bukti deklarasi)")
        if want_final and (seg.get("mode_uji") is True or (
                isinstance(dek, dict) and dek.get("mode_uji") is True)):
            fails.append(f"{tag}: mode_uji di FINAL (bahan UJI tidak "
                         "pernah FINAL)")
        if isinstance(dek, dict):
            if klaim_bersih and dek.get("subtitle_terbakar") is True:
                fails.append(f"{tag}: dinyatakan bersih subtitle "
                             "tapi deklarasi 05 subtitle_terbakar:"
                             "true (burn-in pemilik 07, vonis 3)")
            if dek.get("subtitle_terbakar") is True and \
                    seg.get("mode_uji") is not True and \
                    dek.get("mode_uji") is not True:
                fails.append(f"{tag}: segmen ber-subtitle tanpa "
                             "mode_uji (hanya pratinjau UJI "
                             "eksplisit)")
            for c in dek.get("cue_sfx") or []:
                if not isinstance(c, dict) or not finite(
                        c.get("detik")) or not c.get("jenis"):
                    fails.append(f"{tag}: cue_sfx deklarasi "
                                 f"{{detik,jenis,momen}} rusak: {c!r}")
        # status TEST/UJI blokir FINAL saja (usulan, tertunda)
        status = str(seg.get("status") or "").upper()
        aset = seg.get("status_aset") or {}
        tampil = []
        if status in STATUS_BLOKIR_FINAL:
            tampil.append(f"status segmen {status}")
        if isinstance(dek, dict):  # status diperiksa ulang ke deklarasi 05
            s_dek = str(dek.get("status") or "").upper()
            if s_dek in STATUS_BLOKIR_FINAL and s_dek != status:
                tampil.append(f"status deklarasi {s_dek}")
            if isinstance(aset, dict) and isinstance(
                    dek.get("status_aset"), dict):
                aset = dict(aset, **{
                    k: v for k, v in dek["status_aset"].items()
                    if str(v).upper() in STATUS_BLOKIR_FINAL})
        if isinstance(aset, dict):
            for nama, nilai in aset.items():
                if str(nilai).upper() in STATUS_BLOKIR_FINAL:
                    tampil.append(f"aset {nama} {nilai}")
        if tampil and want_final:
            fails.append(f"{tag}: {', '.join(tampil)} di FINAL "
                         "(aset TEST/UJI blokir FINAL saja; "
                         "output ANIMATIC/UJI berlabel boleh "
                         "[usulan paket 1, keputusan Skipper "
                         "tertunda])")
        elif tampil:
            warns.append(f"{tag}: {', '.join(tampil)} — output "
                         "wajib berlabel ANIMATIC/UJI, bukan FINAL "
                         "[usulan paket 1, tertunda]")
    # durasi gabungan = manifest (output.durasi_s bila dinyatakan,
    # else ujung baris terakhir tidak boleh melewati segmen)
    if finite(out.get("durasi_s")) and total and \
            abs(total - float(out["durasi_s"])) > TOL:
        fails.append(f"segments durasi gabungan {total:.3f}s != "
                     f"output.durasi_s {out['durasi_s']}")
    return fails, warns, {"durasi_total_s": total, "ids": ids}


def wav_senyap(path):
    """True hanya bila berkas WAV PCM yang semua sampelnya nol. Berkas
    lain (tak terbaca, bukan WAV PCM) dianggap rekaman berisi."""
    try:
        with wave.open(str(path), "rb") as w:
            nol = 0x80 if w.getsampwidth() == 1 else 0
            while True:
                data = w.readframes(65536)
                if not data:
                    return True
                if data.count(nol) != len(data):
                    return False
    except (OSError, EOFError, wave.Error):
        return False


def audio_used(man, base):
    """Used non-VO audio from the manifest audio object.

    Returns dict(used_files=[(label, relpath)], used_ids=[asset_id],
    problems=[msg] always-FAIL, final_problems=[msg] FAIL only for
    FINAL, warns=[msg]). Shared with assembly_qc so the package gate
    and the technical QC judge the same used set."""
    audio = man.get("audio", {}) or {}
    used_files, used_ids = [], []
    problems, final_problems, warns = [], [], []

    def resolve(rel):
        p = pathlib.Path(rel)
        return p if p.is_absolute() else base / p

    for k in sorted(set(audio) - AUDIO_KEYS):
        problems.append(f"audio.{k} is not a known audio key "
                        f"{sorted(AUDIO_KEYS)}; unknown keys are "
                        "never silently ignored")
    if "room_tone_volume_db" in audio and not finite(
            audio["room_tone_volume_db"]):
        problems.append("audio.room_tone_volume_db non-finite")
    if "vo_ref_lufs" in audio and not finite(audio["vo_ref_lufs"]):
        problems.append("audio.vo_ref_lufs non-finite (gain satu "
                        "episode = -16 - vo_ref_lufs)")
    gate0 = audio.get("gate0_decision")
    gate0_ok = isinstance(gate0, str) and len(gate0.strip()) >= 10
    if gate0 is not None and not gate0_ok:
        problems.append("audio.gate0_decision must be a written "
                        "decision (text), not an empty marker")
    act_ids = [a.get("id") for a in man.get("acts", [])]
    bed, beds = audio.get("bed"), audio.get("beds")
    if bed and beds:
        problems.append("audio.bed and audio.beds[] both present; "
                        "one bed schema only")
    if beds is not None:
        if not isinstance(beds, list) or not beds:
            problems.append("audio.beds must be a non-empty list of "
                            "{act, file} (music is placed per act)")
        else:
            covered = []
            for i, b in enumerate(beds):
                if not isinstance(b, dict) or not b.get("file"):
                    problems.append(f"audio.beds[{i}] lacks file: {b!r}")
                    continue
                for k in ("mulai_s", "selesai_s", "fade_in_s",
                          "fade_out_s", "volume_db"):
                    if k in b and not finite(b[k]):
                        problems.append(f"audio.beds[{i}].{k} "
                                        "non-finite")
                if finite(b.get("mulai_s")) and finite(
                        b.get("selesai_s")) and \
                        b["selesai_s"] <= b["mulai_s"]:
                    problems.append(f"audio.beds[{i}] selesai_s <= "
                                    "mulai_s")
                covered.append(b.get("act"))
                used_files.append((f"beds[{i}]", b["file"]))
            missing = [a for a in act_ids if a not in covered]
            if missing:
                problems.append(f"audio.beds[] has no bed for act(s) "
                                f"{missing} (music placed per act)")
            extra = [c for c in covered if c not in act_ids]
            if extra:
                problems.append(f"audio.beds[] names unknown act(s) "
                                f"{extra}")
    elif bed:
        bed_file = bed.get("file") if isinstance(bed, dict) else bed
        if not bed_file:
            problems.append("audio.bed object lacks file")
        else:
            used_files.append(("bed", bed_file))
    if audio.get("peta_suara"):  # ikut dicampur walau ada bed/beds
        # musik per emosi adegan (campur_suara.py) [TEST 2026-12-29]
        try:
            peta = json.loads(resolve(audio["peta_suara"]).read_text(
                encoding="utf-8"))
            kat = {e["id"]: e for e in json.loads(resolve(
                audio["katalog"]).read_text(encoding="utf-8"))["assets"]}
            if not peta.get("musik") and len(str(
                    peta.get("tanpa_musik", "")).strip()) < 10:
                problems.append("peta_suara tidak punya musik dan tidak "
                                "menulis alasan tanpa_musik")
            if peta.get("ruang") == "sintetis-uji":
                final_problems.append("peta_suara memakai ruang sintetis; "
                                      "FINAL butuh rekaman berlisensi")
            dekat = [str(c.get("id")) for c in peta.get("musik", [])
                     if min(float(c.get("bawah_vo_lu", 13)),
                            float(c.get("min_lu", 10))) < 10]
            if dekat:
                final_problems.append(
                    "peta_suara musik %s kurang dari 10 LU di bawah VO "
                    "(06 audio-rules, VO protection)" % ", ".join(dekat))
            for bag in ("musik", "ambience", "sfx"):
                for c in peta.get(bag, []):
                    e = kat.get(c.get("aset"))
                    if e is None:
                        problems.append(f"peta_suara {c.get('id')}: aset "
                                        f"{c.get('aset')!r} tidak ada di "
                                        "katalog")
                        continue
                    folder = resolve(audio.get("assets_dir") or ".")
                    q = folder / e["local_file"]
                    if not q.exists():
                        q = folder / pathlib.Path(e["local_file"]).name
                    used_files.append((f"peta_suara {c['id']}", str(q)))
        except (OSError, KeyError, ValueError, TypeError) as e:
            problems.append(f"audio.peta_suara/katalog tidak terbaca: {e}")
    elif beds is None and not bed and not gate0_ok:
        problems.append("no audio bed (audio.bed / audio.beds[]) and "
                        "no written Gate 0 decision; bed is required "
                        "or its absence is decided in writing")
    # room tone opsional [Skipper 2027-01-01]; placeholder senyap tidak
    # butuh entri lisensi, rekaman ruang asli tetap butuh
    ruang = audio.get("room_tone")
    if ruang and not wav_senyap(resolve(ruang)):
        used_files.append(("room_tone", ruang))
    elif ruang and not resolve(ruang).exists():
        problems.append(f"audio room_tone not found: {ruang}")
    for label, rel in used_files:
        if not resolve(rel).exists():
            problems.append(f"audio {label} not found: {rel}")

    # SFX: sfx_cues.json placements -> cues.json asset_id -> credits id
    cues_by_id = {}
    if audio.get("cues"):
        if not resolve(audio["cues"]).exists():
            problems.append(f"audio.cues not found: {audio['cues']}")
        else:
            try:
                cues = json.loads(resolve(audio["cues"]).read_text(encoding="utf-8"))
                for c in cues if isinstance(cues, list) else []:
                    if isinstance(c, dict) and c.get("id"):
                        cues_by_id[c["id"]] = c
                if not cues_by_id:
                    problems.append("audio.cues holds no cue objects "
                                    "with id (05 cues.json shape)")
            except Exception as e:
                problems.append(f"audio.cues unreadable: {e}")
    if audio.get("sfx_cues"):
        if not resolve(audio["sfx_cues"]).exists():
            problems.append(f"audio.sfx_cues not found: "
                            f"{audio['sfx_cues']}")
        else:
            sfx_fps = None
            try:
                data = json.loads(resolve(audio["sfx_cues"]).read_text(encoding="utf-8"))
                placements = data.get("cues") if isinstance(data, dict) \
                    else data
                if isinstance(data, dict):
                    sfx_fps = data.get("fps")
                if not isinstance(placements, list):
                    raise ValueError("no cues list")
            except Exception as e:
                problems.append(f"audio.sfx_cues unreadable: {e}")
                placements = []
            out_fps = (man.get("output") or {}).get("fps")
            if sfx_fps is None:
                problems.append("sfx_cues.fps missing (wajib == "
                                "manifest fps; ep2+ 24 vonis 1)")
            elif finite(out_fps) and sfx_fps != out_fps:
                problems.append(f"sfx_cues.fps {sfx_fps!r} != "
                                f"manifest fps {out_fps!r} "
                                "(sfx_cues fps30 ditolak ep2+)")
            seen_cue = set()
            for c in placements:
                if not isinstance(c, dict) or not c.get("id"):
                    final_problems.append(
                        f"sfx_cues entry without id: {c!r} (cue ids "
                        "are kept unchanged from cues.json)")
                    continue
                cid = c["id"]
                if cid in seen_cue:
                    problems.append(f"sfx_cues cue {cid} duplicated")
                seen_cue.add(cid)
                cue = cues_by_id.get(c.get("cue_id") or cid)
                if audio.get("cues") and cue is None:
                    problems.append(
                        f"sfx cue {cid} is not in cues.json (cue "
                        "asing ditolak; id tidak berubah dari "
                        "cues.json 06)")
                if finite(c.get("frame")) and finite(c.get("detik")) \
                        and finite(sfx_fps) and sfx_fps and abs(
                        c["frame"] / sfx_fps - c["detik"]) > \
                        0.5 / sfx_fps + 1e-9:
                    problems.append(
                        f"sfx cue {cid}: frame {c['frame']} @{sfx_fps} "
                        f"!= detik {c['detik']} (frame konsisten "
                        "detik)")
                if finite(c.get("gain_db")) and not (
                        SFX_GAIN_BAND_DB[0] <= c["gain_db"]
                        <= SFX_GAIN_BAND_DB[1]):
                    warns.append(
                        f"sfx cue {cid}: gain_db {c['gain_db']} di "
                        f"luar band {SFX_GAIN_BAND_DB} "
                        "(assembly-rules: manifest warning)")
                asset_id = c.get("asset_id") or \
                    (cue or {}).get("asset_id")
                if c.get("asset_id") and (cue or {}).get("asset_id") \
                        and c["asset_id"] != cue["asset_id"]:
                    problems.append(
                        f"sfx cue {cid}: asset_id {c['asset_id']!r} != "
                        f"cues.json asset_id {cue['asset_id']!r}")
                cue_file = c.get("file") or c.get("path")
                if cue_file:
                    used_files.append((f"sfx cue {cid}", cue_file))
                    if not resolve(cue_file).exists():
                        problems.append(f"sfx cue {cid} file not "
                                        f"found: {cue_file}")
                if asset_id:
                    used_ids.append(asset_id)
                elif not cue_file:
                    final_problems.append(
                        f"sfx cue {cid} has no asset_id link "
                        "(sfx_cues -> cues.json asset_id -> credits "
                        "entry) and no file; every SFX asset needs "
                        "a verified ledger entry [LOCKED 2026-12-12]")
                if cue is not None and cue.get("empty_reason") \
                        and not asset_id:
                    final_problems.append(
                        f"sfx cue {cid} asset not chosen yet "
                        f"({cue['empty_reason']!r}); a placeholder "
                        "never ships FINAL")
    elif not gate0_ok:
        warns.append("no sfx_cues and no Gate 0 decision recorded; "
                     "sfx_cues scope is [TEST pending Skipper] and "
                     "does not hold this gate, but the absence is "
                     "recorded, never silent")
    return {"used_files": used_files, "used_ids": used_ids,
            "problems": problems, "final_problems": final_problems,
            "warns": warns}


def perintah_gate(nama, man, base, args):
    """Susun perintah satu gate dari input yang disebut manifest.

    Returns (daftar [(argv, [file input])], daftar kekurangan). Ada
    kekurangan = gate belum lengkap, tidak dijalankan."""
    kurang, inputs = [], man.get("gate_inputs")
    inputs = inputs if isinstance(inputs, dict) else {}
    audio = man.get("audio") or {}

    def berkas(label, rel):
        if not isinstance(rel, str) or not rel.strip():
            kurang.append(f"{label} tidak disebut")
            return None
        p = pathlib.Path(rel)
        if not p.is_absolute():
            p = base / p
        if not p.is_file():
            kurang.append(f"{label} tidak ada: {rel}")
            return None
        return p.resolve()

    def daftar(key):
        v = inputs.get(key)
        v = v if isinstance(v, list) else [v]
        return [berkas(f"gate_inputs.{key}", x) for x in v or [None]]

    def cli(label, rel):
        # path dari baris perintah: relatif cwd dulu, lalu manifest
        if rel and pathlib.Path(rel).is_file():
            return pathlib.Path(rel).resolve()
        return berkas(label, rel)

    skrip = SKILL_ROOT / GATE_SCRIPTS[nama]
    if not skrip.is_file():
        kurang.append(f"skrip pemeriksa tidak ada: {GATE_SCRIPTS[nama]}")
    head = [sys.executable, "-X", "utf8", "-I", str(skrip)]
    vo_rel = args.vo_manifest or man.get("vo_manifest")
    runs = []
    if nama == "shotplan_check":
        plans = daftar(nama)
        assets = daftar("asset_manifest")
        script = cli("--script (naskah terkunci)", args.script)
        vo = cli("vo_manifest", vo_rel)
        if not kurang:
            for plan in plans:
                argv = head + ["--manifest", str(plan), "--stage", "render",
                               "--script", str(script),
                               "--vo-manifest", str(vo)]
                for x in assets:
                    argv += ["--asset-manifest", str(x)]
                for x in plans:
                    if x != plan:
                        argv += ["--plan-lain", str(x)]
                runs.append((argv, [plan, script, vo, *assets]))
    elif nama == "cue_check":
        cues = berkas("audio.cues", audio.get("cues"))
        vo = cli("vo_manifest", vo_rel)
        ledger = berkas("audio.credits_manifest",
                        audio.get("credits_manifest"))
        onsets = (berkas("audio.sfx_cues", audio["sfx_cues"])
                  if audio.get("sfx_cues") else None)
        if not kurang:
            argv = head + ["--cues", str(cues), "--vo-manifest", str(vo),
                           "--episode",
                           "1" if episode_nomor(man) == 1 else "2"]
            files = [cues, vo, ledger]
            if onsets:
                argv += ["--onsets", str(onsets)]
                files.append(onsets)
            try:
                isi = json.loads(ledger.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                kurang.append("audio.credits_manifest tidak terbaca")
            else:
                # cue_check hanya membaca bentuk ledger aset[]; bentuk
                # katalog asset_id-nya dinilai check_credits di sini
                if isinstance(isi, dict) and "aset" in isi:
                    argv += ["--manifest", str(ledger)]
                runs.append((argv, files))
    else:
        files = daftar(nama)
        script = (cli("--script (naskah terkunci)", args.script)
                  if nama == "manifest_audit" else None)
        if not kurang:
            for f in files:
                argv = head + [GATE_FLAG[nama], str(f)]
                if script:
                    argv += ["--script", str(script)]
                runs.append((argv, [f, script] if script else [f]))
    return runs, kurang


HILANG = re.compile(r"FAIL (\S+): locked script line missing from manifest")


def hanya_luar_blok(man, args, keluaran):
    """True bila satu-satunya FAIL manifest_audit adalah baris naskah di
    luar blok ini (dan tidak ada yang NOT MEASURED)."""
    baris = keluaran.splitlines()
    gagal = [HILANG.match(x) for x in baris if x.startswith("FAIL ")]
    if not gagal or not all(gagal) or not any(
            x.startswith("summary:") and x.endswith(", 0 NOT MEASURED")
            for x in baris):
        return False
    dalam = {x.get("id") for a in man.get("acts") or []
             for b in a.get("blocks") or [] for x in b.get("lines") or []}
    return not any(m.group(1) in dalam for m in gagal)


def jalankan_gate(man, base, args):
    """Jalankan semua REQUIRED_GATES; hasil PASS | FAIL | BELUM LENGKAP.

    PASS hanya bila setiap jalan exit 0; exit 1 = FAIL; exit lain
    (2 tak bisa jalan/HELD, 3 NOT MEASURED, timeout) = BELUM LENGKAP."""
    hasil = []
    for nama in REQUIRED_GATES:
        runs, kurang = perintah_gate(nama, man, base, args)
        jalan, kode = [], []
        for argv, files in runs:
            try:
                r = subprocess.run(argv, capture_output=True, text=True,
                                   encoding="utf-8", errors="replace",
                                   timeout=GATE_TIMEOUT_S)
                rc, out = r.returncode, (r.stdout + r.stderr).strip()
            except (OSError, subprocess.TimeoutExpired) as e:
                rc, out = 2, str(e)
            if rc == 1 and nama == "manifest_audit" \
                    and man.get("cakupan") == "blok" \
                    and hanya_luar_blok(man, args, out):
                rc = 0
            kode.append(rc)
            jalan.append({"perintah": argv, "exit": rc, "keluaran": out,
                          "input": {str(f): sha256_file(f) for f in files}})
        if 1 in kode:
            status = "FAIL"
        elif kurang or not kode or any(kode):
            status = "BELUM LENGKAP"
        else:
            status = "PASS"
        alasan = "; ".join(kurang) or "; ".join(
            f"exit {j['exit']}: " + " | ".join(j["keluaran"].splitlines()[-3:])
            for j in jalan if j["exit"] != 0)
        hasil.append({"nama": nama, "hasil": status, "alasan": alasan,
                      "jalan": jalan})
    return hasil


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--script", help="locked script file")
    ap.add_argument("--vo-manifest",
                    help="02 vo-manifest.json (required for FINAL)")
    ap.add_argument("--description",
                    help="description text file (attribution placement)")
    ap.add_argument("--credit-card",
                    help="closing credit card text file (placement)")
    ap.add_argument("--final", action="store_true",
                    help="enforce FINAL credits completeness")
    a = ap.parse_args()
    mpath = pathlib.Path(a.manifest)
    try:
        man = json.loads(mpath.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"cannot run: manifest unreadable: {e}")
        return 2
    base = mpath.resolve().parent
    fails, warns, not_measured = [], [], []

    def fail(msg):
        fails.append(msg)
        print("FAIL", msg)

    def warn(msg):
        warns.append(msg)
        print("WARN", msg)

    def nm(msg):
        if msg not in not_measured:
            not_measured.append(msg)
            print("NOT MEASURED", msg)

    def resolve(rel):
        p = pathlib.Path(rel)
        return p if p.is_absolute() else base / p

    def exists(rel):
        return resolve(rel).exists()

    if man.get("schema") != "assembly-manifest/1":
        fail(f"schema {man.get('schema')!r} != assembly-manifest/1")
    out = man.get("output", {})
    kind = out.get("kind")
    if kind not in ("FINAL", "ANIMATIC"):
        fail(f"output.kind {kind!r} must be FINAL or ANIMATIC")
    for k in ("width", "height", "fps"):
        if not finite(out.get(k)) or not out.get(k):
            fail(f"output.{k} missing or non-finite")
    want_final = a.final or kind == "FINAL"
    if want_final and (out.get("width"), out.get("height")) != (1920, 1080):
        fail(f"FINAL output {out.get('width')}x{out.get('height')} != "
             "1920x1080 (ep2+ final native 1080p; 1280x720 "
             "is ep1; UJI is also 1920x1080)")
    if want_final and out.get("fps") != FPS_KANONIK:
        fail(f"FINAL fps {out.get('fps')!r} != {FPS_KANONIK} "
             "(fps ep2+ terkunci 24, model_30s.FPS_KANONIK "
             "[LOCKED Skipper 2026-12-28 07:03 vonis 1])")
    for masalah in masalah_lima_vonis(man):
        fail(f"lima_vonis: {masalah}")
    _seg_fails, _seg_warns, _seg_info = masalah_segments(
        man, base, want_final)
    for masalah in _seg_fails:
        fail(masalah)
    for masalah in _seg_warns:
        warn(masalah)
    if not man.get("format_file"):
        fail("format_file missing (locked format owns plaque geometry)")
    elif not exists(man["format_file"]):
        fail(f"format_file not found: {man['format_file']}")
    else:
        try:
            fmt = json.loads(resolve(man["format_file"]).read_text(encoding="utf-8"))
            style = fmt.get("subtitles", {})
            missing = [k for k in STYLE_KEYS if k not in style]
            if missing:
                fail(f"format subtitles style missing {missing}")
            for masalah in masalah_warna_subtitle(style):
                fail(f"subtitle {masalah}")
            if not missing and want_final and (
                    style.get("font") != "Alegreya"
                    or cek_format_subtitle(style.get("font_size"))):
                fail(f"subtitle style {style.get('font')!r} Fontsize "
                     f"{style.get('font_size')!r} != Alegreya 28 px = "
                     "Fontsize 41 [LOCKED ep2 plaque, ukuran vonis "
                     "Skipper 2026-12-28 13:27]")
        except Exception as e:
            fail(f"format_file unreadable: {e}")
    if not man.get("font_dir"):
        fail("font_dir missing (missing font = stop, no system fallback)")
    elif not exists(man["font_dir"]):
        fail(f"font_dir not found: {man['font_dir']}")
    elif not any(p.suffix.lower() in (".ttf", ".otf")
                 for p in resolve(man["font_dir"]).rglob("*")
                 if p.is_file()):
        fail(f"font_dir {man['font_dir']} holds no .ttf/.otf font file")
    elif want_final and not ada_alegreya(resolve(man["font_dir"])):
        fail(f"font_dir {man['font_dir']}: tidak ada font keluarga Alegreya "
             "yang terbaca (FINAL tidak boleh jatuh ke font sistem)")
    if (man.get("subtitles") or {}).get("burn_in") is not True:
        fail("subtitles.burn_in must be true (burn-in mandatory)")

    # locked script via the official 02 parser: rows, order, jeda,
    # kata_aksen, quotes, block segments
    rows, segments, quotes = [], None, []
    if a.script:
        sp = pathlib.Path(a.script)
        if not sp.exists():
            print(f"cannot run: {a.script} missing")
            return 2
        sha = sha256_file(sp)
        if not man.get("script_sha256"):
            fail("manifest has no script_sha256")
        elif man["script_sha256"] != sha:
            fail("script_sha256 mismatch vs locked script")
        try:
            rows = parse_locked_rows(
                sp, napas_manifest(man, base, a.vo_manifest))
        except SystemExit as e:
            fail(f"locked script unparseable by 02 parse_naskah: {e}")
        if rows:
            segments, seg_err = script_segments(sp, rows)
            blok_final = man.get("cakupan") == "blok"
            if blok_final and segments:
                for masalah in masalah_blok_final(man, segments):
                    fail(masalah)
            if not seg_err and (not want_final or blok_final):
                segments, rows = cakupan_naskah(man, segments, rows)
            quotes = script_quotes(rows)
            if seg_err:
                fail(seg_err)
            elif segments is None:
                nm("block/Rel mapping (script carries no ### Blok "
                   "headings; merged blocks cannot be detected)")
        elif not fails:
            fail("no VO lines parsed from locked script")
    else:
        nm("script sha/text/order/jeda/block mapping "
           "(--script not given)")
    row_by_id = {r["id_baris"]: r for r in rows}

    # VO manifest binding (02 contract), required for FINAL
    vo_units = {}
    vo_rel = a.vo_manifest or man.get("vo_manifest")
    if vo_rel:
        vp = pathlib.Path(vo_rel)
        if not vp.is_absolute() and not vp.exists():
            vp = resolve(vo_rel)
        if not vp.exists():
            fail(f"vo manifest not found: {vo_rel}")
        else:
            try:
                vo = json.loads(vp.read_text(encoding="utf-8"))
                if vo.get("hanya_id") and want_final:
                    fail("vo manifest is partial (--hanya-id pace "
                         "test); never a FINAL timing ruler")
                for u in vo.get("unit", []):
                    if isinstance(u, dict) and u.get("id_baris"):
                        vo_units[u["id_baris"]] = u
                if not vo_units:
                    fail("vo manifest holds no unit[] entries "
                         "(02 manifest-contract shape)")
            except Exception as e:
                fail(f"vo manifest unreadable: {e}")
    elif want_final:
        nm("VO manifest binding (--vo-manifest not given; per-line "
           "berkas/sha256/teks_kanon/durasi_dtk unverified)")

    # flatten blocks with act context and span ends
    flat = []
    for act in man.get("acts", []):
        if not act.get("blocks"):
            fail(f"act {act.get('id','?')} has no blocks")
        for block in act.get("blocks", []):
            flat.append((act.get("id"), block))
    if not flat:
        fail("manifest has no blocks")
    block_ids = [b.get("id") for _, b in flat]
    if len(set(block_ids)) != len(block_ids):
        fail(f"duplicate block ids: {block_ids}")

    def line_interval(line):
        onset, dur = line.get("onset_s"), line.get("duration_s")
        if finite(onset) and finite(dur):
            return float(onset), float(onset) + float(dur)
        return None

    # JN references live on the DESTINATION block's rel_in but point
    # back at the last line of the finished block (01 template); a
    # same-block first-line JN (entry bridge) is also accepted.
    jn_ref, quote_fase_all = {}, []
    for bi, (_, block) in enumerate(flat):
        rel0 = block.get("rel_in")
        if isinstance(rel0, dict):
            if rel0.get("jn_line_id"):
                jn_ref[bi] = rel0["jn_line_id"]
            for f in rel0.get("fase") or []:
                if isinstance(f, dict) and f.get("jenis") == "quote" \
                        and finite(f.get("mulai_s")) \
                        and finite(f.get("selesai_s")):
                    quote_fase_all.append((float(f["mulai_s"]),
                                           float(f["selesai_s"])))
    # Pembuka Rel Timeline (R-25) membawa JN blok sebelumnya tanpa
    # rel_in; buktinya deklarasi render segmen pembuka.
    pembuka = pembuka_rel_blok(man, base)
    for bi, (_, block) in enumerate(flat):
        if bi and bi not in jn_ref and block.get("rel_in") is None \
                and _kunci_blok(block.get("id")) in pembuka:
            akhir = ((flat[bi - 1][1].get("lines") or [{}])[-1]).get("id")
            if JN_AKHIR.fullmatch(str(akhir)):
                jn_ref[bi] = akhir
    jn_ids = set(jn_ref.values())

    seen_ids, seen_image_hash, seen_still_hash = set(), {}, {}
    all_lines, all_fase = [], []  # dicts with block id + interval
    prev_lines_info = None  # [(line id, end)] of previous block
    for f in fase_jeda_segmen(man, base):
        all_fase.append(dict(f, block="segmen"))
        if abs(f["end"] - f["start"] - FASE_DUR[f["jenis"]]) > TOL:
            fail(f"segmen {f['jenis']} {f['end'] - f['start']:.2f}s != "
                 f"{FASE_DUR[f['jenis']]}s")
        if f["jenis"] == "quote" and rows and norm_text(
                f["quote"] or "") not in [norm_text(q) for q in quotes]:
            fail(f"kutipan segmen {f['quote']!r} != [QUOTE] naskah")
    for bi, (act_id, block) in enumerate(flat):
        bid = block.get("id", "?")
        lines = block.get("lines", [])
        if not lines:
            fail(f"{bid}: block has no lines")
        onset_b = block.get("onset_s")
        if not finite(onset_b):
            fail(f"{bid}: onset_s missing or non-finite")
            onset_b = 0.0
        intervals = [line_interval(l) for l in lines]
        line_ends = [iv[1] for iv in intervals if iv]
        next_onset = flat[bi + 1][1].get("onset_s") \
            if bi + 1 < len(flat) else None
        span_end = float(next_onset) if finite(next_onset) else \
            (max(line_ends) if line_ends else float(onset_b))
        if prev_lines_info is not None:
            # The transition may start while the previous block's JN
            # summary is still being spoken over the rail; it may not
            # start over any other previous line.
            prev_content = [end for lid0, end in prev_lines_info
                            if lid0 != jn_ref.get(bi)]
            if prev_content and float(onset_b) < \
                    max(prev_content) - TOL:
                fail(f"{bid}: block onset {onset_b} overlaps previous "
                     f"block's last line end {max(prev_content)}")
        prev_lines_info = [(l.get("id"), iv[1])
                           for l, iv in zip(lines, intervals) if iv]
        rel = block.get("rel_in")
        buka, buka_akhir = pembuka.get(_kunci_blok(bid), (None, None))
        if buka is not None and rel is None:
            all_fase.append({"block": bid, "jenis": "jn", "start": buka,
                             "end": buka_akhir, "quote": None})
        if buka is not None and abs(buka - float(onset_b)) > TOL:
            fail(f"{bid}: segmen pembuka Rel Timeline mulai {buka}s, "
                 f"bukan di awal blok {onset_b}s")
        if rel is None and bi > 0 and buka is None:
            fail(f"{bid}: rel_in missing (Rel at every block "
                 "transition; merging blocks to skip it FAILs the "
                 "script-heading check) dan tidak ada segmen pembuka "
                 "rel_blok berdeklarasi render untuk blok ini")
        quote_fase = []
        if rel is not None:
            for k in REL_FILES:
                if not rel.get(k):
                    fail(f"{bid}: Rel input {k} missing "
                         "(five inputs: Background, Rel, Script, "
                         "Still, Map)")
                elif not exists(rel[k]):
                    fail(f"{bid}: Rel {k} file not found: {rel[k]}")
            if rel.get("still") and exists(rel["still"]):
                h = sha256_file(resolve(rel["still"]))
                if h in seen_still_hash:
                    fail(f"{bid}: Rel still content duplicates "
                         f"{seen_still_hash[h]} (each still is "
                         "unique to its block)")
                seen_still_hash[h] = bid
            if not rel.get("script") and not rel.get("description"):
                fail(f"{bid}: Rel Script input missing "
                     "(script/description from locked script)")
            pj = rel.get("peta_jenis")
            if not pj:
                fail(f"{bid}: rel_in.peta_jenis missing")
            elif str(pj).lower() in ("data-sheet", "data sheet",
                                     "datasheet", "still"):
                print(f"WARN {bid}: block opens on {pj} instead of a "
                      "map [TEST pending Skipper — recorded, does "
                      "not hold the gate, never silently decided]")
            fase = rel.get("fase")
            if not isinstance(fase, list) or not fase:
                fail(f"{bid}: rel_in.fase must be a non-empty timed list")
            else:
                last = None
                for f in fase:
                    if not isinstance(f, dict) or not all(
                            k in f for k in
                            ("nama", "mulai_s", "selesai_s", "jenis")):
                        fail(f"{bid}: fase entry lacks "
                             f"nama/mulai_s/selesai_s/jenis: {f!r}")
                        continue
                    if not finite(f["mulai_s"]) or \
                            not finite(f["selesai_s"]):
                        fail(f"{bid}: fase {f['nama']} non-finite time")
                        continue
                    fs, fe = float(f["mulai_s"]), float(f["selesai_s"])
                    dur_f = fe - fs
                    if dur_f <= 0:
                        fail(f"{bid}: fase {f['nama']} selesai <= mulai")
                    if last is not None and fs < last - TOL:
                        fail(f"{bid}: fase {f['nama']} out of order / "
                             "overlaps previous fase")
                    last = fe
                    if fs < float(onset_b) - TOL or fe > span_end + TOL:
                        fail(f"{bid}: fase {f['nama']} {fs}-{fe}s lies "
                             f"outside the block span "
                             f"{onset_b}-{span_end}s (a fase at an "
                             "invented time exempts nothing)")
                    if f["jenis"] not in FASE_JENIS:
                        fail(f"{bid}: fase {f['nama']} jenis "
                             f"{f['jenis']!r} not in {sorted(FASE_JENIS)}")
                    elif f["jenis"] in FASE_DUR and \
                            abs(dur_f - FASE_DUR[f["jenis"]]) > TOL:
                        fail(f"{bid}: {f['jenis']} fase {f['nama']} "
                             f"{dur_f:.2f}s != {FASE_DUR[f['jenis']]}s "
                             "(silence 3 s act boundary/heaviest, "
                             "quote held 7.0 s)")
                    if f["jenis"] == "quote":
                        quote_fase.append((fs, fe))
                        if not f.get("quote"):
                            fail(f"{bid}: quote fase without quote text")
                        elif rows and norm_text(f["quote"]) not in \
                                [norm_text(q) for q in quotes]:
                            fail(f"{bid}: quote fase text "
                                 f"{f['quote']!r} != any script "
                                 "[QUOTE ...] entry (verified quote "
                                 "only; a fake quote fase hides no "
                                 "subtitle)")
                    all_fase.append({"block": bid, "jenis": f["jenis"],
                                     "start": fs, "end": fe,
                                     "quote": f.get("quote")})
            jn_id = rel.get("jn_line_id")
            if jn_id:
                own_ids = [l.get("id") for l in lines]
                prev_ids = [l.get("id") for l in
                            flat[bi - 1][1].get("lines", [])] \
                    if bi > 0 else []
                if jn_id in own_ids and own_ids.index(jn_id) != 0:
                    fail(f"{bid}: jn_line_id {jn_id} sits mid-block; "
                         "a same-block JN is the entry bridge (first "
                         "line), a summary JN is the last line of "
                         "the finished block")
                elif jn_id in prev_ids and prev_ids[-1] != jn_id:
                    fail(f"{bid}: jn_line_id {jn_id} is not the last "
                         "line of the previous block (the JN summary "
                         "closes the finished block, 01 template)")
                elif jn_id not in own_ids and jn_id not in prev_ids:
                    fail(f"{bid}: jn_line_id {jn_id} is not a line in "
                         "this or the previous block (JN lines are "
                         "ordinary lines entries)")
        else:
            jn_id = None
        for line, iv in zip(lines, intervals):
            lid = line.get("id", "?")
            if lid in seen_ids:
                fail(f"{lid}: duplicate line id")
            seen_ids.add(lid)
            if "ts_sumber" in line:
                fail(f"{lid}: line-level ts_sumber is not the 02 "
                     "contract; ts_sumber lives per word in "
                     "kata_ts[].ts_sumber")
            if "burn_in" in line and not isinstance(line["burn_in"], bool):
                fail(f"{lid}: burn_in must be true/false")
            if not (line.get("text") or "").strip():
                fail(f"{lid}: empty text")
            elif rows:
                if lid not in row_by_id:
                    fail(f"{lid}: not in locked script")
                elif norm_text(line["text"]) != \
                        norm_text(row_by_id[lid]["teks_kanon"]):
                    fail(f"{lid}: text != locked script")
            if not line.get("vo_file"):
                fail(f"{lid}: vo_file missing")
            elif not exists(line["vo_file"]):
                fail(f"{lid}: vo_file not found: {line['vo_file']}")
            if iv is None:
                fail(f"{lid}: onset_s/duration_s missing or "
                     "non-finite (NaN never passes a comparison)")
                continue
            onset, end = iv
            dur = end - onset
            if onset < 0 or dur <= 0:
                fail(f"{lid}: onset {onset} / duration {dur} invalid")
            # A transition JN belongs to the finished block in the
            # script but is spoken after the destination onset, over
            # the rail; it may run past this block's span end, never
            # past the destination block's first line.
            is_transition_jn = bool(lines) and \
                lines[-1].get("id") == lid and \
                jn_ref.get(bi + 1) == lid
            next_first = None
            if bi + 1 < len(flat):
                nxt = flat[bi + 1][1].get("lines") or []
                if nxt and finite(nxt[0].get("onset_s")):
                    next_first = float(nxt[0]["onset_s"])
            if onset < float(onset_b) - TOL or \
                    (end > span_end + TOL and not (
                        is_transition_jn and
                        (next_first is None or
                         end <= next_first + TOL))):
                fail(f"{lid}: line {onset}-{end}s lies outside block "
                     f"{bid} span {onset_b}-{span_end}s")
            pause = line.get("pause_after_s")
            if not finite(pause) or pause < 0:
                fail(f"{lid}: pause_after_s missing/non-finite "
                     "(jeda_sesudah_rancang mapping is required)")
                pause = 0.0
            if line.get("vo_file") and exists(line["vo_file"]):
                try:
                    with audio_vo.buka(resolve(line["vo_file"])) as w:
                        real = w.getnframes() / w.getframerate()
                    if abs(real - dur) > TOL:
                        fail(f"{lid}: duration_s {dur} != real WAV "
                             f"duration {real:.3f}s (estimates are "
                             "replaced before frames are built)")
                except Exception as e:
                    fail(f"{lid}: vo_file not a readable WAV: {e}")
            # VO manifest binding
            unit = vo_units.get(lid)
            if vo_units and unit is None:
                fail(f"{lid}: no unit in VO manifest")
            if unit is not None:
                for k in ("berkas", "sha256", "teks_kanon",
                          "durasi_dtk"):
                    if not unit.get(k) and unit.get(k) != 0:
                        fail(f"{lid}: VO manifest unit missing {k}")
                if unit.get("berkas") and line.get("vo_file") and \
                        pathlib.PurePosixPath(line["vo_file"]).name \
                        != pathlib.PurePosixPath(unit["berkas"]).name:
                    fail(f"{lid}: vo_file {line['vo_file']} != VO "
                         f"manifest berkas {unit['berkas']} (a stale "
                         "or swapped WAV never passes on duration "
                         "alone)")
                if unit.get("sha256") and line.get("vo_file") \
                        and exists(line["vo_file"]) and \
                        sha256_file(resolve(line["vo_file"])) != \
                        str(unit["sha256"]).lower():
                    fail(f"{lid}: vo_file sha256 != VO manifest "
                         "sha256 (retake/stale WAV)")
                if unit.get("teks_kanon") and \
                        norm_text(line.get("text", "")) != \
                        norm_text(unit["teks_kanon"]):
                    fail(f"{lid}: text != VO manifest teks_kanon")
                if finite(unit.get("durasi_dtk")) and \
                        abs(float(unit["durasi_dtk"]) - dur) > TOL:
                    fail(f"{lid}: duration_s {dur} != VO manifest "
                         f"durasi_dtk {unit['durasi_dtk']}")
                if finite(unit.get("jeda_sesudah_rancang")) and \
                        abs(float(unit["jeda_sesudah_rancang"])
                            - float(pause)) > TOL:
                    fail(f"{lid}: pause_after_s {pause} != VO "
                         "manifest jeda_sesudah_rancang "
                         f"{unit['jeda_sesudah_rancang']}")
            check_kata_ts(lid, line, unit, row_by_id.get(lid),
                          want_final, fail)
            if line.get("burn_in") is False and not any(
                    onset < fe and fs < end
                    for fs, fe in quote_fase_all):
                fail(f"{lid}: burn_in:false but the line interval "
                     f"{onset}-{end}s does not overlap a quote fase "
                     "in its block (burned-in subtitles mandatory; "
                     "only the quote card hides, and only while it "
                     "is on screen)")
            images = line.get("images", [])
            if not images and lid not in jn_ids:
                fail(f"{lid}: images empty (every VO line carries "
                     "its visual; only the JN rail line may be "
                     "imageless)")
            if len(images) > 1 and not line.get("potong_kata") \
                    and not any(im.get("potong_kata") for im in images) \
                    and not line.get("potong_alasan") \
                    and not line.get("reason"):
                warn(f"{lid}: >1 image without potong_kata or "
                     "written reason [TEST: warns, does not hold "
                     "the gate]")
            for im in images:
                if "fallback_tier" not in im:
                    fail(f"{lid}: image fallback_tier missing "
                         f"({im.get('file','?')}); absence is never "
                         "tier 0 by default")
                elif im["fallback_tier"] != 0:
                    fail(f"{lid}: fallback_tier "
                         f"{im['fallback_tier']} != 0 "
                         f"({im.get('file','?')})")
                for k in ("file", "kind", "display", "owner"):
                    if not im.get(k):
                        fail(f"{lid}: image missing {k}: {im!r}")
                f = im.get("file")
                if f:
                    if not exists(f):
                        fail(f"{lid}: image file not found: {f}")
                    else:
                        h = sha256_file(resolve(f))
                        if h in seen_image_hash and \
                                seen_image_hash[h] != lid:
                            fail(f"duplicate image content {f} in "
                                 f"{seen_image_hash[h]} and {lid} "
                                 "(sha256 match across contexts; "
                                 "renaming does not make it unique)")
                        seen_image_hash[h] = lid
            all_lines.append({"id": lid, "block": bid, "onset": onset,
                              "end": end, "pause": float(pause),
                              "burn_in": line.get("burn_in")})

    script_silences = []  # (start,end) script-directed silence markers
    # order, directed pauses, fase/VO overlap
    listed = [l["id"] for l in all_lines]
    if rows:
        script_ids = [r["id_baris"] for r in rows]
        for lid in sorted(set(script_ids) - seen_ids):
            fail(f"{lid}: in locked script, missing from manifest")
        if set(listed) == set(script_ids) and listed != script_ids:
            fail(f"manifest line order {listed} != locked script "
                 f"order {script_ids}")
        by_onset = [l["id"] for l in
                    sorted(all_lines, key=lambda l: l["onset"])]
        if set(by_onset) == set(script_ids) and by_onset != script_ids:
            fail(f"line onset order {by_onset} != locked script "
                 f"order {script_ids} (lines swapped on the "
                 "timeline)")
        if segments is not None:
            man_segments = [{"heading": re.sub(
                                r"\s+", " ",
                                str(b.get("heading", ""))).strip(),
                             "line_ids": [l.get("id") for l in
                                          b.get("lines", [])]}
                            for _, b in flat]
            if man_segments != segments:
                fail(f"manifest blocks {man_segments} != script "
                     f"headings {segments} (block list == script "
                     "headings; merging blocks to skip a Rel "
                     "transition FAILs)")
        for q in quotes:
            if norm_text(q) not in [norm_text(f["quote"] or "")
                                    for f in all_fase
                                    if f["jenis"] == "quote"]:
                fail(f"script [QUOTE] {q!r} has no quote fase in "
                     "the manifest")
    prev = None
    for l in all_lines:
        if prev is not None:
            gap = l["onset"] - prev["end"]
            if gap < -TOL:
                fail(f"{l['id']}: onset {l['onset']} overlaps "
                     f"previous line {prev['id']} end {prev['end']}")
            row = row_by_id.get(prev["id"], {})
            jeda = row.get("jeda")
            if jeda is not None and abs(prev["pause"] - jeda) > TOL:
                fail(f"{prev['id']}: pause_after_s {prev['pause']} "
                     f"!= script directed jeda {jeda} "
                     f"({row.get('penanda_jeda') or 'jeda= note'})")
            need = max(prev["pause"], jeda or 0.0)
            if gap < need - TOL:
                fail(f"{prev['id']} -> {l['id']}: directed pause "
                     f"mapped to {gap:.2f}s < designed {need:.2f}s "
                     f"({row.get('penanda_jeda') or 'pause_after_s'}; "
                     "a mapped directed pause of 0 s is a FAIL)")
            rinci = row.get("penanda_jeda_rinci") or []
            if rinci:
                # Sequential markers in script order: each silence /
                # quote sub-gap needs its own fase covering exactly
                # that stretch (hening 3 s then quote 7 s at an act
                # boundary is not a 10 s silence).
                offset = 0.0
                for pen in rinci:
                    dur_p = float(pen.get("durasi_dtk") or 0.0)
                    if pen.get("jenis") in ("silence", "quote") \
                            and dur_p:
                        gs = prev["end"] + offset
                        ge = gs + dur_p
                        if pen["jenis"] == "silence":
                            script_silences.append((gs, ge))
                        if not any(f["jenis"] == pen["jenis"] and
                                   f["start"] <= gs + TOL and
                                   f["end"] >= ge - TOL
                                   for f in all_fase):
                            fail(f"{prev['id']}: script "
                                 f"{pen['jenis']} marker "
                                 f"{pen.get('label')} has no "
                                 f"{pen['jenis']} fase covering "
                                 f"{gs:.2f}-{ge:.2f}s (designed in "
                                 "fase, in marker order, never "
                                 "implied)")
                    offset += dur_p
            elif row.get("jeda_jenis") == "silence" and jeda:
                script_silences.append((prev["end"], prev["end"] + jeda))
                cover = [min(f["end"], l["onset"]) -
                         max(f["start"], prev["end"])
                         for f in all_fase if f["jenis"] == "silence"]
                if not cover or max(cover) < jeda - 0.5:
                    fail(f"{prev['id']}: script directed silence "
                         f"{jeda}s has no silence fase covering the "
                         "gap (silence is designed in fase, never "
                         "implied)")
        prev = l
    # JN spoken over rail movement [LOCKED 2026-12-23]: the
    # destination block's jn/gerak fase must cover the whole JN
    # interval, and the transition (destination onset) starts at or
    # before the JN does.
    line_map = {l["id"]: l for l in all_lines}
    for bi, jn_id in sorted(jn_ref.items()):
        bid = flat[bi][1].get("id", "?")
        jl = line_map.get(jn_id)
        if jl is None:
            continue  # dangling reference already FAILed above
        onset_b = flat[bi][1].get("onset_s")
        if finite(onset_b) and float(onset_b) > jl["onset"] + TOL:
            fail(f"{bid}: block onset {onset_b} starts after JN "
                 f"{jn_id} onset {jl['onset']} (the Rel transition "
                 "carries the JN; it cannot begin after it)")
        rail = sorted((f["start"], f["end"]) for f in all_fase
                      if f["block"] == bid
                      and f["jenis"] in ("jn", "gerak"))
        # [user 2027-01-01] JN boleh berlanjut di atas gambar diam asal
        # didahului gerak rel/match-zoom: gerak menyentuh awal JN.
        if not any(fs <= jl["onset"] + TOL and fe >= jl["onset"] - TOL
                   for fs, fe in rail):
            fail(f"{bid}: JN {jn_id} {jl['onset']}-{jl['end']}s is "
                 "not preceded by rail movement (no jn/gerak fase at "
                 "its start) [2027-01-01]")
    if segments:
        for si, seg in enumerate(segments[:-1]):
            if not (seg["heading"] or "").lower().startswith("blok") \
                    or not (segments[si + 1]["heading"] or "") \
                    .lower().startswith("blok"):
                continue  # epilog Rel pattern is [TEST pending]
            last_id = seg["line_ids"][-1]
            if re.fullmatch(r"JN\d+[a-z]*", last_id) and \
                    jn_ref.get(si + 1) != last_id:
                fail(f"{last_id}: script JN summary closing "
                     f"{seg['heading']} is not referenced by the "
                     "next block's rel_in.jn_line_id (JN spoken "
                     "over the Rel rail movement) [LOCKED "
                     "2026-12-23]")
    for f in all_fase:
        for l in all_lines:
            overlap = l["onset"] < f["end"] and f["start"] < l["end"]
            if not overlap:
                continue
            if f["jenis"] == "silence":
                fail(f"{f['block']}: silence fase "
                     f"{f['start']}-{f['end']}s overlaps VO line "
                     f"{l['id']} {l['onset']}-{l['end']}s")
            if f["jenis"] == "quote" and l["burn_in"] is not False:
                fail(f"{f['block']}: quote fase "
                     f"{f['start']}-{f['end']}s overlaps VO line "
                     f"{l['id']} whose subtitle is burned in (only "
                     "the hidden quote-card line may sit under a "
                     "quote fase)")
    # Reverse: every silence fase needs a script silence marker
    # [LOCKED ep2+: ordinary transitions have no silence]. Only
    # judged when the locked script was read (else NOT MEASURED
    # already holds via missing script).
    if rows:
        for f in all_fase:
            if f["jenis"] != "silence":
                continue
            if not any(s <= f["start"] + TOL and e >= f["end"] - TOL
                       for s, e in script_silences):
                fail(f"{f['block']}: silence fase {f['start']}-{f['end']}s "
                     "has no script silence marker (ordinary transition "
                     "silence is forbidden ep2+)")
    if vo_units:
        dinilai = set(vo_units) if not rows else \
            set(vo_units) & {r["id_baris"] for r in rows}
        for lid in sorted(dinilai - seen_ids):
            fail(f"{lid}: in VO manifest, missing from assembly "
                 "manifest")
    if not seen_ids:
        fail("manifest has no lines")

    # Upstream gate evidence [LOCKED render calls its gates]: FINAL
    # runs the checkers itself; a hand-written gates[] is not evidence.
    # ANIMATIC still reads the declared gates[] as before.
    if want_final:
        if man.get("gates"):
            warn("gates[] tulisan tangan diabaikan: FINAL menjalankan "
                 "pemeriksa sendiri")
        gi = man.get("gate_inputs")
        if gi is not None and not isinstance(gi, dict):
            fail("gate_inputs harus objek {nama_gate: path | [path]}")
        elif gi:
            for k in sorted(set(gi) - GATE_INPUT_KEYS):
                fail(f"gate_inputs.{k} tidak dikenal "
                     f"{sorted(GATE_INPUT_KEYS)}")
        results = jalankan_gate(man, base, a)
        for g in results:
            print(f"GATE {g['nama']}: {g['hasil']}")
            if g["hasil"] == "FAIL":
                fail(f"gate {g['nama']} FAIL: {g['alasan']}")
            elif g["hasil"] != "PASS":
                nm(f"gate {g['nama']} belum lengkap: {g['alasan']}")
        rekaman = base / f"{mpath.stem}.gate-results.json"
        try:
            rekaman.write_text(json.dumps({
                "manifest_sha256": sha256_file(mpath),
                "tanggal": datetime.date.today().isoformat(),
                "gates": results}, indent=1, ensure_ascii=False) + "\n",
                encoding="utf-8")
        except OSError as e:
            fail(f"hasil gate tidak bisa direkam: {e}")
    else:
        gates = man.get("gates")
        if not isinstance(gates, list):
            gates = []
        seen_gates = {}
        for g in gates:
            if not isinstance(g, dict) or not g.get("nama"):
                fail(f"gates entry unreadable: {g!r}")
                continue
            seen_gates[g["nama"]] = g
            hasil = str(g.get("hasil", "")).upper()
            if hasil == "FAIL":
                fail(f"gate {g['nama']} hasil FAIL (upstream gate holds)")
            elif hasil in ("INCOMPLETE", "NOT MEASURED", "NOT_MEASURED"):
                nm(f"gate {g['nama']} hasil {hasil}")
            elif hasil != "PASS":
                fail(f"gate {g['nama']} hasil {g.get('hasil')!r} not PASS/FAIL")
            lap = g.get("laporan")
            if not lap or not exists(lap):
                fail(f"gate {g['nama']} laporan {lap!r} missing")
            elif g.get("sha256") != sha256_file(resolve(lap)):
                fail(f"gate {g['nama']} laporan sha256 mismatch")
    audio = man.get("audio", {}) or {}
    used = audio_used(man, base)
    for msg in used["problems"]:
        fail(msg)
    for msg in used["final_problems"]:
        if want_final:
            fail(msg)
        else:
            print("WARN", msg, "(ANIMATIC; FINAL would FAIL)")
    for msg in used["warns"]:
        print("WARN", msg)
    placement = placement_paths(a, audio, base, resolve, fail)
    for msg in cek_label_ai(man, base, placement):
        if want_final:
            fail(msg)
        else:
            print("WARN", msg, "(ANIMATIC; FINAL would FAIL)")
    check_credits(audio, base, resolve, want_final, fail, nm,
                  used["used_files"], used["used_ids"], placement)
    if fails:
        print(f"RESULT FAIL ({len(fails)} item(s)) — refuse to start, "
              "return to owning stage")
        return 1
    if not_measured:
        print("RESULT INCOMPLETE — NOT MEASURED:",
              "; ".join(not_measured), "; gate not passed")
        return 3
    print(f"RESULT PASS manifest_check ({len(warns)} WARN)")
    return 0


def check_kata_ts(lid, line, unit, row, want_final, fail):
    """kata_ts per 02 contract; ts_sumber is per word."""
    own, vo = line.get("kata_ts"), (unit or {}).get("kata_ts")
    if own and vo and own != vo:
        fail(f"{lid}: kata_ts != VO manifest kata_ts")
    kata = own or vo
    tagged = bool(row and row.get("kata_aksen"))
    if not kata:
        if tagged and want_final:
            fail(f"{lid}: tagged words {row['kata_aksen']} but "
                 "kata_ts missing in FINAL (real-source word "
                 "timestamps required for tagged words)")
        elif tagged:
            print(f"WARN {lid}: tagged words without kata_ts "
                  "(animatic only)")
        return
    if not isinstance(kata, list):
        fail(f"{lid}: kata_ts is not a list")
        return
    for i, k in enumerate(kata):
        if not isinstance(k, dict):
            fail(f"{lid}: kata_ts[{i}] is not an object")
            continue
        for key in ("kata", "i", "mulai_s", "selesai_s"):
            if key not in k:
                fail(f"{lid}: kata_ts[{i}] missing {key} "
                     "(02 contract {kata,i,mulai_s,selesai_s,"
                     "ts_sumber})")
        if not finite(k.get("mulai_s")) or \
                not finite(k.get("selesai_s")):
            fail(f"{lid}: kata_ts[{i}] non-finite times")
        ts = k.get("ts_sumber")
        if ts is None or ts == "":
            if want_final:
                fail(f"{lid}: kata_ts[{i}] ts_sumber empty in "
                     "FINAL (provenance unproven)")
            else:
                print(f"WARN {lid}: kata_ts[{i}] ts_sumber empty "
                      "(animatic only)")
        elif ts not in TS_SUMBER:
            fail(f"{lid}: kata_ts[{i}] ts_sumber {ts!r} not in 02 "
                 f"vocabulary {sorted(TS_SUMBER)}")
        elif ts == "estimated" and want_final:
            fail(f"{lid}: kata_ts[{i}] ts_sumber estimated in "
                 "FINAL (estimated is animatic only; listened/asr "
                 "required)")


def placement_paths(args, audio, base, resolve, fail):
    """(description, credit_card) resolved paths or (None, None)."""
    desc = getattr(args, "description", None) or audio.get("description")
    card = getattr(args, "credit_card", None) or \
        audio.get("credit_card")
    if bool(desc) != bool(card):
        fail("attribution placement needs BOTH description and "
             "credit card (attribution lives in two places; one "
             "alone proves nothing)")
        return None, None
    if not desc:
        return None, None
    out = []
    for label, rel in (("description", desc), ("credit_card", card)):
        p = pathlib.Path(rel)
        if not p.is_absolute() and not p.exists():
            p = resolve(rel)
        if not p.exists():
            fail(f"{label} file not found: {rel}")
            return None, None
        out.append(p)
    return tuple(out)


def run_ledger_check(ledger_path, assets_dir, placement):
    """05's own judge. Returns (returncode, output lines)."""
    ledger = (SKILL_ROOT / "06-audio" / "bgm-sfx-creator"
              / "review-qc" / "scripts" / "ledger_check.py")
    cmd = [sys.executable, "-X", "utf8", "-I", str(ledger), "--manifest",
           str(ledger_path), "--assets-dir", str(assets_dir)]
    if placement and placement[0]:
        cmd += ["--description", str(placement[0]),
                "--credit-card", str(placement[1])]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    baris = (r.stdout + r.stderr).splitlines()
    # placeholder senyap tidak butuh entri ledger [Skipper 2027-01-01]:
    # bila satu-satunya FAIL adalah orphan WAV yang semua sampelnya nol
    orphan = "FAIL: orphan asset file with no ledger entry: "
    gagal = [x for x in baris if x.startswith("FAIL: ")
             and not re.match(r"FAIL: \d+ fail\(s\)", x)]
    if r.returncode == 1 and gagal and all(
            x.startswith(orphan)
            and wav_senyap(pathlib.Path(assets_dir) / x[len(orphan):])
            for x in gagal):
        return 0, ["PASS: hanya placeholder senyap tanpa entri ledger"]
    return r.returncode, baris


def normalise_catalog_licence(lic):
    """Narrow translation of the real 05 catalog's licence spellings
    to the canonical forms ledger_check accepts. Anything else is
    passed through unchanged for the judge to FAIL — this is a
    spelling map for two known catalog strings, not a second judge:
    'Creative Commons: By Attribution 4.0' -> 'CC-BY-4.0', and the
    catalog's '(tanpa atribusi)' tail on the Mixkit licence is
    dropped. GPL / All rights reserved / NC forms pass through and
    FAIL in ledger_check."""
    lic = str(lic or "").strip()
    m = re.fullmatch(r"Creative Commons: By Attribution (\d\.\d)", lic)
    if m:
        return f"CC-BY-{m.group(1)}"
    if lic == "Mixkit Sound Effects Free License (tanpa atribusi)":
        return "Mixkit Sound Effects Free License"
    return lic


def check_credits(audio, base, resolve, want_final, fail, nm,
                  used_files, used_ids, placement):
    """Credits gate: 06 ledger_check.py judges both shapes."""
    def gate(msg):
        if want_final:
            fail(msg)
        else:
            print("WARN", msg, "(ANIMATIC; FINAL would FAIL)")

    credits_rel = audio.get("credits_manifest")
    if not credits_rel:
        gate("credits_manifest missing")
        return
    if not resolve(credits_rel).exists():
        fail(f"credits_manifest not found: {credits_rel}")
        return
    cpath = resolve(credits_rel)
    try:
        credits = json.loads(cpath.read_text(encoding="utf-8"))
    except Exception as e:
        fail(f"credits manifest unreadable: {e}")
        return
    assets_dir = resolve(audio["assets_dir"]) \
        if audio.get("assets_dir") else cpath.parent
    if want_final and not (placement and placement[0]):
        nm("attribution placement in description + credit card "
           "(--description/--credit-card not given; two-place "
           "attribution unchecked in code)")

    if isinstance(credits.get("aset"), list):
        code, lines = run_ledger_check(cpath, assets_dir, placement)
        for ln in lines:
            print("ledger_check:", ln)
        if code != 0:
            gate("credits ledger fails 06 ledger_check.py "
                 "(see ledger_check lines above)")
        listed, by_id = {}, {}
        for e in credits["aset"]:
            if not isinstance(e, dict):
                continue
            if e.get("id"):
                by_id[e["id"]] = e
            note = str(e.get("catatan", ""))
            m = re.search(r"\bfile\s*[:=]\s*(\S+)", note)
            rel = e.get("file") or (m.group(1).strip(";,") if m else "")
            if rel:
                listed[pathlib.PurePosixPath(rel).as_posix()] = e
        for label, u in used_files:
            up = resolve(u)
            try:
                rel = up.resolve().relative_to(
                    assets_dir.resolve()).as_posix()
            except ValueError:
                rel = None
            if rel is None or rel not in listed:
                gate(f"audio {label} file {u} has no ledger aset[] "
                     f"entry (file= under assets_dir {assets_dir})")
        for aid in used_ids:
            e = by_id.get(aid)
            if e is None:
                gate(f"SFX asset_id {aid!r} has no ledger aset[] "
                     "entry id")
            elif str(e.get("jenis", "")).lower() not in \
                    ("musik", "music", "bed", "sfx", "ambience"):
                gate(f"SFX asset_id {aid!r} ledger jenis "
                     f"{e.get('jenis')!r} is not an audio kind")
        return

    if isinstance(credits.get("assets"), list):
        # 06 asset catalog: convert USED entries to ledger shape and
        # let ledger_check judge licence/source/status/attribution.
        entries = [e for e in credits["assets"] if isinstance(e, dict)]
        if len(entries) != len(credits["assets"]):
            gate("catalog holds non-object entries")
        by_id, by_local = {}, {}
        for e in entries:
            if e.get("id"):
                if e["id"] in by_id:
                    gate(f"catalog duplicate id {e['id']!r}")
                by_id[e["id"]] = e
            if e.get("local_file"):
                key = resolve(e["local_file"]).resolve() \
                    if resolve(e["local_file"]).exists() else \
                    pathlib.PurePosixPath(e["local_file"]).as_posix()
                if key in by_local:
                    gate(f"catalog duplicate local_file "
                         f"{e['local_file']!r}")
                by_local[key] = e
        selected = {}
        for label, u in used_files:
            up = resolve(u)
            key = up.resolve() if up.exists() else \
                pathlib.PurePosixPath(u).as_posix()
            e = by_local.get(key)
            if e is None:
                gate(f"audio {label} file {u} has no asset-catalog "
                     "entry (local_file must match the used file)")
            else:
                selected[id(e)] = e
        for aid in used_ids:
            e = by_id.get(aid)
            if e is None:
                gate(f"SFX asset_id {aid!r} has no asset-catalog "
                     "entry id")
            else:
                selected[id(e)] = e
        if want_final and not selected:
            fail("asset catalog selects no used assets (FINAL)")
        aset = []
        for e in selected.values():
            name = e.get("name") or e.get("id", "?")
            kind_map = {"BGM": "musik", "SFX": "sfx"}
            if e.get("kind") not in kind_map or "licence" in e:
                gate(f"catalog: {name} is not a 06 asset-catalog "
                     "entry (kind BGM/SFX + license required; "
                     "invented assets[] shapes never pass FINAL)")
                continue
            local = e.get("local_file")
            if not local:
                gate(f"catalog: {name} missing local_file")
                continue
            lp = resolve(local)
            try:
                rel = lp.resolve().relative_to(
                    assets_dir.resolve()).as_posix()
            except ValueError:
                gate(f"catalog: {name} local_file {local} is "
                     f"outside assets_dir {assets_dir}; sha256/"
                     "orphans unverifiable, never FINAL")
                continue
            attribution = e.get("attribution") or ""
            m = re.search(r"https://creativecommons\.org/licenses/"
                          r"[^\s]+", attribution)
            # attribution_required is deliberately NOT read: the
            # licence decides, in ledger_check. A CC BY entry with
            # attribution_required:false still needs exact text in
            # both places.
            aset.append({
                "id": e.get("id"), "jenis": kind_map[e["kind"]],
                "nama": name, "sumber": e.get("source") or "",
                "lisensi": normalise_catalog_licence(e.get("license")),
                "lisensi_url": m.group(0) if m else
                               (e.get("url") or e.get("file_url") or ""),
                "atribusi": attribution,
                "status": "jelas" if e.get("status") ==
                          "verified-provenance" else
                          (e.get("status") or ""),
                "catatan": f"file={rel} sha256={e.get('sha256') or ''}",
            })
        print(f"catalog: {len(selected)} used entr(ies) converted "
              f"to ledger shape for 06 ledger_check.py "
              f"({len(entries) - len(selected)} unused library "
              "entries not judged)")
        if aset:
            with tempfile.NamedTemporaryFile(
                    "w", suffix=".json", delete=False) as tf:
                json.dump({"aset": aset}, tf)
                tmp = tf.name
            try:
                code, lines = run_ledger_check(tmp, assets_dir,
                                               placement)
            finally:
                pathlib.Path(tmp).unlink(missing_ok=True)
            for ln in lines:
                print("ledger_check:", ln)
            if code != 0:
                gate("used catalog assets fail 06 ledger_check.py "
                     "(allowlist source, accepted licence form, "
                     "exact status, attribution; see lines above)")
        return

    gate("credits manifest is neither the 06 ledger (aset[]) nor "
         "the 06 asset catalog (assets[] kind BGM/SFX); unknown "
         "schema never passes FINAL")


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
