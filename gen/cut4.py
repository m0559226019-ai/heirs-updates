import cv2,numpy as np
o=cv2.imread('drg_o.png'); print(o.shape); a=cv2.imread('drg.png',-1); k=a[60:-60,60:-60,3].copy()
sx=o.shape[1]/1199
for p in ([(108,652),(138,648),(130,690),(141,750),(112,714),(102,680)],[(170,655),(204,658),(195,700),(205,764),(178,724),(166,690)],[(238,676),(267,678),(264,715),(268,763),(247,732),(237,700)],[(772,902),(799,910),(780,945),(769,1008),(752,965),(755,928)],[(826,926),(858,930),(852,975),(813,1027),(821,985),(820,955)],[(886,930),(912,942),(910,985),(868,1029),(884,985)]):
    cv2.fillPoly(k,[(np.array(p)*sx).astype(int)],255)
H,W=k.shape
# flame shaped ends where the picture frame cut the mane and the coil
top=np.zeros_like(k); x=np.arange(W); hgt=(26+22*np.abs(np.sin(x*.055))*1+((x-600)/300.)**2*26); 
for i in range(W): top[:int(max(0,hgt[i])),i]=1
k[top>0]=0
y=np.arange(H); e=(W-6-16*np.abs(np.sin(y*.03))).astype(int)
for j in range(H): k[j,e[j]:]=0
c,l,s,_=cv2.connectedComponentsWithStats((k>0).astype(np.uint8)); k=np.where(l==1+s[1:,4].argmax(),255,0).astype(np.uint8)
cv2.imwrite('drg2.png',cv2.copyMakeBorder(np.dstack([o,k]),70,70,70,70,cv2.BORDER_CONSTANT,value=(0,0,0,0)))
# phoenix
c=cv2.imread('phx.png',-1); H,W=c.shape[:2]; h=cv2.cvtColor(c[...,:3],cv2.COLOR_BGR2HSV).astype(int); yy,xx=np.mgrid[0:H,0:W]; A=c[...,3]
fire=(h[...,0]>5)&(h[...,0]<40)&(h[...,1]>95)&(h[...,2]>190)&(yy>H*.6); fire=cv2.dilate(fire.astype(np.uint8),np.ones((9,9)))>0; A[fire]=0
bolt=((h[...,0]>128)&(h[...,0]<163)&(h[...,2]>225))&(yy<H*.55)&(abs(xx-(900+325))>190); bolt=(cv2.dilate(bolt.astype(np.uint8),np.ones((11,11)))*255); 
from scipy.ndimage import distance_transform_edt as edt
bad=(bolt>0)|(cv2.erode((A>0).astype(np.uint8),np.ones((5,5)))==0); ii=edt(bad,return_indices=True)[1]; fill=c[...,:3][ii[0],ii[1]]; fill=np.where(bad[...,None],cv2.GaussianBlur(fill,(0,0),2),c[...,:3]); keep=(abs(xx-1225)<190)|(yy>H*.55); rgb=np.where((bolt>0)[...,None]&~keep[...,None],fill,c[...,:3]); rgb0=(rgb,7,0)
q=H/760; x0=int(895*q*0); A[(yy>600*q)&(xx<(1246-895)*q)]=0; A[(yy>608*q)&(xx>(1400-895)*q)&(xx<(1445-895)*q)&(h[...,1]<120)]=0; m=A>0; xs=np.where(m.any(0))[0]; L,Rr=xs[0],xs[-1]
for j in range(H):  # feather tips: saw edge in place of the straight cut
    f=((j*.0135)%1); cut=int(8+95*f**1.3); 
    if j<H*.55: A[j,:L+cut]=0; A[j,Rr-cut:]=0
n,l,s,_=cv2.connectedComponentsWithStats((A>0).astype(np.uint8)); A[:]=np.where(l==1+s[1:,4].argmax(),255,0)
c=np.dstack([rgb,A]); cv2.imwrite('phx2.png',c)
g=[]
for n in('drg2','phx2'):
    i=cv2.imread(n+'.png',-1); al=i[...,3:]/255; v=(i[...,:3]*al+np.array([90,160,90])*(1-al)).astype(np.uint8); g.append(cv2.resize(v,(int(v.shape[1]*760/v.shape[0]),760)))
cv2.imwrite('/tmp/cut3.jpg',np.hstack(g))
