from port import *; from paint3 import load,bleed,look
k=1.5; p_=lambda *a:tuple(v*k for v in a)
B=[('hips',None,p_(-.10,1.95,.50)),('chest','hips',p_(-.45,2.35,.60)),('neck','chest',p_(-.36,2.72,.52)),('neck1','neck',p_(-.30,2.98,.50)),('neck2','neck1',p_(-.26,3.20,.52)),('head','neck2',p_(-.25,3.42,.65)),('jaw','head',p_(-.25,3.20,.85),'-'),('halo','head',p_(-.25,3.6,.2),'-'),('earL','head',p_(0,3.6,.6),'-'),('earR','head',p_(-.5,3.6,.6),'-')]
for s,q in(('R',[(-1.0,2.25,.45),(-1.27,2.02,.72),(-1.60,1.93,1.12)]),('L',[(.28,1.88,.62),(.52,1.58,.88),(.60,1.20,1.25)])):
    p='chest' if s=='R' else 'hips'
    for n,v in zip(('fth','fsh','fpa'),q): B.append((n+s,p,p_(*v))); p=n+s
ring=[(.35,1.60,.35),(.80,1.25,.25),(1.0,.80,.20),(.80,.35,.12),(.25,.15,.05),(-.40,.25,0),(-1.0,.35,-.05),(-1.35,.55,-.25),(-1.30,.90,-.65),(-.70,1.15,-1.05),(0,1.25,-1.30),(.70,1.45,-1.30),(1.35,1.75,-1.10),(1.70,2.25,-.65),(1.60,2.75,-.25),(1.10,2.95,0),(.50,2.65,.10)]
B+=[(f'r{i}','hips',p_(*q)) for i,q in enumerate(ring)]; sg={f'r{i}':p_(*((np.array(ring[i])*.6+np.array(ring[i+1])*.4) if i<16 else (.30,2.55,.15))) for i in range(17)}
sg.update(head=p_(-.25,3.5,1.1),fpaR=p_(-1.72,1.8,1.35),fpaL=p_(.62,.95,1.5),hips=p_(-.1,2.1,.5),chest=p_(-.4,2.55,.55))
ns=load('col_drg.py'); cam=np.load('cam_drg.npy'); img,al=bleed(ns['a']); ey=lambda p,c:np.clip((c[:,0]-.75)*5,0,1)*np.clip((c[:,0]-c[:,2]-.45)*6,0,1)*(np.hypot(np.abs(p[:,0]-0)-.17*k,p[:,1]-3.42*k)<.11*k)*(p[:,2]>.3)*.8
nh=load('col_drh.py'); ch=np.load('cam_drh.npy'); ih,_=bleed(nh['a']); z9=np.load('d9.npz'); ish=z9['ish']; tb=cKDTree(z9['V'][~ish][::3]); th=cKDTree(z9['V'][ish]); HV=z9['HV']
def both(p):
    a=look(img,ns['proj'](p,cam)[0]); dh,ih_=th.query(p,k=3,workers=-1); db=tb.query(p,workers=-1)[0]; w=1/(dh+1e-5)**2; w/=w.sum(1,keepdims=True); m=dh[:,0]<db; q=(HV[ih_]*w[...,None]).sum(1)
    if m.any(): a[m]=look(ih,nh['proj'](q[m],ch)[0])
    return a
run('draco','d9.npz',2.0*k,0,(-.1*k,0),B,{},faces=92000,draw=lambda p:(lambda c:(c.mean(1,keepdims=True)*.14+c*.86)**.66)(both(p)),segs=sg,meta=dict(glow=ey,eyes=[]))
