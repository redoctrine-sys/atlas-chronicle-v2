# Profil episode untuk buat_blok.py

`buat_blok.py N --profil <berkas>.json --kerja ... --titipan ...`
Bawaan: `baghdad-1251-1264.json` (episode 2). Episode baru: salin berkas
itu, ganti nilainya, hapus `khusus`.

| Kunci | Isi |
|---|---|
| episode, episode_id, tahun_episode, tahun_baku | nomor, id, rentang, tahun bila rencana tidak menyebut |
| slug, slug_still, tanggal_berkas | dipakai di nama berkas keluaran |
| naskah | berkas naskah di folder `--kerja` |
| titipan_serah, rencana_visual | folder serah terima dan rencana visual di repo titipan |
| tambalan | JSON tambalan rencana, atau `null` |
| titipan_vo, titipan_gambar | folder rekaman dan gambar; VO yang belakang menang |
| acuan_kontrak | manifest dan beat yang dipakai sebagai contoh bentuk field |
| rel_timeline, rel_peta_dunia | aset pembuka blok |
| tanda_dunia_baku, buang_tanda_dunia | tanda di peta dunia pembuka |
| cek | aturan checker khusus episode: `bbox_jalan`, `banner_nama_wajib`, `warna_pihak` (`cek_model_blok.py`, `audit_shotplan_qc.py`); tanpa kunci ini aturan itu tidak diterapkan |
| khusus | `ep2-baghdad` menyalakan tambalan khusus Baghdad di dalam kode (adegan perang blok 4, jalan Baghdad, sisipan beat). Episode lain: hapus |

Yang BELUM bisa diatur dari sini dan masih tertanam di kode: daftar nama
bukan kota, alias pihak, data wash/luas perkiraan, `PARTIES` lambang, dan
data Rel Timeline (`rel-timeline/creator/scripts/episode_data.py`).
