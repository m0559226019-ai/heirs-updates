import cv2,numpy as np
o=cv2.imread('/mnt/user-data/uploads/64cedb10-image.png'); a=cv2.imread('cut_isnet-anime.png',-1)[...,3]; b=cv2.imread('cut_isnet-general-use.png',-1)[...,3]
H,W=a.shape; m=np.full((H,W),cv2.GC_BGD,np.uint8); s=(a.astype(int)+b)//2
m[s>40]=cv2.GC_PR_BGD; m[s>150]=cv2.GC_PR_FGD; m[(a>235)&(b>235)]=cv2.GC_FGD
hsv=cv2.cvtColor(o,cv2.COLOR_BGR2HSV); cream=(hsv[...,1]<110)&(hsv[...,2]>150)&(s>40); m[cream]=cv2.GC_FGD
cv2.grabCut(o,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
f=((m==1)|(m==3)).astype(np.uint8); f=cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
n,l,st,_=cv2.connectedComponentsWithStats(f); f=(l==1+np.argmax(st[1:,4])).astype(np.uint8)*255
f=cv2.GaussianBlur(f,(3,3),0); cv2.imwrite('kin.png',np.dstack([o,f]))
w=f[...,None]/255.; cv2.imwrite('/tmp/kin.jpg',np.hstack([(o*w+255*(1-w)).astype(np.uint8),cv2.merge([a,a,a]),cv2.merge([b,b,b])])[::2,::2])
