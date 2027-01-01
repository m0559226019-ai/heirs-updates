cd /home/claude/gen
./venv/bin/python run.py drg2.png drg 7 6 256 > drg.log 2>&1; ls drg_7_lat.pt && ./venv/bin/python mesh.py drg_7_lat.pt drg7.ply 97 4 >> drg.log 2>&1
./venv/bin/python run.py phx2.png phx 7 6 256 > phx.log 2>&1; ls phx_7_lat.pt && ./venv/bin/python mesh.py phx_7_lat.pt phx7.ply 97 4 >> phx.log 2>&1
