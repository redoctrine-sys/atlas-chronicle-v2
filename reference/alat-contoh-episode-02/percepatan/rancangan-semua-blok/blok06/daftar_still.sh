# daftar 3 gambar baru ke MANIFEST still (clone lokal saja, tidak didorong)
B=<SCRATCH>/blok6
cd <SCRATCH>/full
D=skill/03-raw-asset/still/result/scene-still
G=$B/titipan-main/dari-muse/gambar-v2.11/blok06
cp $G/b6-04-utusan-paus-mahkota-sisilia-UJI.png $D/20261230-baghdad-still-episode-1258-b6-04-utusan-paus-UJI.png
cp $G/b6-09a-pemanah-muslim-italia-UJI.png $D/20261230-baghdad-still-episode-1258-b6-09a-pemanah-UJI.png
cp $G/b6-14-galangan-seville-UJI.png $D/20261230-baghdad-still-episode-1258-b6-14-galangan-UJI.png
echo "prompt: lihat dari-muse/gambar-v2.11/blok06/MANIFEST-BLOK06.json di atlas-titipan main" > $B/cara.txt
for f in $D/20261230-baghdad-still-episode-1258-b6-*; do
  python -X utf8 skill/03-raw-asset/asset_manifest.py --daftar $f --manifest skill/03-raw-asset/still/result/MANIFEST.json \
    --siapa "Muse (gambar); Claude Sonnet (daftar)" --diminta "render uji blok 6 (Skipper: Oke)" \
    --alat "Muse image gen, model lihat MANIFEST-BLOK06.json" --cara-berkas $B/cara.txt \
    --diperiksa "Claude: dilihat di sesi audit gambar titipan 27a7043" --source "atlas-titipan main" \
    --licence "AI generated (project)" --status "UJI: menunggu vonis Skipper" --gambar-ai
done
