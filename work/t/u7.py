from h import *
G=Game(900,410,lvl=1,save=PRO);ev=G.ev
ev("G.go({p:'shihab',e:'saqr',a:'desert',lv:.3,mf:3,ef:1})");G.g.wait_for_function("G.s().mode==='play'",timeout=60000);G.step(.5);G.shot('arena')
ev("G.P().p.copy(G.B().p);G.P().p.x-=1.5")
seq=[]
for i in range(9):
    ev("G.act('hit');G.btn.hit=false");G.step(.2,60);seq.append(ev("[G.P().st,G.P().combo,G.B().st,G.B().hp|0]"))
    if i in(1,5): G.shot('hit%d'%i)
print(seq);G.step(.5);G.shot('after');ev("G.P().en=100;G.act('beam')");G.step(1.35);G.shot('beam');G.step(1.2);ev("G.tf(G.P())");G.step(2.4);G.shot('form');G.step(2)
for q in range(40):
    ev("if(G.B())G.B().hp=Math.min(G.B().hp,2);G.act('hit')");G.step(.25,60)
    if ev("G.mode()")!='play': break
G.step(6);print('end',ev("G.mode()"),ev("document.getElementById('ot').textContent"));G.shot('over')
ev("document.getElementById('om').click()");G.step(.5);G.world()
def info(l):
    ev(f"G.setLvl({l})");G.step(.6);ev("G.rn.info.autoReset=false;G.rn.info.reset();G.once(.016,true)");return ev("[G.rn.info.render.calls,Math.round(G.rn.info.render.triangles/1000)+'k tris',G.rn.info.memory.textures,G.rn.info.memory.geometries]")
for l in range(5): print('level',l,info(l)); G.shot('L%d'%l) if l in(0,2,4) else 0
print('err',G.err);G.sheet(cols=3,k=.72);G.end()
