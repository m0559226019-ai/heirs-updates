# the eight arts in a duel
from h import *
import sys
G=Game(900,410,lvl=2,save=PRO);ev=G.ev
for k in ['horn','coils','bast','wings','sword','ava','web','reap']:
    ev(f"G.go({{p:'shihab',e:'saqr',a:'valley',lv:.5,mf:1,ef:1,mu:'duel',tough:1,eq:['pulse','{k}']}})");G.g.wait_for_function("G.mode()==='play'||G.mode()==='talk'",timeout=90000)
    for i in range(40):
        if ev("G.mode()")=='play': break
        G.step(.3)
    G.step(.5);h0=ev("[G.P().hp,G.B().hp]")
    ev("(()=>{const P=G.P(),B=G.B();P.en=100;B.st='idle';B.t=0;P.p.set(-3,P.p.y,0);B.p.set(3,B.p.y,0);P.st='idle';P.inv=2;G.act('s3')})()")
    st=ev("G.P().st")
    for i in range(20):
        G.step(.1,30);ev("G.B().inv=0")
        if k=='sword' and i in (4,8): G.shot(k)
        if k in('wings','reap') and i==7: G.shot(k)
    print(k,st,[round(a-b,1) for a,b in zip(h0,ev("[G.P().hp,G.B().hp]"))],ev("[G.P().st,G.B().st,G.mode()]"),flush=True)
print(G.err);G.sheet(k=.7);G.end()
