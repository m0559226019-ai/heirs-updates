import cv2,numpy as np
R='/home/claude/apk/res/';I=cv2.imread('/tmp/icon.png')
cv2.imwrite(R+'drawable-nodpi/ic_bg.png',cv2.resize(I,(432,432),interpolation=cv2.INTER_AREA))
S=1000;m=np.zeros((S,S),np.uint8);r=220;cv2.rectangle(m,(r,8),(S-r,S-8),255,-1);cv2.rectangle(m,(8,r),(S-8,S-r),255,-1);[cv2.circle(m,(x,y),r-8,255,-1,cv2.LINE_AA) for x in(r,S-r) for y in(r,S-r)]
Z=cv2.resize(I[10:890,60:940],(S,S));cv2.imwrite(R+'mipmap-xxxhdpi/ic_launcher.png',cv2.resize(np.dstack([Z,m]),(192,192),interpolation=cv2.INTER_AREA))
# cover: cov9.py
c=np.zeros((432,432),np.uint8);cv2.circle(c,(216,216),144,255,-1,cv2.LINE_AA);b=cv2.resize(I,(432,432),interpolation=cv2.INTER_AREA)
cv2.imwrite('/tmp/ip.png',np.hstack([np.where(c[...,None]>0,b,255)[60:372,60:372],cv2.resize(Z,(312,312),interpolation=cv2.INTER_AREA)]+[cv2.resize(cv2.imread(f'/home/claude/g9/pic/{n}.webp'),(280,312)) for n in('shihab','mirror')]))
