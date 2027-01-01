#!/usr/bin/env python3
"""Penyusun shot plan Blok 6 (UJI) dari TABEL-NARASI-BLOK-06 + vo-manifest.
Dijalankan dengan cwd = akar clone atlas-chronicle-v2. Semua tebakan
ditandai di CATATAN-BLOK6.md, bukan diam-diam di sini."""
import glob, hashlib, json, pathlib, sys

B = pathlib.Path(__file__).resolve().parent
TGL = "20261230"
RAW = pathlib.Path("skill/03-raw-asset")
ENV = RAW / "environment/result"
SM = pathlib.Path("skill/04-shot-plan/story-and-shots/result/shot-manifest")
NASKAH = "skill/01-script/script-forge/result/20261229-baghdad-script-forge-script-v2.11.0.md"

ref5 = json.load(open(glob.glob(str(SM / "*blok05-v1.6.0.json"))[0], encoding="utf-8"))
beat5 = {x["kode"]: x for x in ref5["beats"]}
MAP5 = beat5["B5-10"]
vo = json.load(open(B / "vo/vo-manifest-blok06.json", encoding="utf-8"))
unit = {u["id_baris"][0] if isinstance(u["id_baris"], list) else u["id_baris"]: u for u in vo["unit"]}

# ---------- kota baru ke data fakta peta (clone lokal saja) ----------
FP = ENV / "kota/20261229-umum-environment-fakta-peta.json"
fakta = json.load(open(FP, encoding="utf-8"))
def kota_baru(nama, lonlat, url, isi):
    fakta["kota"].setdefault(nama, {"lonlat": lonlat, "peran": "cerita",
        "zaman": [{"dari": 1200, "sampai": 1300, "status": "hidup"}],
        "sumber": [{"url": url, "isi": isi}]})
W = "https://en.wikipedia.org/wiki/"
kota_baru("Genoa", [8.93, 44.41], "https://en.wikipedia.org/wiki/Genoa", "republik maritim abad 11-1797")
kota_baru("Oxford", [-1.26, 51.75], W + "Oxford", "guildhall sejak abad 13; koordinat Wikipedia")
kota_baru("Palermo", [13.35, 38.11], W + "Palermo", "ibu kota Kerajaan Sisilia abad 13; koordinat Wikipedia [isi abad 13 dari ingatan]")
kota_baru("Acre", [35.08, 32.93], W + "Acre,_Israel", "pelabuhan tentara salib, jatuh 1291")
kota_baru("Seville", [-5.99, 37.39], W + "Seville", "direbut Kastilia 23 November 1248, terus berkembang")
kota_baru("Salé", [-6.82, 34.05], W + "Salé", "diserbu armada Alfonso X September 1260")
json.dump(fakta, open(FP, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
KOTA = fakta["kota"]

# ---------- panel ----------
def panel(nama, span, anchor):
    if nama == "dasar":
        pola = "*baghdad-environment-base-map-%s.meta.json" % span
        f = glob.glob(str(ENV / "base-map" / pola))[0]
    else:
        f = glob.glob(str(ENV / "base-map" / ("*-%s-environment-base-map-panel-dem-span%d-uji.meta.json" % (nama, span))))[0]
    m = json.load(open(f, encoding="utf-8"))
    png = pathlib.Path(f[:-len(".meta.json")] + ".png")
    sungai = pathlib.Path(f[:-len(".meta.json")] + "-sungai-alpha.png")
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    lebar = Image.open(png).width
    bbox = m.get("bbox") or m.get("panel", {}).get("bbox")
    s = bbox[2] - bbox[0]
    s = 360.0 if s > 359 else s
    span_bulat = next((v for v in (12, 24, 40, 64, 120, 360) if abs(v - s) < 1.5), s)
    return {"base_ref": "base-map/" + png.name, "bbox": bbox, "span_deg": span_bulat,
            "frame_km": round(span_bulat * 93), "anchor_lonlat": anchor,
            "proyeksi": "mercator", "lebar_px": lebar, "resep": "palet-v4",
            "sungai_ref": "base-map/" + sungai.name}

PIN = {"kota-penting": ("besar", 58), "kota-cerita": ("sedang", 30)}
def pin(nama, kelas, subjek=False):
    kelas = kelas_fakta(nama)
    uk, t = PIN["kota-penting" if subjek else "kota-cerita"]
    return {"aset_ref": "20261226-umum-city-pin-pin-kota-bulat-generatif-alpha-%s.png" % uk,
            "teks": nama, "lonlat": KOTA[nama]["lonlat"], "tinggi": t, "kelas": kelas,
            "set": "bersama", "gelombang": "regional", "bertahan": True}
def kelas_fakta(nama):
    return "kota-penting" if KOTA[nama]["peran"] == "penting" else "kota-cerita"
def lab_kota(nama, kelas, sisi="kanan"):
    return {"kelas": kelas_fakta(nama), "teks": nama, "lonlat": KOTA[nama]["lonlat"], "set": "bersama",
            "gelombang": "regional", "sisi_label": sisi, "bertahan": True}
def lab_wil(teks, lonlat):
    return {"kelas": "negara", "teks": teks, "lonlat": lonlat, "set": "bersama"}

CAT = sorted(beat5["B5-10"]["inventaris_aset"])
LAMBANG = {"ENGLAND": "england", "CASTILE": "castile"}  # lambang ada di shield_flag_coa.PARTIES
def lab_negara(teks, lonlat):
    d = lab_wil(teks, lonlat)
    if teks in LAMBANG:
        party = LAMBANG[teks]
        d["banner_nama"] = {"party": party, "coa_id": "shield-" + party, "checklist_coa": True,
                            "sumber_coa": "coa", "lebar_px": 270}
    else:
        d["banner_nama"] = {"tanpa_lambang": True, "lebar_px": 270}  # plakat netral
    return d

def inventaris(dipakai):
    out = {}
    for c in CAT:
        if c in dipakai:
            out[c] = dipakai[c]
        else:
            out[c] = {"status": "tidak-dipakai", "alasan": "tidak ada unsur %s di beat ini" % c}
    return out
def pakai(ref, trig, fk=None, **x):
    d = {"status": "dipakai", "ref": ref if isinstance(ref, list) else [ref], "trigger": ("beat: " + (trig or "label")),
         "ukuran": "fullscreen", "wash_state": "non-wash", "palet": "palet-v4"}
    if fk:
        d["zoom_frame_km"] = fk
    d.update(x)
    return d

def kalimat(teks):
    import re
    return [s for s in re.split(r"(?<=[.?!])\s+", teks) if s]

def kartu(teks, maks=62):
    out = []
    for kal in kalimat(teks):
        cur = ""
        for bag in kal.replace(", ", ",\x00").split("\x00"):
            if cur and len(cur) + 1 + len(bag) > maks:
                out.append(cur); cur = bag
            else:
                cur = (cur + " " + bag).strip()
        out.append(cur)
    if len(out) > 1 and (len(out[-1].split()) < 3 or (len(out[-1]) < 25 and len(out[-2] + out[-1]) < 80)):
        ekor = out.pop(); out[-1] += " " + ekor
    return out

def dasar(kode, baris, teks, peran, dur, **x):
    d = {"kode": kode, "baris": baris, "vo": teks, "peran": peran, "durasi_detik": round(dur, 3),
         "fallback": 0, "efek": [], "teks_layar": [],
         "subtitle_kartu": [{"teks": s, "mulai_detik": 0.3, "selesai_detik": 0.3} for s in kartu(teks)],
         "deklarasi_warna": {"subtitle_fill": [250, 242, 222]},
         "lag_cut_detik": 0.5, "lag_detik": 0.4}
    d.update(x)
    return d

def dur(kode, napas=0.0):
    return 0.3 + unit[kode]["durasi_dtk"] + 0.3 + napas

def cut(hub, alasan="info-baru"):
    return {"transisi_masuk": {"jenis": "cut", "hubungan": hub, "alasan": alasan},
            "jangkar_mata": {"dari": "tengah", "ke": "tengah"}}

def still(kode, teks, aset, d, inv_ref, hub, bidik=None, persen=None, baris=None, sub=None, catatan=""):
    b = dasar(kode, baris or [kode], teks, "still", d, aset_ref=aset, mode_still="fullscreen",
              still={"file": None, "asal_popup": False}, rute_aset="render-data",
              furniture=["label-ai", "subtitle", "border"], fungsi_kalimat="dampak-manusia",
              inventaris_aset=inventaris({"still": pakai(inv_ref, "kalimat ini"),
                                          "typography": pakai("subtitle plakat", "subtitle")}),
              catatan=catatan, **cut(hub))
    if bidik:
        b["still"]["bidik"] = bidik
    if persen:
        b["still"]["persen"] = persen
    if sub is not None:
        b["subtitle_kartu"] = sub
    return b

LAUT = {"B6-02": "North Sea", "B6-03": "Mediterranean Sea", "B6-06": "North Sea", "B6-08": "Mediterranean Sea",
        "B6-09": "Mediterranean Sea", "B6-10": "Mediterranean Sea", "B6-12": "Mediterranean Sea",
        "B6-13": "Mediterranean Sea", "B6-14": "Mediterranean Sea", "B6-15": "Atlantic Ocean"}
MERAH, UNGU, HIJAU = [150, 45, 35], [112, 58, 130], [60, 115, 60]
WASH = {"B6-02": [("hre", HIJAU)], "B6-03": [("england", MERAH)], "B6-10": [("venice", MERAH), ("genoa", UNGU)], "B6-08": [("sicily", UNGU)],
        "B6-09": [("sicily", UNGU)], 
        "B6-13": [("castile", MERAH)], "B6-15": [("morocco", HIJAU)]}
WASH_VO = {"B6-02": ["hre"], "B6-03": ["england"], "B6-10": ["venice", "genoa"], "B6-08": ["sicily", "hre"], "B6-09": ["sicily"],
           "B6-13": ["castile"], "B6-15": ["morocco"]}
KATA_WASH = {"hre": "Germany", "england": "England", "sicily": "Sicily", "venice": "Venice",
             "genoa": "Genoa", "castile": "Castile", "morocco": "Morocco"}

def peta(kode, teks, d, panels, kata, kota, wil, tahun, subjek, pusat, hub, baris=None, sub=None,
         kapal=None, sorot_fk=None, catatan="", fk_kalimat="di-mana-ke-mana", berubah=False):
    dari, ke = panels[0]["span_deg"], panels[-1]["span_deg"]
    km = {360: 12000}
    dari_km, ke_km = km.get(dari, round(dari * 93)), km.get(ke, round(ke * 93))
    mulai = 0.5
    lama = max(2.4, round(d - 2.0, 1))  # gerak kamera sampai dekat akhir beat (tidak diam)
    washnya = WASH.get(kode)
    if washnya:  # wash baru boleh sesudah kamera berhenti (environment-rules)
        lama = max(2.4, round(d - 3.5, 1))
    plakat = [t for t, _ in wil]
    labels = [lab_kota(n, k, s) for n, k, s in kota] + [lab_negara(t, ll) for t, ll in wil]
    furn = ["label-kota", "label-wilayah", "label-sungai", "label-geografi", "city-pin", "tahun", "subtitle", "border"]
    if plakat:
        furn.append("banner-nama")
    inv = {
        "environment": pakai([p["base_ref"] + " [UJI]" for p in panels], "base DEM polos", ke_km,
                             sublayer={"kota": {"status": "dipakai", "ref": FP.name},
                                       "label": {"status": "dipakai", "ref": "label kota/wilayah"},
                                       "jalan": {"status": "tidak-dipakai", "alasan": "tidak ada data jalan di luar Baghdad (MANIFEST-DATA-LUAR 5)"}}),
        "city-pin": pakai("pin kota tier terkunci", "kota disebut", ke_km),
        "typography": pakai("label kota + chip tahun + subtitle", "label", ke_km),
    }
    if plakat:
        inv["banner-label"] = pakai("banner-nama: " + ", ".join(plakat), "negara disebut", ke_km)
        if any(t in LAMBANG for t in plakat):
            inv["coa"] = pakai("coa/result (PARTIES): " + ", ".join(LAMBANG[t] for t in plakat if t in LAMBANG), "lambang plakat negara", ke_km)
    b = dasar(kode, baris or [kode], teks, "peta", d,
        aset_ref=[p["base_ref"] for p in panels], frame_km=ke_km,
        kanvas={"id": "eropa-" + kode, "frame_km": ke_km},
        zoom={"jenis": "kontinu", "dari": dari, "ke": ke,
              "gerak": "zoom-in" if ke < dari else "zoom-out", "kata_pemicu": kata,
              "dari_km": dari_km, "ke_km": ke_km, "mulai_detik": mulai,
              "durasi_detik": lama, "selesai_detik": round(mulai + lama, 2)},
        panel=panels, labels=labels, pin=[pin(n, k, n == subjek) for n, k, s in kota],
        data_blok={"subjek_kota": subjek, "kota_regional": [n for n, k, s in kota if n != subjek],
                   "kota_lokal": [], "label_wilayah_wajib": plakat,
                   "label_wilayah_koordinat": {t: ll for t, ll in wil if t in plakat}, "sungai_wajib": [], "lingkup": "L", "wilayah": "eropa-" + pusat.lower(),
                   "label_alam": True, "sumber_daftar_kota": str(FP).replace("\\", "/"), "jalan_tidak_ada": "sumber jalan Eropa belum ada"},
        cek_sonnet_1_9=True, deklarasi_layer=MAP5["deklarasi_layer"],
        model_acuan=MAP5["model_acuan"], deklarasi_model_30s=MAP5["deklarasi_model_30s"],
        jenis_base="polos", resep_base="palet-v4", negara_vo=[], mask=[], identitas_pihak=[],
        kredit_game="keduanya", rute_aset="render-data", furniture=furn,
        jangkar_lokasi={"nama": pusat, "jenis": "kota-berlabel", "cara_baca": "berlabel"},
        landmark_terrain=[{"jenis": "laut", "nama": LAUT[kode], "cara_baca": "bentuk"}], environment_overlay={"frame_px": [1920, 1080], "bbox_terburuk": []},
        tahun_layar=tahun, pusat=pusat, fungsi_kalimat=fk_kalimat,
        alasan_peta_lama="satu kalimat satu pertanyaan tempat; kamera bergerak sampai label terbaca",
        label_baca={"teks": pusat, "rumus": "beegnyc", "lantai_detik": 1.33, "tahan_detik": 2.0,
                    "baru": True, "mulai_detik": round(mulai + lama, 2)},
        aksi_cerita={"pelaku": pusat, "tindakan": hub, "sasaran": pusat, "akibat": hub},
        inventaris_aset=inventaris(inv), catatan=catatan, **cut(hub, "orientasi"))
    berubah = berubah or kode == "B6-02"
    b["deklarasi_warna"].update(tahun_berubah=berubah, wash=[])
    if max(p["span_deg"] for p in panels) >= 64:
        b["world_furniture"] = {"label-samudra": True, "graticule": True, "kompas": True,
            "kompas_ref": "furniture/20261226-umum-environment-furniture-kompas-alpha.png",
            "label_samudra": [], "atribusi": "Map data: Cliopatria (Seshat Global History Databank), CC BY 4.0"}
        b["furniture"] += ["kompas"]
    if berubah:
        b["deklarasi_warna"]["tahun_fill"] = [154, 44, 36]
    if washnya:
        penuh = round(mulai + lama + 0.8, 2)
        hilang = round(min(penuh + 2.5, d - 0.1), 2)
        dekat = {"border": "tebal-tinta-warna-area", "garis_temu": "satu-border-bersama-tinta-gelap-netral"}
        b["negara_vo"] = WASH_VO[kode]
        b["mask"] = [p for p, _ in washnya]
        b["mask_ref"] = [{"negara": p, "tahun": 1258, "kata_pemicu_wash": KATA_WASH[p]} for p, _ in washnya]
        b["identitas_pihak"] = [{"pihak": p, "cara": "banner-nama", "alasan": "disebut narasi baris ini"} for p, _ in washnya]
        b["deklarasi_warna"]["wash"] = [dict(dekat, negara=p, rgb=rgb, model="opsi-c", tint=0.2,
            reveal="sesudah-kamera-settle", giliran="bergantian-sesuai-vo", penuh_detik=penuh,
            hilang_mulai_detik=hilang, hilang_setelah_detik=round(hilang - penuh, 2)) for p, rgb in washnya]
        b["inventaris_aset"]["environment"]["wash_state"] = "wash"
        b.setdefault("world_furniture", {"atribusi": "Map data: Cliopatria (Seshat Global History Databank), CC BY 4.0"})
    if kapal:
        b["simbol"] = kapal
        b["inventaris_aset"]["ship"] = pakai("ship/result/20261226-umum-ship-single-generatif-alpha.png", "armada disebut", ke_km)
    if sub is not None:
        b["subtitle_kartu"] = sub
    return b

SHIP = "20261226-umum-ship-single-generatif-alpha.png"
def kapal(kata, titik, frac=0.045):
    return {"jenis": "kapal", "aset_ref": SHIP, "kata_pemicu": kata, "armada": titik,
            "tinggi_frac": frac, "pihak": "netral"}

T = {k: unit[k]["teks_kanon"] for k in unit}
def belah(teks, i):
    s = kalimat(teks)
    return " ".join(s[:i]), " ".join(s[i:])
def potong_dur(kode, i):
    """detik rekaman tempat kalimat ke-i mulai (dari kata_ts)."""
    kepala, _ = belah(T[kode], i)
    n = len(kepala.split())
    return unit[kode]["kata_ts"][n]["mulai_s"]

beats = []

# ---- pembuka ----
TL = "collage/20261228-baghdad-rel-timeline-collage-gabungan-v1.6.0.png"
TILE = "still-card/20261226-baghdad-rel-timeline-still-card-blok06.png"
total = 0.8 + unit["JN5"]["durasi_dtk"] + 0.3 + 1.0
fase = [("rel-timeline", 1.3), ("match-zoom-tile-blok", 3.2), ("buka-still-landscape", 1.0)]
fase.append(("still-layar-penuh", round(total - sum(f for _, f in fase), 3)))
rel = dasar("B6-R", ["JN5"], T["JN5"], "rel", sum(f for _, f in fase), peta_jenis="still",
    aset_ref=[TL, TILE], urutan_blok=[n for n, _ in fase],
    rel_blok={"timeline_ref": TL, "tile_ref": TILE, "tile_rect_collage": [929, 665, 1053, 851],
              "fase": [{"nama": n, "durasi_detik": d} for n, d in fase]},
    furniture=["subtitle", "border"],
    inventaris_aset=inventaris({"rel-timeline": pakai([TL, TILE], "pembuka blok"),
                                "typography": pakai("subtitle plakat", "subtitle")}),
    catatan="Pembuka blok 6 membawa JN5.")
beats.append(rel)

S1 = "scene-still/20261225-baghdad-still-episode-1258-b6-01.webp"
S11 = "scene-still/20261225-baghdad-still-episode-1258-b6-11.webp"
N4 = "scene-still/20261230-baghdad-still-episode-1258-b6-04-utusan-paus-UJI.png"
N9 = "scene-still/20261230-baghdad-still-episode-1258-b6-09a-pemanah-UJI.png"
N14 = "scene-still/20261230-baghdad-still-episode-1258-b6-14-galangan-UJI.png"

beats.append(still("B6-01", T["B6-01"], S1, dur("B6-01"), S1, "pembuka ke biarawan menulis", [0.55, 0.65], 10))

beats.append(peta("B6-02", T["B6-02"], dur("B6-02"),
    [panel("oxford", 40, [-0.13, 51.51]), panel("oxford", 24, [-0.13, 51.51])], "London",
    [("London", "kota-penting", "kiri")], [("ENGLAND", [-1.6, 53.0]), ("GERMANY", [9.8, 51.8])],
    1258, "London", "London", "biarawan ke London yang lapar",
    kapal=[kapal("ships", [[5.0, 53.9], [3.0, 53.0]])]))

beats.append(peta("B6-03", T["B6-03"], dur("B6-03"),
    [panel("dasar", "panel-dem-span120-uji", [7.0, 45.6]), panel("barat", 48, [7.0, 45.6])], "island",
    [("Palermo", "kota-penting", "kanan"), ("London", "kota-cerita", "kanan")], [("ENGLAND", [-1.8, 53.0]), ("SICILY", [14.3, 37.4])],
    1258, "Palermo", "Palermo", "London ke pulau Sisilia"))
for o in beats[-1]["labels"] + beats[-1]["pin"]:
    if o.get("teks") in ("London", "ENGLAND", "SICILY", "Palermo"):
        o["tampil_sejak_span"] = 70

beats.append(still("B6-04", T["B6-04"], N4, dur("B6-04"), N4, "pulau ke tawaran mahkota", [0.5, 0.5]))
beats.append(still("B6-05", T["B6-05"], N4, dur("B6-05"), N4, "tawaran ke janji yang ditagih", [0.3, 0.6], 12,
    catatan="Gambar sama dengan B6-04, bidik lain (tabel narasi baris 7)."))

# B6-06: peta Oxford lalu data sheet
a, b_ = belah(T["B6-06"], 1)
t2 = potong_dur("B6-06", 1)
u = unit["B6-06"]["durasi_dtk"]
beats.append(peta("B6-06", a, 0.3 + t2,
    [panel("oxford", 24, [-1.26, 51.75]), panel("oxford", 12, [-1.26, 51.75])], "Oxford",
    [("Oxford", "kota-penting", "kanan"), ("London", "kota-cerita", "kanan")], [("ENGLAND", [-2.2, 52.8])],
    1258, "Oxford", "Oxford", "janji ke jawaban para baron di Oxford", baris=["B6-06"]))
beats[-1]["vo_potongan"] = True
scroll = dasar("B6-06b", ["B6-06"], b_, "data", u - t2 + 0.3, keluarga_data="peristiwa",
    kartu={"varian": "scroll", "border": "r1c1", "peletakan": "tengah", "still_ref": N4,
           "deskripsi": {"teks": "A council of fifteen above the king.",
                         "sumber": [NASKAH + " B6-06 (kalimat naskah terkunci)"]}},
    aset_ref="scroll-fact/20261226-umum-data-sheets-scroll-peletakan1-base-gulungan-alpha.png",
    rute_aset="generate", furniture=["subtitle", "border"], fungsi_kalimat="peristiwa",
    inventaris_aset=inventaris({"data-sheets": pakai("scroll-fact r1c1", "keputusan dewan"),
                                "still": pakai(N4, "gambar di dalam scroll"),
                                "typography": pakai("judul+deskripsi+subtitle", "scroll")}),
    catatan="Lanjutan kalimat B6-06.", vo_potongan=True, **cut("Oxford ke keputusan"))
scroll["teks_layar"] = ["Oxford, June 1258"]
beats.append(scroll)

beats.append(still("B6-07", T["B6-07"], N4, dur("B6-07"), N4, "dewan ke raja yang kehilangan", [0.7, 0.45], 12,
    catatan="Gambar B6-04 lagi (tabel narasi baris 10). Renderer tidak bisa zoom-out di still."))

beats.append(peta("B6-08", T["B6-08"], dur("B6-08"),
    [panel("dasar", "panel-dem-span120-uji", [13.35, 38.11]), panel("dasar", "panel-dem-span64-uji", [13.35, 38.11]), panel("palermo", 24, [13.35, 38.11])], "Sicily",
    [("Palermo", "kota-penting", "kanan")], [("SICILY", [14.3, 37.4])],
    1258, "Palermo", "Palermo", "raja Inggris ke desas-desus tentang raja sah Sisilia"))

beats.append(peta("B6-09", T["B6-09"], dur("B6-09"),
    [panel("palermo", 24, [13.35, 38.11]), panel("palermo", 12, [13.35, 38.11])], "Manfred",
    [("Palermo", "kota-penting", "kanan")], [("SICILY", [14.3, 37.4])],
    1258, "Palermo", "Palermo", "anak yang hidup ke pamannya yang mengambil mahkota"))

beats.append(still("B6-09a", T["B6-09a"], N9, dur("B6-09a", 1.0), N9, "mahkota ke pemanah Manfred", [0.5, 0.45], 8))

beats.append(peta("B6-10", T["B6-10"], dur("B6-10"),
    [panel("dasar", "panel-dem-span24-uji", [35.08, 32.93]), panel("medi", 64, [26.0, 36.0])], "Acre",
    [("Acre", "kota-penting", "kanan"), ("Venice", "kota-cerita", "kanan"), ("Genoa", "kota-cerita", "kiri")], [("PALESTINE", [35.3, 31.6])],
    1258, "Acre", "Acre", "Italia selatan ke pelabuhan Acre"))

# Venice dan Genoa harus terbaca sejak bingkai lebar; kamera baru bergerak sesudah disebut
for o in beats[-1]["labels"] + beats[-1]["pin"]:
    if o.get("teks") in ("Venice", "Genoa", "Acre"):
        o["tampil_sejak_span"] = 70
z = beats[-1]["zoom"]
z.update(mulai_detik=1.5, durasi_detik=round(z["selesai_detik"] - 1.5, 2))
beats[-1]["label_baca"]["mulai_detik"] = z["selesai_detik"]
beats.append(still("B6-11", T["B6-11"], S11, dur("B6-11"), S11, "Acre ke pedagang yang saling bunuh", [0.5, 0.55], 8))

beats.append(peta("B6-12", T["B6-12"], dur("B6-12", 1.0),
    [panel("dasar", "panel-dem-span24-uji", [35.08, 32.93]), panel("medi", 64, [26.0, 36.0])], "harbour",
    [("Acre", "kota-penting", "kanan"), ("Venice", "kota-cerita", "kanan"), ("Genoa", "kota-cerita", "kiri")], [],
    1258, "Acre", "Acre", "dermaga ke pertempuran laut",
    kapal=[kapal("fleet", [[33.6, 33.3], [33.2, 32.7], [34.1, 32.9]], 0.06)]))
for o in beats[-1]["labels"] + beats[-1]["pin"]:
    o["tampil_sejak_span"] = 70

beats.append(peta("B6-13", T["B6-13"], dur("B6-13"),
    [panel("seville", 24, [-5.5, 36.2]), panel("seville", 12, [-5.5, 36.2])], "Castile",
    [("Seville", "kota-cerita", "kanan")], [("CASTILE", [-4.4, 38.7])],
    1257, "Seville", "Seville", "Laut Tengah timur ke ujung barat", berubah=True))

a, b_ = belah(T["B6-14"], 1)
t2 = potong_dur("B6-14", 1)
u = unit["B6-14"]["durasi_dtk"]
beats.append(peta("B6-14", a, 0.3 + t2,
    [panel("seville", 12, [-5.5, 36.2]), panel("seville", 24, [-5.5, 36.2])], "Africa",
    [("Seville", "kota-penting", "kanan")], [("AFRICA", [-3.5, 33.0])],
    1258, "Seville", "Seville", "Kastilia ke pantai Afrika", baris=["B6-14"], berubah=True))
beats[-1]["vo_potongan"] = True
beats.append(still("B6-14b", b_, N14, u - t2 + 0.3, N14, "Afrika ke galangan Seville", [0.45, 0.55], 8,
    baris=["B6-14"], catatan="Lanjutan kalimat B6-14."))
beats[-1]["vo_potongan"] = True

beats.append(peta("B6-15", T["B6-15"], dur("B6-15", 1.0),
    [panel("sale", 24, [-6.82, 34.05]), panel("sale", 12, [-6.82, 34.05])], "Morocco",
    [("Salé", "kota-penting", "kiri"), ("Seville", "kota-cerita", "kanan")], [("MOROCCO", [-5.6, 32.6])],
    1258, "Salé", "Salé", "galangan ke sasaran yang belum diserang",
    kapal=[kapal("ships", [[-7.8, 35.2]])]))

sha = hashlib.sha256(open(NASKAH, "rb").read()).hexdigest()
plan = {
    "blok": "B6", "episode": 2, "episode_id": "baghdad-1251-1264", "tahun_episode": [1251, 1264],
    "fps": 24, "jalur_renderer": "render_frame_peta.py", "subtitle_dibakar_di": "07-assembly",
    "subtitle_terbakar": False, "mode_uji": True, "status_kunci": {"mask": "TEST", "banner": "UJI"},
    "naskah_sha256": sha,
    "vo_manifest": "skill/02-voice-over/vo-production/result/%s-baghdad-vo-production-vo-manifest-blok06-v0.1.0.json" % TGL,
    "aset_manifest": ref5["aset_manifest"],
    "baris_wajib": ["JN5"] + ["B6-%02d" % i for i in range(1, 10)] + ["B6-09a"] + ["B6-%02d" % i for i in range(10, 16)],
    "rel_checklist": ref5["rel_checklist"], "jn_hening": [],
    "catatan": "UJI Blok 6: uji apakah agent lain bisa memakai repo. Tabel narasi RANCANGAN, belum dikunci.",
    "beats": beats,
}
out = SM / ("%s-baghdad-story-and-shots-shot-manifest-blok06-v0.1.0.json" % TGL)
json.dump(plan, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
import shutil
shutil.copy(B / "vo/vo-manifest-blok06.json", plan["vo_manifest"])
print(out, len(beats), round(sum(x["durasi_detik"] for x in beats), 1))
