cd /home/claude/gen; while pgrep -f both.sh >/dev/null; do sleep 5; done
./venv/bin/python run.py drh.png drh 7 6 256 > drh.log 2>&1; ./venv/bin/python mesh.py drh_7_lat.pt drh7.ply 97 4 >> drh.log 2>&1
