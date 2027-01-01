#!/usr/bin/env python3
"""Fixture proof for vo-production (Opus review V1-V13, 2026-12-25).

Official-template fixture (P, B, JN, suffixed codes, [NAPAS], 3 s
silence) must yield every unit with the right gaps; broken fixtures
for V2 and every V10 false-green path must exit 1. WAVs are generated
in a temp dir (sine, duration = words / 2.2); nothing is committed.
Run: python3 -I tests/run_fixtures.py
"""
import json, math, os, struct, subprocess, sys, tempfile, wave

HERE = os.path.dirname(os.path.abspath(__file__))
VO = os.path.dirname(HERE)
MANIFEST_PY = os.path.join(VO, "creator/scripts/vo_manifest.py")
GVO_PY = os.path.join(VO, "review-qc/scripts/gvo_check.py")
ASR_PY = os.path.join(VO, "review-qc/scripts/asr_diff.py")
FIXTURE = os.path.join(HERE, "fixture-script-official.md")

GAGAL = []


def cek(nama, kondisi, detail=""):
    print(f"[{'PASS' if kondisi else 'FAIL'}] {nama}" + (f" — {detail}" if detail and not kondisi else ""))
    if not kondisi:
        GAGAL.append(nama)


def jalan(*args):
    r = subprocess.run([sys.executable, "-X", "utf8", "-I", *args], capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def buat_wav(path, kata, amplitudo=0.5):
    rate = 22050
    n = int(rate * kata / 2.2)
    frames = b"".join(struct.pack("<h", int(32767 * amplitudo * math.sin(2 * math.pi * 440 * i / rate)))
                      for i in range(n))
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
        w.writeframes(frames)


def tulis_manifest(vo_dir, keluar, naskah=FIXTURE, ekstra=()):
    ekstra = list(ekstra)
    if "--napas-dtk" not in ekstra:
        ekstra += ["--napas-dtk", "2.5"]  # explicit: plain [NAPAS] has no default
    if "--target-pace" in ekstra and "--target-asal" not in ekstra:
        ekstra += ["--target-asal", "fixture"]
    return jalan(MANIFEST_PY, "--naskah", naskah, "--vo-dir", vo_dir,
                 "--bahasa", "en", "--speed", "92", "--batch-id", "fixture-batch",
                 "--keluar", keluar, *ekstra)


def gvo(manifest, vo_dir, ekstra=()):
    if "--naskah" not in ekstra:
        ekstra = ("--naskah", FIXTURE, *ekstra)
    return jalan(GVO_PY, "--manifest", manifest, "--vo-dir", vo_dir, *ekstra)


def muat(path):
    return json.load(open(path, encoding="utf-8"))


def simpan(obj, path):
    json.dump(obj, open(path, "w", encoding="utf-8"), ensure_ascii=False)


def main():
    for py in (MANIFEST_PY, GVO_PY, ASR_PY):
        rc, out = jalan("-m", "py_compile", py)
        cek(f"py_compile {os.path.basename(py)}", rc == 0, out)

    with tempfile.TemporaryDirectory() as tmp:
        vo_dir = os.path.join(tmp, "vo"); os.makedirs(vo_dir)
        # Word counts of the fixture lines (canonical text, flags stripped).
        kata = {"P01": 13, "P02": 9, "B1-01": 16, "B1-02a": 14,
                "JN1": 15, "PA05a": 14, "B2-01": 11}
        for uid, n in kata.items():
            buat_wav(os.path.join(vo_dir, uid + ".wav"), n)

        # --- Official fixture: every unit, right gaps (V1, V2, V5, V8)
        mpath = os.path.join(tmp, "vo-manifest.json")
        rc, out = tulis_manifest(vo_dir, mpath, ekstra=("--target-pace", "2.2"))
        cek("fixture resmi: manifest tertulis", rc == 0, out)
        m = muat(mpath)
        units = {u["id_baris"]: u for u in m["unit"]}
        cek("V1 unit P/B/JN/sufiks lengkap, lampiran tidak terbaca",
            [u["id_baris"] for u in m["unit"]] ==
            ["P01", "P02", "B1-01", "B1-02a", "JN1", "PA05a", "B2-01"],
            str([u["id_baris"] for u in m["unit"]]))
        cek("V1 [CHECK-PRONUNCIATION] tidak masuk teks_kanon/teks_tts",
            "CHECK" not in units["P02"]["teks_kanon"] and "CHECK" not in units["P02"]["teks_tts"])
        jeda = {i: u["jeda_sesudah_rancang"] for i, u in units.items()}
        cek("V2 jeda: [NAPAS]=2.5 eksplisit, hening 3 s=3.0, jeda= terbaca",
            jeda == {"P01": 0.0, "P02": 2.5, "B1-01": 2.0, "B1-02a": 1.5,
                     "JN1": 3.0, "PA05a": 0.0, "B2-01": 1.0}, str(jeda))
        cek("V2 penanda_jeda tersimpan",
            units["P02"]["penanda_jeda"] == "[NAPAS]"
            and units["JN1"]["penanda_jeda"] == "[NAPAS — hening 3 s]")
        cek("V5 kurung kedua + koma + sinonim Indonesia ternormalisasi",
            units["B1-02a"]["jeda_jenis"] == "breath"
            and units["B1-02a"]["jeda_fungsi"] == "transition")
        cek("V5 catatan di ujung baris terbaca, tidak masuk teks",
            units["B2-01"]["jeda_jenis"] == "silence"
            and units["B2-01"]["jeda_fungsi"] == "punch"
            and "jeda=" not in units["B2-01"]["teks_kanon"])
        cek("V8 field babak dari ## BABAK/## PROLOG",
            [u["babak"] for u in m["unit"]] ==
            ["PROLOG", "PROLOG", "BABAK I", "BABAK I", "BABAK I", "BABAK II", "BABAK II"])

        # --- Gate over the official fixture (V6 count, V8, V9, V12)
        rc, out = gvo(mpath, vo_dir, ("--uji-dengar", "P01,JN1,PA05a,B2-01",
                                      "--pendengar", "skipper"))
        cek("G-VO fixture resmi exit 0 (sampel dengar 4 unit, V12)", rc == 0, out)
        cek("V8 laporan per babak tercetak",
            all(s in out for s in ("babak PROLOG", "babak BABAK I", "babak BABAK II", "median")))
        cek("V9 ringkasan manual/deferred lengkap",
            all(s in out for s in ("[MANUAL] 6.", "[MANUAL] 10.", "[MANUAL] 11.",
                                   "[MANUAL] 12.", "[MANUAL] 14.",
                                   "[DEFERRED] 15.", "DEFERRED to 08-qc, not part of G-VO")))
        cek("V6 jumlah unit beraksen tercetak", "kata_aksen [TEST]: 2 unit beraksen" in out, out)

        # --napas-dtk override (V2)
        m2 = os.path.join(tmp, "m-napas.json")
        rc, out = tulis_manifest(vo_dir, m2, ekstra=("--napas-dtk", "1.25"))
        cek("V2 --napas-dtk 1.25 dipakai apa adanya",
            rc == 0 and {u["id_baris"]: u for u in muat(m2)["unit"]}["P02"]["jeda_sesudah_rancang"] == 1.25, out)

        # --- 01 template act boundary: JN, then hening 3 s + quote 7 s
        # sequential. Total gap 10 s, but kinds stay separate in
        # penanda_jeda_rinci and jeda_jenis is never "silence" for 10 s.
        batas = os.path.join(tmp, "script-batas-babak.md")
        open(batas, "w", encoding="utf-8").write(
            "STATUS: LOCKED BY SKIPPER 2026-12-25\n## BABAK I — uji\n"
            "### Blok 1 — Baghdad · visit I (1251–1258)\n"
            "- **B1-01** [TAHUN: 1251] — Baghdad was the centre of learning and wealth.\n"
            "- **JN1** [TAHUN: 1258] — The block that began in ceremony ended in silence.\n"
            "- **[NAPAS — hening 3 s]**\n"
            "- **[QUOTE 7 s — Fixture Source: \"A verified quote\"]**\n"
            "## BABAK II — uji\n"
            "### Blok 2 — Egypt · visit I (1260)\n"
            "- **B2-01** [TAHUN: 1260] — In Cairo, the riders gathered for the storm.\n")
        vo_batas = os.path.join(tmp, "vo-batas"); os.makedirs(vo_batas)
        for uid, kata_b in (("B1-01", 9), ("JN1", 11), ("B2-01", 9)):
            buat_wav(os.path.join(vo_batas, uid + ".wav"), kata_b)
        mb = os.path.join(tmp, "m-batas-babak.json")
        rc, out = tulis_manifest(vo_batas, mb, naskah=batas,
                                 ekstra=("--target-pace", "2.2"))
        jn = {u["id_baris"]: u for u in muat(mb)["unit"]}["JN1"] \
            if rc == 0 else {}
        cek("batas babak templat 01: jeda total JN1 = 10 dtk",
            rc == 0 and jn.get("jeda_sesudah_rancang") == 10.0, out)
        cek("batas babak: penanda_jeda_rinci hening 3 + quote 7 berurutan",
            [(p["jenis"], p["durasi_dtk"])
             for p in jn.get("penanda_jeda_rinci", [])]
            == [("silence", 3.0), ("quote", 7.0)], str(jn))
        cek("batas babak: jeda_jenis campuran null, bukan silence 10 dtk",
            jn.get("jeda_jenis") is None, str(jn.get("jeda_jenis")))

        # --- V2 broken fixture: marker producing 0 s must FAIL the gate
        rusak = os.path.join(tmp, "script-hening-nol.md")
        open(rusak, "w", encoding="utf-8").write(
            "STATUS: LOCKED BY SKIPPER 2026-12-25\n## BABAK I — uji\n"
            "- **B1-01** [TAHUN: 1251] — A line that ends in a broken silence marker here.\n"
            "- **[NAPAS — hening 0 s]**\n"
            "- **B1-02** [TAHUN: 1252] — And the next line carries on regardless of it all.\n")
        buat_wav(os.path.join(vo_dir, "B1-02.wav"), 11)
        m3 = os.path.join(tmp, "m-hening-nol.json")
        rc, out = tulis_manifest(vo_dir, m3, naskah=rusak, ekstra=("--target-pace", "2.2"))
        cek("V2 fixture rusak: manifest mencatat penanda jeda 0", rc == 0, out)
        rc, out = gvo(m3, vo_dir)
        cek("V2 fixture rusak: G-VO exit 1 (penanda jeda 0)", rc == 1 and "penanda jeda" in out, out)

        # --- V1/V5 hard failures in the writer
        for nama, isi in (
            ("baris VO tak terbaca", "- **B1-01** [TAHUN: 1251] no dash separator here\n"),
            ("penanda tak dikenal", "- **B1-01** — A spoken line with enough words in it.\n- **[HENING]**\n"),
            ("kunci catatan tak dikenal", "- **B1-01** [tempo=cepat] — A spoken line with enough words.\n"),
            ("catatan teks bebas", "- **B1-01** [pelan-pelan] — A spoken line with enough words.\n"),
        ):
            p = os.path.join(tmp, "rusak.md")
            open(p, "w", encoding="utf-8").write("STATUS: LOCKED BY SKIPPER 2026-12-25\n## BABAK I — uji\n" + isi)
            rc, out = tulis_manifest(vo_dir, os.path.join(tmp, "m-rusak.json"), naskah=p)
            cek(f"V1/V5 gagal keras: {nama}", rc != 0, out)

        # --- V10 false-green paths, each exit 1
        m4 = os.path.join(tmp, "m-tanpa-target.json")
        tulis_manifest(vo_dir, m4)  # no --target-pace
        rc, out = gvo(m4, vo_dir)
        cek("V10 tanpa target pace: G-VO exit 1", rc == 1 and "tanpa target pace" in out, out)
        rc, out = gvo(m4, vo_dir, ("--uji-pace",))
        cek("V10 --uji-pace: tercatat, exit 0", rc == 0 and "uji pace" in out, out)

        rc, out = gvo(mpath, vo_dir, ("--uji-dengar", "P01,JN1,B2-01", "--pendengar", "agent"))
        cek("V10 --pendengar agent: exit 1", rc == 1 and "pendengar tidak sah" in out, out)
        rc, out = gvo(mpath, vo_dir, ("--uji-dengar", "P01,B2-01", "--pendengar", "user"))
        cek("V12 sampel dengar <3: exit 1", rc == 1, out)

        lama = os.path.join(tmp, "m-lama.json")
        simpan({"baris": [{"id": "P01", "file": "P01.wav", "teks": "x",
                           "durasi_dtk": 1.0, "onset_dtk": 0.0}]}, lama)
        rc, out = gvo(lama, vo_dir)
        cek("V10 manifest lama baris[]: exit 1", rc == 1 and "baris[]" in out, out)

        kosong = muat(mpath)
        kosong["unit"][0]["sha256"] = ""
        m5 = os.path.join(tmp, "m-sha-kosong.json"); simpan(kosong, m5)
        rc, out = gvo(m5, vo_dir)
        cek("V10 sha256 kosong: exit 1", rc == 1 and "sha256 kosong" in out, out)

        nol = os.path.join(tmp, "m-nol.json"); simpan({"unit": []}, nol)
        tr = os.path.join(tmp, "tr.json"); simpan({}, tr)
        rc, out = jalan(ASR_PY, "--manifest", nol, "--transcripts", tr)
        cek("V10 asr_diff 0 unit: exit 1", rc == 1, out)
        tr_ok = {"_model": "fixture-whisperx", **{u["id_baris"]: {"text": u["teks_kanon"], "sha256": u["sha256"]} for u in m["unit"]}}
        simpan(tr_ok, tr)
        rc, out = jalan(ASR_PY, "--manifest", mpath, "--transcripts", tr, "--naskah", FIXTURE)
        cek("asr_diff fixture resmi: exit 0", rc == 0, out)
        rc, out = jalan(ASR_PY, "--manifest", mpath, "--transcripts", tr)
        cek("asr_diff tanpa --naskah: TIDAK DIUKUR", rc == 1 and "TIDAK DIUKUR" in out, out)
        basi = json.loads(json.dumps(tr_ok)); basi[m["unit"][0]["id_baris"]]["sha256"] = "0" * 64
        simpan(basi, tr)
        rc, out = jalan(ASR_PY, "--manifest", mpath, "--transcripts", tr, "--naskah", FIXTURE)
        cek("asr_diff transkrip basi: exit 1", rc == 1 and "basi" in out, out)
        kurang = dict(m, unit=m["unit"][1:])
        mk = os.path.join(tmp, "m-kurang.json"); simpan(kurang, mk)
        simpan(tr_ok, tr)
        rc, out = jalan(ASR_PY, "--manifest", mk, "--transcripts", tr, "--naskah", FIXTURE)
        cek("asr_diff baris hilang: exit 1", rc == 1 and "tidak ada di manifest" in out, out)
        rc, out = gvo(mk, vo_dir)
        cek("gvo baris naskah hilang: exit 1", rc == 1 and "baris naskah tidak ada" in out, out)
        rc, out = jalan(GVO_PY, "--manifest", mpath, "--vo-dir", vo_dir)
        cek("gvo tanpa --naskah: TIDAK DIUKUR", rc == 1 and "TIDAK DIUKUR" in out, out)

        # --- V10 mixed batch + V11 carry-over
        m = muat(mpath)
        for u in m["unit"]:
            if u["id_baris"] in ("B1-01", "PA05a"):
                u["kata_ts"] = [{"kata": "x", "i": 0, "mulai_s": 0.0,
                                 "selesai_s": 0.4, "ts_sumber": "asr"}]
        simpan(m, mpath)
        buat_wav(os.path.join(vo_dir, "PA05a.wav"), kata["PA05a"], amplitudo=0.25)
        rc, out = tulis_manifest(vo_dir, mpath, ekstra=("--target-pace", "2.2"))
        cek("V10 WAV berubah tanpa --retake: rewrite exit 1",
            rc != 0 and "tanpa --retake" in out, out)
        rc, out = tulis_manifest(vo_dir, mpath, ekstra=(
            "--target-pace", "2.2", "--retake", "PA05a:lafal nama"))
        cek("V10/V11 rewrite dengan --retake: exit 0", rc == 0, out)
        m = muat(mpath)
        units = {u["id_baris"]: u for u in m["unit"]}
        cek("V11 kata_ts unit sha sama dibawa, unit retake batal",
            units["B1-01"]["kata_ts"] is not None and (units["PA05a"]["kata_ts"] or [{}])[0].get("kata") != "x"
            and units["PA05a"]["take"] == 2)
        rc, out = tulis_manifest(vo_dir, mpath, ekstra=("--target-pace", "2.2"))
        m = muat(mpath)
        cek("V11 retake_log + kata_ts bertahan di rewrite berikutnya",
            rc == 0 and len(m["batch"]["retake_log"]) == 1
            and {u["id_baris"]: u for u in m["unit"]}["B1-01"]["kata_ts"] is not None, out)

        # --- V3 run across non-gap units, V4 unknown vocab, V6 accent
        m = muat(mpath)
        pola = [  # (jeda, jenis, fungsi, aksen) per unit in fixture order
            (1.0, "Breathing", "rest", []),
            (0.0, None, None, []),
            (1.0, "napas", "rest", ["TidakAda"]),
            (0.0, None, None, []),
            (1.0, "breath", "aneh", []),
            (0.0, None, None, []),
            (0.0, None, None, []),
        ]
        for u, (j, jenis, fungsi, aksen) in zip(m["unit"], pola):
            u["jeda_sesudah_rancang"] = j
            u["jeda_jenis"], u["jeda_fungsi"], u["kata_aksen"] = jenis, fungsi, aksen
            if j == 0:
                u["penanda_jeda"] = None
        m6 = os.path.join(tmp, "m-audit.json"); simpan(m, m6)
        rc, out = gvo(m6, vo_dir)
        cek("V3 rangkaian hening tidak putus oleh unit tanpa jeda",
            "hening sejenis berurutan: 3 jeda 'breath'" in out, out)
        cek("V4 nilai kosakata asing dilaporkan",
            "jeda_fungsi di luar kosakata" in out and "aneh" in out, out)
        cek("V6 kata_aksen tak ada di teks_kanon: WARNING",
            "kata_aksen B1-01" in out and "TidakAda" in out, out)

        # --- V13 required flags + pace-test subset
        rc, out = jalan(MANIFEST_PY, "--naskah", FIXTURE, "--vo-dir", vo_dir,
                        "--speed", "92", "--keluar", os.path.join(tmp, "x.json"))
        cek("V13 --bahasa wajib", rc != 0, out)
        rc, out = jalan(MANIFEST_PY, "--naskah", FIXTURE, "--vo-dir", vo_dir,
                        "--bahasa", "en", "--keluar", os.path.join(tmp, "x.json"))
        cek("V13 --speed wajib", rc != 0, out)
        m7 = os.path.join(tmp, "m-parsial.json")
        rc, out = tulis_manifest(vo_dir, m7, ekstra=("--hanya-id", "P01,JN1"))
        mp = muat(m7) if rc == 0 else {}
        cek("V13 --hanya-id subset uji pace",
            rc == 0 and [u["id_baris"] for u in mp["unit"]] == ["P01", "JN1"]
            and mp["hanya_id"] == ["P01", "JN1"], out)
        rc, out = gvo(m7, vo_dir, ("--uji-pace",))
        cek("V13 manifest parsial ditandai di G-VO",
            rc == 0 and "manifest parsial" in out, out)

        # --- 2026-12-26 Opus lane B: silent-drop / stale-text / ruler gaps
        for nama, isi in (
            ("penanda berekor teks", "- **B1-01** — A spoken line with enough words in it.\n- **[HENING]** — judul babak\n"),
            ("flag JEDA NAPAS palsu", "- **JN1** — [JEDA NAPAS] A summary line with enough words.\n"),
            ("penanda tanpa bullet", "- **B1-01** — A spoken line with enough words in it.\n[NAPAS] — akhir episode\n"),
        ):
            p = os.path.join(tmp, "rusak2.md")
            open(p, "w", encoding="utf-8").write("STATUS: LOCKED BY SKIPPER 2026-12-25\n## BABAK I — uji\n" + isi)
            rc, out = tulis_manifest(vo_dir, os.path.join(tmp, "m-rusak2.json"), naskah=p)
            cek(f"gagal keras: {nama}", rc != 0, out)
        rc, out = jalan(MANIFEST_PY, "--naskah", FIXTURE, "--vo-dir", vo_dir,
                        "--bahasa", "en", "--speed", "92",
                        "--keluar", os.path.join(tmp, "m-napas-pol.json"))
        cek("[NAPAS] polos tanpa --napas-dtk gagal (tanpa default)",
            rc != 0 and "tanpa --napas-dtk" in out, out)
        m8 = os.path.join(tmp, "m-antar.json")
        rc, out = tulis_manifest(vo_dir, m8, ekstra=("--target-pace", "2.2",
                                                     "--jeda-antarunit", "0.5"))
        ma = muat(m8) if rc == 0 else {}
        cek("--jeda-antarunit masuk penggaris (field + agregat + minimum)",
            rc == 0 and ma["agregat"]["total_jeda_antarunit_dtk"] == 1.0
            and ma["unit"][0]["jeda_antarunit_dtk"] == 0.5
            and ma["unit"][-1]["jeda_antarunit_dtk"] == 0.0
            and ma["agregat"]["estimasi_durasi_film_minimum_dtk"] ==
                round(ma["agregat"]["total_durasi_dtk"]
                      + ma["agregat"]["total_jeda_rancang_dtk"] + 1.0, 3), out)
        cek("antarunit: tanpa pad sesudah JN/jeda terarah",
            rc == 0 and all(u["jeda_antarunit_dtk"] == 0.0 for u in ma["unit"]
                            if u["id_baris"].startswith("JN") or u["penanda_jeda"]
                            or u["jeda_sesudah_rancang"] > 0), out)
        rc, out = gvo(m7, vo_dir)
        cek("manifest parsial tanpa --uji-pace: G-VO exit 1",
            rc == 1 and "parsial" in out, out)
        rc, out = tulis_manifest(vo_dir, os.path.join(tmp, "m-retake.json"),
                                 ekstra=("--retake", "P01:"))
        cek("--retake tanpa alasan gagal", rc != 0 and "tanpa alasan" in out, out)
        # text changed, WAV unchanged -> stale voice must fail
        ubah = os.path.join(tmp, "script-ubah.md")
        open(ubah, "w", encoding="utf-8").write(
            open(FIXTURE, encoding="utf-8").read().replace(
                "when the old world broke apart", "when the old world fell apart"))
        rc, out = tulis_manifest(vo_dir, m8, naskah=ubah,
                                 ekstra=("--target-pace", "2.2", "--jeda-antarunit", "0.5"))
        cek("teks berubah + WAV lama gagal (suara basi)",
            rc != 0 and "teks naskah berubah" in out, out)
        tr_kosong = {"_model": "fixture", **{u["id_baris"]: {"text": "", "sha256": u["sha256"]} for u in m["unit"]}}
        simpan(tr_kosong, tr)
        rc, out = jalan(ASR_PY, "--manifest", mpath, "--transcripts", tr)
        cek("asr_diff transkrip kosong: exit 1", rc == 1 and "kosong" in out, out)
        simpan({u["id_baris"]: {"text": u["teks_kanon"]} for u in m["unit"]}, tr)
        rc, out = jalan(ASR_PY, "--manifest", mpath, "--transcripts", tr)
        cek("asr_diff tanpa identitas model: exit 1", rc == 1 and "model" in out, out)

    print()
    if GAGAL:
        print(f"FIXTURES: FAIL {len(GAGAL)}: {', '.join(GAGAL)}")
        return 1
    print("FIXTURES: all PASS")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
