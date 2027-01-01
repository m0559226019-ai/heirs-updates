import sys,numpy as np,cv2,trimesh; sys.path.insert(0,'/home/claude/titan'); import view
from scipy import ndimage as ND, sparse as sp
from scipy.spatial import cKDTree
m=trimesh.load('k7.ply',process=False); V=np.array(m.vertices,float); F=np.array(m.faces); z=np.load('k7c.npz'); C=z['C'].copy(); ok=z['ok']; n=len(V)
# what is hair: whatever vanishes when the shape is rubbed down with a ball
g=.0125; lo=V.min(0)-.1; d=np.ceil((V.max(0)+.1-lo)/g).astype(int); vox=m.voxelized(g).fill(); P=np.round((vox.points-lo)/g).astype(int); S=np.zeros(d+1,bool); S[tuple(P.T)]=1
di=ND.distance_transform_edt(S)*g; core=di>.040; do=ND.distance_transform_edt(~core)*g-.040; h=ND.map_coordinates(do,((V-lo)/g).T,order=1); 
E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); A=sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),(n,n)).tocsr(); A=((A+A.T)>0).astype(float); D=sp.diags(1/np.maximum(1,np.asarray(A.sum(1)).ravel()))@A
def sm(x,k):
    for _ in range(k): x=.5*x+.5*(D@x)
    return x
hair=np.clip((sm(h,6)-.004)/.014,0,1); hair=sm(hair,8)
# trust in the drawing fades away from what it shows
conf=sm(ok.astype(float),40); conf=np.clip((conf-.25)/.45,0,1)
# the unseen hair is calmer: its ragged little spikes melt into locks
free=(1-conf)[:,None]*np.clip(hair*1.6,0,1)[:,None]; X=V.copy()
for _ in range(26): X=X+(D@X-X)*.55*free
for _ in range(3): X=X+(D@X-X)*.4*(1-conf)[:,None]
M=trimesh.Trimesh(X,F,process=False); N=np.array(M.vertex_normals)
y=X[:,1]; root=np.clip(h/.07,0,1)
red,deep,cream,warm,gold=[np.array(c)/255 for c in((188,24,30),(122,12,24),(248,232,196),(232,178,118),(238,172,62))]
up=np.clip(N[:,1]*.5+.5,0,1)[:,None]; body=deep+(red-deep)*(.35+.65*up); loc=warm+(cream-warm)*np.clip(root*1.35,0,1)[:,None]; col=body*(1-hair[:,None])+loc*hair[:,None]
edge=np.clip(1-np.abs(hair-.42)/.20,0,1)[:,None]; col=col*(1-edge*.75)+gold*edge*.75
claw=((y<-.965)&(hair<.6))[:,None]; col=np.where(claw&(~ok[:,None]),np.array((34,26,32))/255,col)
C=C*conf[:,None]+col*(1-conf[:,None]); s=C.max(1,keepdims=True)-C.min(1,keepdims=True); C=np.clip(C.mean(1,keepdims=True)+(C-C.mean(1,keepdims=True))*1.10,0,1)
np.savez('k8.npz',V=X,F=F,C=C,N=N,hair=hair,conf=conf); im=[]; W=X-(X.max(0)+X.min(0))/2
for a,pt in[(-.05,0),(.6,.05),(1.57,.05),(2.6,.2)]:
    e=5.4*np.array([np.sin(a)*np.cos(pt),np.sin(pt),np.cos(a)*np.cos(pt)]); im.append(view.look(W,F,tuple(e),(0,0,0),560,680,24,col=C**2.2,N=N,ao=8))
cv2.imwrite('/tmp/k8.png',np.vstack([np.hstack(im[:2]),np.hstack(im[2:])]))
