import cv2,sys,numpy as np
T=[cv2.imread(f'/tmp/c9_{n}.png') for n in sys.argv[1:]]; w=max(t.shape[1] for t in T); T=[cv2.copyMakeBorder(t,0,0,0,w-t.shape[1],cv2.BORDER_CONSTANT) for t in T]
if len(T)%2: T.append(T[0]*0)
cv2.imwrite('/home/claude/c2.png',cv2.resize(np.vstack([np.hstack(T[i:i+2]) for i in range(0,len(T),2)]),None,fx=.72,fy=.72,interpolation=cv2.INTER_AREA))
