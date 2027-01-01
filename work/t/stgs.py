# several final moves, one sheet each: python stgs.py saqr:t1,t2 nowara:...
from h import *
import sys
G=Game(960,440,lvl=1,save=PRO);ev=G.ev
for a in sys.argv[1:]:
    n,ts=a.split(':');ts=[float(x) for x in ts.split(',')];foe='kusuf' if n!='kusuf' else 'shihab'; ar={'saqr':'tower','nowara':'valley','sakhr':'valley','kusuf':'desert','dab3':'desert','mirror':'coast','rasool':'void','ramad':'frost','sohail':'coast','abur':'desert','ghumaisa':'void'}.get(n,'desert')
    ev("void G.go({p:'%s',e:'%s',a:'%s',lv:.3,mf:3,ef:1})"%(n,foe,ar));G.g.wait_for_timeout(300);G.g.wait_for_function('G.mode()==="play"',timeout=90000);G.step(.2);ev("G.B().ai=99");G.step(1.6);ev("G.B().ai=99;G.P().inv=0;G.P().st=\"idle\";G.P().p.set(-4,0,1);G.B().p.set(6,0,-1);G.ult(G.P())");t=0;k0=len(G.names)
    for x in ts:
        while t<x-1e-3: d=min(1/30,x-t);ev("G.once(%f,false)"%d);t+=d
        G.shot('%s%.2f'%(n,x))
    print(n,ev("G.mode()"),ev("JSON.stringify(G.s())"),G.err);G.sheet(out='/home/claude/s_%s.png'%n,cols=3,k=.62,frm=k0);G.step(3)
G.end()
