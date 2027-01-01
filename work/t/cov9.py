# cover, icon: the new cast in front of the broken star
import numpy as np,cv2,sys
from cover import backdrop
def load(n): F=cv2.imread(f'/tmp/cut/{n}.png',-1).astype(np.float32)/255; F[...,3]=np.clip((F[...,3]-.13)/.82,0,1); return F
def put(B,F,cx,foot,h,tint=None,k=0.,dark=1.,rim=None,al=1.,flip=False):  # h: height of the whole cut-out on the picture; cx, foot: where the figure's middle and feet go
    a=F[...,3]>.5; ys,xs=np.where(a); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max(); s=h/(y1-y0); G=F[max(0,y0-30):,max(0,x0-60):x1+60]; G=G[:,::-1] if flip else G; pm=G.copy(); pm[...,:3]*=pm[...,3:]; G=cv2.resize(pm,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); A=np.clip(G[...,3:],0,1); C=G[...,:3]*dark
    if tint is not None: C=C*(1-k)+np.array(tint[::-1],np.float32)/255*A*k
    if rim is not None:  # light of the star along the edges
        e=np.clip(A[...,0]-cv2.GaussianBlur(np.roll(A[...,0],(int(5*s+3),0),(0,1)),(0,0),3*s+1),0,1)*A[...,0]; C=C+e[...,None]*np.array(rim[::-1],np.float32)/255*.9
    H,W=B.shape[:2]; x=int(cx-G.shape[1]/2); y=int(foot-(y1-max(0,y0-30))*s); X0,Y0=max(0,x),max(0,y); X1,Y1=min(W,x+G.shape[1]),min(H,y+G.shape[0]); g=(slice(Y0-y,Y1-y),slice(X0-x,X1-x)); A=A*al; B[Y0:Y1,X0:X1]=B[Y0:Y1,X0:X1]*(1-A[g])+C[g]*al
W,H=1920,1080; cx,cy,R=690,430,330
B=backdrop(W,H,cx,cy,R).astype(np.float32); B=B/255 if B.max()>2 else B; B=B[...,::-1].copy() if '--rgb' in sys.argv else B
put(B,load('kusuf_kusuf_st'),cx,1180,1240,(52,24,96),.62,.8,(190,120,255),.62)
put(B,load('sakhr_sakhr_st'),1215,1190,960,(70,30,80),.20,.85,(255,190,110)); put(B,load('ramad_ramad_menu') if 0 else load('ramad_menu'),250,1190,960,(70,40,120),.16,.88,(255,200,150))
put(B,load('nowara_nowara_st'),430,1235,985,(90,30,80),.08,.95,(255,200,120)); put(B,load('saqr_saqr_st'),1000,1245,1040,(90,30,60),.08,.95,(255,200,120))
put(B,load('shihab_shihab_st'),655,1400,1300,None,0,1.03,(255,225,160))
y,x=np.mgrid[0:H,0:W].astype(np.float32); f=np.clip((y-820)/260,0,1)[...,None]*.55; B=B*(1-f)+np.array([.10,.03,.07],np.float32)*f  # the ground falls into dusk
b=cv2.GaussianBlur(np.clip(B-.75,0,1),(0,0),18); B=np.clip(B+b*.6,0,1); I=(B*255).astype(np.uint8); cv2.imwrite('/tmp/cover.png',cv2.resize(I,(1600,900),interpolation=cv2.INTER_AREA)); cv2.imwrite('/home/claude/g9/pic/cover.webp',I,[cv2.IMWRITE_WEBP_QUALITY,86])
# icon
S=1000; J=backdrop(S,S,500,430,330,ridge=False).astype(np.float32)/255; F=load('shihab_rest'); A=F[...,3:]; C=F[...,:3]; q=cv2.resize(np.dstack([C*A,A]),(980,980),interpolation=cv2.INTER_AREA); X=cv2.copyMakeBorder(q,20,0,10,10,cv2.BORDER_CONSTANT); e=np.clip(X[...,3]-cv2.GaussianBlur(np.roll(X[...,3],7,0),(0,0),5),0,1)*X[...,3]; J=J*(1-X[...,3:])+X[...,:3]*1.04+e[...,None]*np.array([.63,.88,1],np.float32)*.8; J=np.clip(J+cv2.GaussianBlur(np.clip(J-.8,0,1),(0,0),14)*.4,0,1); cv2.imwrite('/tmp/icon.png',(J*255).astype(np.uint8))
cv2.imwrite('/home/claude/c1.png',np.hstack([cv2.resize(I,(1280,720),interpolation=cv2.INTER_AREA),cv2.resize((J*255).astype(np.uint8),(720,720))]))
