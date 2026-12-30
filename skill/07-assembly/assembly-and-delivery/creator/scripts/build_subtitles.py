#!/usr/bin/env python3
"""Build ASS (burn-in) + SRT (sidecar) cues from an assembly manifest.

Text is the locked VO text exactly; never ASR. Cue limits come from
creator/assembly-rules.md (Subtitles) via cue_rules.py (shared with
review-qc so builder and QC cannot drift): <=42 chars/line, <=2
lines, <=20 chars/s, 1.0-7 s per cue, 2-frame gap, no line under
2 words, em dash kept or replaced by a comma, names (incl.
multi-word) never split, no cue ending on a preposition/article
(verb-object / preposition-object break). Cue timing: line onset to
onset+duration; `kata_ts` word timestamps, when present on a line,
anchor sub-cue starts to real word onsets, else proportional by
characters. A line with "burn_in": false (quote card) is written to
the SRT only, never to the ASS — and only when the line interval
actually overlaps a quote fase in its block; a quote fase elsewhere
on the timeline hides nothing (manifest_check additionally requires
the quote text to match a script [QUOTE] entry).

Subtitle wajib LIGHT (plaque krem terang, teks tinta; plaque
hitam/gelap ditolak cue_rules.masalah_warna_subtitle).
Plaque style is read from the manifest's locked `format_file`
(`subtitles` object: font, font_size, text_color, plaque_color as
#RRGGBB, outline_px, margin_lr_px, margin_v_px, alignment). No
style number lives in this script; a missing/incomplete format file
is exit 2, never a silent default. ASS colours are &HAABBGGRR
(BGR order); BorderStyle 3 draws the plaque box in OutlineColour,
so OutlineColour is in the Format and set to the plaque colour.

Kartu detik tetap: line.subtitle_kartu[{teks, mulai_detik,
selesai_detik}] (dari 04, dibawa manifest line) dipakai verbatim
sebagai cue ASS+SRT — timing TIDAK dihitung ulang bobot teks
[LOCKED §1O subtitle detik tetap]. Teks gabungan kartu wajib ==
teks baris terkunci; kartu tumpang tindih / di luar interval
baris = violation. Tanpa subtitle_kartu, jalur kata_ts/
proporsional lama (animatic-grade) apa adanya.

output.fps/width/height wajib di manifest (tanpa default fps/
ukuran senyap; fps ep2+ 24 vonis 1) — hilang = exit 2.
Stdlib only. Exit 0 ok, 1 cue-rule violation, 2 cannot run.
"""
import argparse, json, math, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cue_rules import (MAX_CHARS, MAX_LINES, MAX_CPS, MIN_DUR, MAX_DUR,
                       GAP_FRAMES, MIN_WORDS_LINE,
                       masalah_warna_subtitle)

PREP = {"of", "to", "in", "on", "at", "for", "with", "from", "by",
        "the", "a", "an", "and", "or", "but"}
STYLE_KEYS = ("font", "font_size", "text_color", "plaque_color",
              "outline_px", "margin_lr_px", "margin_v_px", "alignment")


def units_of(text, names):
    """Split text into units; a (multi-word) name is one unit."""
    words = text.split()
    phrases = sorted((n.split() for n in names if n.split()),
                     key=len, reverse=True)
    units, i = [], 0
    strip = lambda w: w.strip(",.;:!?\"()")
    while i < len(words):
        hit = None
        for ph in phrases:
            if [strip(w) for w in words[i:i + len(ph)]] == ph:
                hit = ph
                break
        if hit:
            units.append(" ".join(words[i:i + len(hit)]))
            i += len(hit)
        else:
            units.append(words[i])
            i += 1
    return units


def nwords(units):
    return sum(len(u.split()) for u in units)


def ends_bad(unit):
    return unit.strip(",.;:").lower() in PREP


def wrap(units):
    """Wrap into <=MAX_LINES lines of <=MAX_CHARS: choose the split
    that keeps both lines >=MIN_WORDS_LINE words, upper not ending
    on a preposition/article, lower line longer when possible."""
    whole = " ".join(units)
    if len(whole) <= MAX_CHARS:
        return [whole]
    best = None
    for i in range(1, len(units)):
        up, lo = " ".join(units[:i]), " ".join(units[i:])
        if len(up) > MAX_CHARS or len(lo) > MAX_CHARS:
            continue
        if nwords(units[:i]) < MIN_WORDS_LINE \
                or nwords(units[i:]) < MIN_WORDS_LINE:
            continue
        if ends_bad(units[i - 1]):
            continue
        # prefer lower longer, then most balanced
        score = (0 if len(lo) >= len(up) else 1, abs(len(lo) - len(up)))
        if best is None or score < best[0]:
            best = (score, [up, lo])
    if best:
        return best[1]
    # no legal 2-line split: greedy (caller reports the violation)
    lines, cur = [], []
    for u in units:
        if len(" ".join(cur + [u])) <= MAX_CHARS or not cur:
            cur.append(u)
        else:
            lines.append(" ".join(cur))
            cur = [u]
    if cur:
        lines.append(" ".join(cur))
    return lines


def split_cues(text, names):
    """Split one VO line into cue texts honouring clause boundaries,
    name units and no-preposition-ending breaks."""
    text = text.replace(" — ", ", ").replace("—", ", ").strip()
    text = re.sub(r"\s+", " ", text)
    parts = re.split(r"(?<=[.;:!?])\s+|(?<=,)\s+", text)
    chunks, cur = [], ""
    for p in parts:
        trial = f"{cur} {p}".strip()
        if len(trial) <= MAX_CHARS * MAX_LINES or not cur:
            cur = trial
        else:
            chunks.append(cur)
            cur = p
    if cur:
        chunks.append(cur)
    cues = []
    for c in chunks:  # hard-split overlong chunks at unit boundaries
        units = units_of(c, names)
        while len(" ".join(units)) > MAX_CHARS * MAX_LINES:
            take, n = [], 0
            for u in units:
                if n + len(u) + 1 > MAX_CHARS * MAX_LINES and take:
                    break
                take.append(u)
                n += len(u) + 1
            while len(take) > 1 and ends_bad(take[-1]):
                take.pop()
            cues.append(take)
            units = units[len(take):]
        if units:
            cues.append(units)
    # merge a trailing sub-2-word cue into the previous one
    if len(cues) > 1 and nwords(cues[-1]) < MIN_WORDS_LINE:
        cues[-2] = cues[-2] + cues[-1]
        cues.pop()
    return cues


def ts_srt(s):
    ms = int(round(s * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    sec, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{sec:02d},{ms:03d}"


def ts_ass(s):
    cs = int(round(s * 100))
    h, cs = divmod(cs, 360000)
    m, cs = divmod(cs, 6000)
    sec, cs = divmod(cs, 100)
    return f"{h}:{m:02d}:{sec:02d}.{cs:02d}"


def ass_colour(rgb):
    """#RRGGBB -> &H00BBGGRR (ASS BGR order)."""
    m = re.fullmatch(r"#?([0-9A-Fa-f]{6})", str(rgb).strip())
    if not m:
        raise ValueError(f"bad colour {rgb!r}, want #RRGGBB")
    r, g, b = m.group(1)[0:2], m.group(1)[2:4], m.group(1)[4:6]
    return f"&H00{b}{g}{r}".upper()


def load_style(man, manifest_path):
    fmt_rel = man.get("format_file")
    if not fmt_rel:
        raise ValueError("manifest has no format_file; plaque style "
                         "must come from the locked format, no defaults")
    fmt_path = pathlib.Path(fmt_rel)
    if not fmt_path.is_absolute():
        cand = pathlib.Path(manifest_path).resolve().parent / fmt_path
        fmt_path = cand if cand.exists() else fmt_path
    fmt = json.loads(fmt_path.read_text(encoding="utf-8"))
    style = fmt.get("subtitles")
    if not isinstance(style, dict):
        raise ValueError(f"{fmt_path}: no 'subtitles' style object")
    missing = [k for k in STYLE_KEYS if k not in style]
    if missing:
        raise ValueError(f"{fmt_path}: subtitles style missing {missing}")
    warna = masalah_warna_subtitle(style)
    if warna:
        raise ValueError(f"{fmt_path}: " + "; ".join(warna))
    return style, fmt_path


CARD_KEYS = ("font_file", "font_px", "height_px", "line_gap_px",
             "radius_px", "pad_total_px", "bottom_px", "outline_px",
             "shadow_offset_px")


def path_kartu(w, h, r):
    """Perintah gambar ASS kotak bersudut bulat (0,0)-(w,h)."""
    w, h, r = round(w), round(h), round(min(r, w / 2, h / 2))
    k = round(r * 0.448)  # titik kontrol bezier seperempat lingkaran
    return (f"m {r} 0 l {w - r} 0 b {w - k} 0 {w} {k} {w} {r} "
            f"l {w} {h - r} b {w} {h - k} {w - k} {h} {w - r} {h} "
            f"l {r} {h} b {k} {h} 0 {h - k} 0 {h - r} "
            f"l 0 {r} b 0 {k} {k} 0 {r} 0")


def _emit_kartu(ass, cues, style, gaya, man, manifest_path,
                lebar_frame, tinggi_frame):
    """Satu kartu utuh per cue: bayangan + plakat bulat berbingkai
    (gambar vektor, style PlaqueBingkai) lalu tiap baris teks
    di atasnya (style Plaque). Lebar = baris terpanjang + pad."""
    from PIL import ImageFont
    missing = [k for k in CARD_KEYS if k not in gaya]
    if missing:
        raise ValueError(f"format card tanpa {missing}")
    font_dir = pathlib.Path(man.get("font_dir") or "")
    if not font_dir.is_absolute():
        font_dir = pathlib.Path(manifest_path).resolve().parent / font_dir
    font = ImageFont.truetype(str(font_dir / gaya["font_file"]),
                              gaya["font_px"])
    teks_col = ass_colour(style["text_color"])
    isi = ass_colour(style["plaque_color"])[4:]
    bingkai = ass_colour(style["border_color"])[4:]
    bayang = ass_colour(style["shadow_color"])[4:]
    i = next(i for i, x in enumerate(ass)
             if x.startswith("Style: Plaque,"))
    dasar = (f"{style['font']},{style['font_size']},{teks_col},"
             f"{ass_colour(style['plaque_color'])},"
             f"{ass_colour(style['plaque_color'])},0,1,0,0,"
             f"{style['alignment']},0,0,0")
    ass[i] = "Style: Plaque," + dasar
    ass.insert(i + 1, "Style: PlaqueBingkai," + dasar)
    dx, dy = gaya["shadow_offset_px"]
    langkah = gaya["font_px"] + gaya["line_gap_px"]
    for s, e, ls, burn, _id in cues:
        if not burn:
            continue
        w = max(font.getlength(x) for x in ls) + gaya["pad_total_px"]
        h = gaya["height_px"] + langkah * (len(ls) - 1)
        x0 = round((lebar_frame - w) / 2)
        y0 = round(tinggi_frame - gaya["bottom_px"] - h)
        jalur = path_kartu(w, h, gaya["radius_px"])
        waktu = f"{ts_ass(s)},{ts_ass(e)}"
        ass.append(f"Dialogue: 0,{waktu},PlaqueBingkai,,0,0,0,,"
                   f"{{\\an7\\pos({x0 + dx},{y0 + dy})\\bord0"
                   f"\\1c&H{bayang}&\\1a&H99&\\p1}}{jalur}")
        ass.append(f"Dialogue: 1,{waktu},PlaqueBingkai,,0,0,0,,"
                   f"{{\\an7\\pos({x0},{y0})\\bord{gaya['outline_px']}"
                   f"\\1c&H{isi}&\\3c&H{bingkai}&\\p1}}{jalur}")
        atas = y0 + gaya["height_px"] / 2
        for n, baris in enumerate(ls):
            ass.append(f"Dialogue: 2,{waktu},Plaque,,0,0,0,,"
                       f"{{\\an5\\pos({lebar_frame // 2},"
                       f"{round(atas + langkah * n)})}}{baris}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--ass", required=True)
    ap.add_argument("--srt", required=True)
    ap.add_argument("--names", default="",
                    help="comma-separated names never to split "
                         "(multi-word names allowed)")
    a = ap.parse_args()
    try:
        man = json.loads(pathlib.Path(a.manifest).read_text(encoding="utf-8"))
        style, fmt_path = load_style(man, a.manifest)
        text_col = ass_colour(style["text_color"])
        plaque_col = ass_colour(style["plaque_color"])
    except Exception as e:
        print(f"cannot run: {e}")
        return 2
    out = man.get("output", {})
    if not all(isinstance(out.get(k), (int, float))
               and math.isfinite(out[k]) and out[k] > 0
               for k in ("fps", "width", "height")):
        print("cannot run: output.fps/width/height wajib di "
              "manifest (tanpa default senyap; fps ep2+ 24 "
              "vonis 1)")
        return 2
    fps = float(out["fps"])  # manifest governs; ep2+ 24 vonis 1
    gap = GAP_FRAMES / fps
    names = {n.strip() for n in a.names.split(",") if n.strip()}
    names |= set(man.get("subtitle_names", []))
    cues, problems = [], []  # (start, end, lines, burn_in, line_id)
    prev_end = None
    for act in man.get("acts", []):
        for block in act.get("blocks", []):
            quote_fase = [(float(f["mulai_s"]), float(f["selesai_s"]))
                          for f in (block.get("rel_in") or {})
                          .get("fase", [])
                          if isinstance(f, dict)
                          and f.get("jenis") == "quote"
                          and isinstance(f.get("mulai_s"), (int, float))
                          and isinstance(f.get("selesai_s"), (int, float))
                          and math.isfinite(f["mulai_s"])
                          and math.isfinite(f["selesai_s"])]
            for line in block.get("lines", []):
                lid = line.get("id", "?")
                try:
                    start = float(line["onset_s"])
                    dur = float(line["duration_s"])
                except (KeyError, TypeError, ValueError):
                    problems.append(f"{lid}: onset_s/duration_s "
                                    "missing or non-numeric")
                    continue
                if not (math.isfinite(start) and math.isfinite(dur)):
                    problems.append(f"{lid}: onset_s/duration_s "
                                    "non-finite (NaN never passes)")
                    continue
                if line.get("burn_in") is False and not any(
                        start < fe and fs < start + dur
                        for fs, fe in quote_fase):
                    problems.append(
                        f"{lid}: burn_in:false but the line interval "
                        f"{start}-{start + dur}s does not overlap a "
                        "quote fase in its block (burned-in subtitles "
                        "mandatory; only the quote card hides, and "
                        "only while it is on screen)")
                if dur <= 0:
                    problems.append(f"{lid}: duration_s {dur} <= 0")
                    continue
                if prev_end is not None and start < prev_end + gap - 1e-9:
                    problems.append(
                        f"{lid}: onset {start:.3f} overlaps/too close to "
                        f"previous line end {prev_end:.3f} "
                        f"(need {GAP_FRAMES}-frame gap)")
                prev_end = start + dur
                kartu = line.get("subtitle_kartu")
                if kartu:
                    # kartu detik tetap verbatim, tidak dihitung
                    # ulang bobot teks [LOCKED §1O]
                    teks_kartu = []
                    akhir = None
                    for k in kartu:
                        try:
                            ks = float(k.get("mulai_detik",
                                             k.get("mulai_s")))
                            ke = float(k.get("selesai_detik",
                                             k.get("selesai_s")))
                            kt = str(k["teks"]).strip()
                        except (KeyError, TypeError, ValueError):
                            problems.append(
                                f"{lid}: subtitle_kartu rusak {k!r}")
                            continue
                        teks_kartu.append(kt)
                        if not (math.isfinite(ks)
                                and math.isfinite(ke)) or ke <= ks:
                            problems.append(
                                f"{lid}: kartu {ks}-{ke}s tidak sah")
                        if ks < start - 1e-9 or \
                                ke > start + dur + 1e-9:
                            problems.append(
                                f"{lid}: kartu {ks}-{ke}s di luar "
                                f"interval baris {start}-"
                                f"{start + dur}s")
                        if akhir is not None and ks < akhir - 1e-9:
                            problems.append(
                                f"{lid}: kartu tumpang tindih di "
                                f"{ks}s (satu subtitle pada satu "
                                "waktu)")
                        akhir = ke
                        klines = wrap(units_of(kt, names))
                        if len(klines) > MAX_LINES or any(
                                len(x) > MAX_CHARS for x in klines):
                            problems.append(
                                f"{lid}: kartu over limit: {kt!r}")
                        if ke - ks < MIN_DUR or ke - ks > MAX_DUR:
                            problems.append(
                                f"{lid}: kartu durasi {ke - ks:.2f}s "
                                f"di luar {MIN_DUR}-{MAX_DUR}s")
                        elif len(kt) / (ke - ks) > MAX_CPS:
                            problems.append(
                                f"{lid}: kartu "
                                f"{len(kt) / (ke - ks):.1f} cps > "
                                f"{MAX_CPS}")
                        cues.append((ks, ke, klines,
                                     line.get("burn_in", True)
                                     is not False, lid))
                    gabung = " ".join(teks_kartu)
                    norm = lambda t: re.sub(
                        r"\s+", " ", t.replace("—", ", ")).strip()
                    if norm(gabung) != norm(line["text"]):
                        problems.append(
                            f"{lid}: teks gabungan subtitle_kartu "
                            f"!= teks baris terkunci")
                    continue
                cue_units = split_cues(line["text"], names)
                texts = [" ".join(u) for u in cue_units]
                # kata_ts anchors: word index of each cue start
                anchors = None
                kata = line.get("kata_ts")
                if kata:
                    words = line["text"].replace("—", " ").split()
                    if len(kata) == len(words) and all(
                            "mulai_s" in k for k in kata):
                        anchors, idx = [], 0
                        for u in cue_units:
                            anchors.append(start + float(kata[idx]["mulai_s"]))
                            idx += nwords(u)
                    else:
                        problems.append(
                            f"{lid}: kata_ts unusable "
                            f"({len(kata)} entries vs {len(words)} words); "
                            "proportional timing is animatic-grade")
                total = sum(len(t) for t in texts) or 1
                t = start
                for i, (units, txt) in enumerate(zip(cue_units, texts)):
                    if anchors is not None:
                        t = anchors[i] if i else start
                    d = dur * len(txt) / total
                    end = start + dur if i == len(texts) - 1 else \
                        (anchors[i + 1] - gap if anchors is not None
                         else t + d - gap)
                    lines = wrap(units)
                    if len(lines) > MAX_LINES or \
                            any(len(x) > MAX_CHARS for x in lines):
                        problems.append(f"{lid}: cue over limit: {txt!r}")
                    if any(len(x.split()) < MIN_WORDS_LINE for x in lines):
                        problems.append(
                            f"{lid}: line under {MIN_WORDS_LINE} words: {lines}")
                    if ends_bad(units[-1]) and i < len(texts) - 1:
                        problems.append(
                            f"{lid}: cue ends on preposition/article: {txt!r}")
                    cdur = end - t
                    if cdur < MIN_DUR:
                        problems.append(
                            f"{lid}: cue {cdur:.2f}s < {MIN_DUR}s minimum")
                    if cdur > MAX_DUR:
                        problems.append(f"{lid}: cue {cdur:.2f}s > {MAX_DUR}s")
                    if cdur <= 0:
                        problems.append(f"{lid}: cue duration {cdur:.2f}s <= 0")
                    elif len(txt) / cdur > MAX_CPS:
                        problems.append(
                            f"{lid}: {len(txt)/cdur:.1f} cps > {MAX_CPS}")
                    cues.append((t, end, lines,
                                 line.get("burn_in", True) is not False, lid))
                    t = end + gap
    if not cues:
        print("cannot run: manifest has no lines/cues")
        return 2
    cues.sort(key=lambda c: c[0])
    srt = "\n".join(f"{i}\n{ts_srt(s)} --> {ts_srt(e)}\n" + "\n".join(ls) + "\n"
                    for i, (s, e, ls, _b, _id) in enumerate(cues, 1))
    pathlib.Path(a.srt).write_text(srt, encoding="utf-8")
    ass = ["[Script Info]", "ScriptType: v4.00+",
           f"PlayResX: {int(out['width'])}",
           f"PlayResY: {int(out['height'])}", "",
           "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, "
           "OutlineColour, BackColour, Bold, BorderStyle, Outline, "
           "Shadow, Alignment, MarginL, MarginR, MarginV",
           f"Style: Plaque,{style['font']},{style['font_size']},"
           f"{text_col},{plaque_col},{plaque_col},0,3,"
           f"{style['outline_px']},{style.get('shadow_px',0)},{style['alignment']},"
           f"{style['margin_lr_px']},{style['margin_lr_px']},"
           f"{style['margin_v_px']}",
           "", "[Events]",
           "Format: Layer, Start, End, Style, Name, MarginL, MarginR, "
           "MarginV, Effect, Text"]
    kartu_gaya = style.get("card")
    if kartu_gaya:
        try:
            _emit_kartu(ass, cues, style, kartu_gaya, man, a.manifest,
                        int(out["width"]), int(out["height"]))
        except Exception as e:
            print(f"cannot run: kartu subtitle: {e}")
            return 2
    else:
        for s, e, ls, burn, lid in cues:
            if burn and len(ls) > 1:
                problems.append(
                    f"{lid}: kartu dua baris tanpa format 'card': "
                    "BorderStyle 3 libass menggambar satu kotak per "
                    "baris (berundak); wajib satu kartu utuh")
    tebal_bingkai = 0 if kartu_gaya else style.get("border_px", 0)
    if tebal_bingkai:
        # Kartu berbingkai ala 30s (T-08 / §1O vonis 11):
        # layer 0 kotak warna bingkai + bayangan gelap, layer 1
        # plakat krem di atasnya menyisakan bingkai.
        warna = ass_colour(style["border_color"])
        bayang = ass_colour(style["shadow_color"])
        idx = next(i for i, x in enumerate(ass)
                   if x.startswith("Style: Plaque,"))
        isi = ass[idx].split(",")
        isi[9] = "0"  # bayangan pindah ke layer bingkai
        ass[idx] = ",".join(isi)
        ass.insert(idx + 1, (
            f"Style: PlaqueBingkai,{style['font']},"
            f"{style['font_size']},{warna},{warna},{bayang},0,3,"
            f"{style['outline_px'] + tebal_bingkai},"
            f"{style.get('shadow_px', 0)},{style['alignment']},"
            f"{style['margin_lr_px']},{style['margin_lr_px']},"
            f"{style['margin_v_px']}"))
    for s, e, ls, burn, _id in ([] if kartu_gaya else cues):
        if not burn:
            continue
        teks = "\\N".join(ls)
        if tebal_bingkai:
            ass.append(f"Dialogue: 0,{ts_ass(s)},{ts_ass(e)},"
                       f"PlaqueBingkai,,0,0,0,,{teks}")
        ass.append(f"Dialogue: {1 if tebal_bingkai else 0},"
                   f"{ts_ass(s)},{ts_ass(e)},Plaque,,0,0,0,,{teks}")
    pathlib.Path(a.ass).write_text("\n".join(ass) + "\n", encoding="utf-8")
    if not any(c[3] for c in cues):
        problems.append("ASS has no Dialogue cues (every line "
                        "burn_in:false); burn-in cannot be empty")
    hidden = sum(1 for c in cues if not c[3])
    print(f"{len(cues)} cues -> {a.ass} ({len(cues)-hidden} burned, "
          f"{hidden} SRT-only), {a.srt}; style from {fmt_path}")
    for p in problems:
        print("VIOLATION", p)
    return 1 if problems else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
