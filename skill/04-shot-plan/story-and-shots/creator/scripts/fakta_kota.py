"""Menambah kota ke data fakta peta; aman bila beberapa builder paralel."""
import json
import os
import time


def tambah_kota(fp, nama, entri, tunggu=30.0):
    """Di bawah kunci: baca ulang berkas, tambah kota bila belum ada,
    tulis atomik. -> isi berkas terbaru. Kunci macet = galat, tidak
    dihapus diam-diam."""
    kunci = str(fp) + ".lock"
    batas = time.monotonic() + tunggu
    while True:
        try:
            os.close(os.open(kunci, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
            break
        except (FileExistsError, PermissionError):  # PermissionError: Windows
            if time.monotonic() > batas:
                raise TimeoutError("%s masih ada sesudah %g detik; hapus bila "
                                   "tidak ada builder lain" % (kunci, tunggu))
            time.sleep(0.05)
    try:
        mentah = fp.read_bytes()
        data = json.loads(mentah.decode("utf-8"))
        if nama not in data["kota"]:
            data["kota"][nama] = entri
            teks = json.dumps(data, ensure_ascii=False, indent=1)
            if b"\r\n" in mentah:
                teks = teks.replace("\n", "\r\n")
            if mentah.endswith(b"\n"):
                teks += "\r\n" if b"\r\n" in mentah else "\n"
            tmp = fp.with_name("%s.%d.tmp" % (fp.name, os.getpid()))
            tmp.write_bytes(teks.encode("utf-8"))
            os.replace(tmp, fp)
        return data
    finally:
        os.remove(kunci)
