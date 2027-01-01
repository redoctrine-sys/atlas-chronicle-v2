# Profil episode untuk buat_blok.py

`buat_blok.py N [--profil <berkas>.json] [--kerja ...] [--titipan ...]`

Tanpa argumen: profil dari env `ATLAS_PROFIL`, folder kerja dari env
`ATLAS_KERJA`, repo titipan dari env `ATLAS_TITIPAN` lalu kunci
`titipan_repo` (jalur relatif dari akar repo).

Bawaan: `baghdad-1251-1264.json` (episode 2). Episode baru: salin berkas
itu, ganti nilainya, hapus `khusus`, dan ganti `acuan_kontrak` ke templat netral:
`{"manifest": "skill/04-shot-plan/story-and-shots/creator/support/kontrak-beat-templat.json", "beat": "CONTOH"}`.
Acuan blok 5 Baghdad di profil bawaan tetap ada sebagai contoh.

Format rencana visual dan tambalan:
`../../creator/support/rencana-visual.md`. Akses titipan, cabangnya, dan
folder kerja: `MULAI-DI-SINI.md` "Bahan episode".

| Kunci | Isi |
|---|---|
| episode, episode_id, tahun_episode, tahun_baku | nomor, id, rentang, tahun bila rencana tidak menyebut |
| slug, slug_still, tanggal_berkas | dipakai di nama berkas keluaran |
| napas_dtk | lama `[NAPAS]` dalam detik (episode 2: 1.8) |
| naskah | berkas naskah di folder `--kerja` |
| titipan_serah, rencana_visual | folder serah titipan; rencana visual (`skill/...` = berkas di repo ini, selain itu relatif folder serah) |
| tambalan | JSON tambalan rencana, atau `null` |
| titipan_vo, titipan_gambar | folder rekaman dan gambar; VO yang belakang menang |
| acuan_kontrak | manifest dan beat yang dipakai sebagai acuan field (episode baru: templat netral di atas) |
| rel_timeline, rel_peta_dunia | aset pembuka blok |
| tanda_dunia_baku, buang_tanda_dunia | tanda di peta dunia pembuka |
| cek | aturan checker khusus episode: `bbox_jalan`, `banner_nama_wajib`, `warna_pihak` (`cek_model_blok.py`, `audit_shotplan_qc.py`); tanpa kunci ini aturan itu tidak diterapkan |
| versi_naskah | versi yang ditulis di catatan plan dan sumber kartu |
| titipan_kartu, titipan_gambar_blok | folder kartu tanpa halo; pola folder gambar yang punya subfolder `blokNN` |
| aset | nama berkas aset: fakta_peta, kapal, pin_kota (`%s` = ukuran), gulungan, kompas, latar_kutipan |
| bukan_kota | nama negeri: label wilayah, tidak pernah pin kota |
| alias_wash, wilayah_ganda | alias id wash; label yang dibuang bila padanannya ada |
| pusat_baku | pusat peta bila rencana tidak memberi apa pun |
| laut, samudra | nama laut dan samudra beserta `lon, lat` |
| sungai_utama | sungai yang digambar bersama di sekitar `pusat` (nama pertama = pemicu) |
| jalan | lapis jalan: bbox, batas span, berkas per tahun; hapus bila tidak ada data jalan |
| banner_jejak | banner kain untuk `jejak` di rencana |
| sumber_kutipan | atribusi kartu kutipan, dipilih dari kata di label |
| still_bertag_lama, kotak_tag_khusus | pengecualian kotak tag "AI generated" |
| sisipan | ubahan rencana visual: wash_tambah, salin_peta, ganti_entri, salin_entri |
| perang | adegan perang dari manifest lama; hanya aktif bersama `khusus` |
| khusus | `ep2-baghdad` menyalakan `perang` (posisi pasukan dan labelnya masih di kode). Episode lain: hapus `khusus` dan `perang` |

Alias pihak, penguasa, nama Cliopatria, tahun berdiri, dan luas perkiraan:
`skill/03-raw-asset/environment/creator/support/wilayah/episode-*.json`.

Yang BELUM bisa diatur dari sini dan masih tertanam di kode: penyesuaian
posisi di `pakai_perang`, `PARTIES` lambang, dan data Rel Timeline
(`rel-timeline/creator/scripts/episode_data.py`).
