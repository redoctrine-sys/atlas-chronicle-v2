"""Scroll data-sheet: border dipakai VARIATIF, flow POTONG jangan SCALE.

Aturan: creator/data-sheets-rules.md section 7
[LOCKED Skipper 2026-12-26 19:48 WIB].

- Delapan border type yang selamat (section 6) dipakai bergiliran;
  satu sheet/episode tidak memakai satu type untuk semua peletakan,
  dan dua data-sheet berurutan tidak memakai type yang sama.
- Border TIDAK PERNAH di-scale/stretch mengikuti kotak panel
  (ornamen gepeng dan bertumpuk). Flow-nya: (1) tentukan rasio
  panel peletakan; (2) bila rasio border type terpilih sudah sama
  dengan panel, pakai apa adanya; (3) bila beda, GENERATE ULANG
  border type itu pada rasio panel di atas magenta; (4) key magenta
  -> alpha, tinta ramp sepia terkunci, opacity 80% (alpha max 204);
  (5) POTONG (crop) ke bbox ornamen; (6) pasang hasil potong apa
  adanya (tanpa resize) di tengah panel; (7) font digeser (bukan
  di-scale) sampai tengahnya persis tengah border.
- Layer tetap pisah empat: base gulungan -> still -> border -> font.

Penugasan sheet ini: A=R1C1, B=R1C5 (rasio panel sama, apa adanya),
C=R2C1, D=R2C3 (generate ulang wide 1248x384), E=R2C5 (704x544),
F=R3C3 (768x640). R2C4 dan R3C4 berikutnya dalam giliran.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DS = os.path.normpath(os.path.join(HERE, '..', '..'))
# Satu kelompok scroll-fact (Skipper 2026-12-28 18:09 WIB):
# peletakan1 + variasi + contact sheet tinggal bersama.
RES = os.path.join(DS, 'result', 'scroll-fact')
SCROLL = RES
SHEET = os.path.join(DS, 'result', 'scroll-fact',
                     '20261226-umum-data-sheets-contact-sheet-scroll-border-variatif.png')
FONTDIR = os.path.normpath(os.path.join(
    DS, '..', 'typography', 'result', 'font'))
W, H = 2048, 1152
P = '20261226-umum-data-sheets-scroll-variasi-'
INTI, TEPI = (85, 58, 30), (165, 122, 74)


def key_magenta_potong(path):
    """Magenta -> alpha sepia, alpha max 204, lalu POTONG ke bbox.
    Tanpa resize."""
    im = Image.open(path).convert('RGB')
    px = im.load()
    out = Image.new('RGBA', im.size)
    op = out.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b = px[x, y]
            a = max(0.0, min(1.0, 1.0 - (min(r, b) - g) / 200.0))
            if a <= 0.02:
                op[x, y] = (0, 0, 0, 0)
            else:
                op[x, y] = (round(TEPI[0] + (INTI[0] - TEPI[0]) * a),
                            round(TEPI[1] + (INTI[1] - TEPI[1]) * a),
                            round(TEPI[2] + (INTI[2] - TEPI[2]) * a),
                            round(204 * a))
    # opacity terkunci 80%: alpha maksimum dinormalkan ke 204
    amax = out.getchannel('A').getextrema()[1]
    if amax and amax != 204:
        out.putalpha(out.getchannel('A').point(
            lambda v: round(v * 204 / amax)))
    bbox = out.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox()
    return out.crop(bbox)


def border_terkunci_potong(code):
    """Border terkunci peletakan 1 dipotong ke bbox-nya, apa adanya."""
    im = Image.open(os.path.join(
        SCROLL,
        f'20261226-umum-data-sheets-scroll-peletakan1-border-{code}-alpha.png')
    ).convert('RGBA')
    bbox = im.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox()
    return im.crop(bbox)


# label, panel box, border type, sumber, fill alpha panel overlay
VARIANTS = [
    ('A · STILL KIRI · PANEL KANAN · BORDER R1C1', (1320, 169, 1917, 960), 'r1c1', 'terkunci', 0),
    ('B · PANEL KIRI · STILL KANAN · BORDER R1C5', (205, 169, 802, 960), 'r1c5', 'terkunci', 0),
    ('C · STILL ATAS · PANEL BAWAH · BORDER R2C1', (430, 665, 1660, 1045), 'r2c1', 'generate', 0),
    ('D · PANEL ATAS · STILL BAWAH · BORDER R2C3', (430, 105, 1660, 485), 'r2c3', 'generate', 0),
    ('E · STILL TENGAH · PANEL OVERLAY · BORDER R2C5', (1245, 470, 1945, 1020), 'r2c5', 'generate', 205),
    ('F · STILL KIRI-ATAS · PANEL KANAN-BAWAH · BORDER R3C3', (1150, 390, 1905, 1020), 'r3c3', 'generate', 120),
]


def masukan_kurang():
    """Berkas masukan yang belum ada (tidak dibuat/dikarang di sini)."""
    perlu = [os.path.join(SCROLL, '20261226-umum-data-sheets-scroll-'
                          'peletakan1-base-gulungan-alpha.png')]
    for idx, (_l, _p, code, sumber, _f) in enumerate(VARIANTS):
        h = chr(97 + idx)
        perlu.append(os.path.join(
            SCROLL, '20261226-umum-data-sheets-scroll-peletakan1-'
            f'border-{code}-alpha.png') if sumber == 'terkunci' else
            os.path.join(RES, f'{P}generate-{h}-{code}.webp'))
        perlu += [os.path.join(RES, f'{P}still-{h}-alpha.png'),
                  os.path.join(RES, f'{P}font-{h}-alpha.png')]
    perlu.append(os.path.join(FONTDIR,
                              'cormorant-sc/CormorantSC-SemiBold.ttf'))
    return [p for p in perlu if not os.path.isfile(p)]


def main():
    kurang = masukan_kurang()
    if kurang:  # sebelum menulis apa pun
        print('BELUM ADA, berkas masukan:', *kurang, sep='\n  ')
        return 2
    base = Image.open(os.path.join(
        SCROLL,
        '20261226-umum-data-sheets-scroll-peletakan1-base-gulungan-alpha.png')
    ).convert('RGBA')
    proofs, gagal = [], 0
    for idx, (label, pbox, code, sumber, fill) in enumerate(VARIANTS):
        letter = chr(97 + idx)
        if sumber == 'terkunci':
            bsrc = border_terkunci_potong(code)
        else:
            bsrc = key_magenta_potong(os.path.join(
                RES, f'{P}generate-{letter}-{code}.webp'))
        # pasang TANPA resize: tengah hasil potong = tengah panel
        cx, cy = (pbox[0] + pbox[2]) / 2, (pbox[1] + pbox[3]) / 2
        bx, by = round(cx - bsrc.width / 2), round(cy - bsrc.height / 2)
        border = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        if fill:
            fl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ix, iy = round(bsrc.width * 0.045), round(bsrc.height * 0.045)
            ImageDraw.Draw(fl).rectangle(
                [bx + ix, by + iy, bx + bsrc.width - ix, by + bsrc.height - iy],
                fill=(250, 240, 214, fill))
            border.alpha_composite(fl.filter(ImageFilter.GaussianBlur(14)))
        border.alpha_composite(bsrc, (bx, by))
        still = Image.open(os.path.join(RES, f'{P}still-{letter}-alpha.png')).convert('RGBA')
        teks = Image.open(os.path.join(RES, f'{P}font-{letter}-alpha.png')).convert('RGBA')
        bb = (bx, by, bx + bsrc.width, by + bsrc.height)
        tb = teks.getchannel('A').getbbox()
        dx = round((bb[0] + bb[2]) / 2 - (tb[0] + tb[2]) / 2)
        dy = round((bb[1] + bb[3]) / 2 - (tb[1] + tb[3]) / 2)
        teks2 = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        teks2.alpha_composite(teks, (dx, dy))
        border.save(os.path.join(RES, f'{P}border-{letter}-{code}-alpha.png'))
        bsrc.save(os.path.join(RES, f'{P}border-potong-{letter}-{code}-alpha.png'))
        teks2.save(os.path.join(RES, f'{P}font-{letter}-alpha.png'))
        gab = Image.new('RGBA', (W, H), (216, 207, 192, 255))
        for layer in (base, still, border, teks2):
            gab.alpha_composite(layer)
        proofs.append((label, gab.convert('RGB')))
        tb2 = teks2.getchannel('A').getbbox()
        offset = (round((tb2[0] + tb2[2]) / 2 - (bb[0] + bb[2]) / 2, 1),
                  round((tb2[1] + tb2[3]) / 2 - (bb[1] + bb[3]) / 2, 1))
        sudut = [border.getchannel('A').getpixel(p)
                 for p in [(0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1)]]
        ok = (abs(offset[0]) <= 1 and abs(offset[1]) <= 1
              and sudut == [0, 0, 0, 0]
              and bsrc.getchannel('A').getextrema()[1] == 204)
        gagal += 0 if ok else 1
        print(letter.upper(), code, sumber, 'potong', bsrc.size,
              'panel', (pbox[2] - pbox[0], pbox[3] - pbox[1]),
              'resize: TIDAK', 'offset font-border', offset,
              'alpha sudut', sudut, 'PASS' if ok else 'FAIL')
    sw, margin, gap, label_h = 1920, 18, 18, 46
    cell_w = (sw - margin * 2 - gap) // 2
    cell_h = int(cell_w * H / W)
    sheet = Image.new('RGB', (sw, margin * 2 + 3 * (label_h + cell_h) + 2 * gap),
                      (238, 231, 216))
    sd = ImageDraw.Draw(sheet)
    lf = ImageFont.truetype(os.path.join(
        FONTDIR, 'cormorant-sc/CormorantSC-SemiBold.ttf'), 27)
    for i, (label, proof) in enumerate(proofs):
        x = margin + (i % 2) * (cell_w + gap)
        y = margin + (i // 2) * (label_h + cell_h + gap)
        sd.text((x, y + 4), label, font=lf, fill=(59, 50, 39))
        sheet.paste(proof.resize((cell_w, cell_h), Image.LANCZOS), (x, y + label_h))
    sheet.save(SHEET)
    print('sheet', sheet.size, SHEET, 'FAILURES', gagal)
    return gagal


if __name__ == '__main__':
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    raise SystemExit(main())
