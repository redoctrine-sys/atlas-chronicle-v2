# semua tes sejajar, tiap tes proses sendiri
cd $1; git ls-files | grep -E 'tests/(test_|run_)[^/]*\.py$' | xargs -P 6 -I{} sh -c 'o=$(echo {} | tr / _); if timeout 900 python3 {} >/tmp/log_$o 2>&1; then echo "PASS {}"; else echo "FAIL {}"; fi' _ x | sort > $2
