import sys;sys.path.insert(0,'/home/claude/tc');from tc import *
def load(f,H):a=np.fromfile(f'/home/claude/sky/{f}.raw',np.float32);return a.reshape(H,-1,4)
def bleed(a,n=24):  # carry colour past the edge of the clouds so shrinking never pulls in black
    c,al=a[...,:3].copy(),a[...,3:];w=(al>.02).astype(np.float32);c*=w
    for i in range(n):
        k=5 if i<12 else 31;W=np.concatenate([w[:,-k:],w,w[:,:k]],1);C=np.concatenate([c[:,-k:],c,c[:,:k]],1);bw=cv2.blur(W,(k,k))[:,k:-k];bc=cv2.blur(C,(k,k))[:,k:-k];bw=bw[...,None] if bw.ndim==2 else bw;f=(w<.5)&(bw>1e-4);c=np.where(f,bc/np.maximum(bw,1e-4),c);w=np.where(f,1,w)
    return np.concatenate([np.where(w>0,c,.5),al],-1)
for f in ('c0','c1'):
    a=load(f,1024);b=np.clip(bleed(a)*255+.5,0,255).astype(np.uint8);pack(f,b,6,False,60.);cv2.imwrite(f'/home/claude/g3/m/{f}.webp',b[...,[2,1,0]],[cv2.IMWRITE_WEBP_QUALITY,86]);cv2.imwrite(f'/home/claude/g3/m/{f}_m.webp',b[...,3],[cv2.IMWRITE_WEBP_QUALITY,80])
for f in ('m0','m1'):
    a=load(f,288);b=np.clip(bleed(a,16)*255+.5,0,255).astype(np.uint8);pack(f,b,5,False,60.);cv2.imwrite(f'/home/claude/g3/m/{f}.webp',b[...,[2,1,0]],[cv2.IMWRITE_WEBP_QUALITY,88]);cv2.imwrite(f'/home/claude/g3/m/{f}_m.webp',b[...,3],[cv2.IMWRITE_WEBP_QUALITY,85])
