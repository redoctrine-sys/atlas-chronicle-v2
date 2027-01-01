B=<SCRATCH>/blok6
cd <SCRATCH>/full
echo "render_panel_dem.py, perintah di blok6/panel.sh, tile dari atlas-titipan dari-muse/peta-mentah" > $B/cara-panel.txt
for f in skill/03-raw-asset/environment/result/base-map/20261230-*.png; do
  python -X utf8 skill/03-raw-asset/asset_manifest.py --daftar $f --manifest skill/03-raw-asset/environment/result/MANIFEST.json \
    --siapa "Claude Sonnet" --diminta "render uji blok 6 (Skipper: Oke)" --alat "render_panel_dem.py, OpenCV 5.0.0" \
    --cara-berkas $B/cara-panel.txt --diperiksa "belum dilihat saat didaftar" --source "AWS Terrain Tiles Terrarium; Natural Earth" \
    --licence "Terrarium per-constituent; Natural Earth PD" --status "test — UJI panel Eropa blok 6, belum vonis"
done
