# contoh.sh <nama> [detik]
cd /home/user/kerja; ROOT=/home/user/atlas-chronicle-v2/skill; AM=$(ls $ROOT/03-raw-asset/*/result/MANIFEST.json | sed 's/^/--asset-manifest /' | tr '\n' ' ')
python3 contoh.py $1 plan-$1.json && python3 $ROOT/05-video-creator/motion/creator/scripts/plan_ke_beat.py --shot-plan plan-$1.json $AM --mode uji --out beat-$1.json 2>&1 | grep -E "DITOLAK|FAIL|plan_ke" ; python3 frame.py beat-$1.json B5-03 contoh-$1.jpg . ${2:-4.6} 2>&1 | tail -4
