# Audit tumpang tindih repo lama (2026-12-25)

Repo lama `atlas-chronicle` (HEAD ter-push 6268ab1, 196 MB, 17 skill,
133 file .md) diaudit sebelum v2 dibuat. Duplikasi/konflik nyata:

1. **Aturan peta dua jalur bertabrakan.** Lima level terkunci
   (world/region 2000/tactical 1000/war 350/micro 20 + furniture
   border/inset/legend/banner) hidup di map-timeline (2.074 baris),
   story-and-shots (1.590 baris), atlas-chronicle-engine, video-qa —
   sementara produksi nyata berjalan jalur panel Vox yang melewati
   furniture itu. Audit piksel 2026-12-25: border sobekan 1/152 unit
   peta, inset 1/152, 0 dari render engine furniture terkunci.
   Keputusan Skipper 2026-12-25 menyelesaikan konflik: model Vox world
   map + permainan zoom, region/tactical dihapus diganti zoom level.
   Di repo lama kedua aturan masih tertulis aktif bersamaan.
2. **Rel Fullscreen diulang di 6 skill** (story-and-shots 6 sebutan,
   map-timeline 4, review_kontinuitas 3, script-forge, animasi-code-peta,
   atlas-chronicle-engine) tanpa satu rumah kanonik; berkas aturan lama
   bersembunyi di skills/map-timeline/, bukan docs/.
3. **Checklist tersebar:** docs/CHECKLIST-SERAH-TERIMA,
   CHECKLIST-DOKUMEN-PAKET, CHECKLIST-UPLOAD, plus checklist di dalam
   skill masing-masing; tidak ada satu daftar gabungan.
4. **Skill di luar jalur sekarang:** map-creator, rigging-castle-war,
   rigging-micro, rigging-naval, rigging-open-plain,
   rigging-open-plain-terrain, assembly-and-delivery,
   atlas-chronicle-engine, video-qa — 9 dari 17 skill tidak masuk v2.
5. **Engine tiga rumah:** atlas-chronicle-1204, atlas-chronicle-1258,
   rel-fullscreen-engine, plus thumbnail-engine dan ship-v4-terkunci;
   block_engine.py memuat hunk lama EDGE_AA yang tidak boleh ikut.
6. **Dokumen keputusan menumpuk:** KEPUTUSAN-DAN-PERTIMBANGAN,
   PANEL-DATA-SHEET-TERKUNCI, BRIEF-LANE-ANIMASI, antrean-kulik-animasi,
   arsip/ — riwayat bercampur aturan aktif.

Perlakuan v2: aturan per bahasan di `docs/aturan/`, satu
`docs/CHECKLIST-PRODUKSI.md`, 8 skill inti dengan penunjuk ke berkas bahasan,
engine jalur sekarang + warisan dinyatakan apa adanya. Riwayat dan arsip
tetap di repo lama, tidak disalin.
