from h import *
import sys
G=Game(1200,540);D='G.rpg.dbg.';G.world();G.step(4)
def at(x,z,y,p,n,hr=9):
    G.ev(f"({D}save().hr={hr},{D}put({x},{z}),{D}look({y},{p}))");G.step(1.2)
    G.g.wait_for_timeout(700);G.ev("document.getElementById('ctl').style.display=document.getElementById('hud').style.display=document.getElementById('wh').style.display=document.getElementById('banner').style.display='none'");G.step(.5);G.shot(n)
V={'village':(8,58,.4,.12),'hill':(60,-40,2.6,.05),'lake':(-60,150,1.4,.10,17.4),'desert':(436,132,2.9,.12),'coast':(100,492,3.6,.12),'tower':(-440,75,1.6,.06,17),'frost':(-118,-392,.3,.10),'void':(330,-330,-1.0,.08)}
for k in (sys.argv[1:] or V): at(*V[k][:4],k,*V[k][4:])
G.sheet(k=.75);G.end()
