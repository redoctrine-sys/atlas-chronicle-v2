# panel.sh <wilayah> <lon,lat>   : 5 panel ke repo + MANIFEST
cd /home/user/atlas-chronicle-v2; w=$1; p=$2; L=/home/user/kerja/log; mkdir -p $L
satu() { a=$(date +%s); python3 skill/03-raw-asset/environment/creator/scripts/render_panel_dem.py --pusat=$p --span-deg $1 --nama $w-span$1-uji --out skill/03-raw-asset/environment/result/base-map/20261229-$w-environment-base-map-panel-dem-span$1-uji.png --tiles-dir ../peta-mentah/tile --rivers-zip ../peta-mentah/ne_10m_rivers_lake_centerlines.zip --garis-kaspia -26 --masuk-manifest --siapa "Claude (sesi cloud); tile diunduh Muse (atlas-titipan dari-muse)" --diminta "\"Boleh semua\" (Skipper 2026-12-29 16:19 WIB)" --diperiksa "Claude 2026-12-29: gambarnya dilihat; cara buatnya dibandingkan dengan panel Baghdad 24 derajat (lihat CHANGELOG 6.45.0). Belum dilihat Skipper" > $L/$w-$1 2>&1; r=$?; [ $r = 0 ] && echo "$w $1 ok $(( $(date +%s)-a ))s" || { echo "$w $1 GAGAL"; tail -n2 $L/$w-$1; }; }
export -f satu; export w p L
satu 120
