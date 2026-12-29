#!/usr/bin/env python3
"""Struktur banner dua layer [LOCKED Skipper 2026-12-27 19:24 WIB].

Skipper: "Buat ini layer 1 lalu COA adalah layer dua berasal
dari asset COA. Lalu buat pemegang bendera ini alpha".

- Layer 1: base pasukan pemegang bendera + bendera, troop
  generatif fill (warna bendera hanya aksen kecil), kain
  kosong tanpa emblem. Pemegang bendera di atas alpha:
  latar transparan bersih, sudut alpha 0, tanpa sisa
  putih/magenta opak di luar siluet.
- Layer 2: CoA saja di kanvas yang sama persis, berasal dari
  aset CoA terkunci (shield token `../../shield/`, sumber
  `../../coa/` / flag EU4), tidak pernah digambar generator.
  Centered + margin >= 8px dari border bendera
  (coa_placement.py [LOCKED 2026-12-27 19:23]).
- Composite = alpha_composite(layer1, layer2); aset banner
  tidak pernah satu gambar flattened yang CoA-nya baked.
  Ganti pihak = ganti layer 2 saja.

Gate: check_layers() mengembalikan daftar pelanggaran;
kosong = lolos. Termasuk anti-tabrakan warna kain vs CoA
[LOCKED Skipper 2026-12-26 11:08] di jalur dua layer aktif
(review Sonnet raw1-5 B2, vonis Skipper 2026-12-28 18:42
"Perbaiki"): warna kain dominan layer1 di cloth_bbox
diklantai lawan warna signifikan CoA layer2
(banner_coa.coa_palette/collides); bertabrakan = pelanggaran,
bukan lolos diam-diam. Set UJI yang kainnya bertabrakan
(mis. contoh England merah-di-atas-merah) FAIL gate ini
sampai kainnya diganti warna tangga cloth_colour.
Anti-tabrakan yang sama (cek_tabrakan_kain /
cek_tabrakan_file) wajib dijalankan gate 04, adapter
plan_ke_beat, dan renderer grammar di jalur render
(review ulang Sonnet 2026-12-28 B2/R5), bukan hanya
build_layers saat aset dibuat.

Modul aktif ini rumah BEARER_TOP + shield_file (review
Sonnet 2026-12-28 B6: sebelumnya diimpor dari script
superseded banner_gemini_detail/banner_coa; kedua script
itu kini mengimpor dari sini, nama lama tetap terbaca).
"""
import sys
from collections import Counter
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from coa_placement import (check_coa_placement,  # noqa: E402
                           coa_bbox_centered, fit_coa_size)

sys.path.append(str(Path(__file__).resolve().parents[3]
                    / "shield" / "creator" / "scripts"))

# Awal zona pasukan (fraksi tinggi kanvas): di bawah garis
# ini figur pemegang bendera, di atasnya zona bendera.
# Diukur dari base tiap bentuk (kepala pasukan mulai
# sesudah ujung/tassel bendera); angka sama seperti rumah
# lamanya banner_gemini_detail sebelum B6.
BEARER_TOP = {"swallowtail": 0.595, "shield": 0.615,
              "membulat": 0.615, "lancip-v": 0.625,
              "hravenian": 0.675}

_SHIELD_RESULT = (Path(__file__).resolve().parents[3]
                  / "shield" / "result")


def shield_file(party):
    """Token shield pihak dari aset shield terkunci."""
    from shield_flag_coa import out_name  # nama token dari pemiliknya
    return _SHIELD_RESULT / out_name(party)


def cloth_bbox(img, shape):
    """Bbox zona bendera dari siluet alpha, bukan saturasi.

    Review Sonnet 2026-12-28 B3: cara lama (piksel jenuh
    selisih kanal >40) crash min() kosong pada kain abu/
    hitam/krem polos dan pada aset nyata bbox-nya
    ditentukan trim/pita jenuh, bukan kainnya. Siluet
    alpha>128 di zona bendera (y < BEARER_TOP) bekerja
    untuk warna kain apa pun; lebar dari baris tengah
    supaya pita samping di luar kain tidak melebarkan
    bbox. Bentuk tak dikenal / zona kosong = ValueError
    jelas, bukan crash min(). shape=None (bentuk tidak
    dinyatakan pemanggil jalur render): zona memakai
    BEARER_TOP terkecil, aman di atas figur pemegang.

    Review ulang Sonnet 2026-12-28 R2: baris sempit
    tiang/finial di atas kain dikeluarkan dari bbox.
    Tanpa itu tepi atas bergeser y=5 -> y=2 dan 3 dari 4
    composite UJI asli gagal centering (toleransi 1px).
    Baris sempit = baris terdepan berurutan selebar
    <=1% baris terlebar zona bendera (terukur aset asli
    1000px: ujung finial 2-4px, kain/pole di bawahnya
    >=5px; ambang lebih besar ikut memakan pole dan
    menggeser pusat kain keluar toleransi). Hasilnya
    keempat composite 20261227-baghdad-* lulus
    centering; England hanya FAIL tabrakan warna
    (diklaim). Dites test_banner_layers atas aset asli.
    """
    if shape is not None and shape not in BEARER_TOP:
        raise ValueError(
            f"bentuk banner {shape!r} tak dikenal; wajib "
            f"{sorted(BEARER_TOP)}")
    img = img.convert("RGBA")
    w, h = img.size
    px = img.load()
    frac = BEARER_TOP[shape] if shape else min(
        BEARER_TOP.values())
    ymax = int(frac * h)
    rows = []
    for y in range(ymax):
        xs = [x for x in range(w) if px[x, y][3] > 128]
        if xs:
            rows.append((y, min(xs), max(xs), len(xs)))
    if not rows:
        raise ValueError(
            f"zona bendera bentuk {shape!r} kosong: tidak "
            "ada piksel alpha>128 di atas BEARER_TOP; "
            "bbox kain tidak dikarang")
    sempit = max(2, 0.01 * max(r[3] for r in rows))
    awal = 0
    while awal < len(rows) - 1 and rows[awal][3] <= sempit:
        awal += 1
    rows = rows[awal:]
    mid_y = (rows[0][0] + rows[-1][0]) // 2
    mid = [r for r in rows if abs(r[0] - mid_y) < 6]
    return (min(r[1] for r in mid), rows[0][0],
            max(r[2] for r in mid), rows[-1][0])


def clean_alpha(img):
    """Latar pemegang bendera -> alpha bersih.

    Piksel nyaris putih tak jenuh yang opak (sisa latar
    generator) di seluruh kanvas dibuat alpha 0; siluet
    pasukan/bendera yang berwarna/gelap tidak disentuh.
    Sudut dipaksa alpha 0.
    """
    img = img.convert("RGBA").copy()
    px = img.load()
    w, h = img.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if 0 < a <= 24:
                px[x, y] = (r, g, b, 0)
            elif a > 0 and min(r, g, b) >= 242 and \
                    max(r, g, b) - min(r, g, b) <= 12:
                px[x, y] = (r, g, b, 0)
    for c in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
        r, g, b, _ = px[c]
        px[c] = (r, g, b, 0)
    return img


def opaque_near_white(img):
    px = img.load()
    w, h = img.size
    return sum(1 for y in range(h) for x in range(w)
               if px[x, y][3] > 128 and min(px[x, y][:3]) >= 242
               and max(px[x, y][:3]) - min(px[x, y][:3]) <= 12)


def build_layers(base, shape, party):
    """(layer1, layer2, composite, info) dari base + CoA aset."""
    layer1 = clean_alpha(base)
    bbox = cloth_bbox(layer1, shape)
    shield = Image.open(shield_file(party)).convert("RGBA")
    sb = shield.getchannel("A").getbbox()
    if sb:
        shield = shield.crop(sb)
    size = fit_coa_size(bbox, shield.size)
    placed = coa_bbox_centered(bbox, size)
    layer2 = Image.new("RGBA", layer1.size, (0, 0, 0, 0))
    layer2.alpha_composite(shield.resize(size, Image.LANCZOS),
                           (placed[0], placed[1]))
    composite = layer1.copy()
    composite.alpha_composite(layer2)
    info = {"cloth_bbox": list(bbox), "coa_bbox": list(placed),
            "coa_source": shield_file(party).name}
    violations = check_layers(layer1, layer2, composite, bbox,
                              placed)
    if violations:
        raise ValueError("banner layers gate FAIL: "
                         + "; ".join(violations))
    return layer1, layer2, composite, info


def warna_kain_dominan(layer1, cloth_bbox_):
    """Warna kain dominan layer1 di cloth_bbox: klaster
    kuantisasi //32*32+16 terbesar dari piksel opak (sama
    kuantisasi coa_palette). None bila tidak ada piksel opak."""
    crop = layer1.crop(tuple(cloth_bbox_))
    counts = Counter((r // 32 * 32 + 16, g // 32 * 32 + 16,
                      b // 32 * 32 + 16)
                     for r, g, b, a in crop.getdata() if a > 128)
    return counts.most_common(1)[0][0] if counts else None


def tabrakan_warna_kain(layer1, layer2, cloth_bbox_,
                        coa_bbox=None):
    """Pelanggaran anti-tabrakan warna kain vs CoA saja.

    B2 review Sonnet 2026-12-28: satu definisi dipakai
    check_layers (build aset), gate 04, adapter, dan
    renderer, supaya composite bertabrakan (England)
    FAIL di jalur render, bukan hanya saat dibangun.
    coa_bbox None = bbox alpha layer2.
    """
    v = []
    if coa_bbox is None:
        coa_bbox = layer2.getchannel("A").getbbox()
    if not coa_bbox:
        return ["layer2 CoA kosong; palet CoA tidak "
                "terukur (anti-tabrakan kain NOT MEASURED, "
                "bukan lolos)"]
    kain = warna_kain_dominan(layer1, cloth_bbox_)
    if kain is None:
        return ["layer1 cloth_bbox tanpa piksel opak; warna "
                "kain tidak terukur (anti-tabrakan CoA NOT "
                "MEASURED, bukan lolos)"]
    try:
        from banner_coa import coa_palette, collides
        _dominan, signifikan = coa_palette(
            layer2.crop(tuple(coa_bbox)))
    except ValueError:
        return ["layer2 CoA tanpa piksel interior opak; "
                "palet CoA tidak terukur (anti-tabrakan "
                "kain NOT MEASURED, bukan lolos)"]
    for warna in signifikan:
        if collides(kain, warna):
            v.append(f"warna kain {kain} bertabrakan "
                     f"dengan warna signifikan CoA {warna} "
                     "(anti-tabrakan kain terkunci "
                     "2026-12-26; ganti kain tangga "
                     "cloth_colour)")
    return v


def bentuk_dari_nama(nama):
    """Bentuk banner dari token nama file layer, atau None."""
    teks = str(nama or "").lower()
    for shape in BEARER_TOP:
        if shape in teks:
            return shape
    return None


def cek_tabrakan_kain(layer1, layer2, shape=None):
    """Anti-tabrakan dari dua layer terbuka (jalur render)."""
    return tabrakan_warna_kain(
        layer1, layer2, cloth_bbox(layer1, shape))


def _png_terbaca(path):
    """Path bila file PNG nyata (bukan pointer LFS), else None."""
    p = Path(path)
    try:
        with p.open("rb") as f:
            return p if f.read(8) == b"\x89PNG\r\n\x1a\n" \
                else None
    except OSError:
        return None


def cek_tabrakan_file(layer1_ref, layer2_ref, shape=None,
                      basis=()):
    """(pelanggaran, terukur, alasan) dari ref/path layer.

    Ref dicoba apa adanya lalu relatif tiap basis (root
    repo / skill / 03-raw-asset). File tidak ketemu atau
    masih pointer LFS = terukur False + alasan, pemanggil
    wajib menyatakannya (NOT MEASURED), tidak lolos
    diam-diam; renderer yang benar-benar membuka layer
    tetap fail-closed di cek_tabrakan_kain.
    """
    terbuka = []
    for ref in (layer1_ref, layer2_ref):
        kandidat = [ref] + [str(Path(b) / str(ref))
                             for b in basis if b]
        path = next((p for p in (_png_terbaca(k)
                                 for k in kandidat) if p),
                    None)
        if path is None:
            return [], False, (
                f"layer {ref!r} tidak terukur: file PNG "
                "tidak ketemu / masih pointer LFS")
        terbuka.append(path)
    l1 = Image.open(terbuka[0]).convert("RGBA")
    l2 = Image.open(terbuka[1]).convert("RGBA")
    if l1.size != l2.size:
        return [f"layer1/layer2 kanvas beda {l1.size} vs "
                f"{l2.size} (struktur dua layer "
                "2026-12-27 19:24)"], True, ""
    shape = shape or bentuk_dari_nama(terbuka[0].name)
    try:
        return cek_tabrakan_kain(l1, l2, shape), True, ""
    except ValueError as e:
        return [str(e)], True, ""


def check_layers(layer1, layer2, composite, cloth_bbox_,
                 coa_bbox):
    v = []
    if layer1.size != layer2.size or \
            layer1.size != composite.size:
        v.append("kanvas layer tidak sama persis")
    w, h = layer1.size
    for name, img in [("layer1", layer1), ("layer2", layer2)]:
        corners = [img.getpixel(c)[3] for c in
                   [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]]
        if any(corners):
            v.append(f"{name} sudut alpha bukan 0: {corners}")
    n = opaque_near_white(layer1)
    if n:
        v.append(f"layer1 sisa putih opak {n}px "
                 "(pemegang bendera belum alpha bersih)")
    lb = layer2.getchannel("A").getbbox()
    if not lb or lb[0] < coa_bbox[0] or lb[1] < coa_bbox[1] \
            or lb[2] > coa_bbox[2] or lb[3] > coa_bbox[3]:
        v.append(f"layer2 bbox {lb} di luar CoA terpasang "
                 f"{tuple(coa_bbox)} (layer2 bukan CoA saja)")
    v += check_coa_placement(cloth_bbox_, coa_bbox)
    # B2: anti-tabrakan warna kain (terkunci 2026-12-26),
    # satu definisi tabrakan_warna_kain yang sama dengan
    # gate 04/adapter/renderer jalur render.
    v += tabrakan_warna_kain(layer1, layer2, cloth_bbox_,
                             coa_bbox)
    expect = layer1.copy()
    expect.alpha_composite(layer2)
    if expect.tobytes() != composite.tobytes():
        v.append("composite != alpha_composite(layer1, layer2)")
    return v
