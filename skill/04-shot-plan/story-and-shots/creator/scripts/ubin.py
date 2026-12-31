"""Unduh ubin DEM paralel (render_panel_dem mengunduh satu per satu; 1000+ ubin = >5 menit per panel)."""
import concurrent.futures as cf, os, time

def unduh(rpd, tiles_dir, z, tiles, n=32):
    def satu(t):
        x, y = t
        p = os.path.join(tiles_dir, str(z), str(x), "%d.png" % y)
        if os.path.exists(p) and os.path.getsize(p) > 0:
            return 0
        for i in range(4):
            try:
                import urllib.request
                url = "https://s3.amazonaws.com/elevation-tiles-prod/terrarium/%d/%d/%d.png" % (z, x, y)
                data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "atlas-render-panel-dem"}), timeout=60).read()
                if data[:8] != b"\x89PNG\r\n\x1a\n":
                    raise RuntimeError("bukan PNG")
                os.makedirs(os.path.dirname(p), exist_ok=True)
                tmp = p + ".%d.tmp" % os.getpid()
                open(tmp, "wb").write(data)
                os.replace(tmp, p)
                return 1
            except Exception:
                if i == 3:
                    raise
                time.sleep(2 * (i + 1))
    with cf.ThreadPoolExecutor(n) as ex:
        return sum(ex.map(satu, tiles))
