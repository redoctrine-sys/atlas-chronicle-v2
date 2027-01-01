cd "<SCRATCH>/full"
for R in oxford:-1.26,51.75 palermo:13.35,38.11 akka:35.08,32.93 sale:-6.82,34.05; do
  W=${R%%:*}; P=${R#*:}
  for S in 120 64 40 24 12; do
    python -X utf8 skill/03-raw-asset/environment/creator/scripts/render_panel_dem.py --pusat=$P --span-deg $S --nama $W-span$S       --out skill/03-raw-asset/environment/result/base-map/20261230-$W-environment-base-map-panel-dem-span$S-uji.png       --tiles-dir "<SCRATCH>/blok6/tiles" --rivers-zip "<SCRATCH>/blok6/tar/ne_10m_rivers_lake_centerlines.zip" > "<SCRATCH>/blok6/panel-$W-$S.log" 2>&1
    echo "$W $S exit $?"
  done
done
