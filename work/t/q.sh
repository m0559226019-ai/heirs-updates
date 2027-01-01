export GDIR=/tmp/wwwtest
for r in "200 225" "225 250" "250 275" "275 300" "300 320" "320 341"; do timeout 280 python3 talks.py $r 2>&1 | grep -v "^404\|inside wall"|cut -c1-300|tail -22 >> /tmp/qt.txt; done
for k in $(seq 0 23); do timeout 280 python3 solids.py $k 24 2>&1 | grep -v ^404 | tail -80 >> /tmp/qs.txt; done; echo DONE >> /tmp/qs.txt
