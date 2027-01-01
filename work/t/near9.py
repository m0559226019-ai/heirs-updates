from h import *
G=Game(1100,560,lvl=0,save=PRO);ev=G.ev;D='G.rpg.dbg.';ev('G.lowres=1');G.world();G.step(1.2,30)
def eye(n,x,z,h,tx,tz,th,fov=42,hr=10):
    ev(f"({D}save().hr={hr},{D}put({x},{z}))");G.step(.8,20);G.g.wait_for_timeout(200)
    ev("document.querySelectorAll('body>*').forEach(e=>{if(e.tagName!=='CANVAS')e.style.visibility='hidden'})")
    ev(f"(async()=>{{const L=await import('./land.js');G.eye=[{x},L.landY({x},{z})+{h},{z},{tx},L.landY({tx},{tz})+{th},{tz},{fov}]}})()");G.step(.4);G.shot(n)
import sys
V=dict(a=(14,52,1.7,26,30,3.2),b=(-20,30,1.6,-6,34,1.6),c=(66,-30,1.8,74,-50,3.5),d=(-52,120,2.2,-70,96,2.0),e=(190,80,3,205,60,3.5),f=(150,70,2.5,178,84,3),g=(420,120,2.0,440,150,3),h=(-340,150,2.,-350,186,2.5),i=(-110,-392,2,-134,-430,4),j=(100,440,2,112,466,3))
for k in sys.argv[1:] or 'abcd': eye(k,*V[k])
G.sheet(k=.85);print(G.err);G.end()
