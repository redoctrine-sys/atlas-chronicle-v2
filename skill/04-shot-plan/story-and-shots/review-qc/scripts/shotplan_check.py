#!/usr/bin/env python3
"""Gate G-SHOT automatic items: validate one block shot-manifest JSON.

Contract: creator/support/manifest-contract.md.
Exit 0 PASS (manual items may still be open), 1 FAIL, 2 HELD
(recorded asset gap or Rel item-5 conflict pending Skipper).
Without --script/--vo-manifest/--asset-manifest those cross-checks
are reported NOT MEASURED, never passed silently.
Cross-stage shapes are the real ones: stage-02 vo-manifest
unit[].id_baris + teks_kanon; stage-03 asset manifest plain list
(03-raw-asset/asset-manifest-contract.md; inventory name/status or
selection id/status). Asset status class is read from that
manifest, never from a beat's own declaration:
withdrawn/superseded FAIL at any stage, candidate/TEST FAIL at
render (render requires locked), UNSELECTED is HELD at sheet
stage (selection pending Skipper) and FAIL at render,
unclassified FAILs NOT MEASURED.
[TEST] items (potong_kata, pop-up placement, vonis_fullscreen,
effect kata_pemicu, teks_layar/efek.data production codes,
frame_km vs kanvas.frame_km, alasan_zoom, and G-SHOT 15-18:
join reasons/eye anchor, spoken labels + reading floor, graphic
lag, pacing distribution) WARN only; they do not hold the gate
until Skipper locks them. Pacing is printed as an INFO distribution
(median/longest/count/longest no-new-information run; film ASL
~4-5 s [Cutting 2011, study] as labelled reference) — no score,
no target. Items 19-21 are manual (checklist). [LOCKED] items (zoom
trigger word, war/micro frame_km, fallback 0, coverage) FAIL.

2026-12-26 Opus bedah shot-plan A1-A6 contract: efek[] carries
mulai/target/redup/keadaan_akhir and its motion mode is derived
from jenis (never typed; a typed mode_gerak that disagrees WARNs),
the longest empty gap on a map beat is measured from efek mulai
times (head/interior/tail), fungsi_kalimat is checked against the
visual-choice table, and sync tolerance is one table per kind
(cut/efek/still). Those are [TEST] (G-SHOT 22, 24, and the cut row
of 17): missing fields WARN, figures WARN, gate not held. Two
parts FAIL because the underlying rule is already [LOCKED]:
jangkar_lokasi on every map beat (environment §1B, 2026-12-26
13:48) and declared furniture[] against environment §1A
(2026-12-26 13:46; banner on war/micro or with troops FAILs), plus
still/data keyword lag > 1 s (still ST-37). A zoom beat with
gerak=tahan needs no kata_pemicu (camera holds); a declared one
must still be in the VO.
"""
import argparse, hashlib, json, math, pathlib, re, statistics, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4]
                       / "03-raw-asset"))
from asset_manifest import classify_status, entry_refs, load_manifest

PERAN = {"peta", "still", "data", "rel"}
ZOOM_OK = {"kontinu", "war", "micro"}
GERAK = {"zoom-in", "zoom-out", "pan", "tahan"}
ALASAN_SAMBUNGAN = {"info-baru", "ikut-gerak", "orientasi", "napas"}  # [TEST 2026-12-25] item 15
RUMUS_BACA = {"beegnyc", "agent-video-editor"}  # [TEST 2026-12-25] item 16, never averaged
# [LOCKED environment §1B 2026-12-26] zoom location anchor kinds
JANGKAR_JENIS = {"laut", "sungai", "pegunungan", "danau", "garis-pantai",
                 "kota-berlabel", "wilayah-berlabel", "inset"}
JANGKAR_BERLABEL = {"kota-berlabel", "wilayah-berlabel", "inset"}  # label/inset IS the anchor
CARA_BACA = {"berlabel", "bentuk"}
# furniture[] vocabulary; behaviour per zoom is environment §1A [LOCKED]
FURNITURE = {"banner", "pasukan", "shield", "inset", "legend", "kompas",
             "scale-bar", "label-wilayah", "label-kota", "tahun",
             "kartu-tanggal", "subtitle", "border"}
# [TEST 2026-12-26 Opus A4] fungsi_kalimat -> expected visual.
# Value: (peran, keluarga_data or None, popup_ok)
FUNGSI_VISUAL = {
    "di-mana-ke-mana": ("peta", None, False),
    "siapa": ("data", "tokoh", True),            # kartu tokoh, or pop-up on map
    "hubungan-keluarga": ("data", "relasi", False),
    "angka-diperselisihkan": ("data", "klaim-banding", False),
    "sebab-akibat": ("data", "rantai", False),
    "dampak-manusia": ("still", None, False),
    "peristiwa": ("data", "peristiwa", False),   # 5th data family, not in Opus table
}
KELUARGA_DATA = {"tokoh", "peristiwa", "klaim-banding", "relasi", "rantai"}
# [TEST 2026-12-26 Opus A5] motion mode derived from efek.jenis, never
# typed: lines/circles/highlights stepped; wash/troops/camera continuous.
# Kinds not listed have no derived mode yet (NOT MEASURED, not guessed).
MODE_EFEK = {
    "route-draw": "stepped", "arrow-grow": "stepped",
    "leader-grow": "stepped", "highlight": "stepped", "dim": "stepped",
    "container-fill": "stepped", "label-stagger": "stepped",
    "pin-drop": "stepped", "contact-pop": "stepped",
    "hatch-grow": "stepped", "counter": "stepped",
    "wash-reveal": "kontinu", "border-morph": "kontinu",
    "merge": "kontinu", "trail-fade": "kontinu",
}

def is_num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
CODE_RE = re.compile(r"(SP-\d+|BELUM ADA|vonis_|status\s*:|TODO|UNVERIFIED|\b[A-Z]\d+-\d+[a-z]?\b)")

def word_in(phrase, text):
    return bool(phrase) and re.search(r"(?<!\w)" + re.escape(phrase) + r"(?!\w)", text or "") is not None

def check_asset_status(k, ref, assets, stage, fails, warns, held=None):
    """Status class from the stage-03 asset manifest list, not the beat."""
    if ref not in assets:
        fails.append(f"{k}: aset_ref {ref!r} not in asset manifest")
        return
    status = classify_status(assets[ref])
    if status == "locked":
        return
    if status == "superseded":
        fails.append(f"{k}: aset_ref {ref!r} status {status} in asset manifest: withdrawn asset is unusable")
    elif status == "test":
        if stage == "render":
            fails.append(f"{k}: aset_ref {ref!r} status {status} in asset manifest: render requires locked")
        else:
            warns.append(f"{k}: aset_ref {ref!r} status {status} in asset manifest: not locked yet (sheet stage)")
    elif status == "unselected":
        if stage == "render":
            fails.append(f"{k}: aset_ref {ref!r} UNSELECTED in asset manifest: selection pending Skipper, render requires locked")
        elif held is not None:
            held.append(f"{k}: aset_ref {ref!r} UNSELECTED in asset manifest: selection pending Skipper, not decided here")
        else:
            warns.append(f"{k}: aset_ref {ref!r} UNSELECTED (sheet stage)")
    else:
        fails.append(f"{k}: aset_ref {ref!r} status {assets[ref]!r} in asset manifest not recognised: NOT MEASURED")

def check_furniture(k, b, fails, warns):
    """Declared furniture[] against environment §1A [LOCKED 2026-12-26].

    Entries are names, or {jenis, sifat: sementara|permanen} where the
    temporary/permanent distinction matters (inset/legend). Missing
    declaration on a map beat WARNs [TEST item 23] — absence is not
    proof of violation; a declared violation of §1A FAILs. Compass /
    scale-bar zoom bands are numeric [TEST] in §1A, not gated here.
    """
    furn = b.get("furniture")
    if furn is None:
        if b.get("peran") == "peta":
            warns.append(f"{k}: furniture[] not declared on map beat; §1A check NOT MEASURED "
                         "[TEST item 23: warns, does not hold gate]")
        return
    if not isinstance(furn, list):
        warns.append(f"{k}: furniture must be a list [TEST item 23: warns, does not hold gate]")
        return
    jenis_list, sifat = [], {}
    for entry in furn:
        if isinstance(entry, str):
            jenis_list.append(entry)
        elif isinstance(entry, dict) and isinstance(entry.get("jenis"), str):
            jenis_list.append(entry["jenis"])
            sifat[entry["jenis"]] = entry.get("sifat")
        else:
            warns.append(f"{k}: furniture entry {entry!r} not a name or {{jenis, sifat}} "
                         "[TEST item 23: warns, does not hold gate]")
    for j in jenis_list:
        if j not in FURNITURE:
            warns.append(f"{k}: furniture {j!r} not in {sorted(FURNITURE)} "
                         "[TEST item 23: warns, does not hold gate]")
    present = set(jenis_list)
    zoom_jenis = (b.get("zoom") or {}).get("jenis") if b.get("peran") == "peta" else None
    war_micro = zoom_jenis in ("war", "micro")
    troops_declared = "pasukan" in present or bool(b.get("pasukan"))
    if "banner" in present and war_micro:
        fails.append(f"{k}: banner on {zoom_jenis} beat (environment §1A locked: banner world-theatre only)")
    if "banner" in present and b.get("peran") != "peta":
        fails.append(f"{k}: banner on non-map beat (environment §1A locked: banner is map furniture, world-theatre only)")
    if "banner" in present and troops_declared:
        fails.append(f"{k}: banner together with troop block (environment §1A locked: never together, no morph)")
    if "pasukan" in present and not war_micro:
        fails.append(f"{k}: troop-block furniture outside war/micro (environment §1A locked: troop + leader shield war/micro only)")
    if "shield" in present and not war_micro:
        fails.append(f"{k}: leader shield furniture outside war/micro (environment §1A locked)")
    if "inset" in present and not war_micro:
        fails.append(f"{k}: inset outside war/micro (environment §1A locked: conditional brief inset only after war/micro cut)")
    for j in ("inset", "legend"):
        if sifat.get(j) == "permanen":
            fails.append(f"{k}: permanent {j} (environment §1A locked: conditional/brief, then fade)")
    if "kartu-tanggal" in present and not war_micro:
        fails.append(f"{k}: date card outside war/micro (environment §1A locked: it replaces the year at war/micro)")
    if "tahun" in present and war_micro:
        fails.append(f"{k}: year furniture on {zoom_jenis} beat (environment §1A locked: date card replaces it)")
    if jenis_list.count("label-wilayah") > 3:
        warns.append(f"{k}: {jenis_list.count('label-wilayah')} territory labels declared; §1A allows at most 2-3 at close zoom "
                     "[TEST item 23: warns, does not hold gate]")
    if b.get("peran") == "peta" and "subtitle" not in present:
        warns.append(f"{k}: subtitle not in furniture[] (§1A: subtitle always, quote cards excepted) "
                     "[TEST item 23: warns, does not hold gate]")

def check(m, stage="render", script_bytes=None, vo_units=None, assets=None):
    fails, warns, held, infos = [], [], [], []
    beats = m.get("beats") or []
    if not m.get("naskah_sha256"):
        fails.append("header: naskah_sha256 missing")
    elif script_bytes is not None:
        if hashlib.sha256(script_bytes).hexdigest() != m["naskah_sha256"]:
            fails.append("header: naskah_sha256 != sha256(--script)")
    else:
        (held if stage=="render" else warns).append("NOT MEASURED: script sha256 (no --script)")
    if vo_units is None:
        (held if stage=="render" else warns).append("NOT MEASURED: vo text vs vo-manifest (no --vo-manifest)")
    if assets is None:
        (held if stage=="render" else warns).append("NOT MEASURED: aset_ref resolution (no --asset-manifest)")
    if not beats:
        fails.append("0 beats examined"); return fails, warns, held, infos
    wajib = m.get("baris_wajib") or []
    if not wajib:
        fails.append("baris_wajib missing/empty: coverage check cannot be disabled")
    if beats[0].get("peran") != "rel":
        fails.append("first beat must be the opening rel beat")
    seen, covered, prev_frame, img_hash = set(), [], None, {}
    nm_mode = nm_fungsi = nm_cut_lag = 0
    gap_records = []  # (longest empty gap s, kode) per measured map beat
    for b in beats:
        k = b.get("kode", "?")
        if k in seen: fails.append(f"{k}: duplicate kode")
        seen.add(k)
        for f in ("kode", "vo", "peran"):
            if not b.get(f): fails.append(f"{k}: mandatory field {f} missing/empty")
        if not isinstance(b.get("baris"), list) or (not b["baris"] and b.get("peran") != "rel"):
            fails.append(f"{k}: baris[] missing/empty (only rel beats may be empty)")
        if b.get("peran") not in PERAN:
            fails.append(f"{k}: peran {b.get('peran')!r} invalid")
        covered += b.get("baris") or []
        if vo_units is not None:
            for code in b.get("baris") or []:
                if code not in vo_units:
                    fails.append(f"{k}: baris {code} not in vo-manifest")
            joined = " ".join(vo_units[c] for c in b.get("baris") or [] if c in vo_units)
            if (b.get("baris") and not joined) or (joined and b.get("vo") != joined):
                fails.append(f"{k}: vo != vo-manifest teks_kanon for its baris")
        if not b.get("aset_ref"):
            celah = b.get("celah_aset")
            if isinstance(celah, dict) and all(celah.get(x) for x in ("aset", "alasan", "keputusan_fallback")):
                held.append(f"{k}: recorded asset gap {celah['aset']} — DRAFT, not sheet/render ready")
            else:
                fails.append(f"{k}: no aset_ref and celah_aset not {{aset,alasan,keputusan_fallback}}")
        elif assets is not None:
            refs = b["aset_ref"] if isinstance(b["aset_ref"], list) else [b["aset_ref"]]
            for ref in refs:
                check_asset_status(k, ref, assets, stage, fails, warns, held)
        if assets is not None:
            extra_refs = []
            pop0 = b.get("popup")
            if isinstance(pop0, dict) and pop0.get("aset_ref"):
                extra_refs.append(pop0["aset_ref"])
            for im in b.get("gambar") or []:
                if isinstance(im, dict) and im.get("aset_ref"):
                    extra_refs.append(im["aset_ref"])
            for ref in extra_refs:
                check_asset_status(k, ref, assets, stage, fails, warns, held)
        fb = b.get("fallback")
        if not isinstance(fb, int) or isinstance(fb, bool) or fb != 0:
            fails.append(f"{k}: fallback must be integer 0, got {fb!r}")
        dur = b.get("durasi_detik")
        if isinstance(dur, bool) or not isinstance(dur, (int, float)) or not math.isfinite(dur) or dur <= 0:
            fails.append(f"{k}: durasi_detik wajib > 0")
            dur = 0
        imgs = b.get("gambar") or []
        if len(imgs) > 1 and not b.get("potong_kata"):
            warns.append(f"{k}: multi-image unit without potong_kata [TEST: warns, does not hold gate]")
        if b.get("potong_kata") and not word_in(b["potong_kata"], b.get("vo")):
            warns.append(f"{k}: potong_kata not a word in vo [TEST: warns, does not hold gate]")
        for im in imgs:
            h = im.get("sha256") if isinstance(im, dict) else None
            if h and h in img_hash and not b.get("echo_of"):
                fails.append(f"{k}: duplicate image sha256 also in {img_hash[h]} without echo_of")
            if h: img_hash[h] = k
        # [TEST 2026-12-26 Opus A1/A5/A6] internal-beat contract per efek:
        # mulai (s from beat start), target, redup[] (dimmed, [] = none,
        # explicit), keadaan_akhir; mode derived from jenis, never typed.
        mulai_list = []
        for e in b.get("efek") or []:
            if not isinstance(e, dict):
                warns.append(f"{k}: efek entry not an object [TEST item 22: warns, does not hold gate]")
                continue
            if not word_in(e.get("kata_pemicu", ""), b.get("vo")):
                warns.append(f"{k}: kata_pemicu {e.get('kata_pemicu')!r} not a word/phrase in vo [TEST: warns, does not hold gate]")
            if "[BELUM ADA DI ENGINE]" in str(e.get("jenis", "")):
                (fails if stage == "render" else warns).append(
                    f"{k}: uninstalled effect" + (" cannot enter render" if stage == "render" else " (sheet stage)"))
            mulai = e.get("mulai")
            if not is_num(mulai) or mulai < 0 or (dur and mulai >= dur):
                warns.append(f"{k}: efek {e.get('jenis')!r} mulai {mulai!r} missing/not in [0, durasi_detik) "
                             "[TEST item 22: warns, does not hold gate]")
            else:
                mulai_list.append(float(mulai))
            if not (isinstance(e.get("target"), str) and e["target"].strip()):
                warns.append(f"{k}: efek {e.get('jenis')!r} target missing/empty [TEST item 22: warns, does not hold gate]")
            redup = e.get("redup")
            if not isinstance(redup, list) or not all(isinstance(x, str) and x.strip() for x in redup):
                warns.append(f"{k}: efek {e.get('jenis')!r} redup must be a list of names ([] = nothing dimmed) "
                             "[TEST item 22: warns, does not hold gate]")
            if not (isinstance(e.get("keadaan_akhir"), str) and e["keadaan_akhir"].strip()):
                warns.append(f"{k}: efek {e.get('jenis')!r} keadaan_akhir missing/empty [TEST item 22: warns, does not hold gate]")
            mode = MODE_EFEK.get(e.get("jenis"))
            if mode is None:
                nm_mode += 1
            elif e.get("mode_gerak") is not None and e["mode_gerak"] != mode:
                warns.append(f"{k}: efek {e.get('jenis')!r} mode_gerak {e['mode_gerak']!r} != derived {mode!r} "
                             "(mode is derived from jenis, never typed) [TEST item 22: warns, does not hold gate]")
        if mulai_list != sorted(mulai_list):
            warns.append(f"{k}: efek not ordered by mulai {mulai_list} [TEST item 22: warns, does not hold gate]")
        # [TEST 2026-12-26 Opus A4] visual choice by sentence function
        if b.get("peran") != "rel":
            fungsi = b.get("fungsi_kalimat")
            if fungsi not in FUNGSI_VISUAL:
                nm_fungsi += 1
                warns.append(f"{k}: fungsi_kalimat {fungsi!r} missing/not in {sorted(FUNGSI_VISUAL)} "
                             "[TEST item 24: warns, does not hold gate]")
            else:
                peran_want, keluarga_want, popup_ok = FUNGSI_VISUAL[fungsi]
                keluarga = b.get("keluarga_data")
                if b.get("peran") == "data" and keluarga not in KELUARGA_DATA:
                    warns.append(f"{k}: keluarga_data {keluarga!r} missing/not in {sorted(KELUARGA_DATA)} "
                                 "[TEST item 24: warns, does not hold gate]")
                match = (b.get("peran") == peran_want
                         and (keluarga_want is None or keluarga == keluarga_want)) \
                    or (popup_ok and b.get("peran") == "peta" and bool(b.get("popup")))
                if not match:
                    want = peran_want + (f"/{keluarga_want}" if keluarga_want else "")
                    got = str(b.get("peran")) + (f"/{keluarga}" if keluarga else "")
                    if isinstance(b.get("alasan_visual"), str) and b["alasan_visual"].strip():
                        infos.append(f"{k}: fungsi_kalimat {fungsi} wants {want}, beat is {got}; "
                                     f"alasan_visual recorded [TEST item 24]")
                    else:
                        warns.append(f"{k}: fungsi_kalimat {fungsi} wants {want}, beat is {got}, "
                                     "no alasan_visual [TEST item 24: warns, does not hold gate]")
        tl = b.get("teks_layar")
        if tl is None: tl = []
        if not isinstance(tl, list) or not all(isinstance(x, str) for x in tl):
            warns.append(f"{k}: teks_layar must be list of strings [TEST: warns, does not hold gate]")
        else:
            for t in tl:
                if CODE_RE.search(t):
                    warns.append(f"{k}: production code/status in teks_layar: {t!r} [TEST: warns, does not hold gate]")
        if b.get("peran") == "peta":
            z = b.get("zoom") or {}
            if z.get("jenis") in ("region", "tactical"):
                fails.append(f"{k}: zoom.jenis {z['jenis']} superseded; use kontinu/war/micro")
            elif z.get("jenis") not in ZOOM_OK:
                fails.append(f"{k}: map beat without valid zoom.jenis")
            for f in ("dari", "ke", "gerak"):
                if z.get(f) in (None, ""): fails.append(f"{k}: zoom.{f} missing")
            if z.get("gerak") and z["gerak"] not in GERAK:
                fails.append(f"{k}: zoom.gerak {z['gerak']!r} invalid")
            # gerak=tahan: camera holds, no trigger word required
            # (2026-12-26 Opus A2); a declared one must still be in vo.
            if z.get("gerak") != "tahan" and not z.get("kata_pemicu"):
                fails.append(f"{k}: zoom.kata_pemicu missing (only gerak=tahan may omit it)")
            if z.get("kata_pemicu") and not word_in(z["kata_pemicu"], b.get("vo")):
                fails.append(f"{k}: zoom.kata_pemicu not a word/phrase in vo")
            # [LOCKED environment §1B] named geographic anchor per map beat
            jl = b.get("jangkar_lokasi")
            if not isinstance(jl, dict) or not all(
                    isinstance(jl.get(f), str) and jl[f].strip()
                    for f in ("nama", "jenis", "cara_baca")):
                fails.append(f"{k}: jangkar_lokasi {{nama, jenis, cara_baca}} missing/empty "
                             "on map beat (environment §1B locked: zoom never stops unnamed)")
            else:
                if jl["jenis"] not in JANGKAR_JENIS:
                    fails.append(f"{k}: jangkar_lokasi.jenis {jl['jenis']!r} not in {sorted(JANGKAR_JENIS)} (environment §1B)")
                if jl["cara_baca"] not in CARA_BACA:
                    fails.append(f"{k}: jangkar_lokasi.cara_baca {jl['cara_baca']!r} not in {sorted(CARA_BACA)} (environment §1B)")
                elif jl["jenis"] in JANGKAR_BERLABEL and jl["cara_baca"] != "berlabel":
                    fails.append(f"{k}: jangkar_lokasi {jl['jenis']} is the label/inset itself; cara_baca must be berlabel (environment §1B)")
            if not b.get("alasan_zoom"): warns.append(f"{k}: alasan_zoom missing [TEST: warns, does not hold gate]")
            if z.get("jenis") == "war" and b.get("frame_km") not in (350, 350.0):
                fails.append(f"{k}: war frame_km must be 350")
            if z.get("jenis") == "micro" and b.get("frame_km") not in (20, 20.0):
                fails.append(f"{k}: micro frame_km must be 20")
            kan = b.get("kanvas") or {}
            if kan and (b.get("frame_km") is None or kan.get("frame_km") is None
                        or b["frame_km"] != kan["frame_km"]):
                warns.append(f"{k}: frame_km != kanvas.frame_km (both required) [TEST: warns, does not hold gate]")
            check_furniture(k, b, fails, warns)
            # [TEST 2026-12-26 Opus A6] longest empty gap measured from
            # efek mulai times (head 0->first, interior, tail last->end),
            # not effect count: two effects at 0s/1s in a 10s beat leave
            # a 9s tail. Acting troops / pop-up are untimed actions: the
            # gap is then an upper bound and does not WARN.
            if dur:
                points = sorted(mulai_list)
                gaps = [points[0] if points else dur]
                gaps += [y - x for x, y in zip(points, points[1:])]
                if points:
                    gaps.append(dur - points[-1])
                longest = max(gaps)
                gap_records.append((longest, k))
                untimed = bool(b.get("popup")) or any(
                    isinstance(p, dict) and (p.get("gerak") is True or p.get("kontak") is True)
                    for p in b.get("pasukan") or [])
                if longest > 6 and not b.get("alasan_peta_lama") and not untimed:
                    warns.append(f"{k}: jeda kosong terpanjang {longest:.2f}s (>6s) without alasan_peta_lama "
                                 "[TEST item 22 figure; empty-map principle locked]")
                elif longest > 3 and not untimed:
                    warns.append(f"{k}: jeda kosong terpanjang {longest:.2f}s (>3s) "
                                 "[TEST item 22 figure; empty-map principle locked]")
            frame = (b.get("pusat"), z.get("dari"), z.get("ke"))
            if not b.get("pusat"):
                warns.append(f"{k}: map beat without pusat; same-frame check degraded")
            elif frame == prev_frame:
                warns.append(f"{k}: same map frame two beats running")
            prev_frame = frame
            pop = b.get("popup")
            if pop:
                if not isinstance(pop, dict) or not pop.get("aset_ref") or not word_in(pop.get("kata_pemicu", ""), b.get("vo")):
                    warns.append(f"{k}: popup should be {{aset_ref, kata_pemicu in vo}} on a map beat [TEST: warns, does not hold gate]")
        else:
            prev_frame = None
            check_furniture(k, b, fails, warns)
            if b.get("popup"):
                warns.append(f"{k}: popup only on map beats [TEST propagation: warns, does not hold gate]")
        if b.get("peran") == "still":
            st = b.get("still") or {}
            # still.status in the beat is a declaration, never evidence:
            # the asset-manifest status of aset_ref decides (checked above).
            if assets is not None and st.get("status") and b.get("aset_ref") in assets:
                declared = classify_status(st["status"])
                actual = classify_status(assets[b["aset_ref"]])
                if declared != actual:
                    warns.append(f"{k}: beat-declared still.status {declared!r} ignored; asset manifest says {actual!r}")
            if b.get("fullscreen") and st.get("asal_popup") and not b.get("vonis_fullscreen"):
                warns.append(f"{k}: pop-up-origin asset fullscreen without vonis_fullscreen [TEST: warns, does not hold gate]")
        if b.get("level") in ("region", "tactical"):
            fails.append(f"{k}: legacy level field {b['level']} superseded")
        if b.get("peran") != "peta" and (b.get("zoom") or {}).get("jenis") in ("region", "tactical"):
            fails.append(f"{k}: superseded zoom category on non-map beat")
        for e in b.get("efek") or []:
            data = e.get("data")
            for v in (data.values() if isinstance(data, dict) else [data]):
                if isinstance(v, str) and CODE_RE.search(v):
                    warns.append(f"{k}: production code/status in efek.data: {v!r} [TEST: warns, does not hold gate]")
        for p in b.get("pasukan") or []:
            if p.get("gerak") is not True and p.get("kontak") is not True:
                fails.append(f"{k}: troop party {p.get('pihak')!r} idle+no contact: do not draw/legend")
        if b.get("peran") == "rel":
            if b.get("peta_jenis") not in PERAN - {"rel"}:
                fails.append(f"{k}: rel beat without honest peta_jenis (peta|still|data)")
            if (b.get("hening_detik") or 0) > 0 and k not in (m.get("jn_hening") or []):
                fails.append(f"{k}: hening_detik but kode not in jn_hening")
    # --- [TEST 2026-12-25] G-SHOT 15-18: WARN only, never hold gate ---
    nm_label = nm_tahan = nm_lag = nm_zoom_timing = nm_konten = nm_baru = 0
    for idx, b in enumerate(beats):
        k = b.get("kode", "?")
        # 15 join reasons + eye-flow anchor (rel joins are locked, exempt)
        if b.get("peran") != "rel":
            tm = b.get("transisi_masuk") if isinstance(b.get("transisi_masuk"), dict) else {}
            if tm.get("alasan") not in ALASAN_SAMBUNGAN:
                warns.append(f"{k}: transisi_masuk.alasan {tm.get('alasan')!r} not in "
                             f"{sorted(ALASAN_SAMBUNGAN)} [TEST item 15: warns, does not hold gate]")
            jm = b.get("jangkar_mata") if isinstance(b.get("jangkar_mata"), dict) else {}
            dari, ke = str(jm.get("dari", "")), str(jm.get("ke", ""))
            if (("kiri" in dari and "kanan" in ke) or ("kanan" in dari and "kiri" in ke)) \
                    and tm.get("alasan") != "orientasi":
                warns.append(f"{k}: jangkar_mata jumps {dari}->{ke} without orientasi "
                             "[TEST item 15: warns, does not hold gate]")
        # 16 labels: spoken this/next beat, reading floor, no zoom while reading
        lb = b.get("label_baca") if isinstance(b.get("label_baca"), dict) else None
        if not lb:
            nm_label += 1
        if lb:
            teks = str(lb.get("teks", ""))
            nxt = beats[idx + 1].get("vo") if idx + 1 < len(beats) else ""
            if teks and not (word_in(teks, b.get("vo")) or word_in(teks, nxt)):
                warns.append(f"{k}: label_baca.teks {teks!r} not spoken this/next beat "
                             "[TEST item 16: warns, does not hold gate]")
            words = len(teks.split())
            floors = {"beegnyc": words / 3 + 1,
                      "agent-video-editor": max(1.5, words * 0.33 + 0.5)}
            rumus, lantai = lb.get("rumus"), lb.get("lantai_detik")
            if rumus not in RUMUS_BACA or not isinstance(lantai, (int, float)):
                warns.append(f"{k}: label_baca needs rumus in {sorted(RUMUS_BACA)} + lantai_detik "
                             f"(candidate floors beegnyc={floors['beegnyc']:.2f}s, "
                             f"agent-video-editor={floors['agent-video-editor']:.2f}s; never averaged) "
                             "[TEST item 16: warns, does not hold gate]")
            elif abs(lantai - floors[rumus]) > 0.05:
                warns.append(f"{k}: label_baca.lantai_detik {lantai} != {rumus} floor "
                             f"{floors[rumus]:.2f}s for {words} words "
                             "[TEST item 16: warns, does not hold gate]")
            tahan = lb.get("tahan_detik")
            if not isinstance(tahan, (int, float)):
                nm_tahan += 1
            if isinstance(tahan, (int, float)) and isinstance(lantai, (int, float)) and tahan < lantai:
                warns.append(f"{k}: label hold {tahan}s below reading floor {lantai}s "
                             "[TEST item 16: warns, does not hold gate]")
            if "baru" not in lb:
                nm_baru += 1
            if lb.get("baru") is True and b.get("peran") == "peta" \
                    and (b.get("zoom") or {}).get("gerak") in ("zoom-in", "zoom-out", "pan"):
                z_end = (b.get("zoom") or {}).get("selesai_detik")
                l_start = lb.get("mulai_detik")
                if isinstance(z_end, (int, float)) and isinstance(l_start, (int, float)):
                    if l_start < z_end:
                        warns.append(f"{k}: zoom move overlaps new label reading hold "
                                     f"(label starts {l_start}s < zoom ends {z_end}s) "
                                     "[TEST item 16: warns, does not hold gate]")
                else:
                    nm_zoom_timing += 1
        # 17 sync tolerance, one table per kind (2026-12-26 Opus A3):
        # cut [TEST] 0.3-0.8s after VO onset; efek/panel entry
        # [-0.5, +0.6]s of trigger word, content <=1s after entering;
        # still/data keyword lag <=1s [LOCKED still ST-37] FAILs beyond.
        # 05 sync-rules visual-onset target (0-300ms, max 1s) is a
        # different quantity, owned there, not re-measured here.
        cut_lag = b.get("lag_cut_detik")
        if b.get("peran") != "rel":
            if not is_num(cut_lag):
                nm_cut_lag += 1
            elif not 0.3 <= cut_lag <= 0.8:
                warns.append(f"{k}: lag_cut_detik={cut_lag}s outside [0.3, 0.8]s after VO onset "
                             "[TEST item 17 cut row: warns, does not hold gate]")
        beat_lag = b.get("lag_detik")
        if b.get("peran") in ("still", "data") and is_num(beat_lag) and beat_lag > 1:
            fails.append(f"{k}: still/data keyword lag {beat_lag}s > 1s (still ST-37 locked, ep2+ ERROR)")
        lags = [("lag_detik", b.get("lag_detik"))]
        for e in b.get("efek") or []:
            if isinstance(e, dict):
                lags.append((f"efek {e.get('jenis')!r} lag_detik", e.get("lag_detik")))
                kl = e.get("konten_lag_detik")
                if not isinstance(kl, (int, float)):
                    nm_konten += 1
                if isinstance(kl, (int, float)) and kl > 1:
                    warns.append(f"{k}: efek {e.get('jenis')!r} content {kl}s after entering (>1s) "
                                 "[TEST item 17: warns, does not hold gate]")
        for name, lag in lags:
            if not isinstance(lag, (int, float)) or isinstance(lag, bool):
                nm_lag += 1
            if isinstance(lag, (int, float)) and not isinstance(lag, bool) and (lag < -0.5 or lag > 0.6):
                warns.append(f"{k}: {name}={lag}s outside [-0.5, +0.6]s of trigger word "
                             "[TEST item 17: warns, does not hold gate]")
    infos.append(f"items 16-17 coverage [TEST]: label_baca missing on {nm_label}/{len(beats)} beats, "
                 f"tahan_detik missing {nm_tahan} (of labelled beats), lag_detik missing {nm_lag} (beat+effect entries), konten_lag_detik missing {nm_konten}, label baru flag missing {nm_baru}, "
                 f"zoom/label timing NOT MEASURED on {nm_zoom_timing} beat(s) "
                 "(need zoom.selesai_detik + label_baca.mulai_detik); "
                 f"pertanyaan_peta {'present' if any(b.get('pertanyaan_peta') for b in beats) else 'NOT MEASURED (absent)'}, "
                 f"grammar_sambungan {'present' if m.get('grammar_sambungan') else 'NOT MEASURED (absent)'}")
    if gap_records:
        longest, lk = max(gap_records)
        infos.append(f"jeda kosong terpanjang [TEST item 22]: {longest:.2f}s on {lk} "
                     f"(measured on {len(gap_records)} map beat(s) from efek mulai, "
                     "upper bound where acting troops/pop-up are untimed; "
                     "internal-beat spacing 1.5-3s is the [TEST] figure, reported not gated)")
    infos.append(f"items 22/24/17-cut coverage [TEST]: efek mode NOT MEASURED on {nm_mode} effect(s) "
                 f"(jenis outside derived-mode table), fungsi_kalimat missing/invalid on {nm_fungsi} beat(s), "
                 f"lag_cut_detik missing on {nm_cut_lag} non-rel beat(s)")
    # 18 pacing distribution: reported, never a score/target
    durs = [b["durasi_detik"] for b in beats
            if isinstance(b.get("durasi_detik"), (int, float))
            and not isinstance(b.get("durasi_detik"), bool) and b["durasi_detik"] > 0]
    if durs:
        seen_label, seen_actor, run, run_codes, best, best_codes = set(), set(), 0.0, [], 0.0, []
        for idx, b in enumerate(beats):
            dur = b.get("durasi_detik") if isinstance(b.get("durasi_detik"), (int, float)) else 0
            actors = {p.get("pihak") for p in b.get("pasukan") or [] if isinstance(p, dict)}
            label = (b.get("label_baca") or {}).get("teks") if isinstance(b.get("label_baca"), dict) else None
            new_info = (idx == 0 or b.get("peran") != beats[idx - 1].get("peran")
                        or any(isinstance(e, dict) and word_in(e.get("kata_pemicu", ""), b.get("vo"))
                               for e in b.get("efek") or [])
                        or any(isinstance(p, dict) and (p.get("gerak") is True or p.get("kontak") is True)
                               for p in b.get("pasukan") or [])
                        or bool(b.get("popup"))
                        or (label and label not in seen_label)
                        or bool(actors - seen_actor))
            if label: seen_label.add(label)
            seen_actor |= actors
            if new_info:
                # info may land at the very end of this beat, so the
                # gap ending here can reach run+dur (upper bound);
                # residual after it is at most dur, never 0
                if run + dur > best:
                    best, best_codes = run + dur, run_codes + [b.get("kode", "?")]
                run, run_codes = dur, [b.get("kode", "?")]
            else:
                run += dur; run_codes.append(b.get("kode", "?"))
            if run > best: best, best_codes = run, list(run_codes)
        infos.append(f"pacing [TEST item 18]: beats={len(durs)} median={statistics.median(durs):.2f}s "
                     f"longest_hold={max(durs):.2f}s longest_no_new_info_run_upper_bound={best:.2f}s {best_codes} "
                     "(film ASL ~4-5s [Cutting 2011, study, narrative film] labelled reference only; "
                     "no score, no target)")
        if best > 45:
            warns.append(f"pacing: {best:.2f}s without new information {best_codes} flagged for "
                         "Skipper's eye [TEST item 18, beegnyc 18 trial figure: warns, does not hold gate]")
        for i in range(len(beats) - 2):
            trio = beats[i:i + 3]
            td = [b.get("durasi_detik") for b in trio]
            if (len({b.get("peran") for b in trio}) == 1
                    and all(isinstance(d, (int, float)) and d > 0 for d in td)
                    and max(td) <= min(td) * 1.10):
                warns.append(f"pacing: 3 same-role near-equal beats {[b.get('kode') for b in trio]} "
                             f"{td}s monotony candidate [TEST item 18: warns, does not hold gate]")
    orphans = [c for c in wajib if c not in covered]
    if orphans: fails.append(f"orphan VO lines not covered: {orphans}")
    foreign = [c for c in covered if wajib and c not in wajib]
    if foreign: fails.append(f"covered lines not in baris_wajib: {foreign}")
    dup = sorted({c for c in covered if covered.count(c) > 1})
    if dup: warns.append(f"VO lines covered by >1 beat (declare merge/echo): {dup}")
    rel = m.get("rel_checklist") or {}
    for item in ("background", "rel", "script", "still"):
        if rel.get(item) != "pass":
            fails.append(f"rel_checklist.{item} must be pass, got {rel.get(item)!r}")
    for i, b in enumerate(beats):
        if b.get("peran") == "rel" and i + 1 < len(beats) and b.get("peta_jenis") != beats[i+1].get("peran"):
            fails.append(f"{b.get('kode')}: peta_jenis {b.get('peta_jenis')!r} != next beat peran {beats[i+1].get('peran')!r}")
    dest_nonmap = any(b.get("peran") == "rel" and b.get("peta_jenis") in ("still", "data") for b in beats)
    acting = {p.get("pihak") for b in beats for p in b.get("pasukan") or []
              if p.get("gerak") is True or p.get("kontak") is True}
    for party in m.get("legend") or []:
        if party not in acting:
            fails.append(f"legend party {party!r} never acts/makes contact")
    if rel.get("map") == "pass" and dest_nonmap:
        fails.append("rel_checklist.map=pass but a rel destination is still/data (item-5 conflict hidden)")
    elif rel.get("map") in ("fail", "pending") and rel.get("pending_skipper") is True and dest_nonmap:
        held.append("rel_checklist item 5 PENDING Skipper verdict — HELD, not decided here")
    elif rel.get("map") != "pass":
        fails.append(f"rel_checklist.map {rel.get('map')!r} without pending_skipper record")
    return fails, warns, held, infos

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--stage", choices=("sheet", "render"), default="render")
    ap.add_argument("--script"); ap.add_argument("--vo-manifest")
    ap.add_argument("--asset-manifest", action="append", default=[])
    a = ap.parse_args()
    m = json.load(open(a.manifest, encoding="utf-8"))
    script_bytes = open(a.script, "rb").read() if a.script else None
    vo_units = assets = None
    if a.vo_manifest:
        vm = json.load(open(a.vo_manifest, encoding="utf-8"))
        # Stage-02 real shape: unit[].id_baris + teks_kanon
        # (vo_manifest.py). Legacy units/baris + kode/id read as fallback.
        units = vm.get("unit")
        if isinstance(units, list):
            vo_units = {u.get("id_baris"): u.get("teks_kanon") or "" for u in units if isinstance(u, dict)}
        else:
            units = vm.get("units") or vm.get("baris") or []
            vo_units = {u.get("kode") or u.get("id"): u.get("teks_kanon") or u.get("teks") or "" for u in units if isinstance(u, dict)}
    if a.asset_manifest:
        # Stage-03 real shape: plain list (asset-manifest-contract.md).
        # Repeat --asset-manifest to cite several library manifests;
        # a duplicate ref with a different status class is a FAIL,
        # never a silent overwrite.
        assets = {}
        for path in a.asset_manifest:
            am = json.load(open(path, encoding="utf-8"))
            items, err = load_manifest(am)
            if err:
                print(f"FAIL asset manifest {path}: {err}")
                return 1
            for i in items:
                if not isinstance(i, dict):
                    continue
                for ref in entry_refs(i):
                    if (ref in assets and classify_status(assets[ref])
                            != classify_status(i.get("status"))):
                        print(f"FAIL asset ref {ref!r} has conflicting "
                              "status classes across manifests")
                        return 1
                    assets.setdefault(ref, i.get("status"))
    fails, warns, held, infos = check(m, a.stage, script_bytes, vo_units, assets)
    beats = m.get("beats") or []
    print(f"examined: beats={len(beats)} assets={sum(1 for b in beats if b.get('aset_ref'))} "
          f"transitions={sum(1 for b in beats if b.get('peran')=='rel')}")
    for i in infos: print(f"INFO {i}")
    for w in warns: print(f"WARN {w}")
    for h in held: print(f"HELD {h}")
    for f in fails: print(f"FAIL {f}")
    if fails:
        print("G-SHOT automatic: FAIL"); return 1
    if held:
        print("G-SHOT automatic: HELD (pending verdict / asset gap; manual items open)"); return 2
    print("G-SHOT automatic: PASS (manual items still open)"); return 0

if __name__ == "__main__":
    sys.exit(main())
