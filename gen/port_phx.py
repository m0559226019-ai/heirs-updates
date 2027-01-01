from port import *; from paint3 import load,bleed,look
k=1.5; p_=lambda *a:tuple(v*k for v in a); away=lambda s,x:(lambda P,j:np.clip(x*k-s*P[:,0],0,2)*1.2); body=lambda P,j:np.clip(np.abs(P[:,0])-.42*k,0,2)*1.2; back=lambda P,j:np.clip(P[:,2]-.02,0,1)*.9+np.clip(P[:,1]-1.62*k,0,1)*2
B=[('hips',None,p_(0,1.75,.28),body),('chest','hips',p_(0,2.15,.38),body),('neck','chest',p_(0,2.55,.38),body),('neck1','neck',p_(0,2.75,.40),body),('neck2','neck1',p_(0,2.95,.42),body),('head','neck2',p_(0,3.12,.50)),('jaw','head',p_(.03,3.0,.62),'-'),('halo','head',p_(0,3.3,.3),'-')]
for s,g in(('L',1),('R',-1)):
    B+=[('wa'+s,'chest',p_(.30*g,2.55,.28),away(g,.28)),('wb'+s,'wa'+s,p_(.95*g,2.78,.36),away(g,.5)),('wc'+s,'wb'+s,p_(1.45*g,3.05,.44),away(g,.9)),('wd'+s,'wc'+s,p_(1.85*g,3.25,.52),away(g,1.3))]
    L=[(.22,1.7,.10),(.24,1.35,.02),(.25,1.24,.30)] if g>0 else [(-.22,1.6,.36),(-.20,.90,.40),(-.05,.55,.42)]
    low=lambda P,j:np.clip(P[:,1]-1.9*k,0,1)*3; foot=(lambda P,j:low(P,j)+np.clip(1.08*k-P[:,1],0,1)*3+np.clip(.02-P[:,2],0,1)*4) if g>0 else (lambda P,j:low(P,j)+np.clip(.26*k-P[:,2],0,1)*4); B+=[('th'+s,'hips',p_(*L[0]),low),('sh'+s,'th'+s,p_(*L[1]),foot),('ft'+s,'sh'+s,p_(*L[2]),foot)]
B+=[(f'tl{i}',f'tl{i-1}' if i else 'hips',p_(*q),back) for i,q in enumerate([(0,1.50,-.22),(.02,1.25,-.50),(.05,.85,-.45),(.10,.5,-.2)])]
ns=load('col_phx.py'); cam=np.load('cam_phx.npy'); img,al=bleed(ns['a']); glow=lambda p,c:0
run('fenix','p8.npz',2.4*k,0,(0,0),B,{},faces=60000,segs=dict(head=p_(0,3.35,.5),wdL=p_(2.3,3.3,.6),wdR=p_(-2.3,3.3,.6),ftL=p_(.6,1.2,.5),ftR=p_(0,.1,.55),tl3=p_(.2,.15,.1)),meta=dict(eyes=[]))
