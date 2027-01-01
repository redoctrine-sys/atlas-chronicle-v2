# buka.sh <wilayah> : periksa nama lalu buka tar tile
M=/home/user/atlas-titipan/dari-muse/peta-mentah; T=/home/user/kerja/tile/semua; mkdir -p $T
for t in $M/$1-*.tar; do b=$(tar tf $t | grep -vE '^(\./)?([^/]+/)?([0-9]+/([0-9]+/([0-9]+\.png)?)?)?$' | head -3); [ -n "$b" ] && { echo "nama aneh: $b"; exit 1; }; tar xf $t -C $T --no-same-owner; done
sha256sum $M/$1-*.tar; ls $T | head; find $T -name "*.png" | wc -l
