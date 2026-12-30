#!/usr/bin/env python3
"""Jembatan cue_sfx 05 -> sfx_cues.json 06 (paket 1 Lane C).

Deklarasi segmen renderer 05 (render_frame_peta.py) memuat
cue_sfx[] {detik lokal, jenis, momen} — momen visual, bukan aset.
Jembatan ini satu-satunya konsumennya: detik global =
segments[].onset_s + detik lokal, jenis dipetakan ke cue 06 lewat
cues.json entri {id, asset_id, jenis_sfx, gain_db?} (output-
contract 06), keluaran sfx_cues.json {fps: 24, cues: [{id, frame,
detik, jenis, momen, asset_id, gain_db, kind: "SFX"}]}.

Aturan (assembly-rules + rencana paket 1): fps wajib 24 ep2+
(vonis 1, model_30s.FPS_KANONIK diimpor, tidak disalin); jenis
tanpa cue 06 = cue asing, ditolak (tidak dikarang asetnya);
gain_db band -18..-14 dB, di luar band ditolak di jembatan
(manifest_check memberi WARN untuk file tangan); cue id sama
<3 frame @24 digabung (yang pertama menang, gabungan dicatat).
Validasi hasil: cue_check.py 06 --onsets (dijalankan assembler;
CLI ini juga bisa --cue-check).

    python3 jembatan_cue_sfx.py --manifest assembly-manifest.json \
        --out sfx_cues.json [--cue-check]

Exit 0 ok, 1 cue asing/gain/fps, 2 tidak bisa jalan.
"""
import argparse, importlib.util, json, math, pathlib, subprocess, sys

# Konstanta terpusat model_30s.py (dipindah integrasi paket 1
# 2026-12-28, TODO Lane C selesai).
def _model_30s():
    scripts = (pathlib.Path(__file__).resolve().parents[4]
               / "03-raw-asset" / "environment" / "creator"
               / "scripts")
    spec = importlib.util.spec_from_file_location(
        "model_30s_jembatan", scripts / "model_30s.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_M30 = _model_30s()
GAIN_BAND_DB = _M30.SFX_GAIN_BAND_DB
GAIN_DEFAULT_DB = _M30.SFX_GAIN_DEFAULT_DB
MERGE_FRAME = _M30.SFX_MERGE_FRAME


def _fps_kanonik():
    return _M30.FPS_KANONIK


def bangun_sfx_cues(man, base):
    """-> (sfx_cues dict, merged list). Raise ValueError bila
    cue asing / gain di luar band / fps bukan 24."""
    base = pathlib.Path(base)
    fps = (man.get("output") or {}).get("fps")
    kanonik = _fps_kanonik()
    if fps != kanonik:
        raise ValueError(
            f"output.fps {fps!r} != {kanonik} (fps ep2+ terkunci "
            "24 vonis 1; sfx_cues fps30 ditolak)")
    audio = man.get("audio") or {}
    cues_rel = audio.get("cues")
    if not cues_rel:
        raise ValueError("audio.cues missing (cues.json 06 adalah "
                         "peta jenis_sfx -> cue id/asset)")
    cues_path = pathlib.Path(cues_rel)
    if not cues_path.is_absolute():
        cues_path = base / cues_path
    cues06 = json.loads(cues_path.read_text(encoding="utf-8"))
    per_jenis = {}
    for c in cues06 if isinstance(cues06, list) else []:
        if isinstance(c, dict) and c.get("jenis_sfx"):
            if c["jenis_sfx"] in per_jenis:
                raise ValueError(
                    f"cues.json jenis_sfx {c['jenis_sfx']!r} dobel "
                    "(satu jenis satu cue 06)")
            per_jenis[c["jenis_sfx"]] = c
    hasil, merged = [], []
    for seg in man.get("segments") or []:
        onset = seg.get("onset_s")
        if not isinstance(onset, (int, float)):
            raise ValueError(f"segment {seg.get('id')}: onset_s "
                             "missing")
        dek_rel = seg.get("deklarasi")
        if not dek_rel:
            continue
        dek_path = pathlib.Path(dek_rel)
        if not dek_path.is_absolute():
            dek_path = base / dek_path
        dek = json.loads(dek_path.read_text(encoding="utf-8"))
        for c in dek.get("cue_sfx") or []:
            jenis = c.get("jenis")
            cue = per_jenis.get(jenis)
            if cue is None:
                raise ValueError(
                    f"cue_sfx jenis {jenis!r} momen "
                    f"{c.get('momen')!r} segmen {seg.get('id')}: "
                    "tidak ada cue 06 dengan jenis_sfx itu "
                    "(cue asing ditolak, aset tidak dikarang)")
            gain = cue.get("gain_db", GAIN_DEFAULT_DB)
            if not (isinstance(gain, (int, float))
                    and math.isfinite(gain)
                    and GAIN_BAND_DB[0] <= gain <= GAIN_BAND_DB[1]):
                raise ValueError(
                    f"cue {cue.get('id')}: gain_db {gain!r} di "
                    f"luar band {GAIN_BAND_DB}")
            detik = float(onset) + float(c["detik"])
            frame = int(round(detik * fps))
            # Id instans unik per momen (integrasi paket 1):
            # jenis cue yang sama sah berulang antar momen/
            # segmen (zoom tiap beat, marker chip+wash), id
            # cue 06 asal di cue_id; cue_check/manifest_check
            # menelusur cue_id, duplikat instans tetap FAIL.
            hasil.append({
                "id": f"{cue['id']}@{seg.get('id')}:{frame}",
                "cue_id": cue["id"], "frame": frame,
                "detik": round(detik, 3), "jenis": jenis,
                "momen": c.get("momen"),
                "asset_id": cue.get("asset_id"),
                "gain_db": gain, "kind": "SFX",
                "segment": seg.get("id")})
    hasil.sort(key=lambda c: (c["frame"], c["id"]))
    bersih = []
    for c in hasil:
        if bersih and bersih[-1]["cue_id"] == c["cue_id"] and \
                c["frame"] - bersih[-1]["frame"] < MERGE_FRAME:
            merged.append(c)
            continue
        bersih.append(c)
    return {"fps": fps, "cues": bersih}, merged


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--cue-check", action="store_true",
                    help="validasi hasil dengan cue_check.py 06 "
                         "--onsets")
    a = ap.parse_args()
    mpath = pathlib.Path(a.manifest)
    try:
        man = json.loads(mpath.read_text(encoding="utf-8"))
        sfx, merged = bangun_sfx_cues(man, mpath.resolve().parent)
    except (ValueError, KeyError, OSError) as e:
        print(f"FAIL jembatan_cue_sfx: {e}")
        return 1
    pathlib.Path(a.out).write_text(
        json.dumps(sfx, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"PASS sfx_cues {a.out}: {len(sfx['cues'])} cue @fps "
          f"{sfx['fps']}, {len(merged)} digabung (<{MERGE_FRAME} "
          "frame)")
    if a.cue_check:
        audio = man.get("audio") or {}
        cues = pathlib.Path(audio["cues"])
        if not cues.is_absolute():
            cues = mpath.resolve().parent / cues
        cue_check = (pathlib.Path(__file__).resolve().parents[4]
                     / "06-audio" / "bgm-sfx-creator" / "creator"
                     / "scripts" / "cue_check.py")
        r = subprocess.run(
            [sys.executable, "-X", "utf8", "-I", str(cue_check), "--cues",
             str(cues), "--onsets", a.out],
            capture_output=True, text=True, encoding="utf-8")
        print(r.stdout, end="")
        print(r.stderr, end="", file=sys.stderr)
        if r.returncode != 0:
            print("FAIL cue_check --onsets menolak sfx_cues")
            return 1
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
