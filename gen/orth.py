import sys,numpy as np,cv2
z=np.load(sys.argv[1]); V,C=z['V'],z['C']; s=float(sys.argv[3]); V=V*s; V[:,1]-=V[:,1].min(); im=[]
k=150
for a,b,d in((2,1,0),(0,1,2),(0,2,1)):
    W=int(5.4*k); H=int(5.0*k); I=np.full((H,W,3),235,np.uint8); o=np.argsort(V[:,d]); u=((V[o,a]+2.6)*k).astype(int); oy=0.2 if b==1 else 2.6; v=(H-1-(V[o,b]+oy)*k).astype(int); ok=(u>=0)&(u<W)&(v>=0)&(v<H); I[v[ok],u[ok]]=(C[o][ok][:,::-1]*255)
    for i in range(-5,6): q=int((i*.5+2.6)*k); cv2.line(I,(q,0),(q,H),(150,150,90) if i else (255,0,0),1); cv2.putText(I,f'{i*.5}',(q+2,12),0,.4,(0,0,0),1)
    for i in range(-5,11): q=int(H-1-(i*.5+oy)*k); cv2.line(I,(0,q),(W,q),(150,150,90),1); cv2.putText(I,f'{i*.5}',(2,q-2),0,.4,(0,0,0),1)
    im.append(I)
cv2.imwrite(sys.argv[2],np.hstack(im))
