"""Every character's colours and light map -> the phone's compressed form (and BC7 for tests)."""
import sys,cv2,numpy as np,json,time,os; sys.path.insert(0,'/home/claude/tc'); import tc
FULL='/home/claude/new9/out/full/'
def fill(c):
    # colours flow into the empty gaps between the pieces, so smaller sizes of the picture never pick up black
    a=c[...,3].astype(np.float32)/255; rgb=c[...,:3].astype(np.float32)*a[...,None]; L=[(rgb,a)]
    while min(L[-1][1].shape)>1:
        r,w=L[-1]; h,x=w.shape; L.append((cv2.resize(r,(max(1,x//2),max(1,h//2)),interpolation=cv2.INTER_AREA),cv2.resize(w,(max(1,x//2),max(1,h//2)),interpolation=cv2.INTER_AREA)))
    up=L[-1][0]/np.maximum(L[-1][1],1e-4)[...,None]
    for r,w in reversed(L[:-1]):
        u=cv2.resize(up,(w.shape[1],w.shape[0]),interpolation=cv2.INTER_LINEAR); k=np.clip(w,0,1)[...,None]; up=np.where(w[...,None]>1e-3,r/np.maximum(w,1e-3)[...,None],0)*k+u*(1-k)
    return np.dstack([np.clip(up,0,255).astype(np.uint8),c[...,3]])
for n in sys.argv[1:]:
    t=time.time(); z=np.load(FULL+n+'.npz'); c=z['c'].copy(); l=z['l']; c[c[...,3]==0]=0; c=fill(c)
    k=.75 if n.startswith('n_') else 1; Q=40. if k<1 else 60.; H,W=c.shape[:2]
    if k!=1: c=cv2.resize(c,(int(W*k),int(H*k)),interpolation=cv2.INTER_AREA)
    l=cv2.resize(l,(int(W*k/2),int(H*k/2)),interpolation=cv2.INTER_AREA)
    tc.pack(n,cv2.cvtColor(c,cv2.COLOR_BGRA2RGBA),5 if k==1 else 6,srgb=True,q=Q,out='/home/claude/g9/a'); tc.pack(n+'_l',l,6,srgb=False,q=Q,out='/home/claude/g9/a')
    print(n,round(time.time()-t,1),'s',flush=True)
A='/home/claude/g9/a/list.json';L=json.load(open(A))
for kk,d in (('astc','/home/claude/g9/a'),('bc7','/home/claude/tc/b')): L[kk]=sorted(f[:-3] for f in os.listdir(d) if f.endswith('.tc'))
json.dump(L,open(A,'w'),separators=(',',':'))
