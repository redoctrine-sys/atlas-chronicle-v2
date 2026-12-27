"""Urutan layer peta [LOCKED Skipper 2026-12-27 17:23 WIB].

Satu definisi urutan kanonik layer peta (environment-rules
§1N adalah rumah kanonik aturannya): dipakai gate 04
shotplan_check dan 08 gate_aturan — jangan menyalin daftar
ini ke gate lain.

Skipper: "Layer terbawah adalah base map, layer atasnya
adalah base wash, diatasnya lagi wash area aktif, lalu label
dll kamu tata deh."

Deklarasi beat peta: `deklarasi_layer` = daftar nama layer
dari terbawah ke teratas, persis urutan kanonik lengkap di
bawah. Layer boleh kosong isinya di beat itu (mis. beat
non-wash: wash-area-aktif kosong; beat tanpa pasukan:
troop-banner kosong) tetapi tidak boleh hilang dari daftar
atau tertukar urutannya — stack yang sama di semua beat
supaya tidak ada layer yang diam-diam tertimpa/hilang.
"""

# Terbawah -> teratas. Alasan tiap posisi di §1N.
URUTAN_LAYER = (
    'base-map',        # 1 terrain/darat/pantai/relief
    'base-wash',       # 2 tint parchment/sea palet v4
    'wash-area-aktif',  # 3 highlight event motif D §1M
    'sungai-jalan',    # 4 garis sungai + road
    'pin-kota',        # 5 pin kota hierarki terkunci
    'troop-banner',    # 6 pasukan/banner/kapal/kepung/panah/contact
    'label',           # 7 power/city/river/geografi/pegunungan/laut
    'furniture',       # 8 inset/legend/kompas/plakat/border
    'chip-tahun',      # 9 chip tahun pop-up
    'subtitle',        # 10 paling atas, tidak pernah tertutup
)


def cek_deklarasi_layer(deklarasi):
    """[pesan FAIL] untuk deklarasi_layer satu beat peta.

    Kosong/bukan daftar, layer hilang, layer asing, duplikat,
    atau urutan menyimpang dari URUTAN_LAYER = FAIL.
    """
    if deklarasi is None:
        return ['deklarasi_layer tidak dinyatakan; beat peta '
                'wajib deklarasi_layer urutan kanonik §1N '
                '(base-map, base-wash, wash-area-aktif, '
                'sungai-jalan, pin-kota, troop-banner, label, '
                'furniture, chip-tahun, subtitle)']
    if not isinstance(deklarasi, (list, tuple)):
        return ['deklarasi_layer %r bukan daftar nama layer '
                'terbawah->teratas (§1N)' % (deklarasi,)]
    nama = [str(x or '').strip().lower() for x in deklarasi]
    pesan = []
    asing = [n for n in nama if n not in URUTAN_LAYER]
    if asing:
        pesan.append('deklarasi_layer layer asing %s; kosakata '
                     '§1N %s' % (asing, list(URUTAN_LAYER)))
    duplikat = sorted({n for n in nama if nama.count(n) > 1})
    if duplikat:
        pesan.append('deklarasi_layer duplikat %s; tiap layer '
                     'tepat satu kali (§1N)' % duplikat)
    hilang = [n for n in URUTAN_LAYER if n not in nama]
    if hilang:
        pesan.append('deklarasi_layer hilang %s; stack kanonik '
                     'lengkap wajib dinyatakan walau layer '
                     'kosong isinya di beat ini (§1N)' % hilang)
    if not asing and not duplikat and not hilang \
            and tuple(nama) != URUTAN_LAYER:
        pesan.append('deklarasi_layer urutan salah %s; urutan '
                     'kanonik §1N terbawah->teratas %s'
                     % (nama, list(URUTAN_LAYER)))
    return pesan
