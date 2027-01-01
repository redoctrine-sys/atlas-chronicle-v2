cd <SCRATCH>/full
rm -f skill/04-shot-plan/story-and-shots/result/shot-manifest/20261230-*blok06*
python -X utf8 ../blok6/buat_plan.py || exit 1
PL=$(ls skill/04-shot-plan/story-and-shots/result/shot-manifest/20261230-*blok06*)
python -X utf8 skill/04-shot-plan/story-and-shots/creator/scripts/isi_field_shotplan.py $PL --waktu-subtitle ../blok6/vo/vo-manifest-blok06.json --tulis | tail -1
python -X utf8 ../blok6/ujung_kartu.py $PL ../blok6/vo/vo-manifest-blok06.json
python -X utf8 skill/05-video-creator/motion/creator/scripts/render_blok.py --naskah skill/01-script/script-forge/result/20261229-baghdad-script-forge-script-v2.11.0.md --vo-dir ../blok6/rekaman --kerja ../blok6/kerja --blok 6 --cek 2>&1 | grep -v '^$' | cut -c1-280
