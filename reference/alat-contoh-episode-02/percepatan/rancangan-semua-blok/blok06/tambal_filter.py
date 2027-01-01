import sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
def sub(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
sub('def probe(jalur, path):',
    'def jalur_filter(p):\n'
    '    """Path di dalam filtergraph ffmpeg: garis miring + titik dua di-escape (Windows)."""\n'
    '    return "\'" + pathlib.Path(p).as_posix().replace(":", "\\\\:") + "\'"\n\n\n'
    'def probe(jalur, path):')
sub('vf = f"ass={ass}:fontsdir={font_dir}"',
    'vf = f"ass={jalur_filter(ass)}:fontsdir={jalur_filter(font_dir)}"')
sub('drawtext=fontfile={fonts[0]}:', 'drawtext=fontfile={jalur_filter(fonts[0])}:')
open(p, "w", encoding="utf-8", newline="\n").write(s)
