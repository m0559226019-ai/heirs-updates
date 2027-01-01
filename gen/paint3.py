import sys,numpy as np,cv2,trimesh; sys.path.insert(0,'/home/claude/titan'); import view
from scipy import ndimage as ND, sparse as sp; from scipy.spatial import cKDTree
def load(col): src=open(col).read(); ns={}; exec(src[:src.index('def cost')],ns); return ns
def smoother(F,n): E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); A=sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),(n,n)).tocsr(); A=((A+A.T)>0).astype(float); return sp.diags(1/np.maximum(1,np.asarray(A.sum(1)).ravel()))@A
def bleed(a,k=5): al=(a[...,3]>200).astype(np.uint8); er=cv2.erode(al,np.ones((k,k))); j=ND.distance_transform_edt(er==0,return_indices=True)[1]; return a[...,:3][j[0],j[1]],al
def look(img,U): return np.clip(np.vstack([cv2.remap(img,U[i:i+30000,0].astype(np.float32)[:,None],U[i:i+30000,1].astype(np.float32)[:,None],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)[:,0] for i in range(0,len(U),30000)])[:,::-1].astype(float)/255,0,1)
def seen(ns,cam,V,N,al,slack=.035,face=.22):
    U,Z=ns['proj'](V,cam); H,W=al.shape; u=np.clip(np.round(U/2).astype(int),0,[W//2,H//2]); D=np.full((H//2+2,W//2+2),-9.,np.float32); np.maximum.at(D,(u[:,1],u[:,0]),Z.astype(np.float32)); D=cv2.dilate(D,np.ones((5,5))); px=np.clip(np.round(U).astype(int),0,[W-1,H-1]); nz=ns['proj'](N,[cam[0],cam[1],cam[2],1,0,0,0])[1]; e=cv2.erode(al,np.ones((7,7)))>0; return (Z>D[u[:,1],u[:,0]]-slack)&(nz>face)&e[px[:,1],px[:,0]],U
def hairness(m,V,F,D,g=.0125,ball=.040,lo_=.004,w=.014):
    lo=V.min(0)-.1; d=np.ceil((V.max(0)+.1-lo)/g).astype(int); P=np.round((m.voxelized(g).fill().points-lo)/g).astype(int); S=np.zeros(d+1,bool); S[tuple(P.T)]=1; core=ND.distance_transform_edt(S)*g>ball; h=ND.map_coordinates(ND.distance_transform_edt(~core)*g-ball,((V-lo)/g).T,order=1); x=h.copy()
    for _ in range(6): x=.5*x+.5*(D@x)
    return np.clip((x-lo_)/w,0,1),h
def sheet(V,F,C,N,out,views=((-.05,0),(.6,.05),(1.57,.05),(2.6,.2)),w=640,h=640,dist=5.4,fov=24):
    W=V-(V.max(0)+V.min(0))/2; im=[view.look(W,F,tuple(dist*np.array([np.sin(a)*np.cos(p),np.sin(p),np.cos(a)*np.cos(p)])),(0,0,0),w,h,fov,col=np.clip(C,0,1)**2.2,N=N,ao=8) for a,p in views]; cv2.imwrite(out,np.vstack([np.hstack(im[:2]),np.hstack(im[2:])]))
