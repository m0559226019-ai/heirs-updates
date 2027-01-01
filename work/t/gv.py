import sys,cv,math
rows=[]
for sp,y0 in ((2,0),(7.5,0),(13,0)): rows.append([['shihab','rest',0,i*1.3-4.55,math.pi/2,0,0,sp,i/8*6.2832] for i in range(8)])
jobs=[(f'/tmp/g{i}.png',1800,420,l,[[0,1.0,9.5,0,.85,0,25]]) for i,l in enumerate(rows)]
def clip(n,ts,yaw=1.2): return [['shihab',n,t,i*1.3-4.55,yaw,0,0,0,None] for i,t in enumerate(ts)]
jobs+=[(f'/tmp/g{3+i}.png',1800,420,clip(*a),[[0,1.0,9.5,0,.85,0,25]]) for i,a in enumerate([('jump',[0,.12,.25,.4,.55,.7,.9,1.1]),('dodgeB',[0,.06,.12,.18,.24,.3,.36,.42]),('knee',[0,.06,.12,.18,.24,.3,.36,.42]),('shihab_a1',[0,.05,.09,.115,.165,.24,.32,.44])])]
cv.shoot(jobs)
import cv2;cv2.imwrite('/home/claude/v1.png',cv2.vconcat([cv2.imread(f'/tmp/g{i}.png') for i in range(7)]))
