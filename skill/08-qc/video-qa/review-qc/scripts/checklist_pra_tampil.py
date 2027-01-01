#!/usr/bin/env python3
"""Checklist pra-tampil wajib sebelum bukti ditunjukkan ke Skipper.

Perintah Skipper 2026-12-28 08:39 WIB: "Catatan cacat seperti ini
tolong dipreventif agar tidak cacat lagi". Bukti (klip/frame/contact
sheet) tidak boleh diklaim selesai sebelum checklist ini lulus dan
hasil ceknya tertulis di file asal-aset bukti itu. Registri cacat
yang melahirkan tiap butir: creator/support/registri-cacat.md.

Format butir di asal-aset (.md), satu baris per butir:

    sha256-klip: <hex sha256 klip bukti>
    - [x] <kunci-butir>: PASS [skrip] <angka> <sumber>
    - [x] <kunci-butir>: PASS [manual] <catatan mata/asal>

Preventif U/P/L (vonis Skipper 2026-12-28 15:17 "Oke
terapkan", usul Sonnet): hasil butir terukur ditulis SKRIP
dari berkas hasil pengukuran (--tulis-hasil), terikat sha256
klip; agent tidak mengetik PASS sendiri (PASS tanpa penanda
[skrip]/[manual] ditolak). Status sah: PASS, FAIL,
TIDAK DIUKUR, WARISAN (dari klip sebelumnya). TIDAK DIUKUR
dan WARISAN bukan lulus: exit 1 menyebut butirnya, supaya
"28/28" tidak lagi berarti butir tertulis saja. Butir
manual (claim test, asal aset, status, urutan) berpenanda
[manual]; sisanya wajib [skrip].

Asal hasil terukur (review Opus 2026-12-29 S4/S5): PASS [skrip]
sah hanya bila barisnya menunjuk berkas hasil pengukuran
`sumber=<path> sha256=<hex>` yang (a) ada, (b) sha-nya cocok,
(c) sha256_klip di dalamnya = klip bukti, (d) butir itu PASS
di dalamnya, dan (e) menyebut `alat`: script ukur di repo ini
beserta sha256-nya sekarang, plus `angka` yang diukurnya. Teks
PASS ketik tangan ditolak. --klip wajib.
Batas jujur: gate ini memeriksa asal dan ikatan; ia tidak
menjalankan ulang alat ukurnya. Pemeriksa yang ragu menjalankan
`alat` itu sendiri pada klip yang sama.

Format hasil.json:
    {"sha256_klip": "<hex>",
     "butir": {"<kunci>": {"status": "PASS", "angka": "...",
                           "alat": "skill/.../ukur.py",
                           "sha256_alat": "<hex>"}}}

Pakai:
    checklist_pra_tampil.py <asal-aset.md> --klip klip.mp4
    checklist_pra_tampil.py --tulis-hasil hasil.json \
        --klip klip.mp4 --keluar asal-aset.md \
        [--manual manual.json] [--plan plan.json]
    checklist_pra_tampil.py --template

TIDAK BERLAKU hanya untuk butir di KUNCI_BERLAKU, dibuktikan dari
shot plan (`plan=<path> sha256=<hex>`) yang diperiksa ulang tiap kali.
Batas jujur: gate ini tidak membuktikan klip dirender dari plan itu.
"""
import hashlib
import json
import os
import re
import sys

# Butir wajib; definisi yang sama di registri-cacat.md.
BUTIR_WAJIB = (
    ("claim-test-frame",
     "claim test per frame contact sheet: tiap frame membuktikan "
     "klaim caption-nya (apa yang mata Skipper akan cari)"),
    ("asal-aset-frame",
     "asal aset per frame/segmen: file + script pembuat tiap aset "
     "yang tampil, bukan aset manual tanpa asal"),
    ("status-uji-terkunci",
     "status UJI/terkunci tiap aset tampil; aset UJI/TEST berlabel "
     "terlihat + izin tercatat, tidak tampil sebagai terkunci"),
    ("urutan-terkunci",
     "urutan terkunci tampil utuh (prolog: rel-thumbnail -> "
     "rel-timeline -> match-zoom tile prolog -> world non-wash)"),
    ("anchor-proyeksi",
     "anchor/proyeksi panel cocok (anchor_xy vs proyeksi "
     "anchor_lonlat panel, jalur kamera monoton ke anchor akhir)"),
    ("rasio-upscale",
     "rasio upscale panel kini terukur (lebar tampil / lebar "
     "sumber crop); tengah zoom DAN tiap sisi frame tidak "
     "blur karena upscale"),
    ("georeferensi-pin-road",
     "georeferensi pin/road: pin/label/jalan cocok bbox panel, "
     "tidak kegeser dari lon/lat-nya"),
    ("cakupan-tint",
     "cakupan tint wash penuh, tidak berlubang (mask coverage "
     "terukur, bukan hanya deklarasi)"),
    ("kontinuitas-zoom",
     "kontinuitas kecepatan zoom/anchor antar frame: span "
     "log-utuh satu easing beat, lompatan kecepatan "
     "terukur di bawah ambang checker"),
    ("timing-furniture",
     "timing road/pin/label/font persis model 30s dua "
     "arah: durasi zoom 3,0 dtk, alpha e=0,5/0,75/0,9 "
     "tidak lebih awal dan tidak belakangan dari 30s"),
    ("satu-sumber-flicker",
     "base satu proyeksi Mercator satu resep palet v4 "
     "sepanjang leg zoom (world Mercator vonis Gapapa), "
     "spike flicker/glip-glip antar frame terukur di "
     "bawah ambang checker; yang berubah hanya labeling"),
    ("transisi-kota-30s",
     "transisi kota/font persis visual klip 30s: hanya "
     "kota subjek data_blok pin+label sejak world, kota "
     "lain/road/negara/sungai masuk akhir zoom span "
     "32->25, label kota di samping pin baseline sejajar "
     "pusat pin, font Italianno/Cormorant SC halo kota 1px"),
    ("pasangan-label-pin", "Sonnet 1: tiap kota satu pin satu nama menempel kiri/kanan sejajar tengah, muncul/hilang bersama, subjek tidak tertimpa; angka pasangan per detik + hash bukti"),
    ("sungai-garis", "Sonnet 2: garis sungai data_blok tampil layer sungai-jalan, bukan hanya tulisan; alpha/piksel sungai terukur"),
    ("gelombang-kota", "Sonnet 3: gelombang regional zoom pertama, lokal zoom kedua dengan fade; kota lokal alpha 0 di settle regional"),
    ("label-wilayah", "Sonnet 4: label wilayah wajib data_blok TERGAMBAR di settle regional di koordinat data_blok"),
    ("wash-temporal", "Sonnet 5: wash masuk sesudah settle, border tebal opsi C tint 0,20, bertahan dalam vonis 4; konflik bertahan 30s dicatat eksplisit"),
    ("artefak-sambungan", "Sonnet 6: frame penuh per detik tanpa kotak tambalan/strip buram/bingkai; gradien tepi per detik terukur"),
    ("pin-hierarki", "Sonnet 7: subjek world kecil ke medali 58px, penting merah 30px, lokal merah 28px, sekunder cokelat 22px, tier aset terkunci"),
    ("subtitle-chip", "Sonnet 8: kartu subtitle krem berbingkai berbayang Alegreya 28 px (ASS 41), dua baris tetap satu kartu utuh + chip tanggal data_blok"),
    ("world-furniture-atribusi", "Sonnet 9: label samudra+graticule+kompas+atribusi sumber data tampil; tekstur DEM Mercator palet v4, konflik Robinson dicatat"),
    ("lapisan-sungai", "garis sungai tetap garis di semua frame zoom; fraksi piksel layer terukur, tanpa frame abu-biru"),
    ("jalan-pin-sejajar", "jalan dan pin kamera sama; simpang px terukur, tanpa titik dobel"),
    ("tata-nama-pin", "tanpa nama menimpa pin/nama, tanpa pin yatim, tanpa kota hilang di settle"),
    ("gate08-beat-lengkap",
     "gate_beat_gabungan.py atas plan+sekuens+deklarasi render "
     "tiap beat: TOTAL 0; SFX fixture berlabel, inventaris 18 "
     "kategori jujur"),
    ("sorot-kota", "vonis 13:27: kota besar (subjek + regional penting data_blok) ber-highlighter gaya chip tahun, sekunder/lokal tidak; gate per frame"),
    ("subtitle-ukuran", "vonis 13:27: subtitle bawah 28 px (ASS 41) kartu h56, dua baris satu kartu utuh; ukuran sebelum-sesudah + detik bukti"),
    ("jejak-banner-dotted", "TERKUNCI 2026-12-28 16:42 \"Nice kunci\" sha 608daf71: beat banner kain world map zoom berjejak dotted radius 9px jarak 31px lengkung 0,12, banner di ujung, jejak bertahan selama beat, asal/tujuan kota-utama atau wilayah-naskah disebut VO; tanpa banner nyatakan tidak dipakai dari gate 04; set banner 87 file tetap UJI berlabel"),
    ("banner-coa-konsistensi", "TERKUNCI 2026-12-28 16:44: banner type checklist CoA (coa_id+checklist_coa), unit sama banner konsisten sepanjang episode, banner antar-unit berbeda, negara/vassal sama warna bendera sama logo beda; gate 04 lintas-beat + validasi_banner_unit; tanpa banner nyatakan tidak dipakai dari gate 04; set 87 file tetap UJI"),
    ("banner-nama-country-label", "TERKUNCI 2026-12-28 17:15 \"Oke kunci dan push\" sha 95874f5a (vonis 17:06): country label world map zoom = plakat banner-nama raw asset terkunci di positioning label negara yang sama (lonlat shot-plan), mengganti font teks polos negara; wilayah/laut tetap teks; party+coa_id+checklist_coa+lebar_px di data label, gate 04 FAIL kelas non-negara/CoA hilang/negara zoom-in tanpa banner_nama; lebar prolog 336/270/336px = 560/450/560 -> 50% -> +20%"),
    ("inventaris-bahan-sumber-coa", "vonis 2026-12-28 17:26 \"Betulkan\": beat banner_nama/banner kain/shield turunan CoA (sumber_coa=coa) mencatat kategori coa dipakai+ref file sumber, turunan flag mencatat flag; gate 04 FAIL kategori sumber tidak-dipakai atau sumber_coa hilang; tanpa turunan nyatakan dari gate 04"),
    ("data-sheet-folder-baru", "vonis 2026-12-28 18:13 \"Oke buat aturan. Jima nanti ada perlu data sheet. Bisa recrete baru dengan folder yang baru juga\": data sheet baru boleh folder kelompok baru di result/ data-sheets, tidak dipaksa family-tree/scroll-fact/kartu-tokoh dan tidak menghidupkan folder merged/deleted; folder baru wajib vonis Skipper + tercatat CATALOG+rules+MANIFEST, gate inventory FAIL folder baru belum tercatat; tanpa data sheet folder baru nyatakan dari gate inventory/shot-plan"),
    ("environment-basi", "vonis 2026-12-28 18:17 \"Oke hapus yang basi\": wash kuat era region/tactical + border sobekan furniture absen dari result/MANIFEST, nama file road-zoom-luas/dekat + kota-koordinat-zoom-kontinu (region/tactical di nama file FAIL), font sheet bukan berjudul usulan; gate environment_check FAIL nama basi; tanpa environment nyatakan dari gate/MANIFEST"),
    ("data-jalan-kota-per-wilayah", "Skipper 2026-12-28 18:21 \"Aturan jalan dan faftat kota ketika area lain juga akan berubah juga kan?\" / \"Apakah aturan udah tercatat\": jalan+daftar kota data per wilayah di data_blok{wilayah,sumber_jalan,sumber_daftar_kota}, aturan tampil tetap; beat wilayah lain memakai data Baghdad FAIL cek_data_wilayah gate 04/05/08; tanpa beat peta nyatakan dari gate 04"),
    ("legend-environment", "vonis 2026-12-28 18:31 \"Pindahkan legend ke environment\": aset legend plakat+isi di environment/result/furniture/ (contact sheet environment/contact-sheet/), bukan typography; beat ber-legend inventaris environment dipakai+ref, font isi Cormorant SC + Italianno terkunci 2026-12-26 (Alegreya 19/18 + 272 px superseded, ukuran px [TEST]); gate typography_check/environment_check/04 FAIL rumah salah; tanpa legend nyatakan dari gate 04/MANIFEST"),
    ("kartu-family-generate-konsisten", "vonis 2026-12-28 18:33 \"Iya boleh gitu. Lalu juga kartu tokoh selalu generate baru ketika tokoh berbeda namun konsisten di sepanhan video dengan kartu yang sama. Acuan qcnya adalah style dama dengan yang kita kunci. Begituoun dengan family tree\": kartu tokoh saat tokoh penting pertama diperkenalkan, generate baru per tokoh, tokoh sama kartu sama sepanjang video; family tree saat silsilah menentukan keputusan, generate baru per silsilah, silsilah sama tree sama sepanjang video; acuan QC style terkunci data-sheets §9/§10; gate data-sheets FAIL tidak-konsisten/tidak-generate-baru/acuan bukan style terkunci; tanpa kartu/tree nyatakan dari shot-plan"),
    ("flag-anakronistik-periode", "vonis 2026-12-28 18:42 \"Perbaiki\": beat periode 1251-1264 tanpa flag negara modern/formable pasca-periode (USA/AUS/CAN/MEX + daftar tolak eksplisit 49 tag flag_periode.py); gate 04 shotplan_check + 08 gate_aturan flag_anakronistik FAIL; nama shield tanpa icons-tokens, path sumber ../coa/result|../flag/result, alpha flag 964 RGB + 10 RGBA sesuai ukur; tanpa flag nyatakan dari gate 04"),
    ("perbaiki-review-raw1-5-lane-a", "vonis Skipper 2026-12-28 18:42 \"Perbaiki\" review Sonnet raw1-5 lane A: lisensi kata utuh (limited bukan MIT) + belum terkunci bukan locked; banner check_layers anti-tabrakan kain + checklist tanpa set gemini-detail terhapus; coa_id+sumber_coa cocok PARTIES (Mamluk flag); T3/P3/A3 mati ditolak gate/renderer; pin aktif tunggal 58/30/28/22 sheet superseded; anchor/capital icon absen; tanpa kategori terkait nyatakan dari gate/fixture"),
    ("footage-data-saja", "vonis Skipper 2026-12-28 19:09 \"Perbaiki yang basi. Sebenarnta footage ini sebagai data aja ga sih? Jadi tidak diterapkan secara langsung ke video?\": footage-finder data saja daftar calon+bukti lisensi, tidak diterapkan langsung ke video; inventaris beat footage-finder tidak-dipakai alasan data saja, gate 04 FAIL dipakai, still terpilih lewat inventaris still dipakai+ref; README stage 03 tanpa panel T3/P3/A3 basi dan legend di environment bukan typography; tanpa footage nyatakan dari gate 04"),
    ("kepung-aturan-pakai-renderer", "vonis Skipper 2026-12-28 19:26 \"Aturan pakainya terapkan ke renderer\": simbol kepung ponton/tanggul/mesin-kepung terkunci 2026-12-26 hanya war/micro bila aksinya dinarasikan VO (kata_pemicu semantik aksinya; dikepung/besieged/crossed saja FAIL), aset file terkunci persis jenisnya, digambar renderer render_frame_peta layer troop-banner di atas pin di bawah label, deklarasi kepung[] apa adanya; gate 04 + adapter plan_ke_beat (kontinu ditolak jelas, asal_aset tercatat) + renderer fail-closed satu definisi kepung_pakai; ford belum ada asetnya skematik tercatat saja tidak digambar/diklaim terkunci; tanpa kepung nyatakan dari gate 04/deklarasi render"),
    ("contact-aturan-pakai-renderer", "vonis Skipper 2026-12-28 20:07 \"Oke. Minya sonnet terapkan ini dan saran penerapan flag\": tanda contact hanya PNG pedang silang terkunci, war/micro, kontak<->tanda, kata kontak di VO, dua pihak, posisi pusat, tidak menimpa nama tempat, paling atas troop-banner di bawah label, tanpa X merah; ukuran 72 [TEST] dan armada laut menunggu vonis; tanpa kontak nyatakan dari gate 04/deklarasi render"),
    ("flag-daftar-izin-dan-mentah", "vonis Skipper 2026-12-28 20:23: ref flag hanya file daftar izin PARTIES (MAM, TEU); PNG flag/result mentah tidak ada di slot tampil mana pun (flag hanya lewat token shield); gate 04 + adapter + renderer + 08 flag_izin; tanpa flag nyatakan dari gate 04"),
    ("ukuran-troop-kastil", "vonis Skipper 2026-12-28 20:23: ukuran troop (dimensi terpanjang bbox tampil) war <= 2,0x kastil war, micro <= 0,8x kastil micro (troop-rules); tanpa troop war/micro nyatakan dari gate 04"),
    ("sisa-aset-ikon-pembuka-blok", "vonis 2026-12-28 20:27: ikon kapal/shield/panah ukuran proporsi frame dalam batas [TEST] dan terlihat di frame; blok bukan prolog dibuka Rel Timeline -> match-zoom kartu sampai penuh atas-bawah -> membuka jadi still landscape -> still layar penuh -> world non-wash (2026-12-29 09:34 dan 09:53); still fullscreen bersih subtitle; tanpa ikon/pembuka/still nyatakan dari deklarasi render"),
    ("layer-label-wash",
     "layer label di atas wash (urutan layer terkunci; label "
     "power/city/river tidak tertutup wash)"),
    ("gate-jujur-kemampuan-renderer", "Opus 2026-12-28: efek[]/popup/peran data tidak diklaim tergambar atau pengisi jeda; WARN EFEK-/POPUP-/PERAN-TAK-TERGAMBAR disebut apa adanya dari gate 04/adapter (kemampuan_renderer); hook/janji/aksi_cerita/payoff [TEST] bukan terkunci; tanpa efek/popup nyatakan dari gate 04"),
)

_BARIS = re.compile(r"^\s*-\s*\[(?P<centang>[ xX])\]\s*"
                    r"(?P<kunci>[a-z0-9-]+)\s*:\s*(?P<hasil>.*)$")
_SHA = re.compile(r"^sha256-klip:\s*([0-9a-f]{64})\s*$", re.M)
BUTIR_MANUAL = frozenset((
    "claim-test-frame", "asal-aset-frame",
    "status-uji-terkunci", "urutan-terkunci"))
STATUS_SAH = ("PASS", "FAIL", "TIDAK DIUKUR", "TIDAK BERLAKU", "WARISAN")
# Butir yang boleh TIDAK BERLAKU: teksnya sendiri berkata "tanpa X
# nyatakan dari gate 04", dan X bisa dibaca dari plan. Nilai = kunci plan;
# satu saja terisi di mana pun = butir berlaku.
KUNCI_BERLAKU = {
    "kepung-aturan-pakai-renderer": ("kepung",),
    "contact-aturan-pakai-renderer": ("kontak", "kontak_tanda"),
    "legend-environment": ("legend", "legend_symbols"),
    "jejak-banner-dotted": ("banner", "banner_nama", "jejak"),
    "banner-coa-konsistensi": ("banner", "banner_nama", "jejak"),
}
_PLAN = re.compile(r"\bplan=(?P<path>\S+)\s+sha256=(?P<sha>[0-9a-f]{64})\b")


def _terisi(v, kunci):
    if isinstance(v, dict):
        return any((k in kunci and x) or _terisi(x, kunci)
                   for k, x in v.items())
    return isinstance(v, list) and any(_terisi(x, kunci) for x in v)


def tak_berlaku(plan, kunci):
    """True bila plan (punya beats) tidak memakai hal yang diatur butir."""
    return (kunci in KUNCI_BERLAKU and isinstance(plan, dict)
            and bool(plan.get("beats"))
            and not _terisi(plan["beats"], KUNCI_BERLAKU[kunci]))


def na_sah(hasil, kunci, akar):
    """TIDAK BERLAKU sah hanya bila plan yang ditunjuk membuktikannya."""
    m = _PLAN.search(hasil)
    if not m:
        return False
    path = os.path.join(akar, m.group("path"))
    try:
        if sha256_berkas(path) != m.group("sha"):
            return False
        with open(path, encoding="utf-8") as f:
            return tak_berlaku(json.load(f), kunci)
    except (OSError, ValueError):
        return False
_ASAL = re.compile(r"\bsumber=(?P<path>\S+)\s+sha256=(?P<sha>[0-9a-f]{64})\b")


def templat():
    baris = ["## Checklist pra-tampil (wajib lulus sebelum bukti "
             "ditunjukkan ke Skipper)",
             "",
             "sha256-klip: <!-- hex sha256 klip bukti -->",
             "",
             "<!-- Hasil ditulis skrip: checklist_pra_tampil.py "
             "--tulis-hasil hasil.json --klip klip.mp4 "
             "--keluar file-ini.md. Status PASS/FAIL/"
             "TIDAK DIUKUR/WARISAN; PASS wajib [skrip] "
             "(butir manual [manual]). -->", ""]
    for kunci, arti in BUTIR_WAJIB:
        baris.append("- [ ] %s: <!-- %s -->" % (kunci, arti))
    return "\n".join(baris) + "\n"


REPO = os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), *[".."] * 5))


def alat_sah(entri):
    """Butir menunjuk script ukur nyata di repo, versi sekarang."""
    alat = str(entri.get("alat") or "")
    path = os.path.normpath(os.path.join(REPO, alat))
    return (bool(str(entri.get("angka") or "").strip())
            and alat.endswith(".py")
            and path.startswith(os.path.join(REPO, "skill") + os.sep)
            and os.path.isfile(path)
            and sha256_berkas(path) == entri.get("sha256_alat"))


def asal_sah(hasil, kunci, sha_klip, akar):
    """True bila PASS [skrip] didukung berkas hasil terikat klip."""
    m = _ASAL.search(hasil)
    if not m:
        return False
    path = os.path.join(akar, m.group("path"))
    try:
        if sha256_berkas(path) != m.group("sha"):
            return False
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        entri = data["butir"][kunci]
        return (data.get("sha256_klip") == sha_klip
                and str(entri["status"]).upper() == "PASS"
                and alat_sah(entri))
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return False


def periksa(teks, sha_klip=None, akar="."):
    """(kurang, fail, belum_diukur) dari isi asal-aset.

    kurang: hilang/belum dicentang/tanpa status sah/PASS
    tanpa penanda [skrip]|[manual]/PASS [skrip] tanpa asal hasil
    terukur/sha klip tidak cocok/klip tidak diberikan.
    fail: tertulis FAIL. belum_diukur: TIDAK DIUKUR atau
    WARISAN (bukan lulus). Kemunculan terakhir dinilai.
    """
    hasil_per_kunci = {}
    for baris in teks.splitlines():
        m = _BARIS.match(baris)
        if m and m.group("kunci") in dict(BUTIR_WAJIB):
            hasil = re.sub(r"<!--.*?-->", "", m.group("hasil")).strip()
            hasil_per_kunci[m.group("kunci")] = (
                m.group("centang").lower() == "x", hasil)
    kurang, fail, belum = [], [], []
    m_sha = _SHA.search(teks)
    if not m_sha:
        kurang.append("sha256-klip")
    elif sha_klip and m_sha.group(1) != sha_klip:
        kurang.append("sha256-klip-tidak-cocok")
    if not sha_klip:
        kurang.append("klip-wajib")
    for kunci, _arti in BUTIR_WAJIB:
        centang, hasil = hasil_per_kunci.get(kunci, (False, ""))
        status = next((s for s in STATUS_SAH
                       if hasil.upper().startswith(s)), None)
        if not centang or status is None:
            kurang.append(kunci)
        elif status == "TIDAK BERLAKU":
            if "[skrip]" not in hasil or not na_sah(hasil, kunci, akar):
                kurang.append(kunci)
        elif status == "FAIL" or " FAIL" in hasil.upper():
            fail.append(kunci)
        elif status in ("TIDAK DIUKUR", "WARISAN"):
            belum.append(kunci)
        elif kunci in BUTIR_MANUAL:
            if "[manual]" not in hasil:
                kurang.append(kunci)
        elif "[skrip]" not in hasil or not asal_sah(
                hasil, kunci, sha_klip, akar):
            kurang.append(kunci)
    return kurang, fail, belum


def sha256_berkas(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for potong in iter(lambda: f.read(1 << 20), b""):
            h.update(potong)
    return h.hexdigest()


def tulis_hasil(hasil, manual, sha_klip, sumber=None, plan=None):
    """Asal-aset checklist ditulis skrip dari hasil ukur.

    hasil: isi berkas hasil.json ({"sha256_klip", "butir"});
    sumber: (path relatif asal-aset, sha256) berkas itu.
    Butir tanpa hasil, atau hasil yang tidak terikat klip ini,
    ditulis TIDAK DIUKUR, bukan PASS karangan. plan: (path relatif,
    sha256, isi) shot plan; butir yang terbukti tidak dipakai plan itu
    dan tanpa hasil ukur ditulis TIDAK BERLAKU.
    """
    terikat = bool(hasil) and hasil.get("sha256_klip") == sha_klip
    butir = (hasil or {}).get("butir") or {} if terikat else {}
    baris = ["## Checklist pra-tampil (hasil ditulis skrip, "
             "terikat sha klip)", "",
             "sha256-klip: %s" % sha_klip, ""]
    for kunci, _arti in BUTIR_WAJIB:
        manualkah = kunci in BUTIR_MANUAL
        entri = ((manual or {}) if manualkah else butir).get(kunci) or {}
        status = str(entri.get("status") or "TIDAK DIUKUR").upper()
        if status not in STATUS_SAH or (
                status == "PASS" and not manualkah
                and not (sumber and alat_sah(entri))):
            status = "TIDAK DIUKUR"
        rincian = " ".join(str(entri.get(k) or "") for k in
                           ("angka", "sumber") if manualkah or k == "angka")
        if status == "PASS" and not manualkah:
            rincian += " sumber=%s sha256=%s" % sumber
        rincian = rincian.strip()
        if not entri and plan and tak_berlaku(plan[2], kunci):
            status, rincian = "TIDAK BERLAKU", "plan=%s sha256=%s" % plan[:2]
        centang = "x"  # status tercatat, termasuk TIDAK DIUKUR
        baris.append("- [%s] %s: %s [%s]%s" % (
            centang, kunci, status, "manual" if manualkah else "skrip",
            (" " + rincian) if rincian else ""))
    return "\n".join(baris) + "\n"


def main(argv):
    if argv == ["--template"]:
        sys.stdout.write(templat())
        return 0
    if "--tulis-hasil" in argv:
        try:
            berkas_hasil = argv[argv.index("--tulis-hasil") + 1]
            hasil = json.load(open(berkas_hasil, encoding="utf-8"))
            klip = argv[argv.index("--klip") + 1]
            keluar = argv[argv.index("--keluar") + 1]
            manual = (json.load(open(
                argv[argv.index("--manual") + 1],
                encoding="utf-8")) if "--manual" in argv else {})
        except (ValueError, IndexError, OSError) as e:
            print("FAIL tulis-hasil: %s" % e)
            return 1
        sumber = (os.path.relpath(
            berkas_hasil, os.path.dirname(os.path.abspath(keluar))),
            sha256_berkas(berkas_hasil))
        plan = None
        if "--plan" in argv:
            try:
                p = argv[argv.index("--plan") + 1]
                with open(p, encoding="utf-8") as f:
                    plan = (os.path.relpath(p, os.path.dirname(
                        os.path.abspath(keluar))), sha256_berkas(p),
                        json.load(f))
            except (ValueError, IndexError, OSError) as e:
                print("FAIL tulis-hasil: %s" % e)
                return 1
        if " " in sumber[0] or (plan and " " in plan[0]):
            print("FAIL tulis-hasil: path hasil tidak boleh berspasi")
            return 1
        teks = tulis_hasil(hasil, manual, sha256_berkas(klip), sumber,
                           plan)
        with open(keluar, "w", encoding="utf-8") as f:
            f.write(teks)
        print("checklist ditulis skrip ke %s (sha256-klip %s)"
              % (keluar, sha256_berkas(klip)))
        argv = [keluar, "--klip", klip]
    if len(argv) != 3 or argv[1] != "--klip":
        print("pakai: checklist_pra_tampil.py <asal-aset.md> "
              "--klip klip.mp4 (wajib) | --tulis-hasil hasil.json "
              "--klip klip.mp4 --keluar asal-aset.md "
              "[--manual manual.json] [--plan plan.json] | --template",
              file=sys.stderr)
        return 2
    try:
        with open(argv[0], encoding="utf-8") as f:
            teks = f.read()
        sha_klip = sha256_berkas(argv[2])
    except OSError as e:
        print("FAIL checklist pra-tampil: tidak terbaca: %s" % e)
        return 1
    kurang, fail, belum = periksa(
        teks, sha_klip, os.path.dirname(os.path.abspath(argv[0])))
    if kurang or fail or belum:
        print("FAIL checklist pra-tampil: bukti belum boleh "
              "diklaim selesai/ditunjukkan")
        for kunci in kurang:
            print("- butir kurang/tanpa hasil sah: %s" % kunci)
        for kunci in fail:
            print("- butir ber-hasil FAIL: %s" % kunci)
        for kunci in belum:
            print("- butir TIDAK DIUKUR/WARISAN (bukan "
                  "lulus): %s" % kunci)
        return 1
    na = len(re.findall(r":\s*TIDAK BERLAKU \[skrip\]", teks))
    print("PASS checklist pra-tampil: %d/%d butir PASS, %d TIDAK BERLAKU, "
          "berpenanda skrip/manual terikat sha klip di %s"
          % (len(BUTIR_WAJIB) - na, len(BUTIR_WAJIB), na, argv[0]))
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(sys.argv[1:]))
