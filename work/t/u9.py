from h import *
G=Game(900,410,lvl=2,save=PRO);ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1.5)
for l in range(5):
    ev(f"G.setLvl({l})");G.step(1);ev("G.rn.info.autoReset=false;G.rn.info.reset();G.once(.016,true)");print('level',l,ev("[G.rn.info.render.calls,Math.round(G.rn.info.render.triangles/1000)+'k tris']"))
ev("G.setLvl(2)")
for bo in ('thorn','choir','hush'):
    ev(f"(()=>{{const S={D}save();S.q=64;S.lv=50;const c={D}camps.find(c=>c.beast==='{bo}');c.t=0;{D}put(c.x+8,c.z+8);{D}look(.8,.16);{D}hero().hp=100}})()")
    for i in range(5): G.step(.5);G.g.wait_for_timeout(250)
    G.step(2.2);ev(D+"hero().hp=100");G.shot(bo)
ev(f"{D}put(60,-40)");G.step(1);ev("document.getElementById('bagB').click()");G.step(.2);G.shot('bag');ev("appBack()");G.step(.3);ev("document.getElementById('mapB').click()");G.step(.2);G.shot('map');ev("appBack()");G.step(.3)
G.g.set_viewport_size({'width':410,'height':900});ev("dispatchEvent(new Event('resize'))");G.step(.3);G.shot('portrait');print('err',G.err)
import numpy as np;a=cv2.imread(G.names[-1]);cv2.imwrite(G.names[-1],cv2.rotate(a,cv2.ROTATE_90_COUNTERCLOCKWISE))
G.sheet(cols=3,k=.72);G.end()
