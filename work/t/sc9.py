# python sc9.py NAME [quest step] [shot from] [to]: every shot of an acted scene at two moments
from h import *
import sys,json
n=sys.argv[1]; q=sys.argv[2] if len(sys.argv)>2 else '0'; st=sys.argv[3] if len(sys.argv)>3 else '-1'; a=int(sys.argv[4]) if len(sys.argv)>4 else 0; b=int(sys.argv[5]) if len(sys.argv)>5 else 99
G=Game(960,440,lvl=0,save=PRO); ev=G.ev
G.world(); G.step(1)
ev("import('./saga.js').then(m=>{const s=%s>=0?m.MAIN[%s].s[%s]:null;window.LN=s?(s.k==='talk'||s.k==='go'?s.d:s.x):[];window.lnok=1})"%(st,q,st)); G.g.wait_for_function('window.lnok')
ev("(()=>{G.play('%s',window.LN,%s).then(r=>window.pd=r)})()"%(n,q)); 
for i in range(400):
    G.step(.1,fps=10,draw=False) if i%4==0 else G.g.wait_for_timeout(100)
    if ev("!!(G.cut()&&G.cut().acts&&G.cut().n&&G.mode()==='cut')"): break
N=ev("G.cut().n"); D=ev("G.cut().durs()"); print('shots',N,'dur',D)
for i in range(a,min(N,b)):
    ev("G.cut().at(%d,.05)"%i); d=ev("G.cut().durs()[%d]"%i)
    G.step(max(.2,min(d*.55,d-.3)),fps=12,draw=False); G.step(.09,fps=12); G.shot('s%d'%i)
G.sheet(out='/home/claude/sc/'+n+'.png',cols=4,k=.5); print(G.err[:8]); G.end()
