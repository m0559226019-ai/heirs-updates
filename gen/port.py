"""a finished sculpt (k8.npz: V F C hair) -> a creature the game can move: fewer faces, painted pictures, bones, straightened stance"""
import sys,os,json,gzip,subprocess,time,numpy as np,cv2,trimesh,xatlas,fast_simplification as fs; sys.path.insert(0,'/home/claude/titan')
from scipy import sparse as sp; from scipy.spatial import cKDTree
from trimesh.ray.ray_pyembree import RayMeshIntersector
T0=time.time(); say=lambda *a:print(round(time.time()-T0),*a,flush=True); nz=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
def run(name,src,scale,yaw,mid,bones,twist,faces=64000,size=4096,meta=None,segs=None,draw=None):
    q=np.load(src); V=q['V'].astype(float)*scale; V[:,1]-=V[:,1].min(); F=q['F']; C=q['C']; hair=q['hair']; y0=V[:,1].min()*0+(q['V'][:,1].min()*scale); conf=q['conf'] if 'conf' in q else None; a=np.radians(yaw); R=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]); mid=np.array(mid,float); put=lambda p:(np.asarray(p,float)-[mid[0],0,mid[1]])@R.T
    V=put(V); hN=np.array(trimesh.Trimesh(V,F,process=False).vertex_normals); names=[b[0] for b in bones]; bi={n:i for i,n in enumerate(names)}; par=[bi[b[1]] if b[1] else -1 for b in bones]; J=put([b[2] for b in bones])
    lv,lf=fs.simplify(V.astype(np.float32),F.astype(np.int32),target_reduction=1-faces/len(F),agg=4); lm=trimesh.Trimesh(lv,lf,process=True); P=np.array(lm.vertices); G=np.array(lm.faces); say('few',len(P),len(G)); 
    at=xatlas.Atlas(); at.add_mesh(P.astype(np.float32),G.astype(np.uint32),np.array(lm.vertex_normals,np.float32)); co=xatlas.ChartOptions(); co.max_iterations=1; po=xatlas.PackOptions(); po.resolution=size; po.padding=6; po.bilinear=True; at.generate(co,po); mp,Fx_,uv=at[0]; say('unwrapped',at.chart_count,len(mp),at.utilization)
    N=np.array(lm.vertex_normals)[mp]; P0=P[mp]; F2=Fx_.astype(int); tree=cKDTree(V)
    # bones to skin
    pr=[]; S=segs or {}
    for i,n in enumerate(names):
        ch=[j for j,p in enumerate(par) if p==i]; e=S.get(n); e=put(e) if e is not None else (J[ch].mean(0) if ch else J[i]); pr.append((J[i],e))
    d=np.zeros((len(P),len(names)))
    for i,(u,v) in enumerate(pr): w=v-u; t=np.clip(((P-u)@w)/(w@w+1e-9),0,1); d[:,i]=np.linalg.norm(P-u-t[:,None]*w,axis=1)
    dead=[i for i,b in enumerate(bones) if len(b)>3 and b[3]=='-']; d[:,dead]=99
    for i,b in enumerate(bones):
        if len(b)>3 and callable(b[3]): d[:,i]+=b[3](P,J[i])*9
    # the way along the skin counts more than the way through the air: a hanging feather belongs to its wing, not to the leg beside it
    from scipy.sparse.csgraph import dijkstra
    E=np.vstack([G[:,[0,1]],G[:,[1,2]],G[:,[2,0]]]); wl=np.linalg.norm(P[E[:,0]]-P[E[:,1]],axis=1)+1e-6; g9=sp.coo_matrix((wl,(E[:,0],E[:,1])),(len(P),)*2).tocsr(); g9=g9.maximum(g9.T)
    for i in range(len(names)):
        if i in dead: continue
        m0=d[:,i].min(); sd=np.nonzero(d[:,i]<m0*1.3+.04)[0]; q9=dijkstra(g9,indices=sd,min_only=True); q9[~np.isfinite(q9)]=9; d[:,i]=.3*d[:,i]+.7*np.minimum(q9+m0*.6,9)
    W=1/(d+.03)**7; W/=W.sum(1,keepdims=True); E=np.vstack([G[:,[0,1]],G[:,[1,2]],G[:,[2,0]]]); A=sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),(len(P),)*2).tocsr(); A=((A+A.T)>0).astype(float)+sp.eye(len(P)); A=sp.diags(1/np.asarray(A.sum(1)).ravel())@A
    for _ in range(14): W=A@W
    W=np.asarray(W)[mp]; h=hair[tree.query(P0,k=4,workers=-1)[1]].mean(1)
    # pictures: every spot of the unwrapped skin takes colour and relief from the sculpt
    px=np.round(uv*size-.5).astype(np.float32); idx=np.zeros((size,size),np.int32)-1
    from numba import njit
    @njit
    def ras(U,F,S,I,B):
        for f in range(len(F)):
            a,b,c=U[F[f,0]],U[F[f,1]],U[F[f,2]]; D=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
            if abs(D)<1e-9: continue
            for y in range(max(0,int(min(a[1],b[1],c[1]))-1),min(S,int(max(a[1],b[1],c[1]))+2)):
                for x in range(max(0,int(min(a[0],b[0],c[0]))-1),min(S,int(max(a[0],b[0],c[0]))+2)):
                    w1=((x-a[0])*(c[1]-a[1])-(c[0]-a[0])*(y-a[1]))/D; w2=((b[0]-a[0])*(y-a[1])-(x-a[0])*(b[1]-a[1]))/D; w0=1-w1-w2
                    if min(w0,w1,w2)>-.02: I[y,x]=f; B[y,x,0]=w0; B[y,x,1]=w1; B[y,x,2]=w2
    bc=np.zeros((size,size,3),np.float32); ras((uv*size).astype(np.float64),F2,size,idx,bc); ys,xs=np.nonzero(idx>=0); tri=F2[idx[ys,xs]]; w=bc[ys,xs]; say('texels',len(ys))
    e1=P0[F2[:,1]]-P0[F2[:,0]]; e2=P0[F2[:,2]]-P0[F2[:,0]]; u1=uv[F2[:,1]]-uv[F2[:,0]]; u2=uv[F2[:,2]]-uv[F2[:,0]]; r=u1[:,0]*u2[:,1]-u2[:,0]*u1[:,1]; r=np.where(np.abs(r)<1e-12,1e-12,r); t=(e1*u2[:,1:]-e2*u1[:,1:])/r[:,None]; b=(e2*u1[:,:1]-e1*u2[:,:1])/r[:,None]; Tn=np.zeros_like(P0); Bn=Tn.copy()
    for k in range(3): np.add.at(Tn,F2[:,k],nz(t)); np.add.at(Bn,F2[:,k],nz(b))
    Tn=nz(Tn-N*(Tn*N).sum(1,keepdims=True)); sg=np.where((np.cross(N,Tn)*Bn).sum(1)<0,-1.,1.)
    col=np.zeros((size,size,4),np.float32); nm=np.zeros((size,size,4),np.float32)
    for s in range(0,len(ys),900000):
        k=slice(s,s+900000); tr=tri[k]; ww=w[k][...,None]; p=(P0[tr]*ww).sum(1); dd,ii=tree.query(p,k=4,workers=-1); iw=1/(dd+1e-4)**2; iw/=iw.sum(1,keepdims=True); c=(C[ii]*iw[...,None]).sum(1)
        if draw is not None: po=(p@R+[mid[0],0,mid[1]]); po[:,1]+=y0; cd=(conf[ii]*iw).sum(1); cd=np.clip((cd-.55)/.35,0,1)[:,None]; c=c*(1-cd)+draw(po/scale)*cd
        n=nz((hN[ii]*iw[...,None]).sum(1)); nn=nz((N[tr]*ww).sum(1)); tt=nz((Tn[tr]*ww).sum(1)); bb=np.cross(nn,tt)*sg[tr[:,:1]]
        g=np.clip((c[:,0]-c[:,2])*1.6-.45,0,1)*np.clip((c[:,1]-.45)*4,0,1)*np.clip((.95-c[:,1])*5,0,1); em=meta['glow'](p,c) if meta and 'glow' in meta else 0
        col[ys[k],xs[k],:3]=c; col[ys[k],xs[k],3]=em; nm[ys[k],xs[k]]=np.column_stack([.62-.25*g,(n*bb).sum(1)*.5+.5,(n*tt).sum(1)*.5+.5,g*.55])
    hole=(idx<0).astype(np.uint8); from scipy import ndimage as ND; ii=ND.distance_transform_edt(hole,return_indices=True)[1]; col=col[ii[0],ii[1]]; nm=nm[ii[0],ii[1]]; say('painted')
    # the sculpt stood with its head turned: bring it round to look straight ahead
    bn=[i for i in range(len(names))]; Rb=[np.eye(3) for _ in bn]; Jb=J.copy(); rot=lambda d:np.array([[np.cos(np.radians(d)),0,np.sin(np.radians(d))],[0,1,0],[-np.sin(np.radians(d)),0,np.cos(np.radians(d))]])
    for i in bn:
        p=par[i]; L=rot(twist.get(names[i],0)); Rb[i]=(Rb[p] if p>=0 else np.eye(3))@L; Jb[i]=Jb[p]+Rb[p]@(J[i]-J[p]) if p>=0 else J[i]
    X=np.zeros_like(P0); M3=np.zeros((len(P0),3,3))
    for i in bn: X+=W[:,i:i+1]*((P0-J[i])@Rb[i].T+Jb[i]); M3+=W[:,i][:,None,None]*Rb[i]
    N=nz(np.einsum('nij,nj->ni',M3,N)); Tn=nz(np.einsum('nij,nj->ni',M3,Tn)); rc=RayMeshIntersector(trimesh.Trimesh(X,F2,process=False)); occ=np.zeros(len(X)); rg=np.random.default_rng(4)
    for _ in range(20): dr=nz(nz(rg.normal(size=X.shape))+N*1.03); occ+=~rc.intersects_any(X+N*.016,dr)
    Fx=np.column_stack([np.clip((h-.35)*1.4,0,1)*.55,(np.round(X[:,0]*2)*.37+np.round(X[:,1]*2)*.21)%1,np.clip(occ/20*1.15,0,1),np.where(h>.5,.5,0)]); j=np.argsort(-W,1)[:,:4]; ww=np.take_along_axis(W,j,1); ww[ww<.012]=0; ww/=ww.sum(1,keepdims=True); qv=np.floor(ww*255+.5).astype(int); qv[:,0]+=255-qv.sum(1)
    tmp=f'/tmp/tl_{name}'; os.makedirs(tmp,exist_ok=True); X.astype(np.float32).tofile(tmp+'/p'); np.hstack([N,uv*3]).astype(np.float32).tofile(tmp+'/a'); F2.astype(np.uint32).tofile(tmp+'/i'); r=subprocess.run(['node','/home/claude/titan/lod.mjs',tmp,'.999,.42,.12'],capture_output=True,text=True,cwd='/tmp/lod'); say(r.stdout.strip()[-200:],r.stderr.strip()[-300:]); I=[np.fromfile(f'{tmp}/i{k}',np.uint32) for k in range(3)]; rm=np.fromfile(tmp+'/r',np.uint32); kp=rm!=0xffffffff; inv=np.zeros(int(kp.sum()),int); inv[rm[kp]]=np.nonzero(kp)[0]
    X,N,Tn,U,Fx,j,qv,sg=(x[inv] for x in (X,N,Tn,uv,Fx,j,qv,sg)); lo,hi=X.min(0),X.max(0); atb={}; blob=b''
    def pt(k,x):
        nonlocal blob; blob+=b'\0'*(-len(blob)%4); atb[k]=[len(blob),x.size]; blob+=x.tobytes()
    pt('p',np.round((X-lo)/(hi-lo)*65535).astype(np.uint16)); pt('n',np.column_stack([np.round(N*127),np.zeros(len(N))]).astype(np.int8)); pt('t',np.round(np.column_stack([Tn,sg])*127).astype(np.int8)); pt('u',np.round(np.clip(U,0,1)*65535).astype(np.uint16)); pt('f',np.round(np.clip(Fx,0,1)*255).astype(np.uint8)); pt('j',j.astype(np.uint8)); pt('w',qv.astype(np.uint8)); [pt('i'+(str(k) if k else ''),x) for k,x in enumerate(I)]
    hd=json.dumps(dict(v=len(X),lo=lo.tolist(),hi=hi.tolist(),bones=[[n,par[i],*[round(float(v),5) for v in Jb[i]]] for i,n in enumerate(names)],at=atb,**{k:v for k,v in (meta or {}).items() if k!='glow'})).encode(); hd+=b' '*(-(len(hd)+4)%4); O='/home/claude/titan/out'
    open(f'{O}/{name}.bin','wb').write(gzip.compress(len(hd).to_bytes(4,'little')+hd+blob,9)); sv=lambda k,x:cv2.imwrite(f'{O}/{name}_{k}.png',np.round(np.clip(x,0,1)*255).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,1]); sv('c',np.dstack([col[...,2::-1],col[...,3]])); sv('n',nm); np.savez(f'/tmp/port_{name}.npz',X=X,F=I[0].reshape(-1,3),U=U,J=Jb); say('done',lo.round(2),hi.round(2),{n:Jb[i].round(2).tolist() for i,n in enumerate(names) if n in('hips','chest','head','fftL','fftR','bftL','bftR')})
