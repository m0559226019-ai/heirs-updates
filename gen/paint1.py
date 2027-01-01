import sys,numpy as np,cv2,trimesh; sys.path.insert(0,'/home/claude/titan'); import view
from scipy.spatial import cKDTree
from trimesh.ray.ray_pyembree import RayMeshIntersector
import importlib.util
src=open('col.py').read(); exec(src[:src.index('def cost')].replace("rng=","rng=")); q=np.load('cam.npy')
m=trimesh.Trimesh(V,F,process=False); N=np.array(m.vertex_normals); U,Z=proj(V,q)
# who is seen: a depth picture from that eye
R=2; D=np.full((H//R+2,W//R+2),-9.); u=np.clip(np.round(U/R).astype(int),0,[W//R,H//R]); np.maximum.at(D,(u[:,1],u[:,0]),Z); D=cv2.dilate(D.astype(np.float32),np.ones((5,5))); vis=Z>D[u[:,1],u[:,0]]-.035
e=np.load('cam.npy'); d=np.array([0,0,1.]); Ry=lambda V:proj(V,[e[0],e[1],e[2],1,0,0,0])[1]; nz=Ry(N); px=np.clip(np.round(U).astype(int),0,[W-1,H-1]); er=cv2.erode(al.astype(np.uint8),np.ones((7,7)))>0; ok=vis&(nz>.22)&er[px[:,1],px[:,0]]
rgb=a[...,2::-1].astype(float)/255; C=rgb[px[:,1],px[:,0]]; print('seen',ok.mean())
# the rest takes its colour from the same spot on the other side of the body, or the nearest place that faces the same way
E=np.hstack([V,N*.10]); t=cKDTree(E[ok]); Vm=E*[-1,1,1,-1,1,1]; d1,i1=t.query(E[~ok],k=6,workers=-1); d2,i2=t.query(Vm[~ok],k=6,workers=-1); Co=C[ok]; w1=1/(d1**2+1e-4); w2=1/((d2+.01)**2+1e-4)
c1=(Co[i1]*w1[...,None]).sum(1)/w1.sum(1)[:,None]; c2=(Co[i2]*w2[...,None]).sum(1)/w2.sum(1)[:,None]; k=(d2.min(1)+.01<d1.min(1))[:,None]; C[~ok]=np.where(k,c2,c1)
np.savez('k7c.npz',C=C,ok=ok)
im=[]
for p in [(-.1,.05),(.55,.05),(1.57,.05),(2.6,.15)]: pass
import inspect; print(inspect.signature(view.look))
V2=V-(V.max(0)+V.min(0))/2
for y,pt in [(-.05,0),(.6,.05),(1.57,.05),(2.6,.2)]: eye=5.4*np.array([np.sin(y)*np.cos(pt),np.sin(pt),np.cos(y)*np.cos(pt)]); im.append(view.look(V2,F,tuple(eye),(0,0,0),560,680,24,col=np.clip(C,0,1)**2.2,N=N,ao=8))
cv2.imwrite('/tmp/k7c.png',np.vstack([np.hstack(im[:2]),np.hstack(im[2:])]))
