# close pictures of the new hero in the real engine
from h import *
import sys
G=Game(1500,900,lvl=0,save=PRO);ev=G.ev;ev("document.querySelectorAll('body>*').forEach(e=>{if(e.tagName!=='CANVAS')e.style.visibility='hidden'})");ev("G.hero('shihab').then(()=>window.k1=1)");G.g.wait_for_function('window.k1')
y=ev("G.P().p.y")
def eye(*a): ev('G.eye=%s'%json.dumps(list(a)))
cams=[(.30,y+1.60,1.25,0,y+1.50,0,30),(-.75,y+1.60,1.05,0,y+1.50,0,30),(-1.1,y+1.65,-1.0,0,y+1.45,0,32)]
G.step(1.2)
for i,c in enumerate(cams): eye(*c);ev("G.P().t=.3");G.shot('f%d'%i)
G.sheet(cols=3,k=.8);print(G.err);G.end()
