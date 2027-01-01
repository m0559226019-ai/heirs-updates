import cv2,numpy as np
def gc(n,hi,lo,bgf):
    o=cv2.imread(n+'_o.png'); A=np.load(n+'_m.npz')['A']; h=cv2.cvtColor(o,cv2.COLOR_BGR2HSV).astype(int)
    m=np.full(A.shape,cv2.GC_PR_FGD,np.uint8); m[A<hi]=cv2.GC_PR_BGD; m[A<lo]=cv2.GC_BGD; m[bgf(o.astype(int),h)]=cv2.GC_BGD
    e=cv2.erode((A>250).astype(np.uint8),np.ones((15,15)))>0; m[e&(m!=cv2.GC_BGD)]=cv2.GC_FGD
    cv2.grabCut(o,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK); k=((m==1)|(m==3)).astype(np.uint8)
    k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((3,3))); c,l,s,_=cv2.connectedComponentsWithStats(k); k=(l==1+s[1:,4].argmax()).astype(np.uint8)
    c,l,s,_=cv2.connectedComponentsWithStats(1-k)
    for i in range(1,c):
        if s[i,4]<500: k[l==i]=1
    return o,k
# dragon: night sky is dark blue, clouds are lilac
o,k=gc('drg',200,60,lambda o,h:((h[...,0]>105)&(h[...,0]<150)&(h[...,1]>38)&(h[...,2]<175)))
k[1225:]=0; a=np.dstack([o,k*255]); cv2.imwrite('drg.png',cv2.copyMakeBorder(a,60,60,60,60,cv2.BORDER_CONSTANT,value=(0,0,0,0)))
# phoenix: all blue, cyan and white-violet lightning goes
o,k=gc('phx',235,120,lambda o,h:((h[...,0]>88)&(h[...,0]<134)&(h[...,1]>60)))
a=np.dstack([o,k*255]); H,W=k.shape; cx=325  # body axis; the right wing is whole, mirror it for the left
w=a[:,440:].copy(); wy=720; w[wy:]=0; L=cv2.flip(w,1); pad=900; c=np.zeros((H+120,pad+W+40,4),np.uint8); b=a.copy(); b[330:830,:195]=0
x1=pad+2*cx-440; c[60:60+H,x1-L.shape[1]:x1]=L; r=c[60:60+H,pad:pad+W]; s=b[...,3]>0; r[s]=b[s]; cv2.imwrite('phx.png',c)
g=[]
for n in('drg','phx'):
    i=cv2.imread(n+'.png',-1); al=i[...,3:]/255; v=(i[...,:3]*al+np.array([90,160,90])*(1-al)).astype(np.uint8); g.append(cv2.resize(v,(int(v.shape[1]*760/v.shape[0]),760)))
cv2.imwrite('/tmp/cut3.jpg',np.hstack(g))
