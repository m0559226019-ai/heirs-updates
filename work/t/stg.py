# python stg.py hero ult|wake[1-3] t1,t2,... [arena] [foe]: frames of a directed scene
from h import *
import sys
n=sys.argv[1];kind=sys.argv[2];ts=[float(x) for x in sys.argv[3].split(',')];ar=sys.argv[4] if len(sys.argv)>4 else 'desert';foe=sys.argv[5] if len(sys.argv)>5 else ('kusuf' if n!='kusuf' else 'shihab')
G=Game(960,440,lvl=1,save=PRO);ev=G.ev;ev("void G.go({p:'%s',e:'%s',a:'%s',lv:.3,mf:3,ef:1})"%(n,foe,ar));G.g.wait_for_function('G.mode()==="play"',timeout=90000);G.step(.6)
ev("G.B().ai=99;G.P().p.set(-4,0,1);G.B().p.set(6,0,-1);G.P().en=100")
if kind=='ult': ev("G.ult(G.P())")
else:
    f=int(kind[4:] or 1);ev("G.P().form=%d;%s;G.P().core=100;G.tf(G.P())"%(f-1,'G.P().m.setForm(%d)'%(f-1) if f>1 else ''))
t=0
for x in ts:
    while t<x-1e-3: d=min(1/30,x-t);ev("G.once(%f,false)"%d);t+=d
    if ev("G.mode()")!='scene' : print('ended by',t,ev("G.mode()"),ev("JSON.stringify(G.s())"))
    G.shot('t%.2f'%x)
print('state',ev("JSON.stringify(G.s())"));G.sheet(cols=3,k=.72);print(G.err);G.end()
