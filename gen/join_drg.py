from paint3 import *
nb=load('col_drg.py'); nh=load('col_drh.py'); cb,ch=np.load('cam_drg.npy'),np.load('cam_drh.npy'); b=np.load('d8.npz'); m=trimesh.load('drh7.ply',process=False); V=np.array(m.vertices,float); F=np.array(m.faces); N=np.array(m.vertex_normals); img,al=bleed(nh['a']); ok,U=seen(nh,ch,V,N,al); D=smoother(F,len(V)); conf=ok.astype(float)
for _ in range(30): conf=.5*conf+.5*(D@conf)
conf=np.clip((conf-.25)/.45,0,1); c=lambda *a:np.array(a)/255; up=np.clip(N[:,1]*.5+.5,0,1)[:,None]; X=V.copy()
for _ in range(10): X=X+(D@X-X)*.45*(1-conf)[:,None]
# behind the face everything is mane, except the neck in the middle
back=np.clip((.30-V[:,2])*0+1,0,1)[:,None]; gold=c(222,158,74)+(c(255,226,132)-c(222,158,74))*(.35+.65*up); skin=c(226,214,220); nk=(np.clip(1-np.hypot(V[:,0]-.02,(V[:,2]-.1)*.8)/.30,0,1)*(V[:,1]<-.25))[:,None]; nk=np.clip(nk*3,0,1); col=gold*(1-nk)+skin*nk
lift=lambda C:(lambda q:(q.mean(1,keepdims=True)*.14+q*.86)**.66)(np.clip(C,0,1)); C=lift(look(img,U)*conf[:,None]+col*(1-conf[:,None]))
# the head to the body: same picture, so the same sizes; the nose goes where the old nose was
k=(ch[3]/2.4)/cb[3]; R=lambda q:(lambda y,p:np.array([[np.cos(y),0,-np.sin(y)],[-np.sin(y)*np.sin(p),np.cos(p),-np.cos(y)*np.sin(p)],[np.sin(y)*np.cos(p),np.sin(p),np.cos(y)*np.cos(p)]]))(q[0],q[1]); Rb,Rh=R(cb),R(ch)
Y=X@Rh.T*k; bV=b['V']@Rb.T; ox=((ch[4]-90)/2.4+255+70-cb[4])/cb[3]; oy=-((ch[5]-90)/2.4+70-cb[5])/cb[3]; nose_b=bV[(np.abs(b['V'][:,0]+.12)<.2)&(b['V'][:,1]>.4),2].max(); Y=Y+[ox,oy,0]; Y[:,2]+=nose_b-np.percentile(Y[np.abs(Y[:,0]-ox)<.06,2],99.8)+.05; zt=Y[:,2].max(); Y[:,2]=zt-(zt-Y[:,2])*1.75; Y=Y@Rb; print('scale',k,'at',Y.min(0),Y.max(0),'nose',nose_b)
bv,bf=b['V'],b['F']; cut=(bv[:,1]>.50)&(bv[:,0]<.285)&(bv[:,0]>-.75)&(bv[:,2]>.20+np.clip(.62-bv[:,1],0,1)*1.2); keep=~cut[bf].any(1); used=np.zeros(len(bv),bool); used[bf[keep]]=1; new=np.cumsum(used)-1
VV=np.vstack([bv[used],Y]); FF=np.vstack([new[bf[keep]],F+used.sum()]); CC=np.vstack([b['C'][used],C]); hh=np.concatenate([b['hair'][used],np.clip(1-nk[:,0],0,1)*np.clip((.42-V[:,2])*5,0,1)]); cc=np.concatenate([b['conf'][used],conf]); M=trimesh.Trimesh(VV,FF,process=False)
np.savez('d9.npz',V=VV,F=FF,C=CC,N=np.array(M.vertex_normals),hair=hh,conf=cc,ish=np.r_[np.zeros(used.sum(),bool),np.ones(len(Y),bool)],HV=V); np.savez('join.npz',k=k,Rb=Rb,Rh=Rh,o=[ox,oy],z=Y[0]@Rb.T-(X[0]@Rh.T*k)); sheet(VV,FF,CC,np.array(M.vertex_normals),'/tmp/d9.png',views=((-.05,0),(.6,.05),(1.57,.05),(2.6,.2)),w=520,h=520)
