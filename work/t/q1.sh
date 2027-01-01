export GDIR=/tmp/wwwtest KEEPGEO=1
for k in $(seq 0 11); do timeout 400 python3 solids.py $k 12 2>&1 | grep -v ^404 | tail -90 >> /tmp/qs.txt; done; echo DONE >> /tmp/qs.txt
