"""Satu jalan menulis frame mentah ke ffmpeg lewat stdin.

stderr ffmpeg TIDAK boleh subprocess.PIPE selama frame masih ditulis:
log ffmpeg memenuhi pipa (4 KB di Windows, 64 KB di Linux), ffmpeg
berhenti membaca stdin, penulis frame ikut menunggu, render macet
selamanya. Di sini stderr masuk file sementara, jadi tidak pernah
penuh, dan isinya tetap tampil di pesan galat.

Batas macet: satu frame yang tidak kunjung diterima ffmpeg (atau
penutupan file yang tidak selesai) selama BATAS_MACET_DETIK
menghentikan ffmpeg dengan galat jelas. Waktu MEMBUAT frame tidak
dihitung, jadi render lambat tidak salah dihentikan. Atur lewat env
ATLAS_FFMPEG_BATAS_DETIK; 0 = tanpa batas.
"""
import contextlib
import os
import subprocess
import tempfile
import threading

BATAS_MACET_DETIK = 300.0


def _batas():
    v = os.environ.get("ATLAS_FFMPEG_BATAS_DETIK")
    if v is None or not v.strip():
        return BATAS_MACET_DETIK
    try:
        n = float(v)
    except ValueError:
        n = -1.0
    if not 0 <= n < float("inf"):
        raise ValueError("ATLAS_FFMPEG_BATAS_DETIK %r bukan angka >= 0" % v)
    return n


@contextlib.contextmanager
def tulis_ke_ffmpeg(argumen, nama):
    """with tulis_ke_ffmpeg([...tanpa "ffmpeg"...], "still") as tulis:
           tulis(frame.tobytes())
    Keluar normal dengan returncode != 0, ffmpeg mati di tengah
    penulisan, atau macet -> ValueError memuat ekor log ffmpeg."""
    batas = _batas()
    with tempfile.TemporaryFile() as log:
        proc = subprocess.Popen(
            ["ffmpeg", "-loglevel", "error", "-nostats"]
            + list(argumen),
            stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
            stderr=log)
        macet = threading.Event()

        def hentikan():
            macet.set()
            proc.kill()  # membuka write()/wait() yang tertahan

        @contextlib.contextmanager
        def terpantau():
            if not batas:
                yield
                return
            jam = threading.Timer(batas, hentikan)
            jam.daemon = True
            jam.start()
            try:
                yield
            finally:
                jam.cancel()

        def galat():
            log.seek(0)
            sebab = ("MACET: tidak maju %g detik, dihentikan" % batas
                     if macet.is_set() else "rc %s" % proc.returncode)
            return ValueError("ffmpeg %s FAIL (%s): %s" % (
                nama, sebab,
                log.read().decode("utf8", "replace")[-1500:]))

        def tutup():
            # ffmpeg yang sudah mati membuat flush stdin gagal; sebab
            # aslinya ada di log, bukan di galat pipa ini.
            with terpantau():
                with contextlib.suppress(OSError):
                    proc.stdin.close()
                return proc.wait()

        def tulis(data):
            try:
                with terpantau():
                    proc.stdin.write(data)
            except OSError as e:  # BrokenPipe; EINVAL di Windows
                tutup()
                raise galat() from e

        try:
            yield tulis
        except BaseException:
            tutup()
            raise
        if tutup() != 0:
            raise galat()
