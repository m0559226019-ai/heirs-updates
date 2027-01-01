from paint3 import *
ns=load('col_phx.py'); cam=np.load('cam_phx.npy'); m=trimesh.load('phx7.ply',process=False); V=np.array(m.vertices,float); F=np.array(m.faces); N=np.array(m.vertex_normals); img,al=bleed(ns['a']); ok,U=seen(ns,cam,V,N,al); D=smoother(F,len(V)); conf=ok.astype(float)
for _ in range(25): conf=.5*conf+.5*(D@conf)
conf=np.clip((conf-.25)/.45,0,1); C=look(img,U)   # a wing looks the same from behind: the drawing goes right through it
r,g,b=C.T; x0=np.median(V[(V[:,1]>.5)&(np.abs(V[:,0])<.3),0]); near=(np.abs(V[:,0]-x0)<.3)&(V[:,1]>.1)&(V[:,2]<.06)
yel=np.clip((np.minimum(r,g)-b-.12)*6,0,1)*near*(1-conf); gry=np.clip((.20-(C.max(1)-C.min(1)))*9,0,1)*np.clip((C.mean(1)-.5)*6,0,1)*(1-.0*conf)*((V[:,1]<-.1)|near)
for w,c in((yel,(.80,.16,.30)),(gry,(.90,.42,.58))):
    for _ in range(4): w=.5*w+.5*(D@w)
    w=np.clip(w*1.6,0,1)[:,None]; C=C*(1-w)+np.array(c)*w
dk=(C.mean(1)<.16)&near&(conf<.5); C[dk]=(.55,.10,.24)
# calm the lumps of the unseen side
X=V.copy()
for _ in range(14): X=X+(D@X-X)*.45*(1-conf)[:,None]
np.savez('p8.npz',V=X,F=F,C=C,N=N,hair=np.clip((np.abs(V[:,0])-.25)*4,0,1)*0,conf=np.ones(len(V))); M=trimesh.Trimesh(X,F,process=False); sheet(X,F,C,np.array(M.vertex_normals),'/tmp/p8.png'); print(len(V),ok.mean())
