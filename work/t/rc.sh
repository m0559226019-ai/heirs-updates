cd /home/claude/work/t; GDIR=/tmp/con timeout 280 python3 con.py 123 2>&1 | grep -v ^404 | cut -c1-900; python3 -c "
import cv2
cv2.imwrite('/home/claude/work/t/conall.png',cv2.vconcat([cv2.resize(cv2.imread(f'/home/claude/work/t/con{k}.png'),(960,540),interpolation=cv2.INTER_AREA) for k in '123']))"
