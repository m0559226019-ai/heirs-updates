"""Pictures in the phone's own compressed form. One small file: 'TC1\\n', length, json header, then every size of the picture, largest first."""
import numpy as np,cv2,json,struct,os,sys,concurrent.futures as cf
from astc_encoder import *
import etcpak
def shrink(a,srgb):
    f=a.astype(np.float32)/255
    if srgb:f[...,:3]=f[...,:3]**2.2
    h,w=a.shape[:2];o=cv2.resize(f,(max(1,w//2),max(1,h//2)),interpolation=cv2.INTER_AREA)
    if o.ndim==2:o=o[...,None]
    if srgb:o[...,:3]=np.clip(o[...,:3],0,1)**(1/2.2)
    return np.clip(o*255+.5,0,255).astype(np.uint8)
def chain(a,srgb):
    o=[a]
    while min(o[-1].shape[:2])>4:o.append(shrink(o[-1],srgb))
    return o
def astc(a,b,q,srgb):
    c=ASTCConfig(ASTCProfile.LDR_SRGB if srgb else ASTCProfile.LDR,b,b,1,q);x=ASTCContext(c);a=np.ascontiguousarray(a);return x.compress(ASTCImage(ASTCType.U8,a.shape[1],a.shape[0],1,a.tobytes()),ASTCSwizzle.from_str('RGBA'))
def unastc(d,w,h,b,srgb=False):
    c=ASTCConfig(ASTCProfile.LDR_SRGB if srgb else ASTCProfile.LDR,b,b,1,10);x=ASTCContext(c);im=ASTCImage(ASTCType.U8,w,h,1);x.decompress(d,im,ASTCSwizzle.from_str('RGBA'));return np.frombuffer(im.data,np.uint8).reshape(h,w,4)
def bc7(a):
    h,w=a.shape[:2];H,W=(h+3)//4*4,(w+3)//4*4;p=np.pad(a,((0,H-h),(0,W-w),(0,0)),mode='edge');return etcpak.compress_bc7(p[...,[2,1,0,3]].tobytes() if 0 else p.tobytes(),W,H,None)
def job(x):k,a,b,q,s=x;return bc7(a) if k=='bc7' else astc(a,b,q,s)
def pack(name,arr,block=6,srgb=False,q=60.,mip=True,out='/home/claude/g3/a',test='/tmp/ast/b',only=None):
    arr=np.asarray(arr);L=arr if arr.ndim==4 else arr[None]
    if L.shape[-1]==3:L=np.concatenate([L,np.full(L.shape[:3]+(1,),255,np.uint8)],-1)
    ch=[chain(l,srgb) if mip else [l] for l in L];n=len(ch[0])
    for kind,d in (('astc',out),('bc7',test)):
        if only and kind!=only:continue
        os.makedirs(d,exist_ok=True);jobs=[(kind,ch[l][m],block,q,srgb) for m in range(n) for l in range(len(L))]
        with cf.ThreadPoolExecutor(2) as ex:r=list(ex.map(job,jobs))
        mips=[b''.join(r[m*len(L)+l] for l in range(len(L))) for m in range(n)];h=json.dumps(dict(w=L.shape[2],h=L.shape[1],d=len(L) if arr.ndim==4 else 0,b=block if kind=='astc' else 4,k=kind,s=int(srgb),m=[len(x) for x in mips])).encode();h+=b' '*((-len(h)-8)%16)
        open(f'{d}/{name}.tc','wb').write(b'TC1\n'+struct.pack('<I',len(h))+h+b''.join(mips))
    if only:return
    s=os.path.getsize(f'{out}/{name}.tc')
    if block:
        w,h=L.shape[2],L.shape[1];z=unastc(astc(ch[0][0],block,q,srgb),w,h,block,srgb);e=np.abs(z.astype(int)-ch[0][0].astype(int)).mean((0,1));print(f'{name} {w}x{h}x{len(L)} {block}x{block} {s/1e6:.2f} MB  mean error',e.round(2))
