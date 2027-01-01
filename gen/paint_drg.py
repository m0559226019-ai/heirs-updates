from paint3 import *
ns=load('col_drg.py'); cam=np.load('cam_drg.npy'); m=trimesh.load('drg7.ply',process=False); V=np.array(m.vertices,float); F=np.array(m.faces); N=np.array(m.vertex_normals); img,al=bleed(ns['a']); ok,U=seen(ns,cam,V,N,al); D=smoother(F,len(V)); conf=ok.astype(float)
for _ in range(40): conf=.5*conf+.5*(D@conf)
conf=np.clip((conf-.25)/.45,0,1); hair,h=hairness(m,V,F,D,ball=.050)
for _ in range(8): hair=.5*hair+.5*(D@hair)
hand=((V[:,0]<-.66)&(V[:,1]>-.30)&(V[:,1]<.12)&(V[:,2]>.40))|((V[:,0]>.02)&(V[:,0]<.50)&(V[:,1]>-.72)&(V[:,1]<-.28)&(V[:,2]>.46)); claw=np.clip(hair*2-.7,0,1)*hand; hair=np.where(hand,0,hair); wide=hair.copy()
for _ in range(230): wide=.2*wide+.8*(D@wide)
hair=np.maximum(hair,np.clip(wide*3.6-.45,0,1))
X=V.copy(); free=(1-conf)[:,None]*np.clip(hair*1.6,0,1)[:,None]
for _ in range(30): X=X+(D@X-X)*.55*free
for _ in range(4): X=X+(D@X-X)*.4*(1-conf)[:,None]
M=trimesh.Trimesh(X,F,process=False); N=np.array(M.vertex_normals); up=np.clip(N[:,1]*.5+.5,0,1)[:,None]; c=lambda *a:np.array(a)/255
# pale scales in rows along the unseen side of the body
q=X*46; row=np.abs(np.sin(q[:,0]*.55+q[:,2]*.35)*np.sin(q[:,1]*.62+q[:,0]*.2)); body=c(196,182,196)+(c(244,236,232)-c(196,182,196))*(.3+.7*up); body=body*(1-.10*np.clip(1-row*5,0,1))[:,None]
root=np.clip(h/.09,0,1)[:,None]; gold=c(222,158,74)+(c(255,226,132)-c(222,158,74))*np.clip(root*1.3,0,1); col=body*(1-hair[:,None])+gold*hair[:,None]
col=col*(1-claw[:,None])+c(38,34,44)*claw[:,None]; C=look(img,U)*conf[:,None]+col*(1-conf[:,None]); C=np.clip(C,0,1); C=C.mean(1,keepdims=True)*.14+C*.86; C=C**.66; np.savez('d8.npz',V=X,F=F,C=C,N=N,hair=hair,conf=conf); sheet(X,F,C,N,'/tmp/d8.png',w=560,h=560); print(len(V),ok.mean())
