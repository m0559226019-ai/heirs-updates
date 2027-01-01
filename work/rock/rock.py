# painted cliff stone: big chiselled plates, lit edges, soft brush in the faces. Seamless.
import numpy as np,cv2,sys,json,struct; from scipy.spatial import cKDTree; from scipy import ndimage as ND; sys.path.insert(0,'/home/claude/tc'); import tc
n=2048; rng=np.random.default_rng(5); y,x=np.mgrid[0:n,0:n]/n
def noise(f,o,s):
    r=np.random.default_rng(s); v=np.zeros((n,n)); a=1
    for k in range(o):
        g=r.normal(size=(f*2**k,f*2**k)); g=np.pad(g,2,mode='wrap'); z=cv2.resize(g.astype(np.float32),None,fx=n/(f*2**k),fy=n/(f*2**k),interpolation=cv2.INTER_CUBIC); q=int(2*n/(f*2**k)); v+=a*z[q:q+n,q:q+n]; a*=.5
    return v/v.std()
wx,wy=noise(5,4,1)*.010,noise(5,4,2)*.010
def plates(cnt,sx,sy,tilt,s,w=1):
    r=np.random.default_rng(s); p=r.random((cnt,2)); P=np.vstack([p+[i,j] for i in(-1,0,1) for j in(-1,0,1)]); T=cKDTree(P*[sx,sy]); q=np.stack([(x+wx*w)*sx,(y+wy*w)*sy],-1); d,i=T.query(q.reshape(-1,2),k=2,workers=-1); i=i%cnt*1; c=i[:,0].reshape(n,n); d=d.reshape(n,n,2); t=r.normal(size=(cnt,2))*tilt; h=r.random(cnt)
    full=T.query(q.reshape(-1,2),k=1,workers=-1)[1]; o=(q.reshape(-1,2)-T.data[full]).reshape(n,n,2); return h[c]+o[...,0]*t[c,0]+o[...,1]*t[c,1],d[...,1]-d[...,0],r.random(cnt)[c]
h1,e1,t1=plates(26,1,.62,2.2,11); h2,e2,t2=plates(120,1,.7,3.4,12,1.3); h3,e3,t3=plates(620,1,.8,5,13,1.6)
cr=lambda e,w:1-np.clip(e/w,0,1); H=h1*.62+h2*.24+h3*.055-cr(e1,.014)**1.5*.15-cr(e2,.007)**1.5*.06+noise(18,5,3)*.010
H=ND.gaussian_filter(H,1.6,mode='wrap'); H=H*.75+ND.gaussian_filter(H,5,mode='wrap')*.25
gx=(np.roll(H,-1,1)-np.roll(H,1,1))*n/2; gy=(np.roll(H,-1,0)-np.roll(H,1,0))*n/2; k=.115; N=np.stack([-gx*k,-gy*k,np.ones_like(H)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True)
cav=H-ND.gaussian_filter(H,26,mode='wrap'); cav=np.clip(.58+cav*2.1,0,1); edge=np.clip((ND.gaussian_filter(H,2,mode='wrap')-ND.gaussian_filter(H,9,mode='wrap'))*16,0,1)
L=.47+(t1-.5)*.13+(t2-.5)*.09+(t3-.5)*.04+noise(7,5,6)*.022+(cav-.58)*.26+edge*.16-cr(e1,.009)*.08; strokes=cv2.GaussianBlur(np.random.default_rng(8).normal(size=(n,n)).astype(np.float32),(0,0),sigmaX=2,sigmaY=26,borderType=cv2.BORDER_WRAP if 0 else cv2.BORDER_REFLECT); L+=strokes/strokes.std()*.012
warm=(noise(4,3,9)*.016+(t2-.5)*.03+edge*.02)[...,None]*np.array([1,.1,-1.]); hue=np.clip(L[...,None]+warm,0.05,.95)
u8=lambda v:np.clip(np.round(v*255),0,255).astype(np.uint8); S=np.dstack([u8(N[...,0]*.5+.5),u8(N[...,1]*.5+.5),u8(cav),u8(np.clip(.5+cav*.3,0,1))]); U=np.dstack([u8(hue),u8(np.full((n,n),.84)-edge*.12)])
G='/home/claude/work/v10/'; O='/home/claude/work/v10_small/'
old=[cv2.imread(O+f'm/{f}.webp',-1)[12*1024:13*1024] for f in('surf','surf_m','hue','hue_m')]; print('old',[a.reshape(-1,3).mean(0).round() for a in old],'new',S.reshape(-1,4).mean(0),U.reshape(-1,4).mean(0))
for f,A in(('surf',S),('hue',U)):
    a=cv2.resize(A,(1024,1024),interpolation=cv2.INTER_AREA); i=cv2.imread(O+f'm/{f}.webp'); i[12*1024:13*1024]=a[...,[2,1,0]]; cv2.imwrite(G+f'm/{f}.webp',i,[1,90] if 0 else [cv2.IMWRITE_WEBP_QUALITY,90]); i=cv2.imread(O+f'm/{f}_m.webp'); i[12*1024:13*1024]=a[...,3:]; cv2.imwrite(G+f'm/{f}_m.webp',i,[cv2.IMWRITE_WEBP_QUALITY,70])
cv2.imwrite('/tmp/rock.jpg',np.hstack([cv2.resize(U[...,[2,1,0]],(700,700)),cv2.resize(S[...,[2,1,0]],(700,700))]))
def splice(name,A):
    b=open(O+f'a/{name}.tc','rb').read(); n_=struct.unpack('<I',b[4:8])[0]; h=json.loads(b[8:8+n_]); w=h['w']; tc.pack('one',cv2.resize(A,(w,w),interpolation=cv2.INTER_AREA)[None] if w!=n else A[None],h['b'],srgb=bool(h['s']),q=60.,out='/tmp/one',only='astc'); c=open('/tmp/one/one.tc','rb').read(); m_=struct.unpack('<I',c[4:8])[0]; k=json.loads(c[8:8+m_]); p=8+n_; q=8+m_; out=bytearray(b); assert len(k['m'])>=len(h['m']),(len(k['m']),len(h['m']))
    for a,z in zip(h['m'],k['m']): l=a//h['d']; assert l==z,(l,z); out[p+12*l:p+13*l]=c[q:q+z]; p+=a; q+=z
    open(G+f'a/{name}.tc','wb').write(out); print(name,'ok',flush=True)
if 'tc' in sys.argv:
    for f,A in(('surf',S),('surf_2k',S),('hue',U),('hue_2k',U)): splice(f,A)
