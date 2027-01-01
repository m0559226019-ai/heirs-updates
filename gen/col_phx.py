"""first colour: lay the drawing on the front of the sculpt, find the camera by matching outlines"""
import sys,numpy as np,cv2,trimesh; from scipy.optimize import minimize; from scipy.spatial import cKDTree
m=trimesh.load('phx7.ply',process=False); V=np.array(m.vertices,float); F=np.array(m.faces); a=cv2.imread('phx2.png',-1); al=a[...,3]>128; H,W=al.shape; S=4; am=cv2.resize(al.astype(np.uint8),(W//S,H//S),interpolation=cv2.INTER_AREA)>0
rng=np.random.default_rng(0); P=V[rng.choice(len(V),60000,False)]
def proj(V,q):
    y,p,r,s,cx,cy,k=q; cy_,sy=np.cos(y),np.sin(y); X=V[:,0]*cy_-V[:,2]*sy; Z=V[:,0]*sy+V[:,2]*cy_; Y=V[:,1]*np.cos(p)-Z*np.sin(p); Z=V[:,1]*np.sin(p)+Z*np.cos(p); X,Y=X*np.cos(r)-Y*np.sin(r),X*np.sin(r)+Y*np.cos(r); w=1/(1-k*Z); return np.stack([cx+s*X*w,cy-s*Y*w],1),Z
def cost(q):
    U,_=proj(P,q); u=np.round(U/S).astype(int); ok=(u[:,0]>=0)&(u[:,0]<W//S)&(u[:,1]>=0)&(u[:,1]<H//S); M=np.zeros_like(am,np.uint8); M[u[ok,1],u[ok,0]]=1; M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))>0; return 1-(M&am).sum()/((M|am).sum()+1e-9)+(~ok).mean()
ys,xs=np.nonzero(al); best=(9,None)
for y in np.linspace(-.9,.9,13):
  for p in (-.15,0,.15):
    q=np.array([y,p,0,(ys.max()-ys.min())/2.0,(xs.max()+xs.min())/2,(ys.max()+ys.min())/2,.1]); c=cost(q)
    if c<best[0]: best=(c,q)
print('start',best)
q=best[1]
for it in range(3): r=minimize(cost,q,method='Nelder-Mead',options=dict(initial_simplex=q+np.vstack([np.zeros(7),np.diag([.12,.08,.04,40,20,20,.08])/(it+1)]),maxiter=350)); q=r.x
print('fit',r.fun,q.round(3)); np.save('cam_phx.npy',q)
