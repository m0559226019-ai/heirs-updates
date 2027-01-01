from port import *
side=lambda s:(lambda P,j:np.clip(-s*(P[:,0]-.0)-.05,0,1)); low=lambda P,j:np.clip(P[:,1]-2.25,0,1)*.6
B=[('hips',None,(.22,2.10,-.30)),('spine','hips',(-.02,2.10,.12)),('chest','spine',(-.42,2.06,.62)),('neck','chest',(-.60,2.44,.82)),('neck1','neck',(-.63,2.74,.86)),('neck2','neck1',(-.64,3.02,.86)),('neck3','neck2',(-.65,3.28,.86)),('head','neck3',(-.65,3.52,.92)),('jaw','head',(-.65,3.38,1.10),'-'),('halo','neck1',(-.62,3.2,.6),'-')]
# left is the side toward +x once he looks ahead
L=dict(fL=[(-.34,2.34,.92),(-.16,1.98,.98),(-.16,1.46,.84),(-.12,.82,.92),(-.10,.26,1.08)],fR=[(-.98,2.34,.62),(-1.20,1.98,.60),(-1.24,1.46,.42),(-1.18,.82,.46),(-1.36,.26,.62)],bL=[(.62,2.02,-.14),(.60,1.44,.02),(1.02,1.02,-.34),(1.02,.28,-.28)],bR=[(-.02,2.02,-.50),(-.28,1.44,-.34),(-.46,1.02,-.84),(-.62,.28,-.92)])
for s in 'LR':
    sg=1 if s=='L' else -1; p='chest'
    for n,q in zip(('fsc','fth','fsh','fpa','fft'),L['f'+s]): B.append((n+s,p,q,side(sg))); p=n+s
    p='hips'
    for n,q in zip(('bth','bsh','bpa','bft'),L['b'+s]): B.append((n+s,p,q,side(sg))); p=n+s
    B+=[('ear'+s,'head',(-.65+.1*sg,3.7,.95),'-')]+[(f'wg{i}{s}','fsc'+s,L['f'+s][0],'-') for i in range(3)]+[('hw'+s,'hips',L['b'+s][0],'-')]
B+=[(f'tl{i}',f'tl{i-1}' if i else 'hips',p,(lambda P,j,i=i:(np.clip((3.42 if i>4 else 0)-P[:,1],0,1) if i>4 else 0*P[:,0])+np.clip(P[:,2]+.45,0,1))) for i,p in enumerate([(.50,2.30,-.42),(.86,2.34,-.72),(1.26,2.66,-.98),(1.50,3.16,-1.08),(1.42,3.62,-1.02),(1.08,3.92,-.88),(.64,3.86,-.66)])]
glow=lambda p,c:np.clip((c[:,0]-.9)*12,0,1)*np.clip((c[:,1]-.62)*6,0,1)*np.clip((.62-c[:,2])*6,0,1)*(p[:,1]>3.1)*(p[:,1]<3.75)*.8
src=open('col.py').read(); ns={}; exec(src[:src.index('def cost')],ns); cam=np.load('cam.npy'); img=cv2.GaussianBlur(ns['a'][...,:3],(0,0),.7)
# colours bleed a little past the outline so no background shows at the rim
al=(ns['a'][...,3]>200).astype(np.uint8); from scipy import ndimage as ND; er=cv2.erode(al,np.ones((5,5))); jj=ND.distance_transform_edt(er==0,return_indices=True)[1]; img=img[jj[0],jj[1]]
def draw(p): U,_=ns['proj'](p,cam); c=cv2.remap(img,U[:,0].astype(np.float32).reshape(-1,1000) if len(U)%1000==0 else U[:,0].astype(np.float32)[:,None][:30000],U[:,1].astype(np.float32)[:,None][:30000],cv2.INTER_CUBIC) if 0 else np.vstack([cv2.remap(img,U[i:i+30000,0].astype(np.float32)[:,None],U[i:i+30000,1].astype(np.float32)[:,None],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)[:,0] for i in range(0,len(U),30000)]); return np.clip(c[:,::-1].astype(float)/255,0,1)
run('kirin','k8.npz',2.3,30,(-.234,.065),B,dict(neck=-5,neck1=-7,neck2=-7,neck3=-6,head=-5),segs=dict(head=(-.65,3.75,1.0),tl6=(.32,3.5,-.5),fftL=(-.1,.1,1.3),fftR=(-1.5,.1,.75),bftL=(.95,.1,-.1),bftR=(-.75,.1,-.72)),draw=draw,meta=dict(glow=glow,eyes=[]))
