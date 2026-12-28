#!/usr/bin/env python3
"""Checklist pra-tampil wajib sebelum bukti ditunjukkan ke Skipper.

Perintah Skipper 2026-12-28 08:39 WIB: "Catatan cacat seperti ini
tolong dipreventif agar tidak cacat lagi". Bukti (klip/frame/contact
sheet) tidak boleh diklaim selesai sebelum checklist ini lulus dan
hasil ceknya tertulis di file asal-aset bukti itu. Registri cacat
yang melahirkan tiap butir: creator/support/registri-cacat.md.

Format butir di asal-aset (.md), satu baris per butir:

    - [x] <kunci-butir>: <hasil>

Hasil wajib memuat PASS, FAIL, atau angka terukur (mis. "PASS,
gradien maks 0,0078" / "rasio maks 1,0"). Butir hilang, belum
dicentang, tanpa hasil, atau ber-hasil FAIL = exit 1 dengan daftar
butirnya; 22 butir lengkap ber-hasil lulus = exit 0.

Pakai:
    checklist_pra_tampil.py <asal-aset.md>
    checklist_pra_tampil.py --template   # templat kosong 22 butir
"""
import re
import sys

# 22 kunci butir persis; definisi yang sama di registri-cacat.md.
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
     "sumber crop); tengah zoom tidak blur karena upscale"),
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
     "kota-penting/Baghdad pin+label sejak world, kota "
     "lain/road/negara/sungai masuk akhir zoom span "
     "32->25, label kota di samping pin baseline sejajar "
     "pusat pin, font Italianno/Cormorant SC halo kota 1px"),
    ("pasangan-label-pin", "Sonnet 1: tiap kota satu pin satu nama menempel kiri/kanan sejajar tengah, muncul/hilang bersama, Baghdad tidak tertimpa; angka pasangan per detik + hash bukti"),
    ("sungai-garis", "Sonnet 2: garis Tigris/Euphrates/Karun tampil layer sungai-jalan, bukan hanya tulisan; alpha/piksel sungai terukur"),
    ("gelombang-kota", "Sonnet 3: gelombang regional zoom pertama, lokal zoom kedua dengan fade; kota lokal alpha 0 di settle regional"),
    ("label-wilayah", "Sonnet 4: MONGOL EMPIRE/ABBASID CALIPHATE/MAMLUK SULTANATE/Syria/Arabia/Persia/Anatolia/Caspian Sea tampil"),
    ("wash-temporal", "Sonnet 5: wash masuk sesudah settle, border tebal opsi C tint 0,20, bertahan dalam vonis 4; konflik bertahan 30s dicatat eksplisit"),
    ("artefak-sambungan", "Sonnet 6: frame penuh per detik tanpa kotak tambalan/strip buram/bingkai; gradien tepi per detik terukur"),
    ("pin-hierarki", "Sonnet 7: Baghdad world kecil ke medali 58px, penting merah sedang 30px, sekunder cokelat kecil 22px, tier aset terkunci"),
    ("subtitle-chip", "Sonnet 8: kartu subtitle krem besar berbatas/bayang + chip 10 Feb 1258 blip 0,6 dtk; konflik font Alegreya 24 terkunci dicatat"),
    ("world-furniture-atribusi", "Sonnet 9: label samudra+graticule+kompas+atribusi Cliopatria CC BY 4.0 tampil; tekstur DEM Mercator palet v4, konflik Robinson dicatat"),
    ("layer-label-wash",
     "layer label di atas wash (urutan layer terkunci; label "
     "power/city/river tidak tertutup wash)"),
)

_BARIS = re.compile(r"^\s*-\s*\[(?P<centang>[ xX])\]\s*"
                    r"(?P<kunci>[a-z0-9-]+)\s*:\s*(?P<hasil>.*)$")
_LULUS = re.compile(r"\bPASS\b", re.IGNORECASE)
_GAGAL = re.compile(r"\bFAIL\b", re.IGNORECASE)
_ANGKA = re.compile(r"\d")


def templat():
    baris = ["## Checklist pra-tampil (wajib lulus sebelum bukti "
             "ditunjukkan ke Skipper)",
             "",
             "<!-- Isi hasil tiap butir: PASS/FAIL dan/atau angka "
             "terukur. Periksa: checklist_pra_tampil.py "
             "<file-ini.md> -->", ""]
    for kunci, arti in BUTIR_WAJIB:
        baris.append("- [ ] %s: <!-- %s -->" % (kunci, arti))
    return "\n".join(baris) + "\n"


def periksa(teks):
    """(butir_kurang, butir_fail) dari isi asal-aset.

    butir_kurang: hilang / belum dicentang / tanpa hasil
    (PASS/FAIL/angka). butir_fail: tertulis FAIL. Kemunculan
    terakhir satu kunci yang dinilai.
    """
    hasil_per_kunci = {}
    for baris in teks.splitlines():
        m = _BARIS.match(baris)
        if m and m.group("kunci") in dict(BUTIR_WAJIB):
            hasil = re.sub(r"<!--.*?-->", "", m.group("hasil")).strip()
            hasil_per_kunci[m.group("kunci")] = (
                m.group("centang").lower() == "x", hasil)
    kurang, fail = [], []
    for kunci, _arti in BUTIR_WAJIB:
        centang, hasil = hasil_per_kunci.get(kunci, (False, ""))
        if not centang or not (_LULUS.search(hasil)
                                or _GAGAL.search(hasil)
                                or _ANGKA.search(hasil)):
            kurang.append(kunci)
        elif _GAGAL.search(hasil):  # FAIL anywhere fails, PASS tidak menutupi
            fail.append(kunci)
    return kurang, fail


def main(argv):
    if argv == ["--template"]:
        sys.stdout.write(templat())
        return 0
    if len(argv) != 1:
        print("pakai: checklist_pra_tampil.py <asal-aset.md> | "
              "--template", file=sys.stderr)
        return 2
    try:
        with open(argv[0], encoding="utf-8") as f:
            teks = f.read()
    except OSError as e:
        print("FAIL checklist pra-tampil: asal-aset tidak terbaca: "
              "%s" % e)
        return 1
    kurang, fail = periksa(teks)
    if kurang or fail:
        print("FAIL checklist pra-tampil: bukti belum boleh "
              "diklaim selesai/ditunjukkan")
        for kunci in kurang:
            print("- butir kurang/tanpa hasil: %s" % kunci)
        for kunci in fail:
            print("- butir ber-hasil FAIL: %s" % kunci)
        return 1
    print("PASS checklist pra-tampil: 22/22 butir tertulis ber-hasil "
          "di %s" % argv[0])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
