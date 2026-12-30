#!/usr/bin/env python3
"""Fixture gate: good manifest is HELD only by pending Rel item 5;
bad and Opus-review manifests FAIL on each named gap.

Probes 04-E cover [TEST 2026-12-25] G-SHOT 15-18: every new item
WARNs (or prints INFO pacing) without holding the gate.
Probes 04-F cover the 2026-12-26 Opus A1-A6 contract (G-SHOT
17-cut/22/23/24): efek mulai/target/redup/keadaan_akhir + derived
mode, longest empty gap, fungsi_kalimat table, cut lag WARN [TEST];
jangkar_lokasi (§1B), banner/furniture (§1A), still lag >1s
(ST-37) FAIL [LOCKED]; gerak=tahan without kata_pemicu passes.
Probes 04-G cover the 2026-12-26 Opus pre-render gate review:
mask gate + composite base (§1D), furniture tightening (§1A,
scale-bar removed, compass war/micro), tahan dari==ke, anchor
name/label/inset, ST-37 missing HELD + lag-row unification,
gap masking, wrong-type readable FAIL.
Probes 04-H cover lane D2 (Opus review 612bd25 celah 1-9 + false
FAIL list): negara_vo without VO evidence FAILs, mask missing
HELDs, polos needs manifest evidence, furniture matched to
pasukan/kontak both ways, banner cloth vs banner-nama vs leader
shield triggers, duplicate/conflicting entries, negative lag,
river/sea anchor labels, alias outside the 18, aset_ref wrong
type, efek name sync with efek_beat.JENIS, kartu tokoh/family
tree vocabulary, hash-bound G-SHOT bukti, Paradox two credits.
Two 04-F/04-G probes that ratified the old holes are reversed
in place (banner+pasukan[] kontinu PASSes; Mamluks declared
without VO evidence FAILs).
Probes 04-K cover lane A rescan P0 1-11 (2026-12-27):
frame_km/zoom km wajib numerik (kosong FAIL render), environment
<=5% terukur dari bbox frame terburuk, deklarasi_warna subtitle
light + tahun merah hanya saat berganti, landmark_terrain tiap
beat peta, field mesin inventaris dipakai, episode-material
bukan pending selection. The old 04-C kanvas-mismatch WARN probe
is reversed in place: mismatch FAILs now.
Probes 04-J cover inventaris raw asset keseluruhan per beat
[LOCKED Skipper 2026-12-27 14:19]: category list read from the
real 03-raw-asset folders (SKILL.md dirs) at check time, every
beat dipakai+ref or tidak-dipakai+alasan per category, missing/
empty/reasonless/unknown/contradicting FAIL, road/label layer
must be named in the ref (§1G/§1H), pin-api dipakai FAIL, and a
new folder stales the hash-bound bukti.
Probes 04-L cover wash highlight vs land/sea [LOCKED Skipper
2026-12-27 15:55, environment §1M]: beat ber-mask wajib
deklarasi_warna.wash=[{negara, rgb}] per negara mask, pigmen
ΔE CIE76 < 35 terhadap ramp darat/sea/inti sungai palet v4
FAIL (dekat sea + dekat land), Abbasid biru terkunci
(196,64,38) vermilion UJI PASS, biru laut FAIL, tanpa deklarasi/kosong/bukan rgb FAIL;
label power/city/river tanpa wash PASS (highlight di wash).
Probes 04-N cover skema kanonik 04-08 (review Opus P0-5/P0-7,
2026-12-28): kontinu tanpa deklarasi model 30s FAIL di 04,
war tanpa deklarasi PASS, subtitle_kartu satu pada satu
waktu, alias deprecated environment_persen/banner[] WARN.
Probes 04-O cover lima vonis terkunci Skipper 2026-12-28
07:03 WIB "Kunci kelimanya sesuai saranmu": fps 24 ep2+,
jalur_renderer render_frame_peta.py (v1 FAIL), burn-in
subtitle assembly 07 (segmen 05 terbakar non-UJI FAIL, UJI
PASS), wash hilang sejak wash penuh, mask TEST + banner
UJI belum dikunci (klaim terkunci FAIL).
Probes 04-P cover urutan prolog terkunci lane REL
(2026-12-28): beat prolog pertama/peran rel wajib
urutan_prolog persis rel-thumbnail -> rel-timeline ->
match-zoom-tile-prolog -> world-non-wash + rel_prolog
lengkap (tile world-map, fase urut jumlah = durasi,
aset_ref + inventaris ref persis); hilang/tertukar FAIL.
Rel antarblok fixture-good tanpa deklarasi prolog PASS
(batas gate, bukan dipaksa urutan prolog).
Cross-stage probes (P0 04-A/04-B/04-C) use the real shapes:
stage-02 vo-manifest unit[].id_baris + teks_kanon
(fixture-vo-manifest.json, as vo_manifest.py writes it) and stage-03
asset manifest plain list (fixture-asset-manifest.json). Each probe
breaks exactly one thing: it must FAIL, or for [TEST] items WARN
without holding the gate."""
import copy, hashlib, json, pathlib, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
CHECK = HERE.parent / "scripts" / "shotplan_check.py"
def run(name, *extra):
    r = subprocess.run([sys.executable, "-X", "utf8", "-I", str(CHECK), "--manifest", str(HERE / name), *extra],
                       capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout
def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))

def main():
    rc, out = run("fixture-good.json", "--stage", "sheet")
    assert rc == 0 and "PASS" in out, out
    rc, out = run("fixture-good.json")
    assert rc == 2 and "NOT MEASURED" in out and "FAIL" not in out, out
    rc, out = run("fixture-bad.json")
    assert rc == 1, out
    for n in ("orphan", "superseded", "kata_pemicu", "fallback", "idle+no contact", "teks_layar",
              "jangkar_lokasi", "banner on war"):
        assert n in out, (n, out)
    rc, out = run("fixture-opus.json")
    assert rc == 1, out
    for n in ("rel_checklist.background", "baris_wajib", "celah_aset", "teks_layar must be list",
              "fallback must be integer 0", "durasi_detik", "zoom.kata_pemicu", "first beat must be",
              "jangkar_lokasi"):
        assert n in out, (n, out)

    # --- cross-stage probes: full inputs, render stage, real shapes ---
    good, vo, assets = load("fixture-good.json"), load("fixture-vo-manifest.json"), load("fixture-asset-manifest.json")
    script = b"locked script fixture\n"
    good["naskah_sha256"] = hashlib.sha256(script).hexdigest()
    probes = 0
    with tempfile.TemporaryDirectory() as td:
        td = pathlib.Path(td)
        (td / "script.md").write_bytes(script)
        def probe(manifest=None, vo_m=None, asset_m=None, stage="render",
                  sync_inv=True):
            manifest = copy.deepcopy(manifest or good)
            if sync_inv:
                # A probe that changes beat content (peran/pasukan/
                # furniture) for another rule also updates the
                # inventory, as a planner would; 04-J probes pass
                # sync_inv=False to break the inventory itself.
                for b in manifest.get("beats", []) if isinstance(manifest.get("beats"), list) else []:
                    if not isinstance(b, dict):
                        continue
                    if b.get("peran") == "peta":
                        b.setdefault("deklarasi_layer", [
                            "base-map", "base-wash",
                            "wash-area-aktif", "sungai-jalan",
                            "pin-kota", "troop-banner", "label",
                            "furniture", "chip-tahun",
                            "subtitle"])
                    # Geometri kontrak paket 1 Lane B ikut
                    # disinkronkan seperti planner: mask_ref
                    # mengikuti mask[]/vo, panel frame mengikuti
                    # zoom dari/ke_km, posisi pasukan terisi.
                    if isinstance(b.get("mask"), list) \
                            and isinstance(b.get("mask_ref"), list):
                        lama = {e.get("negara"): e for e in
                                b["mask_ref"]
                                if isinstance(e, dict)}
                        kata0 = (b.get("vo") or "Baghdad").split()[0].strip(".,")
                        b["mask_ref"] = [{
                            "negara": n,
                            "ref": (lama.get(n) or {}).get(
                                "ref", "env/mask-abbasid"),
                            "tahun": (lama.get(n) or {}).get(
                                "tahun", 1258),
                            "kata_pemicu_wash": (
                                (lama.get(n) or {}).get(
                                    "kata_pemicu_wash")
                                if (lama.get(n) or {}).get(
                                    "kata_pemicu_wash")
                                and (lama.get(n) or {}).get(
                                    "kata_pemicu_wash", "")
                                .lower() in (b.get("vo") or "")
                                .lower() else kata0)}
                            for n in b["mask"]]
                    panel = b.get("panel")
                    z = b.get("zoom") if isinstance(
                        b.get("zoom"), dict) else {}
                    if isinstance(panel, list) and panel:
                        if isinstance(z.get("dari_km"),
                                      (int, float)):
                            panel[0]["frame_km"] = z["dari_km"]
                        if isinstance(z.get("ke_km"),
                                      (int, float)):
                            panel[-1]["frame_km"] = z["ke_km"]
                    for pasukan in b.get("pasukan") or []:
                        if isinstance(pasukan, dict):
                            pasukan.setdefault(
                                "posisi",
                                {"lonlat": [44.0, 33.5],
                                 "tinggi": 120})
                    inv = b.get("inventaris_aset")
                    if not isinstance(inv, dict):
                        continue
                    jl = b.get("jangkar_lokasi")
                    if isinstance(jl, dict) and jl.get("jenis") in (
                            "pegunungan", "laut", "sungai", "danau",
                            "pantai", "garis-pantai"):
                        jenis = ("pantai" if jl["jenis"] == "garis-pantai"
                                 else jl["jenis"])
                        lm = b.setdefault("landmark_terrain", [])
                        if not any(isinstance(e, dict)
                                   and e.get("nama") == jl.get("nama")
                                   for e in lm):
                            lm.append({"jenis": jenis,
                                       "nama": jl.get("nama"),
                                       "cara_baca": jl.get(
                                           "cara_baca", "bentuk")})
                    furn = {e if isinstance(e, str) else e.get("jenis")
                            for e in b.get("furniture") or []
                            if isinstance(e, (str, dict))}
                    need = set()
                    if b.get("peran") == "peta": need.add("environment")
                    if b.get("peran") == "still": need.add("still")
                    if b.get("peran") == "data": need.add("data-sheets")
                    if b.get("pasukan"): need.add("troop")
                    if furn & {"banner", "banner-nama", "label-pasukan"}:
                        need.add("banner-label")
                    for lab in b.get("labels") or []:
                        bn = lab.get("banner_nama") if isinstance(lab, dict) else None
                        if isinstance(bn, dict) and bn.get("sumber_coa") in ("coa", "flag"):
                            need.add(bn["sumber_coa"])
                    for pas in b.get("pasukan") or []:
                        bn = pas.get("banner") if isinstance(pas, dict) else None
                        if isinstance(bn, dict) and bn.get("sumber_coa") in ("coa", "flag"):
                            need.add(bn["sumber_coa"])
                    if furn & {"shield", "shield-kota"}: need.add("shield")
                    if "city-pin" in furn: need.add("city-pin")
                    if "kapal" in furn: need.add("ship")
                    if "contact" in furn: need.add("panah-contact")
                    simbol = {e.get("jenis") for e in b.get("simbol") or []
                              if isinstance(e, dict)} if isinstance(
                                  b.get("simbol"), list) else set()
                    if any(str(x).startswith("panah-") for x in simbol):
                        need.add("panah-gerak")
                    if simbol & {"ponton", "tanggul", "mesin-kepung", "ford"}:
                        need.add("kepung")
                    if "kapal" in simbol: need.add("ship")
                    if "contact" in simbol: need.add("panah-contact")
                    if simbol & {"pin-besar", "pin-sedang", "pin-kecil"}:
                        need.add("city-pin")
                    if furn & {"subtitle", "label-kota", "label-wilayah",
                               "label-sungai", "label-laut", "label-danau",
                               "label-pegunungan", "label-geografi",
                               "label-ai", "tahun", "kartu-tanggal",
                               "judul-act", "kartu-quote", "legend",
                               "inset"}:
                        need.add("typography")
                    if (b.get("peran") == "peta" and isinstance(
                            b.get("zoom"), dict)
                            and b["zoom"].get("jenis") == "kontinu"
                            and isinstance(inv.get("environment"), dict)):
                        inv["environment"].setdefault("sublayer", {
                            "kota": {"status": "dipakai",
                                     "ref": "probe sync daftar kota"},
                            "label": {"status": "dipakai",
                                      "ref": "probe sync label penamaan"},
                            "jalan": {"status": "dipakai",
                                      "ref": "probe sync road jalan layer"}})
                    for cat, e in inv.items():
                        if isinstance(e, dict) and e.get("status") == "dipakai":
                            e.setdefault("trigger", f"probe sync {cat}")
                            e.setdefault("ukuran", [36, 88] if cat == "troop"
                                         else [200, 200])
                            e.setdefault("wash_state", "tidak-relevan")
                            e.setdefault("palet", "palet-v4")
                            if b.get("peran") == "peta" and b.get("frame_km"):
                                e["zoom_frame_km"] = b["frame_km"]
                            if cat == "environment" and isinstance(
                                    b.get("mask"), list):
                                e["wash_state"] = ("wash" if b["mask"]
                                                   else "non-wash")
                    for cat in need:
                        if (inv.get(cat) or {}).get("status") != "dipakai":
                            inv[cat] = {"status": "dipakai",
                                        "ref": f"probe sync {cat} label penamaan",
                                        "trigger": f"probe sync {cat}",
                                        "ukuran": [36, 88] if cat == "troop"
                                        else [200, 200],
                                        "wash_state": "tidak-relevan",
                                        "palet": "palet-v4"}
                            if b.get("peran") == "peta":
                                inv[cat]["zoom_frame_km"] = b.get("frame_km")
                                if cat == "environment":
                                    inv[cat]["wash_state"] = (
                                        "wash" if b.get("mask")
                                        else "non-wash")
            (td / "m.json").write_text(json.dumps(manifest), encoding="utf-8", newline="\n")
            (td / "vo.json").write_text(json.dumps(vo_m or vo), encoding="utf-8", newline="\n")
            (td / "aset.json").write_text(json.dumps(asset_m or assets), encoding="utf-8", newline="\n")
            r = subprocess.run([sys.executable, "-X", "utf8", "-I", str(CHECK), "--manifest", str(td / "m.json"),
                                "--stage", stage, "--script", str(td / "script.md"),
                                "--vo-manifest", str(td / "vo.json"),
                                "--asset-manifest", str(td / "aset.json")],
                               capture_output=True, text=True, encoding="utf-8")
            return r.returncode, r.stdout + r.stderr
        def expect(name, cond, out):
            nonlocal probes; probes += 1
            assert cond, (name, out)
            print(f"[PASS] {name}")

        # 04-A: real stage-02 shape passes at render with full inputs
        rc, out = probe(); expect("04-A real vo unit[] + asset plain list render PASS", rc == 0 and "PASS" in out, out)
        v = copy.deepcopy(vo); v["unit"][1]["teks_kanon"] = "In Damascus, the caliph waited."
        rc, out = probe(vo_m=v); expect("04-A one teks_kanon changed FAILs", rc == 1 and "teks_kanon" in out, out)
        v = copy.deepcopy(vo); v["unit"][1]["id_baris"] = "B1-99"
        rc, out = probe(vo_m=v); expect("04-A one id_baris renamed FAILs", rc == 1 and "not in vo-manifest" in out, out)

        # 04-B: status from asset manifest list, beat declaration ignored
        for status, stage, want_rc, needle in (
                ("withdrawn", "render", 1, "withdrawn"), ("withdrawn", "sheet", 1, "withdrawn"),
                ("candidate", "render", 1, "render requires locked"),
                ("TEST", "render", 1, "render requires locked"),
                ("candidate", "sheet", 0, "not locked yet")):
            a = copy.deepcopy(assets)
            for it in a:
                if it["id"] == "still/library": it["status"] = status
            # beat still declares still.status=locked; manifest must win
            rc, out = probe(asset_m=a, stage=stage)
            expect(f"04-B still {status} at {stage} -> exit {want_rc}",
                   rc == want_rc and needle in out, out)
        a = [i for i in copy.deepcopy(assets) if i["id"] != "still/library"]
        rc, out = probe(asset_m=a); expect("04-B aset_ref absent from asset list FAILs",
                                           rc == 1 and "not in asset manifest" in out, out)

        # 04-C: [TEST] warns, never holds the gate
        m = copy.deepcopy(good)
        m["beats"][3]["gambar"] = [{"sha256": "e" * 64}, {"sha256": "f" * 64}]
        rc, out = probe(manifest=m); expect("04-C multi-image without potong_kata WARNs, PASS",
                                            rc == 0 and "WARN" in out and "potong_kata" in out, out)
        m = copy.deepcopy(good)
        m["beats"][3]["popup"] = {"aset_ref": "still/library", "kata_pemicu": "library"}
        rc, out = probe(manifest=m); expect("04-C popup on still beat WARNs, PASS",
                                            rc == 0 and "WARN" in out and "popup only on map" in out, out)
        m = copy.deepcopy(good)
        m["beats"][3]["fullscreen"] = True; m["beats"][3]["still"]["asal_popup"] = True
        rc, out = probe(manifest=m); expect("04-C fullscreen without vonis_fullscreen WARNs, PASS",
                                            rc == 0 and "WARN" in out and "vonis_fullscreen" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["efek"][0]["kata_pemicu"] = "Damascus"
        rc, out = probe(manifest=m); expect("04-C effect kata_pemicu not in vo WARNs, PASS",
                                            rc == 0 and "WARN" in out and "kata_pemicu" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["teks_layar"] = ["B1-01 status: UNVERIFIED"]
        rc, out = probe(manifest=m); expect("04-C production code in teks_layar WARNs, PASS",
                                            rc == 0 and "WARN" in out and "teks_layar" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["kanvas"]["frame_km"] = 900
        rc, out = probe(manifest=m); expect("04-K frame_km != kanvas.frame_km FAILs (reversed 04-C)",
                                            rc == 1 and "frame_km 800 != kanvas.frame_km 900" in out, out)
        # but a withdrawn popup asset is a locked-rule FAIL, not [TEST]
        m = copy.deepcopy(good)
        m["beats"][1]["popup"] = {"aset_ref": "still/library", "kata_pemicu": "Baghdad"}
        a = copy.deepcopy(assets)
        for it in a:
            if it["id"] == "still/library": it["status"] = "withdrawn"
        rc, out = probe(manifest=m, asset_m=a)
        expect("04-B/C withdrawn popup asset still FAILs", rc == 1 and "withdrawn" in out, out)


        # 04-D: UNSELECTED (real inventory wording) HELD at sheet, FAIL render
        a = copy.deepcopy(assets)
        for it in a:
            if it["id"] == "still/library":
                it["status"] = "locked form; UNSELECTED \u2014 awaiting Skipper selection"
        rc, out = probe(asset_m=a, stage="sheet")
        expect("04-D UNSELECTED sheet HELD pending Skipper",
               rc == 2 and "UNSELECTED" in out and "pending Skipper" in out, out)
        rc, out = probe(asset_m=a, stage="render")
        expect("04-D UNSELECTED render FAILs", rc == 1 and "UNSELECTED" in out, out)
        # legacy wrapper rejected by name, never crash
        rc, out = probe(asset_m={"items": assets})
        expect("04-D legacy items[] wrapper FAILs, no crash",
               rc == 1 and "plain list" in out and "Traceback" not in out, out)
        # real repo manifest: locked environment entry resolves by name
        real = (HERE.parents[3] / "03-raw-asset" / "environment"
                / "result" / "MANIFEST.json")
        if real.is_file():
            m = copy.deepcopy(good)
            m["beats"][1]["aset_ref"] = "base-map/20261227-baghdad-environment-base-map-palet-v4-sheet.png"
            m["beats"][1]["jenis_base"] = "komposit"  # honest: §1D composite
            # panel base_ref ikut base komposit yang sama
            # (kontrak geometri paket 1 Lane B)
            for panel in m["beats"][1].get("panel") or []:
                panel["base_ref"] = m["beats"][1]["aset_ref"]
            (td / "m.json").write_text(json.dumps(m), encoding="utf-8", newline="\n")
            (td / "vo.json").write_text(json.dumps(vo), encoding="utf-8", newline="\n")
            r = subprocess.run([sys.executable, "-X", "utf8", "-I", str(CHECK),
                                "--manifest", str(td / "m.json"),
                                "--stage", "sheet",
                                "--script", str(td / "script.md"),
                                "--vo-manifest", str(td / "vo.json"),
                                "--asset-manifest", str(real),
                                "--asset-manifest",
                                str(HERE / "fixture-asset-manifest.json")],
                               capture_output=True, text=True, encoding="utf-8")
            # Locked world PNG resolves, but it is composite (§1D):
            # a continuous-zoom sheet on it HELDs, never PASSes as a
            # plain render base.
            expect("04-D real environment MANIFEST.json palet-v4 sheet composite HELDs sheet",
                   r.returncode == 2 and "composite base" in r.stdout
                   and "HELD" in r.stdout,
                   r.stdout + r.stderr)
        # 04-E: [TEST] G-SHOT 15-18 WARN/INFO, never hold the gate
        m = copy.deepcopy(good)
        for b in m["beats"][1:]:
            b["transisi_masuk"] = {"jenis": "cut", "hubungan": "lanjut", "alasan": "orientasi"}
        rc, out = probe(manifest=m)
        expect("04-E valid join reasons: no item-15 WARN, pacing INFO printed, PASS",
               rc == 0 and "item 15" not in out and "INFO pacing [TEST item 18]" in out
               and "no score, no target" in out, out)
        m["beats"][1]["transisi_masuk"]["alasan"] = "biar keren"
        m["beats"][1]["jangkar_mata"] = {"dari": "kiri-tengah", "ke": "kanan-tengah"}
        rc, out = probe(manifest=m)
        expect("04-E free-text alasan + anchor jump WARN item 15, PASS",
               rc == 0 and "item 15" in out and "jangkar_mata jumps" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["label_baca"] = {"teks": "Samarkand", "rumus": "beegnyc",
                                       "lantai_detik": 9.9, "tahan_detik": 1.0, "baru": True}
        m["beats"][1]["lag_detik"] = 2.0
        m["beats"][1]["efek"][0]["konten_lag_detik"] = 3.0
        rc, out = probe(manifest=m)
        expect("04-E unspoken label/floor/hold WARN 16, zoom timing NOT MEASURED, lag WARN 17, PASS",
               rc == 0 and "not spoken this/next beat" in out and "reading floor" in out
               and "zoom/label timing NOT MEASURED" in out and "item 17" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["label_baca"] = {"teks": "Baghdad", "rumus": "agent-video-editor",
                                       "lantai_detik": 1.5, "tahan_detik": 2.0}
        rc, out = probe(manifest=m)
        expect("04-E spoken label at recorded floor: no item-16 WARN, PASS",
               rc == 0 and "item 16" not in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["label_baca"] = {"teks": "Baghdad", "rumus": "beegnyc",
                                       "lantai_detik": 1.33, "tahan_detik": 2.0,
                                       "baru": True, "mulai_detik": 0.5}
        m["beats"][1].setdefault("zoom", {})["selesai_detik"] = 2.0
        rc, out = probe(manifest=m)
        expect("04-E zoom/label overlap measured WARN 16, PASS",
               rc == 0 and "zoom move overlaps" in out, out)
        m = copy.deepcopy(good)
        for b in m["beats"][1:]:
            b["peran"] = "peta"; b["durasi_detik"] = 25; b["efek"] = []
            b.pop("pasukan", None)
            # zoom-in bergeometri kontrak paket 1 Lane B
            # (tahan kontinu HELD, bukan PASS pacing)
            b["zoom"] = {"jenis": "kontinu", "dari": 1, "ke": 3,
                         "gerak": "zoom-in",
                         "kata_pemicu": b["vo"].split()[0].strip(".,"),
                         "dari_km": 2400, "ke_km": 800,
                         "mulai_detik": 0.6, "durasi_detik": 2.4}
            b["frame_km"] = 800
            b["panel"] = copy.deepcopy(good["beats"][1]["panel"])
            b["labels"] = copy.deepcopy(good["beats"][1]["labels"])
            for f in ("pin", "data_blok", "world_furniture"):
                b[f] = copy.deepcopy(good["beats"][1][f])
            b.pop("mask_ref", None); b.pop("jalan", None)
            b["landmark_terrain"] = [{"jenis": "sungai",
                                      "nama": "Tigris",
                                      "cara_baca": "bentuk"}]
            b["environment_overlay"] = {"frame_px": [1920, 1080],
                                        "bbox_terburuk": []}
            # beat diubah jadi kontinu: deklarasi model 30s
            # wajib (P0-5), salin deklarasi beat kontinu good
            b["model_acuan"] = "prolog-30s-manual"
            b["deklarasi_model_30s"] = copy.deepcopy(
                good["beats"][1]["deklarasi_model_30s"])
            b["tahun_layar"] = 1258
            b["deklarasi_warna"] = {
                "subtitle_fill": [250, 242, 222],
                "tahun_berubah": b is m["beats"][1],
                "tahun_fill": [154, 44, 36] if b is m["beats"][1] else None}
            b["pusat"] = "Baghdad"; b["alasan_zoom"] = "hold"
            b["jangkar_lokasi"] = {"nama": "Baghdad", "jenis": "kota-berlabel",
                                   "cara_baca": "berlabel"}
            b["furniture"] = ["label-kota", "tahun", "subtitle", "border"]
            b["negara_vo"] = []; b["mask"] = []
            # polos only with manifest evidence (lane D2)
            b["aset_ref"] = "env/world-vox"; b["jenis_base"] = "polos"
            b["fungsi_kalimat"] = "di-mana-ke-mana"
            # peran berubah -> inventaris ikut berubah (04-J)
            b["inventaris_aset"]["environment"] = {
                "status": "dipakai",
                "ref": "env/world-vox + label penamaan kota §1H",
                "trigger": "probe pacing", "ukuran": "fullscreen",
                "wash_state": "non-wash", "palet": "palet-v4",
                "zoom_frame_km": 800,
                "sublayer": {
                    "kota": {"status": "dipakai", "ref": "daftar kota"},
                    "label": {"status": "dipakai", "ref": "label penamaan"},
                    "jalan": {"status": "tidak-dipakai",
                              "alasan": "pita world probe pacing"}}}
            b["inventaris_aset"]["still"] = {
                "status": "tidak-dipakai",
                "alasan": "beat diubah jadi peta di probe pacing"}
        for b in m["beats"]:  # yang diuji jarak info, bukan layar beku
            if isinstance(b.get("zoom"), dict):
                b["zoom"].update(mulai_detik=0.5, durasi_detik=20,
                                 selesai_detik=20.5)
        rc, out = probe(manifest=m)
        expect("04-E pacing monotony + >45s no-new-info WARN item 18, PASS",
               rc == 0 and "monotony candidate" in out
               and "without new information" in out, out)
        # 04-F: Opus A1-A6 contract (2026-12-26)
        # A2: zoom without jangkar_lokasi FAILs (§1B locked); tahan
        # without kata_pemicu passes; zoom-in without it still FAILs.
        m = copy.deepcopy(good); del m["beats"][1]["jangkar_lokasi"]
        rc, out = probe(manifest=m)
        expect("04-F map beat without jangkar_lokasi FAILs §1B",
               rc == 1 and "jangkar_lokasi" in out, out)
        m = copy.deepcopy(good); m["beats"][1]["jangkar_lokasi"]["jenis"] = "padang-kosong"
        rc, out = probe(manifest=m)
        expect("04-F jangkar_lokasi.jenis outside §1B vocabulary FAILs",
               rc == 1 and "jangkar_lokasi.jenis" in out, out)
        m = copy.deepcopy(good); del m["beats"][2]["zoom"]["kata_pemicu"]
        rc, out = probe(manifest=m)
        expect("04-F gerak=tahan without kata_pemicu PASSes",
               rc == 0 and "zoom.kata_pemicu" not in out, out)
        m = copy.deepcopy(good); del m["beats"][1]["zoom"]["kata_pemicu"]
        rc, out = probe(manifest=m)
        expect("04-F zoom-in without kata_pemicu still FAILs",
               rc == 1 and "zoom.kata_pemicu missing" in out, out)
        # A6/§1A: banner on war FAILs; banner with troops FAILs;
        # troop furniture on kontinu FAILs; undeclared furniture WARNs.
        m = copy.deepcopy(good); m["beats"][2]["furniture"].append("banner")
        rc, out = probe(manifest=m)
        expect("04-F banner on war beat FAILs §1A",
               rc == 1 and "banner on war" in out, out)
        # REVERSED lane D2: banner cloth + pasukan[] on kontinu is
        # the §1A unit marker, not a violation; banner cloth +
        # troop-block furniture is.
        m = copy.deepcopy(good); m["beats"][1]["furniture"].append("banner")
        m["beats"][1]["kredit_game"] = "ck3"
        m["beats"][1]["pasukan"] = [{"pihak": "mongol", "unit_id": "mongol-1", "negara": "mongol", "gerak": True,
                                     "wujud": "banner",
                                     "posisi": {"lonlat": [46.0, 34.0], "tinggi": 180},
                                     "banner": {"bentuk": "swallowtail",
                                                "warna_kain": "hitam", "layer1_ref": "banner-label/result/layer1.png", "layer2_ref": "banner-label/result/layer2.png", "coa_centered": True, "margin_px": 29, "coa_id": "coa-mongol-1", "checklist_coa": True, "sumber_coa": "coa"}}]
        rc, out = probe(manifest=m)
        expect("04-F/H banner cloth + pasukan[] on kontinu PASSes §1A (reversed)",
               rc == 0 and "FAIL" not in out, out)
        m["beats"][1]["furniture"].append("pasukan")
        rc, out = probe(manifest=m)
        expect("04-H banner cloth + troop-block furniture FAILs §1A",
               rc == 1 and "banner cloth together with troop-block" in out, out)
        m = copy.deepcopy(good); m["beats"][1]["furniture"].append("pasukan")
        rc, out = probe(manifest=m)
        expect("04-F troop furniture on kontinu FAILs §1A",
               rc == 1 and "troop-block furniture outside war/micro" in out, out)
        m = copy.deepcopy(good); del m["beats"][1]["furniture"]
        rc, out = probe(manifest=m)
        expect("04-F/G furniture[] undeclared HELDs render (gate review)",
               rc == 2 and "furniture[] not declared" in out, out)
        rc, out = probe(manifest=m, stage="sheet")
        expect("04-G furniture[] undeclared WARNs sheet, PASS",
               rc == 0 and "furniture[] not declared" in out, out)
        # A1: each efek contract field missing WARNs item 22, PASS.
        for field in ("mulai", "target", "redup", "keadaan_akhir"):
            m = copy.deepcopy(good); del m["beats"][1]["efek"][0][field]
            rc, out = probe(manifest=m)
            expect(f"04-F efek without {field} WARNs item 22, PASS",
                   rc == 0 and field in out and "item 22" in out, out)
        # A5: typed mode contradicting derived mode WARNs.
        m = copy.deepcopy(good); m["beats"][1]["efek"][0]["mode_gerak"] = "kontinu"
        rc, out = probe(manifest=m)
        expect("04-F mode_gerak != derived (highlight=stepped) WARNs, PASS",
               rc == 0 and "mode_gerak" in out and "derived" in out, out)
        # A6: 10s beat, effects at 0s and 1s: efek[] tidak digambar
        # renderer sah, jadi seluruh 10s kosong (kemampuan_renderer).
        m = copy.deepcopy(good); b = m["beats"][1]; b["durasi_detik"] = 10
        b["efek"][0]["mulai"] = 0; b["efek"][1]["mulai"] = 1
        rc, out = probe(manifest=m)
        expect("04-F jeda kosong terpanjang 10.00s WARNs item 22, PASS",
               rc == 0 and "jeda kosong terpanjang 10.00s" in out, out)
        # A4: fungsi_kalimat mismatch WARNs; recorded alasan_visual
        # downgrades to INFO; data family checked.
        m = copy.deepcopy(good); m["beats"][3]["fungsi_kalimat"] = "angka-diperselisihkan"
        rc, out = probe(manifest=m)
        expect("04-F fungsi angka on still beat WARNs item 24, PASS",
               rc == 0 and "fungsi_kalimat angka-diperselisihkan wants data/klaim-banding" in out, out)
        m["beats"][3]["alasan_visual"] = "angka dibacakan di atas still perpustakaan"
        rc, out = probe(manifest=m)
        expect("04-F fungsi mismatch with alasan_visual INFO, no WARN, PASS",
               rc == 0 and "alasan_visual recorded" in out
               and "no alasan_visual" not in out, out)
        # A3: cut lag outside [0.3,0.8] WARNs; still lag >1s FAILs ST-37.
        m = copy.deepcopy(good); m["beats"][1]["lag_cut_detik"] = 1.4
        rc, out = probe(manifest=m)
        expect("04-F lag_cut_detik 1.4s WARNs item 17 cut row, PASS",
               rc == 0 and "lag_cut_detik=1.4s outside [0.3, 0.8]s" in out, out)
        m = copy.deepcopy(good); m["beats"][3]["lag_detik"] = 1.5
        rc, out = probe(manifest=m)
        expect("04-F still keyword lag 1.5s FAILs ST-37",
               rc == 1 and "ST-37" in out, out)

        # 04-G: Opus pre-render gate review 2026-12-26 regression
        # probes. Each of these passed (or only WARNed) before the fix.
        # P0-1 mask gate: wash for VO-unnamed polities FAILs.
        m = copy.deepcopy(good)
        m["beats"][1]["mask"] = ["abbasid", "mamluk", "byzantium"]
        rc, out = probe(manifest=m)
        expect("04-G mask mamluk+byzantium on Baghdad beat FAILs §1D",
               rc == 1 and "mask 'mamluk'" in out and "mask 'byzantium'" in out, out)
        # REVERSED lane D2: declaring Mamluks in negara_vo+mask on a
        # beat whose VO never names them was the planner-assertion
        # hole (celah 1); it FAILs now.
        m = copy.deepcopy(good)
        m["beats"][1]["negara_vo"] = ["Mamluks"]; m["beats"][1]["mask"] = ["mamluk"]
        rc, out = probe(manifest=m)
        expect("04-G/H negara_vo Mamluks without VO evidence FAILs §1D (reversed)",
               rc == 1 and "not evidenced in vo" in out, out)
        m = copy.deepcopy(good)
        del m["beats"][1]["negara_vo"]; del m["beats"][1]["mask"]
        rc, out = probe(manifest=m)
        expect("04-G negara_vo/mask undeclared HELDs render",
               rc == 2 and "mask gate NOT MEASURED" in out, out)
        m = copy.deepcopy(good); del m["beats"][1]["negara_vo"]
        rc, out = probe(manifest=m)
        expect("04-G mask drawn without negara_vo FAILs",
               rc == 1 and "negara_vo[] not declared" in out, out)
        m = copy.deepcopy(good); m["beats"][1]["mask"] = ["atlantis"]
        rc, out = probe(manifest=m)
        expect("04-G unknown polity mask FAILs (unverifiable wash)",
               rc == 1 and "mask 'atlantis'" in out, out)
        # P0-2 composite base: HELD sheet, FAIL render; polos lie FAILs.
        m = copy.deepcopy(good); m["beats"][1]["jenis_base"] = "komposit"
        a = copy.deepcopy(assets)
        for it in a:
            if it["id"] == "env/world-vox": it.pop("jenis_base", None)
        rc, out = probe(manifest=m, asset_m=a)
        expect("04-G composite base kontinu FAILs render §1D",
               rc == 1 and "composite base" in out and "BELUM ADA" in out, out)
        rc, out = probe(manifest=m, asset_m=a, stage="sheet")
        expect("04-G composite base kontinu HELDs sheet §1D",
               rc == 2 and "composite base" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["aset_ref"] = ("world-map/20261225-baghdad-environment-"
                                    "world-map-base-3840.png")
        for panel in m["beats"][1].get("panel") or []:
            panel["base_ref"] = m["beats"][1]["aset_ref"]
        rc, out = probe(manifest=m)
        expect("04-G known composite PNG declared polos FAILs",
               rc == 1 and "jenis_base declared 'polos'" in out, out)
        # resep_base §1L break-one-thing: old recipes FAIL by name,
        # palet-v4 passes this check (no resep failure).
        for lama in ("opsi-b", "plain-tier", "sea biru 172,199,217"):
            m = copy.deepcopy(good); m["beats"][1]["resep_base"] = lama
            rc, out = probe(manifest=m)
            expect(f"04-G resep_base lama {lama!r} FAILs §1L",
                   rc == 1 and "resep_base" in out and "palet-v4" in out, out)
        m = copy.deepcopy(good); m["beats"][1]["resep_base"] = "palet-v4"
        rc, out = probe(manifest=m)
        expect("04-G resep_base palet-v4 no resep FAIL §1L",
               "resep_base" not in out, out)
        m = copy.deepcopy(good); del m["beats"][1]["jenis_base"]
        a = copy.deepcopy(assets)
        for it in a:
            if it["id"] == "env/world-vox": it.pop("jenis_base", None)
        rc, out = probe(manifest=m, asset_m=a)
        expect("04-G jenis_base undeclared HELDs render",
               rc == 2 and "jenis_base not declared" in out, out)
        # P1-3 furniture tightening.
        m = copy.deepcopy(good); m["beats"][1]["furniture"] = "banner"
        rc, out = probe(manifest=m)
        expect("04-G furniture as string FAILs readable",
               rc == 1 and "furniture must be a list" in out
               and "Traceback" not in out, out)
        m = copy.deepcopy(good); m["beats"][1]["furniture"].append("hologram")
        rc, out = probe(manifest=m)
        expect("04-G unknown furniture FAILs",
               rc == 1 and "furniture 'hologram'" in out, out)
        m = copy.deepcopy(good); m["beats"][2]["furniture"].append("scale-bar")
        rc, out = probe(manifest=m)
        expect("04-G scale-bar FAILs (removed Skipper 2026-12-26)",
               rc == 1 and "scale-bar" in out and "not used" in out, out)
        m = copy.deepcopy(good); m["beats"][2]["furniture"].append("kompas")
        rc, out = probe(manifest=m)
        expect("04-G kompas on war FAILs §1A",
               rc == 1 and "kompas on war" in out, out)
        m = copy.deepcopy(good); m["beats"][1]["furniture"].append("kompas")
        rc, out = probe(manifest=m)
        expect("04-G kompas on kontinu PASSes (world zoom, then fade)",
               rc == 0 and "kompas on" not in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["furniture"].append({"jenis": "legend",
                                           "sifat": "permanen"})
        rc, out = probe(manifest=m)
        expect("04-G permanent legend on kontinu FAILs §1A",
               rc == 1 and "permanent legend" in out, out)
        m = copy.deepcopy(good); m["beats"][2]["furniture"].append("legend")
        rc, out = probe(manifest=m)
        expect("04-G legend without sifat FAILs",
               rc == 1 and "legend must declare sifat" in out, out)
        m = copy.deepcopy(good)
        m["beats"][2]["furniture"].append({"jenis": "inset",
                                           "sifat": "sementara"})
        m["beats"][2]["furniture"].append({"jenis": "legend",
                                           "sifat": "sementara"})
        rc, out = probe(manifest=m)
        expect("04-G temporary inset+legend on war PASS",
               rc == 0 and "permanent" not in out, out)
        # P1-4 tahan shortcut.
        m = copy.deepcopy(good)
        m["beats"][2]["zoom"].update({"dari": 1, "ke": 3})
        del m["beats"][2]["zoom"]["kata_pemicu"]
        rc, out = probe(manifest=m)
        expect("04-G gerak=tahan dari!=ke FAILs",
               rc == 1 and "gerak=tahan but zoom dari" in out, out)
        # P1-5 anchor shape-only holes.
        m = copy.deepcopy(good); m["beats"][1]["jangkar_lokasi"]["nama"] = "-"
        rc, out = probe(manifest=m)
        expect("04-G anchor nama '-' FAILs §1B",
               rc == 1 and "not a real geographic name" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["furniture"] = [f for f in m["beats"][1]["furniture"]
                                      if f != "label-kota"]
        m["beats"][1]["teks_layar"] = []  # no label evidence anywhere
        rc, out = probe(manifest=m)
        expect("04-G kota-berlabel anchor without label-kota FAILs",
               rc == 1 and "no label-kota declared" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["jangkar_lokasi"] = {"nama": "Baghdad inset",
                                           "jenis": "inset",
                                           "cara_baca": "berlabel"}
        rc, out = probe(manifest=m)
        expect("04-G inset anchor without declared inset FAILs",
               rc == 1 and "inset anchor but inset not declared" in out, out)
        m["beats"][1]["furniture"].append({"jenis": "inset",
                                           "sifat": "sementara"})
        rc, out = probe(manifest=m)
        expect("04-G declared temporary inset anchor on kontinu PASSes",
               rc == 0 and "inset outside" not in out, out)
        # P1-6/14 ST-37 missing HELDs; 0.8s passes without +0.6 WARN.
        m = copy.deepcopy(good); del m["beats"][3]["lag_detik"]
        rc, out = probe(manifest=m)
        expect("04-G still lag_detik missing HELDs render ST-37",
               rc == 2 and "ST-37 keyword lag NOT MEASURED" in out, out)
        m = copy.deepcopy(good); m["beats"][3]["lag_detik"] = "cepat"
        rc, out = probe(manifest=m)
        expect("04-G still lag_detik non-numeric HELDs render ST-37",
               rc == 2 and "ST-37 keyword lag NOT MEASURED" in out, out)
        m = copy.deepcopy(good); m["beats"][3]["lag_detik"] = 0.8
        rc, out = probe(manifest=m)
        expect("04-G still lag 0.8s PASSes ST-37, no efek-row WARN",
               rc == 0 and "outside [-0.5, +0.6]" not in out, out)
        # P2-13 gap masking: unknown efek / untimed troops do not fill.
        m = copy.deepcopy(good); b = m["beats"][1]; b["durasi_detik"] = 10
        b["efek"] = [{"jenis": "sparkle-magic", "kata_pemicu": "Baghdad",
                      "mulai": 5.0, "target": "Baghdad", "redup": [],
                      "keadaan_akhir": "berkilau"}]
        rc, out = probe(manifest=m)
        expect("04-G unknown efek does not fill empty gap (10.00s WARN)",
               rc == 0 and "jeda kosong terpanjang 10.00s" in out
               and "does not fill the empty gap" in out, out)
        m = copy.deepcopy(good); b = m["beats"][2]
        b["durasi_detik"] = 10; del b["pasukan"][0]["mulai"]
        rc, out = probe(manifest=m)
        expect("04-G untimed acting troop does not fill gap (10.00s WARN)",
               rc == 0 and "jeda kosong terpanjang 10.00s" in out, out)
        # P2-12 wrong types: readable FAIL, never traceback.
        for name, mut in (
                ("beats as dict", lambda m: m.update(beats={})),
                ("beat as string", lambda m: m["beats"].__setitem__(1, "x")),
                ("efek as dict", lambda m: m["beats"][1].update(efek={})),
                ("pasukan as string", lambda m: m["beats"][2].update(pasukan="Hulagu")),
                ("zoom as list", lambda m: m["beats"][1].update(zoom=[])),
                ("baris as string", lambda m: m["beats"][1].update(baris="B1-01"))):
            m = copy.deepcopy(good); mut(m)
            rc, out = probe(manifest=m)
            expect(f"04-G wrong type {name} FAILs readable, no traceback",
                   rc == 1 and "FAIL" in out and "Traceback" not in out, out)
        # 04-H: lane D2 regression probes (Opus 612bd25 celah 1-9)
        m = copy.deepcopy(good); del m["beats"][1]["mask"]
        rc, out = probe(manifest=m)
        expect("04-H mask[] missing (negara_vo declared) HELDs render",
               rc == 2 and "mask[] not declared" in out, out)
        rc, out = probe(manifest=m, stage="sheet")
        expect("04-H mask[] missing WARNs sheet, PASS",
               rc == 0 and "mask[] not declared" in out, out)
        m = copy.deepcopy(good)
        del m["beats"][1]["negara_vo"]; m["beats"][1]["mask"] = []
        rc, out = probe(manifest=m)
        expect("04-H negara_vo[] missing with mask [] HELDs render",
               rc == 2 and "negara_vo[] not declared" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["aset_ref"] = "still/library"  # no jenis_base in manifest
        for panel in m["beats"][1].get("panel") or []:
            panel["base_ref"] = "still/library"
        rc, out = probe(manifest=m)
        expect("04-H polos claimed on still asset without manifest evidence FAILs",
               rc == 1 and "plain-base claim" in out, out)
        m = copy.deepcopy(good); m["beats"][1]["furniture"] = []
        rc, out = probe(manifest=m)
        expect("04-H furniture [] on map beat FAILs subtitle, border WARNs §1A",
               rc == 1 and "FAIL" in out and "subtitle not in furniture" in out
               and "border not in furniture" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["pasukan"] = [{"pihak": "Hulagu", "gerak": True}]
        rc, out = probe(manifest=m)
        expect("04-H pasukan[] kontinu without banner cloth FAILs",
               rc == 1 and "without banner" in out, out)
        m = copy.deepcopy(good)
        m["beats"][2]["pasukan"][0]["kontak"] = True
        rc, out = probe(manifest=m)
        expect("04-H kontak war without contact furniture FAILs",
               rc == 1 and "contact furniture not" in out, out)
        m["beats"][2]["furniture"].append("contact")
        rc, out = probe(manifest=m)
        expect("04-H contact furniture tanpa simbol berposisi FAILs",
               rc == 1 and "tanpa simbol contact" in out, out)
        # Tanda contact lengkap (vonis Skipper 2026-12-28 20:07).
        tanda = {"jenis": "contact", "kata_pemicu": "clashed",
                 "pihak": ["Kitbuqa", "Qutuz"], "lonlat": [44.0, 33.5],
                 "aset_ref": "skill/03-raw-asset/panah-contact/result/"
                 "20261226-umum-panah-contact-pedang-silang-alpha.png"}
        m["beats"][2]["vo"] = "Kitbuqa crossed the river and clashed."
        m["beats"][2]["simbol"] = [tanda]
        m["beats"][2]["pasukan"].append(dict(
            m["beats"][2]["pasukan"][0], pihak="Qutuz"))
        rc, out = probe(manifest=m)
        expect("04-H kontak war dengan tanda contact sah",
               "panah-contact-rules" not in out, out)

        def tolak_tanda(nama, pesan, **ubah):
            n = copy.deepcopy(m)
            n["beats"][2]["simbol"][0].update(ubah)
            rc, out = probe(manifest=n)
            expect(nama, rc == 1 and pesan in out, out)
        tolak_tanda("04-H contact kata marched FAILs",
                    "bukan kata kontak", kata_pemicu="crossed")
        tolak_tanda("04-H contact kata absen FAILs",
                    "tidak ada di vo", kata_pemicu="stormed")
        tolak_tanda("04-H contact satu pihak FAILs",
                    "dua pihak", pihak=["Kitbuqa"])
        tolak_tanda("04-H contact aset X merah FAILs",
                    "bukan PNG pedang silang",
                    aset_ref="x-lingkaran-alpha.png")
        tolak_tanda("04-H contact tanpa posisi FAILs",
                    "posisi pusat", lonlat=None)
        m = copy.deepcopy(good); m["beats"][2]["furniture"].append("contact")
        rc, out = probe(manifest=m)
        expect("04-H contact furniture without kontak FAILs",
               rc == 1 and "no pasukan kontak" in out, out)
        m = copy.deepcopy(good)
        m["beats"][2]["furniture"] = [f for f in m["beats"][2]["furniture"]
                                      if f != "pasukan"]
        rc, out = probe(manifest=m)
        expect("04-H pasukan[] war without pasukan furniture FAILs",
               rc == 1 and "without pasukan furniture" in out, out)
        m = copy.deepcopy(good); m["beats"][2]["pasukan"] = []
        rc, out = probe(manifest=m)
        expect("04-H pasukan/shield furniture without pasukan[] FAILs",
               rc == 1 and "pasukan[] empty" in out, out)
        m = copy.deepcopy(good)
        m["beats"][2]["furniture"] += [{"jenis": "legend", "sifat": "permanen"},
                                       {"jenis": "legend", "sifat": "sementara"}]
        rc, out = probe(manifest=m)
        expect("04-H legend permanen+sementara duplicate/conflict FAILs",
               rc == 1 and "conflicting sifat" in out, out)
        m = copy.deepcopy(good); m["beats"][3]["lag_detik"] = -50
        rc, out = probe(manifest=m)
        expect("04-H still lag -50s HELDs render [TEST lower bound]",
               rc == 2 and "lower bound" in out, out)
        m = copy.deepcopy(good)
        m["beats"][2]["furniture"] = [f for f in m["beats"][2]["furniture"]
                                      if f != "label-sungai"]
        rc, out = probe(manifest=m)
        expect("04-H sungai anchor berlabel without label-sungai FAILs",
               rc == 1 and "no label-sungai declared" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["jangkar_lokasi"] = {"nama": "Mediterranean",
                                           "jenis": "laut",
                                           "cara_baca": "berlabel"}
        m["beats"][1]["furniture"].append("label-laut")
        rc, out = probe(manifest=m)
        expect("04-H laut anchor with label-laut PASSes (vocab known)",
               rc == 0 and "label-laut" not in out, out)
        # alias outside the 18 + ambiguous bare word
        m = copy.deepcopy(good); v = copy.deepcopy(vo)
        teks = "The Ayyubids held Mosul, and France watched."
        m["beats"][1]["vo"] = teks
        m["beats"][1]["zoom"]["kata_pemicu"] = "Mosul"
        m["beats"][1]["negara_vo"] = ["ayyubid", "france"]
        m["beats"][1]["mask"] = ["ayyubid"]
        m["beats"][1]["deklarasi_warna"]["wash"] = [
            {"negara": "ayyubid", "rgb": [170, 60, 50], "model": "opsi-c", "tint": 0.20, "border": "tebal-tinta-warna-area", "garis_temu": "satu-border-bersama-tinta-gelap-netral", "reveal": "sesudah-kamera-settle", "giliran": "bergantian-sesuai-vo", "hilang_setelah_detik": 3, "penuh_detik": 2.0, "hilang_mulai_detik": 5.0}]
        for u in v["unit"]:
            if u["id_baris"] == "B1-01": u["teks_kanon"] = teks
        rc, out = probe(manifest=m, vo_m=v)
        # Perisai Ayyubid dikunci Skipper 2026-12-30: nama di VO
        # terbukti dan lambangnya tidak lagi menahan.
        expect("04-H ayyubid+france evidenced in VO, lambang terkunci",
               "not evidenced" not in out and "masih UJI" not in out
               and "\nFAIL " not in out, (rc, out[-900:]))
        m = copy.deepcopy(good); v = copy.deepcopy(vo)
        teks = "In Baghdad, a song rose over the river."
        m["beats"][1]["vo"] = teks
        m["beats"][1]["negara_vo"] = ["song"]; m["beats"][1]["mask"] = ["song"]
        for u in v["unit"]:
            if u["id_baris"] == "B1-01": u["teks_kanon"] = teks
        rc, out = probe(manifest=m, vo_m=v)
        expect("04-H bare word song is not Song-dynasty evidence FAILs",
               rc == 1 and "not evidenced in vo" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["negara_vo"] = ["abbasid", "Abbasids"]
        rc, out = probe(manifest=m)
        expect("04-H negara_vo canonical duplicate FAILs",
               rc == 1 and "duplicate entry" in out, out)
        # aset_ref types
        m = copy.deepcopy(good); m["beats"][3]["aset_ref"] = ["still/library"]
        rc, out = probe(manifest=m)
        expect("04-H still aset_ref list[str] + still.status PASSes",
               rc == 0 and "Traceback" not in out, out)
        m = copy.deepcopy(good)
        m["beats"][3]["aset_ref"] = 123; m["beats"][3]["fallback"] = 1
        rc, out = probe(manifest=m)
        expect("04-H aset_ref int FAILs readable, fallback finding not masked",
               rc == 1 and "aset_ref must be a string" in out
               and "fallback must be integer 0" in out
               and "Traceback" not in out, out)
        m = copy.deepcopy(good)
        m["beats"][3]["aset_ref"] = ["still/library", "still/library"]
        rc, out = probe(manifest=m)
        expect("04-H aset_ref duplicate FAILs",
               rc == 1 and "aset_ref duplicate" in out, out)
        # efek name sync with engine dispatcher
        import importlib.util, re as _re
        _spec = importlib.util.spec_from_file_location("shotplan_check", CHECK)
        _sc = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_sc)
        _efek_src = (HERE.parents[3] / "05-video-creator" / "effects"
                     / "creator" / "scripts" / "efek_beat.py").read_text(encoding="utf-8")
        _jenis = _re.search(r"JENIS = \((.*?)\)", _efek_src, _re.S).group(1)
        _engine = set(_re.findall(r"'([a-z-]+)'", _jenis))
        expect(f"04-H efek_beat.JENIS {len(_engine)} kinds all in gate MODE_EFEK",
               len(_engine) == 16 and _engine <= set(_sc.MODE_EFEK),  # api-berdenyut dihapus 2026-12-27
               str(sorted(_engine - set(_sc.MODE_EFEK))))
        m = copy.deepcopy(good)
        m["beats"][1]["efek"][0]["jenis"] = "belah-wilayah"
        rc, out = probe(manifest=m)
        expect("04-H engine efek belah-wilayah known, fills gap, PASS",
               rc == 0 and "does not fill" not in out, out)
        # R-42: tanpa tanda cek_sonnet_1_9 pun cacatnya tertahan
        m = copy.deepcopy(good)
        assert "cek_sonnet_1_9" not in m["beats"][1]
        m["beats"][1]["pin"] = []
        rc, out = probe(manifest=m)
        expect("04-H kontinu tanpa tanda Sonnet 1-9 tetap dicek",
               "HELD B1-01: Sonnet 1-9: kota" in out, out)
        m["beats"][1]["cek_sonnet_1_9"] = True
        rc, out = probe(manifest=m)
        expect("04-H bertanda = FAIL", rc == 1
               and "FAIL B1-01: Sonnet 1-9: kota" in out, out)
        # lambang pihak yang belum dilihat Skipper menahan render
        sys.path.insert(0, str(CHECK.parent))
        import shotplan_check as _g
        _asli, _g.PIHAK_UJI = _g.PIHAK_UJI, {"contoh"}
        expect("04-H pihak ber-lambang UJI terbaca di beat (R-31)",
               _g.pihak_uji_beat({"labels": [{"banner_nama": {
                   "party": "contoh"}}], "pihak": "mongol"}) == {"contoh"},
               "")
        _g.PIHAK_UJI = _asli
        # kartu tokoh / family tree vocabulary
        m = copy.deepcopy(good); b = m["beats"][3]
        b["peran"] = "data"; b["keluarga_data"] = "tokoh"
        b["fungsi_kalimat"] = "siapa"; b["kartu_tokoh_variasi"] = "panel-lengkung"
        b["kartu"] = {"varian": "tokoh-a"}
        b["kartu_ref"] = "kartu-tokoh/result/uji.png"
        rc, out = probe(manifest=m)
        expect("04-H kartu tokoh panel-lengkung PASSes §9 vocab",
               rc == 0 and "kartu_tokoh" not in out, out)
        m["beats"][3]["kartu_tokoh_variasi"] = "panel-emas"
        rc, out = probe(manifest=m)
        expect("04-H kartu tokoh invalid variasi FAILs",
               rc == 1 and "kartu_tokoh_variasi" in out, out)
        m = copy.deepcopy(good); b = m["beats"][3]
        b["peran"] = "data"; b["keluarga_data"] = "relasi"
        b["fungsi_kalimat"] = "hubungan-keluarga"
        b["family_tree_model"] = "lima-layer-base-parch"
        b["kartu"] = {"varian": "tree"}
        rc, out = probe(manifest=m)
        expect("04-H family tree lima-layer PASSes §10 vocab",
               rc == 0 and "family_tree" not in out, out)
        m["beats"][3]["keluarga_data"] = "tokoh"
        rc, out = probe(manifest=m)
        expect("04-H family_tree_model on tokoh beat FAILs",
               rc == 1 and "family_tree_model on a beat" in out, out)
        # banner-nama trigger
        m = copy.deepcopy(good)
        m["beats"][1]["furniture"].append("banner-nama")
        m["beats"][1]["teks_layar"] = []
        rc, out = probe(manifest=m)
        expect("04-H banner-nama without name text FAILs",
               rc == 1 and "banner-nama declared but no name" in out, out)
        m["beats"][1]["teks_layar"] = ["Baghdad"]
        m["beats"][1]["kredit_game"] = "ck3"
        rc, out = probe(manifest=m)
        expect("04-H banner-nama with name text PASSes",
               rc == 0 and "banner-nama" not in out, out)
        # hash-bound G-SHOT bukti
        (td / "m.json").write_text(json.dumps(good), encoding="utf-8", newline="\n")
        (td / "vo.json").write_text(json.dumps(vo), encoding="utf-8", newline="\n")
        (td / "aset.json").write_text(json.dumps(assets), encoding="utf-8", newline="\n")
        r = subprocess.run([sys.executable, "-X", "utf8", "-I", str(CHECK),
                            "--manifest", str(td / "m.json"),
                            "--stage", "render",
                            "--script", str(td / "script.md"),
                            "--vo-manifest", str(td / "vo.json"),
                            "--asset-manifest", str(td / "aset.json"),
                            "--tulis-bukti", str(td / "bukti.json")],
                           capture_output=True, text=True, encoding="utf-8")
        expect("04-H render PASS writes hash-bound bukti",
               r.returncode == 0 and (td / "bukti.json").is_file(),
               r.stdout + r.stderr)
        r = subprocess.run([sys.executable, "-X", "utf8", "-I", str(CHECK),
                            "--manifest", str(td / "m.json"),
                            "--cek-bukti", str(td / "bukti.json")],
                           capture_output=True, text=True, encoding="utf-8")
        expect("04-H cek-bukti verifies same manifest PASS",
               r.returncode == 0 and "verified" in r.stdout, r.stdout)
        m2 = copy.deepcopy(good); m2["blok"] = "B2"
        (td / "m2.json").write_text(json.dumps(m2), encoding="utf-8", newline="\n")
        r = subprocess.run([sys.executable, "-X", "utf8", "-I", str(CHECK),
                            "--manifest", str(td / "m2.json"),
                            "--cek-bukti", str(td / "bukti.json")],
                           capture_output=True, text=True, encoding="utf-8")
        expect("04-H cek-bukti rejects bukti for another manifest",
               r.returncode == 1 and "does not match" in r.stdout, r.stdout)
        r = subprocess.run([sys.executable, "-X", "utf8", "-I", str(CHECK),
                            "--manifest", str(td / "m.json"),
                            "--cek-bukti", str(td / "bukti.json"),
                            "--blok", "2"],
                           capture_output=True, text=True, encoding="utf-8")
        expect("04-I cek-bukti rejects bukti for another block",
               r.returncode == 1 and "another block" in r.stdout, r.stdout)
        r = subprocess.run([sys.executable, "-X", "utf8", "-I", str(CHECK),
                            "--manifest", str(td / "m.json"),
                            "--cek-bukti", str(td / "bukti.json"),
                            "--blok", "1"],
                           capture_output=True, text=True, encoding="utf-8")
        expect("04-I cek-bukti accepts bukti for its own block",
               r.returncode == 0 and "verified" in r.stdout, r.stdout)
        # review Opus S1: bukti mengikat hash VO/naskah/aset
        for nama in ("vo.json", "script.md", "aset.json"):
            asli = (td / nama).read_bytes()
            (td / nama).write_bytes(asli + b" ")
            r = subprocess.run([sys.executable, "-X", "utf8", "-I", str(CHECK),
                                "--manifest", str(td / "m.json"),
                                "--cek-bukti", str(td / "bukti.json")],
                               capture_output=True, text=True, encoding="utf-8")
            expect("04-H cek-bukti rejects one byte changed " + nama,
                   r.returncode == 1 and "berubah sejak PASS" in r.stdout,
                   r.stdout)
            (td / nama).write_bytes(asli)
        # Paradox two credits (celah 9)
        sys.path.insert(0, str(HERE.parents[3] / "03-raw-asset"))
        from asset_manifest import licence_state
        expect("04-H paradox-credit ck3db.com alone FAILs",
               licence_state({"licence_status": "paradox-credit",
                              "source": "ck3db.com"})[0] == "fail", "")
        expect("04-H paradox-credit both credits recorded PASSes",
               licence_state({"licence_status": "paradox-credit",
                              "source": "ck3db.com",
                              "attribution": "credit: Paradox Interactive"})[0] == "ok", "")
        # 04-I: lane A raw-asset kapan-pakai fields
        m = copy.deepcopy(good)
        m["beats"][2]["pasukan"][0]["wujud"] = "banner"
        rc, out = probe(manifest=m)
        expect("04-I pasukan wujud banner on war FAILs §1A",
               rc == 1 and "wujud banner on war" in out, out)
        m = copy.deepcopy(good); m["beats"][1]["kredit_game"] = "ck3"
        m["beats"][1]["furniture"].append("banner")
        m["beats"][1]["pasukan"] = [{"pihak": "mongol", "gerak": True,
                                     "wujud": "blok"}]
        rc, out = probe(manifest=m)
        expect("04-I pasukan wujud blok on kontinu FAILs §1A",
               rc == 1 and "wujud blok outside" in out, out)
        m = copy.deepcopy(good)
        m["beats"][2]["pasukan"][0].update(
            {"varian": "vassal", "pihak": "georgia"})
        rc, out = probe(manifest=m)
        expect("04-I vassal blok without label_asal FAILs",
               rc == 1 and "without label_asal" in out, out)
        m["beats"][2]["pasukan"][0]["label_asal"] = "Georgian contingent"
        rc, out = probe(manifest=m)
        expect("04-I vassal blok with label_asal PASSes",
               rc == 0 and "label_asal" not in out, out)
        # Api dihapus semua [LOCKED Skipper 2026-12-27, Opus P0-2]:
        # simbol api / furniture pin-api / efek api-berdenyut FAIL
        # tanpa syarat, city-pin di sampingnya tidak menyelamatkan.
        m = copy.deepcopy(good)
        m["beats"][1]["simbol"] = [{"jenis": "api", "di": "Baghdad",
                                    "kata_pemicu": "Baghdad"},
                                   {"jenis": "pin-besar",
                                    "di": "Baghdad"}]
        m["beats"][1]["furniture"].append("city-pin")
        rc, out = probe(manifest=m)
        expect("04-I simbol api FAILs walau ada city pin (P0-2)",
               rc == 1 and "simbol api declared but api dihapus" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["furniture"] += ["city-pin", "pin-api"]
        rc, out = probe(manifest=m)
        expect("04-I furniture pin-api FAILs walau ada city-pin (P0-2)",
               rc == 1 and "pin-api furniture declared but api" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["efek"].append(
            {"jenis": "api-berdenyut", "kata_pemicu": "Baghdad",
             "durasi_detik": 1.0, "mulai": 4.5, "target": "Baghdad",
             "redup": [], "keadaan_akhir": "api berdenyut"})
        rc, out = probe(manifest=m)
        expect("04-I efek api-berdenyut FAILs (P0-2)",
               rc == 1 and "efek api-berdenyut declared but api" in out, out)
        m = copy.deepcopy(good)
        m["beats"][2]["simbol"] = [{"jenis": "ponton"}]
        rc, out = probe(manifest=m)
        expect("04-I kepung simbol without kata_pemicu in vo FAILs",
               rc == 1 and "kepung" in out, out)
        # Kepung aturan pakai satu definisi kepung_pakai
        # (vonis Skipper 2026-12-28 19:26 "Aturan pakainya
        # terapkan ke renderer"): war/micro + aksi semantik
        # VO + lonlat/tinggi + aset terkunci persis jenis.
        _ponton = {"jenis": "ponton",
                   "kata_pemicu": "bridge of boats",
                   "lonlat": [44.3, 33.35], "tinggi": 90,
                   "aset_ref": "skill/03-raw-asset/kepung/"
                   "result/20261226-umum-kepung-ponton-"
                   "alpha.png"}
        m = copy.deepcopy(good)
        m["beats"][2]["vo"] = ("Kitbuqa crossed on a bridge "
                               "of boats.")
        m["beats"][2]["simbol"] = [dict(_ponton)]
        v = copy.deepcopy(vo)
        for u in v["unit"]:
            if u["id_baris"] in m["beats"][2]["baris"]:
                u["teks_kanon"] = m["beats"][2]["vo"]
        rc, out = probe(manifest=m, vo_m=v)
        expect("04-I kepung ponton war aksi VO aset terkunci PASSes",
               rc == 0 and "simbol ponton" not in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["vo"] = ("In Baghdad, a bridge of boats "
                               "spanned the river.")
        m["beats"][1]["simbol"] = [dict(_ponton)]
        rc, out = probe(manifest=m)
        expect("04-I kepung ponton kontinu FAILs war/micro saja",
               rc == 1 and "war/micro saja" in out, out)
        m = copy.deepcopy(good)
        m["beats"][2]["simbol"] = [dict(_ponton,
                                        kata_pemicu="crossed")]
        rc, out = probe(manifest=m)
        expect("04-I kepung ponton kata generik crossed FAILs",
               rc == 1 and "bukan aksi" in out, out)
        m = copy.deepcopy(good)
        m["beats"][2]["vo"] = ("Kitbuqa crossed on a bridge "
                               "of boats.")
        m["beats"][2]["simbol"] = [dict(
            _ponton, aset_ref="skill/03-raw-asset/kepung/"
            "result/20261226-umum-kepung-tanggul-alpha.png")]
        rc, out = probe(manifest=m)
        expect("04-I kepung ponton aset salah jenis FAILs",
               rc == 1 and "bukan file terkunci persis" in out,
               out)
        m = copy.deepcopy(good)
        m["beats"][2]["simbol"] = [
            {"jenis": "ford", "kata_pemicu": "crossed",
             "skematik": True}]
        rc, out = probe(manifest=m)
        expect("04-I ford skematik tercatat belum ada PASSes",
               rc == 0 and "simbol ford" not in out, out)
        m = copy.deepcopy(good)
        m["beats"][2]["simbol"] = [
            {"jenis": "ford", "kata_pemicu": "crossed",
             "skematik": True,
             "aset_ref": _ponton["aset_ref"]}]
        rc, out = probe(manifest=m)
        expect("04-I ford klaim aset terkunci FAILs belum ada",
               rc == 1 and "tidak boleh diklaim" in out, out)
        m = copy.deepcopy(good); m["beats"][1]["kredit_game"] = "ck3"
        m["beats"][1]["furniture"] += ["banner", "banner-nama"]
        m["beats"][1]["pasukan"] = [{"pihak": "mongol", "unit_id": "mongol-1", "negara": "mongol", "gerak": True,
                                     "wujud": "banner",
                                     "posisi": {"lonlat": [46.0, 34.0], "tinggi": 180},
                                     "banner": {"bentuk": "swallowtail",
                                                "warna_kain": "hitam", "layer1_ref": "banner-label/result/layer1.png", "layer2_ref": "banner-label/result/layer2.png", "coa_centered": True, "margin_px": 29, "coa_id": "coa-mongol-1", "checklist_coa": True, "sumber_coa": "coa"}}]
        m["beats"][1]["identitas_pihak"] = [
            {"pihak": "mongol", "cara": "banner-nama"}]
        rc, out = probe(manifest=m)
        expect("04-I banner-nama beside same party banner cloth FAILs",
               rc == 1 and "beside its banner cloth" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["identitas_pihak"].append(
            {"pihak": "abbasid", "cara": "banner-nama"})
        rc, out = probe(manifest=m)
        expect("04-I two map names for one party FAILs",
               rc == 1 and "two map names" in out, out)
        m = copy.deepcopy(good); del m["beats"][2]["kredit_game"]
        rc, out = probe(manifest=m)
        expect("04-I shield art without kredit_game FAILs",
               rc == 1 and "kredit_game" in out, out)
        m = copy.deepcopy(good); m["beats"][1]["rute_aset"] = "belum-ada"
        rc, out = probe(manifest=m)
        expect("04-I rute_aset belum-ada without celah_aset FAILs",
               rc == 1 and "belum-ada without celah_aset" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["furniture"].append("shield-kota")
        rc, out = probe(manifest=m)
        expect("04-I shield-kota HELDs pending Skipper T-09 vs §1A",
               rc == 2 and "shield-kota" in out and "pending Skipper" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["aset_ref"] = ("base-map/20261226-baghdad-"
                                     "environment-base-map-opsi-b-region.png")
        rc, out = probe(manifest=m)
        expect("04-I opsi-B composite panel declared polos FAILs",
               rc == 1 and "jenis_base declared 'polos'" in out, out)
        m = copy.deepcopy(good); b = m["beats"][3]
        b["peran"] = "data"; b["keluarga_data"] = "tokoh"
        b["fungsi_kalimat"] = "siapa"
        b["kartu"] = {"varian": "tokoh-a", "border": "scroll-1",
                      "peletakan": "kiri"}
        b["kartu_tokoh_variasi"] = "sketsa-sepia"
        rc, out = probe(manifest=m)
        expect("04-I kartu tokoh-a conflicts kartu_tokoh_variasi FAILs",
               rc == 1 and "conflicts with kartu_tokoh_variasi" in out, out)
        m = copy.deepcopy(good); m["beats"][1]["kredit_game"] = "ck3"
        m["beats"][1]["furniture"] += ["banner", "contact"]
        m["beats"][1]["pasukan"] = [{"pihak": "mongol", "unit_id": "mongol-1", "negara": "mongol", "gerak": True,
                                     "kontak": True, "wujud": "banner",
                                     "banner": {"bentuk": "swallowtail",
                                                "warna_kain": "hitam", "layer1_ref": "banner-label/result/layer1.png", "layer2_ref": "banner-label/result/layer2.png", "coa_centered": True, "margin_px": 29, "coa_id": "coa-mongol-1", "checklist_coa": True, "sumber_coa": "coa"}}]
        rc, out = probe(manifest=m)
        expect("04-I contact on kontinu FAILs",
               rc == 1 and "war/micro saja" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["simbol"] = [{"jenis": "panah-serang",
                                    "kata_pemicu": "Baghdad"}]
        rc, out = probe(manifest=m)
        # Vonis 2026-12-28 20:27: entri panah tanpa data wajib kini
        # fail-closed; penempatan kontinu tetap WARN [TEST].
        expect("04-I panah tanpa data wajib FAILs, kontinu tetap WARN",
               rc == 1 and "panah-serang on kontinu" in out
               and "(panah-gerak-rules)" in out, out)

        # 04-J: inventaris raw asset keseluruhan per beat
        # [LOCKED Skipper 2026-12-27 14:19 "Lakukan"]
        m = copy.deepcopy(good); del m["beats"][1]["inventaris_aset"]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-J beat tanpa inventaris FAILs",
               rc == 1 and "inventaris_aset missing/empty" in out, out)
        m = copy.deepcopy(good)
        del m["beats"][1]["inventaris_aset"]["ship"]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-J satu kategori hilang FAILs",
               rc == 1 and "kategori 'ship' hilang" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["inventaris_aset"]["ship"] = {
            "status": "tidak-dipakai", "alasan": ""}
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-J tidak-dipakai tanpa alasan FAILs",
               rc == 1 and "tidak-dipakai tanpa alasan" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["inventaris_aset"]["environment"] = {
            "status": "dipakai", "ref": ""}
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-J dipakai tanpa ref FAILs",
               rc == 1 and "dipakai tanpa ref" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["inventaris_aset"]["kategori-karangan"] = {
            "status": "tidak-dipakai", "alasan": "uji"}
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-J kategori karangan FAILs",
               rc == 1 and "tidak ada di 03-raw-asset" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["inventaris_aset"]["pin-api"] = {
            "status": "dipakai", "ref": "pin-api api Baghdad"}
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-J pin-api dipakai FAILs (api dihapus)",
               rc == 1 and "pin-api" in out and "api dihapus" in out, out)
        # Footage-finder data saja (vonis 2026-12-28 19:09):
        # dipakai di inventaris beat FAIL, still terpilih
        # lewat kategori still.
        m = copy.deepcopy(good)
        m["beats"][1]["inventaris_aset"]["footage-finder"] = {
            "status": "dipakai",
            "ref": "footage-list calon Baghdad",
            "trigger": "probe footage data saja",
            "ukuran": [1920, 1080],
            "wash_state": "tidak-relevan", "palet": "palet-v4",
            "zoom_frame_km": m["beats"][1].get("frame_km")}
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-J footage-finder dipakai FAILs (data saja)",
               rc == 1 and "footage-finder data saja" in out, out)
        # Bahan sumber CoA (vonis 2026-12-28 17:26 "Betulkan"):
        # banner_nama sumber_coa=coa tapi inventaris coa
        # tidak-dipakai FAIL; sumber hilang juga FAIL.
        m = copy.deepcopy(good)
        m["beats"][1].setdefault("labels", []).append(
            {"kelas": "negara", "teks": "ABBASID",
             "banner_nama": {"party": "abbasid",
                             "coa_id": "shield-abbasid",
                             "checklist_coa": True,
                             "sumber_coa": "coa",
                             "lebar_px": 336}})
        m["beats"][1]["inventaris_aset"]["coa"] = {
            "status": "tidak-dipakai",
            "alasan": "tidak ada CoA ditampilkan"}
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-J banner_nama sumber coa vs inventaris coa tidak-dipakai FAILs",
               rc == 1 and "inventaris_aset['coa']" in out
               and "bahan sumber" in out, out)
        del m["beats"][1]["labels"][-1]["banner_nama"]["sumber_coa"]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-J banner_nama tanpa sumber_coa FAILs",
               rc == 1 and "sumber_coa" in out, out)
        # B4/C1: coa_id+sumber_coa cocok PARTIES. Mamluk flag
        # EU4 berlabel coa FAIL; coa_id party lain FAIL.
        for _bn, _nama in (
                ({"party": "mamluk", "coa_id": "MAM-mamluks.png",
                  "checklist_coa": True, "sumber_coa": "coa",
                  "lebar_px": 336}, "mamluk sumber coa"),
                ({"party": "abbasid", "coa_id": "shield-mongol",
                  "checklist_coa": True, "sumber_coa": "coa",
                  "lebar_px": 336}, "coa_id party lain")):
            m = copy.deepcopy(good)
            m["beats"][1].setdefault("labels", []).append(
                {"kelas": "negara", "teks": "X",
                 "banner_nama": _bn})
            rc, out = probe(manifest=m, sync_inv=False)
            expect(f"04-J banner_nama {_nama} FAILs (PARTIES)",
                   rc == 1 and "PARTIES" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["inventaris_aset"]["environment"] = {
            "status": "tidak-dipakai", "alasan": "cuma base+wash"}
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-J environment tidak-dipakai di beat peta FAILs",
               rc == 1 and "contradicts beat content" in out, out)
        m = copy.deepcopy(good)
        del m["beats"][1]["inventaris_aset"]["environment"]["sublayer"]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-J zoom kontinu tanpa sublayer kota/label/jalan FAILs",
               rc == 1 and "sublayer" in out and "missing" in out, out)
        m = copy.deepcopy(good)
        del m["beats"][1]["inventaris_aset"]["environment"]["sublayer"]["jalan"]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-J sublayer jalan hilang FAILs (tidak diam-diam)",
               rc == 1 and "sublayer 'jalan' hilang" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["inventaris_aset"]["environment"]["sublayer"]["jalan"] = {
            "status": "tidak-dipakai", "alasan": ""}
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-J sublayer jalan tanpa alasan FAILs",
               rc == 1 and "sublayer 'jalan' tidak-dipakai tanpa alasan" in out, out)
        m["beats"][1]["inventaris_aset"]["environment"]["sublayer"]["jalan"] = {
            "status": "tidak-dipakai",
            "alasan": "pita world, road fade-in di zoom menengah"}
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-J road furniture vs sublayer jalan tidak-dipakai FAILs",
               rc == 1 and "contradicts furniture road" in out, out)
        m["beats"][1]["furniture"].remove("road")
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-J jalan tidak-dipakai beralasan tanpa road PASSes",
               rc == 0 and "PASS" in out, out)

        # Legend pindah ke environment (vonis 2026-12-28 18:31):
        # beat war ber-legend sementara + inventaris environment
        # tidak-dipakai FAIL, alasannya menyebut legend.
        m = copy.deepcopy(good)
        m["beats"][2]["furniture"].append({"jenis": "legend",
                                           "sifat": "sementara"})
        m["beats"][2]["inventaris_aset"]["environment"] = {
            "status": "tidak-dipakai", "alasan": "legend di typography"}
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-J legend vs inventaris environment tidak-dipakai FAILs",
               rc == 1 and "legend furniture environment" in out, out)

        # Flag anakronistik beat periode (vonis 2026-12-28 18:42
        # "Perbaiki"): USA/AUS/CAN/MEX di inventaris flag beat
        # 1258 FAIL; flag pihak periode Mamluk tidak ditolak.
        for _ref in ("USA-united-states.png", "AUS-australia.png",
                     "CAN-canada.png", "MEX-mexico.png"):
            m = copy.deepcopy(good)
            m["beats"][1]["tahun_layar"] = 1258
            _flag = dict(m["beats"][1]["inventaris_aset"].get("flag")
                         or {})
            _flag.update({"status": "dipakai", "ref": _ref,
                          "trigger": "probe anakronistik",
                          "ukuran": [64, 64],
                          "wash_state": "tidak-relevan",
                          "palet": "palet-v4",
                          "zoom_frame_km":
                              m["beats"][1].get("frame_km")})
            m["beats"][1]["inventaris_aset"]["flag"] = _flag
            rc, out = probe(manifest=m, sync_inv=False)
            expect(f"04-J flag anakronistik {_ref} beat 1258 FAILs",
                   rc == 1 and "flag anakronistik" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["tahun_layar"] = 1258
        _flag = dict(m["beats"][1]["inventaris_aset"].get("flag") or {})
        _flag.update({"status": "dipakai", "ref": "MAM-mamluks.png",
                      "trigger": "bahan sumber shield Mamluk",
                      "ukuran": [64, 64],
                      "wash_state": "tidak-relevan",
                      "palet": "palet-v4",
                      "zoom_frame_km": m["beats"][1].get("frame_km")})
        m["beats"][1]["inventaris_aset"]["flag"] = _flag
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-J flag Mamluk pihak periode tidak anakronistik",
               "flag anakronistik" not in out, out)

        # 04-K: lane A rescan P0 1-11 definisi terukur
        m = copy.deepcopy(good); del m["beats"][1]["frame_km"]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-K frame_km kosong FAIL render",
               rc == 1 and "frame_km" in out and "FAIL render" in out, out)
        rc, out = probe(manifest=m, stage="sheet", sync_inv=False)
        expect("04-K frame_km kosong sheet WARN NOT MEASURED, PASS",
               rc == 0 and "frame_km" in out, out)
        m = copy.deepcopy(good); m["beats"][1]["frame_km"] = "800km"
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-K frame_km string satuan FAILs",
               rc == 1 and "bukan numerik km" in out, out)
        m = copy.deepcopy(good); del m["beats"][1]["zoom"]["ke_km"]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-K zoom.ke_km kosong FAIL render",
               rc == 1 and "zoom.ke_km" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["environment_overlay"]["bbox_terburuk"] = [
            {"jenis": "inset", "bbox_px": [0, 0, 960, 270]}]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-K environment overlay >5% frame terburuk FAILs",
               rc == 1 and "environment overlay" in out and "> 5%" in out, out)
        m = copy.deepcopy(good); del m["beats"][1]["environment_overlay"]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-K environment_overlay kosong FAIL render",
               rc == 1 and "environment_overlay kosong" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["deklarasi_warna"]["subtitle_fill"] = [38, 28, 18]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-K subtitle fill hitam FAILs",
               rc == 1 and "bukan light/subtle" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["deklarasi_warna"]["tahun_fill"] = [74, 58, 40]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-K tahun berganti fill INK bukan merah FAILs",
               rc == 1 and "bukan merah" in out, out)
        m = copy.deepcopy(good)
        m["beats"][3]["furniture"].append("tahun")
        m["beats"][3]["tahun_layar"] = m["beats"][1]["tahun_layar"]
        m["beats"][3]["deklarasi_warna"] = {
            "subtitle_fill": [250, 242, 222], "tahun_berubah": False,
            "tahun_fill": [154, 44, 36]}
        rc, out = probe(manifest=m)
        expect("04-K tahun merah padahal tidak berganti FAILs",
               rc == 1 and "hanya saat tahun berganti" in out, out)
        m = copy.deepcopy(good); m["beats"][1]["landmark_terrain"] = []
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-K landmark_terrain kosong FAIL render",
               rc == 1 and "landmark_terrain kosong" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["landmark_terrain"] = [
            {"jenis": "kota", "nama": "Baghdad", "cara_baca": "berlabel"}]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-K landmark bukan terrain FAILs",
               rc == 1 and "landmark_terrain.jenis" in out, out)
        m = copy.deepcopy(good)
        del m["beats"][1]["inventaris_aset"]["environment"]["trigger"]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-K inventaris dipakai tanpa trigger FAIL render",
               rc == 1 and "tanpa trigger" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["inventaris_aset"]["environment"]["wash_state"] = "non-wash"
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-K wash_state vs mask[] mismatch FAILs",
               rc == 1 and "wash_state" in out and "mask[]" in out, out)
        a = copy.deepcopy(assets)
        for it in a:
            if it["id"] == "still/library":
                it["status"] = "[UNSELECTED calon \u2014 materi/bukti episode 1258]"
        rc, out = probe(asset_m=a, stage="sheet")
        expect("04-K episode-material sheet tidak HELD pending selection",
               rc == 0 and "episode-material" in out, out)
        rc, out = probe(asset_m=a, stage="render")
        expect("04-K episode-material render FAIL bukan UNSELECTED",
               rc == 1 and "episode-material" in out
               and "UNSELECTED pending" not in out, out)
        # folder baru tertangkap: kategori dibaca dari disk, bukan
        # daftar ketik — simulasikan folder bertambah satu.
        import importlib.util as _ilu
        _spec = _ilu.spec_from_file_location("shotplan_check_inv", CHECK)
        _mod = _ilu.module_from_spec(_spec); _spec.loader.exec_module(_mod)
        _cats = _mod.kategori_raw_asset()
        _real = sorted(d.name for d in (HERE.parents[3] / "03-raw-asset").iterdir()
                       if d.is_dir() and d.name != "__pycache__"
                       and not d.name.startswith("."))
        expect("04-J kategori = folder nyata 03-raw-asset",
               _cats == _real and len(_cats) >= 18, str(_cats))
        _orig = _mod.kategori_raw_asset
        _mod.kategori_raw_asset = lambda: _cats + ["kategori-baru-uji"]
        _fails = []
        _mod.check_inventaris_aset("X", good["beats"][1], _fails)
        _mod.kategori_raw_asset = _orig
        expect("04-J folder baru otomatis wajib di inventaris",
               any("kategori-baru-uji" in f and "hilang" in f
                   for f in _fails), str(_fails))

        # 04-L: wash highlight vs land/sea §1M [LOCKED 2026-12-27
        # 15:55] — deklarasi pigmen wajib, ΔE CIE76 >= 35.
        m = copy.deepcopy(good)
        m["beats"][1]["deklarasi_warna"]["wash"] = [
            {"negara": "abbasid", "rgb": [196, 64, 38], "model": "opsi-c", "tint": 0.20, "border": "tebal-tinta-warna-area", "garis_temu": "satu-border-bersama-tinta-gelap-netral", "reveal": "sesudah-kamera-settle", "giliran": "bergantian-sesuai-vo", "hilang_setelah_detik": 3, "penuh_detik": 2.0, "hilang_mulai_detik": 5.0}]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-L wash Abbasid (196,64,38) vermilion UJI PASS, biru laut FAIL §1M",
               rc == 0 and "deklarasi_warna.wash" not in out, out)
        for nama, rgb, acuan in (
                ("sea", [204, 195, 169], "sea v4"),
                ("land", [214, 180, 120], "ramp darat v4"),
                ("inti sungai", [194, 184, 157], "inti sungai v4")):
            m = copy.deepcopy(good)
            m["beats"][1]["deklarasi_warna"]["wash"] = [
                {"negara": "abbasid", "rgb": rgb, "model": "opsi-c", "tint": 0.20, "border": "tebal-tinta-warna-area", "garis_temu": "satu-border-bersama-tinta-gelap-netral", "reveal": "sesudah-kamera-settle", "giliran": "bergantian-sesuai-vo", "hilang_setelah_detik": 3, "penuh_detik": 2.0, "hilang_mulai_detik": 5.0}]
            rc, out = probe(manifest=m, sync_inv=False)
            expect(f"04-L wash dekat {nama} {rgb} FAIL ΔE §1M",
                   rc == 1 and "terlalu dekat" in out
                   and acuan in out and "ΔE" in out, out)
        m = copy.deepcopy(good)
        del m["beats"][1]["deklarasi_warna"]["wash"]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-L wash tanpa deklarasi warna FAIL §1M",
               rc == 1 and "deklarasi_warna.wash tidak dinyatakan"
               in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["deklarasi_warna"]["wash"] = []
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-L deklarasi_warna.wash kosong FAIL §1M",
               rc == 1 and "deklarasi_warna.wash kosong" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["deklarasi_warna"]["wash"] = [
            {"negara": "abbasid", "rgb": "biru"}]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-L wash rgb bukan [r,g,b] FAIL §1M",
               rc == 1 and "bukan [r,g,b]" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["deklarasi_warna"]["wash"] = [
            {"negara": "mongol", "rgb": [60, 60, 60]}]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-L negara mask tanpa entri wash FAIL §1M",
               rc == 1 and "tanpa entri deklarasi_warna.wash"
               in out, out)
        # Label power/city/river boleh tampil tanpa wash:
        # highlight di wash, label bukan highlight (§1M).
        m = copy.deepcopy(good)
        m["beats"][1]["negara_vo"] = []; m["beats"][1]["mask"] = []
        del m["beats"][1]["deklarasi_warna"]["wash"]
        for lab in ("label-wilayah", "label-kota", "label-sungai"):
            if lab not in m["beats"][1]["furniture"]:
                m["beats"][1]["furniture"].append(lab)
        rc, out = probe(manifest=m)
        expect("04-L label power/city/river tanpa wash PASS §1M",
               rc == 0 and "PASS" in out, out)
        # 04-L2: wash area event tanpa nama VO PASS (§1D/§1N),
        # event karangan FAIL, mask tanpa VO/event FAIL.
        m = copy.deepcopy(good)
        m["beats"][1]["negara_vo"] = []
        m["beats"][1]["event_negara"] = ["abbasid"]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-L2 wash area event Abbasid tanpa nama VO PASS §1D",
               rc == 0 and "PASS" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["negara_vo"] = []
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-L2 mask tanpa VO/event FAIL §1D",
               rc == 1 and "area event" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["negara_vo"] = []
        m["beats"][1]["event_negara"] = ["atlantis"]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-L2 event_negara karangan FAIL §1D",
               rc == 1 and "alias table" in out, out)
        # 04-M: urutan layer peta §1N [LOCKED 2026-12-27 17:23]
        m = copy.deepcopy(good)
        lay = m["beats"][1]["deklarasi_layer"]
        lay[2], lay[6] = lay[6], lay[2]  # label di bawah wash
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-M layer label di bawah wash FAIL §1N",
               rc == 1 and "urutan salah" in out, out)
        m = copy.deepcopy(good)
        del m["beats"][1]["deklarasi_layer"]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-M deklarasi_layer hilang FAIL render §1N",
               rc == 1 and "deklarasi_layer tidak dinyatakan"
               in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["deklarasi_layer"] = \
            m["beats"][1]["deklarasi_layer"][:-1]  # subtitle hilang
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-M layer subtitle hilang FAIL §1N",
               rc == 1 and "deklarasi_layer hilang" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["deklarasi_layer"] = \
            list(reversed(m["beats"][1]["deklarasi_layer"]))
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-M layer terbalik subtitle terbawah FAIL §1N",
               rc == 1 and "urutan salah" in out, out)
        # 04-N: skema kanonik 04-08 (review Opus P0-5/P0-7).
        # Kontinu tanpa deklarasi 30s FAIL di 04 (tidak lolos
        # lalu gagal 08); war tanpa deklarasi PASS; subtitle
        # kartu berganti PASS, tumpang tindih FAIL; alias
        # deprecated WARN, beda angka FAIL.
        m = copy.deepcopy(good)
        del m["beats"][1]["model_acuan"]
        del m["beats"][1]["deklarasi_model_30s"]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-N kontinu tanpa deklarasi model 30s FAIL P0-5",
               rc == 1 and "deklarasi_model_30s hilang" in out, out)
        m = copy.deepcopy(good)
        del m["beats"][1]["deklarasi_model_30s"]["jumlah_label"]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-N kontinu deklarasi 30s tidak lengkap FAIL",
               rc == 1 and "jumlah_label" in out, out)
        rc, out = probe(sync_inv=False)
        expect("04-N war tanpa deklarasi model 30s PASS P0-5",
               rc == 0 and "deklarasi_model_30s" not in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["subtitle_kartu"][1]["mulai_detik"] = 1
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-N subtitle_kartu tumpang tindih FAIL P0-7",
               rc == 1 and "satu pada satu waktu" in out, out)
        m = copy.deepcopy(good)
        m["beats"][1]["environment_persen"] = 0.0
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-N environment_persen deprecated WARN, PASS",
               rc == 0 and "environment_persen" in out
               and "deprecated" in out, out)
        m["beats"][1]["environment_persen"] = 2.8
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-N environment_persen beda overlay FAIL",
               rc == 1 and "beda dari environment_overlay" in out,
               out)
        m = copy.deepcopy(good)
        m["beats"][1]["banner"] = [{"layer1": "l1.png",
                                   "layer2": "l2.png",
                                   "coa_centered": True,
                                   "margin_px": 8}]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-N banner[] atas deprecated WARN, PASS",
               rc == 0 and "banner[] field atas deprecated" in out,
               out)
        m["beats"][1]["banner"] = [{"layer1": "l1.png"}]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-N banner deprecated layer2 hilang FAIL",
               rc == 1 and "banner[]" in out, out)
        # 04-O: lima vonis terkunci Skipper 2026-12-28 07:03.
        rc, out = probe(sync_inv=False)
        expect("04-O lima vonis deklarasi sah PASS",
               rc == 0 and "fps" not in out
               and "jalur_renderer" not in out
               and "status_kunci" not in out, out)
        m = copy.deepcopy(good); m["fps"] = 30
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-O fps 30 ep2+ FAIL vonis 1",
               rc == 1 and "fps 30 bukan 24" in out, out)
        m = copy.deepcopy(good); m["beats"][1]["fps"] = 25
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-O fps beat 25 FAIL vonis 1",
               rc == 1 and "fps 25 bukan 24" in out, out)
        m = copy.deepcopy(good)
        m["jalur_renderer"] = "block_engine.py"
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-O jalur v1 block_engine ep2+ FAIL vonis 2",
               rc == 1 and "jalur_renderer" in out
               and "render_frame_peta.py" in out, out)
        m = copy.deepcopy(good); m["episode"] = 1
        m["fps"] = 30; m["jalur_renderer"] = "block_engine.py"
        rc, out = probe(manifest=m, sync_inv=False)
        # 2026-12-29 (review Opus K4): episode 1 tetap bebas vonis
        # 1-2, tetapi pembuka blok ber-rect episode 2 tidak boleh
        # dipakai episode lain (tidak ada data Rel episode 1).
        expect("04-O episode 1 riwayat bebas vonis 1-2",
               "fps 30" not in out and "jalur_renderer" not in out, out)
        expect("04-O episode 1 menyalin rect episode 2 FAIL",
               rc == 1 and "data Rel Timeline" in out, out)
        m = copy.deepcopy(good)
        m["subtitle_dibakar_di"] = "05-video-creator"
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-O burn-in bukan 07-assembly FAIL vonis 3",
               rc == 1 and "subtitle_dibakar_di" in out, out)
        m = copy.deepcopy(good); m["subtitle_terbakar"] = True
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-O segmen 05 terbakar non-UJI FAIL vonis 3",
               rc == 1 and "subtitle_terbakar true" in out, out)
        m["mode_uji"] = True
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-O segmen 05 terbakar mode_uji PASS vonis 3",
               rc == 0 and "subtitle_terbakar" not in out, out)
        m = copy.deepcopy(good)
        w = m["beats"][1]["deklarasi_warna"]["wash"][0]
        w["hilang_mulai_detik"] = w["penuh_detik"] + 1
        w["hilang_setelah_detik"] = 1
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-O wash hilang sebelum penuh+2 FAIL vonis 4",
               rc == 1 and "hilang_mulai_detik" in out
               and "sejak wash penuh" in out, out)
        m = copy.deepcopy(good)
        w = m["beats"][1]["deklarasi_warna"]["wash"][0]
        del w["penuh_detik"]; del w["hilang_mulai_detik"]
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-O wash tanpa penuh/hilang FAIL render vonis 4",
               rc == 1 and "penuh_detik/hilang_mulai_detik" in out,
               out)
        m = copy.deepcopy(good)
        m["status_kunci"]["mask"] = "terkunci"
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-O mask diklaim terkunci FAIL vonis 5",
               rc == 1 and "mask diklaim terkunci" in out, out)
        m = copy.deepcopy(good)
        m["status_kunci"]["banner"] = "locked"
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-O banner diklaim terkunci FAIL vonis 5",
               rc == 1 and "banner diklaim terkunci" in out, out)
        m = copy.deepcopy(good)
        m["beats"][2]["pasukan"][0]["banner"] = {
            "status_kunci": "terkunci"}
        rc, out = probe(manifest=m, sync_inv=False)
        expect("04-O banner beat diklaim terkunci FAIL vonis 5",
               rc == 1 and "banner diklaim terkunci" in out, out)
        # 04-P: urutan prolog terkunci lane REL 2026-12-28.
        thumb = ("gabungan/20261226-baghdad-rel-thumbnail-"
                 "gabungan-cover-terkunci.png")
        tl = ("collage/20261228-baghdad-rel-timeline-"
              "collage-gabungan-v1.6.0.png")
        world = ("base-map/20261228-baghdad-environment-"
                 "base-map-world-mercator-uji.png")
        aset_rel = copy.deepcopy(assets) + [
            {"id": r, "path": r, "sha256": "e" * 64,
             "licence_status": "own-generated",
             "status": "LOCKED"} for r in (thumb, tl, world)]

        def manifest_prolog():
            m = copy.deepcopy(good)
            m["blok"] = "PROLOG"
            b = m["beats"][0]
            b["kode"] = "P-R"
            b["durasi_detik"] = 7.0
            b["aset_ref"] = [thumb, tl, world]
            b["urutan_prolog"] = [
                "rel-thumbnail", "rel-timeline",
                "match-zoom-tile-prolog", "world-non-wash"]
            b["rel_prolog"] = {
                "thumbnail_ref": thumb, "timeline_ref": tl,
                "world_ref": world, "tile_world_ref": world,
                "world_proyeksi": "mercator",
                "world_resep": "palet-v4",
                "tile_prolog": "world-map",
                "tile_rect_collage": [284, 665, 408, 820],
                "map_rect_collage": [284, 707, 408, 777],
                "fase": [
                    {"nama": "rel-thumbnail",
                     "durasi_detik": 1.5},
                    {"nama": "rel-timeline",
                     "durasi_detik": 1.5},
                    {"nama": "match-zoom-tile-prolog",
                     "durasi_detik": 3.2},
                    {"nama": "world-non-wash",
                     "durasi_detik": 0.8}]}
            for cat, ref in (("rel-thumbnail", thumb),
                             ("rel-timeline", tl),
                             ("environment", world)):
                b["inventaris_aset"][cat] = {
                    "status": "dipakai", "ref": ref,
                    "trigger": "beat prolog P-R",
                    "ukuran": "fullscreen",
                    "wash_state": "non-wash"
                    if cat == "environment"
                    else "tidak-relevan",
                    "palet": "palet-v4"
                    if cat == "environment"
                    else "rel-terkunci-dikecualikan-palet-v4"}
            return m

        rc, out = probe(manifest=manifest_prolog(),
                        asset_m=aset_rel, sync_inv=False)
        expect("04-P prolog urutan persis PASS",
               rc == 0 and "urutan_prolog" not in out, out)
        for nama, ubah, kata in (
                ("urutan hilang",
                 lambda b: b.pop("urutan_prolog"),
                 "urutan_prolog"),
                ("urutan tertukar",
                 lambda b: b.update(urutan_prolog=list(
                     reversed(b["urutan_prolog"]))),
                 "urutan_prolog"),
                ("rel_prolog hilang",
                 lambda b: b.pop("rel_prolog"), "rel_prolog"),
                ("tile still",
                 lambda b: b["rel_prolog"].update(
                     tile_prolog="still"), "world-map"),
                ("fase jumlah salah",
                 lambda b: b["rel_prolog"]["fase"][2].update(
                     durasi_detik=3.0), "jumlah durasi fase"),
                ("seam Robinson lama",
                 lambda b: b["rel_prolog"].update(
                     world_proyeksi="robinson1920"),
                 "mercator"),
                ("tile beda world",
                 lambda b: b["rel_prolog"].update(
                     tile_world_ref="base-map/lain.png"),
                 "tile_world_ref"),
                ("inventaris ref lain",
                 lambda b: b["inventaris_aset"][
                     "rel-timeline"].update(
                         ref="collage/lain.png"),
                 "rel-timeline")):
            m = manifest_prolog()
            ubah(m["beats"][0])
            rc, out = probe(manifest=m, asset_m=aset_rel,
                            sync_inv=False)
            expect(f"04-P prolog {nama} FAIL",
                   rc == 1 and kata in out, out)
        rc, out = probe(sync_inv=False)
        expect("04-P rel antarblok tanpa deklarasi prolog "
               "tidak dipaksa urutan PASS",
               rc == 0 and "urutan_prolog" not in out, out)
        # Robinson superseded (Skipper 2026-12-28 19:41):
        # semua panel robinson1920 FAIL gate 04, bukan
        # hanya campuran Robinson->Mercator.
        m = copy.deepcopy(good)
        for panel in m["beats"][1].get("panel") or []:
            panel["proyeksi"] = "robinson1920"
        rc, out = probe(manifest=m)
        expect("04-P semua panel Robinson FAIL",
               rc == 1 and "robinson1920" in out
               and "ditolak" in out, out)
    print(f"fixtures: 3/3 PASS, probes: {probes}/{probes} PASS")
    return 0
if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
