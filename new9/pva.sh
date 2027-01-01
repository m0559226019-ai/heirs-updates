cd /home/claude/new9; python3 $1.py 2>&1 | tail -4; python3 -c "
import cv2
a=cv2.imread('/tmp/ha1.png');b=cv2.imread('/tmp/ha2.png');b=cv2.resize(b,(a.shape[1],int(b.shape[0]*a.shape[1]/b.shape[1])));cv2.imwrite('/tmp/ha.png',cv2.vconcat([a,b]))"
