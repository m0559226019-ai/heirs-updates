# kirin and phoenix falls, egg, gate, galaxy, forms, home, save
from h import *
import json,time
S=json.loads(PRO);S.update(q=300,act={},lv=62,rk=7,form=4,wb=[],gt={})
G=Game(700,330,lvl=3,save=json.dumps(S));ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,20);ev(f"{D}hero().inv=9e9")
sv=lambda k:ev(f"JSON.stringify({D}save().{k})")
def kill(b,sec=6):
    ev(f"(()=>{{const m={D}mobs.find(m=>m.cp.beast==='{b}');m.hp=1;m.al=99}})()")
    for i in range(30):
        ev(f"(()=>{{const h={D}hero(),m={D}mobs.find(m=>m.cp.beast==='{b}'&&m.st!=='die');if(m){{h.inv=9e9;h.hp=100;h.p.set(m.p.x+m.r+.8,m.p.y,m.p.z);h.dir.set(-1,0,0);G.act('hit')}}}})()");G.step(.4,20)
        if not ev(f"{D}mobs.some(m=>m.cp.beast==='{b}'&&m.st!=='die')"): break
    G.step(sec,20)
for b,p in (('kirin',(-600,330)),('fenix',(-430,-560))):
    ev(f"{D}put({p[0]},{p[1]+20})")
    for i in range(40):
        G.step(.2,20);time.sleep(.4)
        if ev(f"{D}mobs.some(m=>m.cp.beast==='{b}')"): break
    kill(b);print(b,'wb',sv('wb'),'rl',sv('rl'),'egg',sv('egg'),'arm',ev(f"{D}hero().m.mat.uniforms.kir.value.w"))
# the egg warms with ten foes
ev(D+'clearMobs()');ev(f"{D}put(-150,60)");G.step(1,20)
for n in range(12):
    ev(f"(()=>{{const d={D[:-1]},h=d.hero();d.spawnMob({{x:h.p.x+2,z:h.p.z,r:'valley',ks:['shard'],n:1,lv:5,tmp:'t',on:true,t:0}},0);const m=d.mobs.at(-1);m.p.set(h.p.x+1.4,h.p.y,h.p.z);m.hp=1;m.al=9;h.dir.set(1,0,0)}})()")
    for i in range(8): ev("G.act('hit')");G.step(.3,20)
print('egg',sv('egg'));G.step(3,20);time.sleep(1);G.step(1,20);print('kid',ev(f"!!{D}spoils().kid"))
ev(D+'clearMobs()');ev(f"{D}put(36,74)");G.step(2,20);print('forms w1',ev(f"G.CH.shihab.forms.map(f=>f.n).join(' | ')"))
G.g.evaluate("()=>{G.rpg.dbg.toGalaxy()}")
for i in range(80):
    G.step(.2,6)
    if ev(f"!!{D}rmNow()"): break
    time.sleep(.5)
G.step(9,20);print('gal',ev(f"!!{D}rmNow()"),'gf',sv('gf'),'forms',ev(f"G.CH.shihab.forms.map(f=>f.n).join(' | ')"),'form btn',ev("document.getElementById('formB')?document.getElementById('formB').textContent:''"))
for b in ('draco','malik'):
    o=ev(f"(()=>{{const o={D}galaxy().isles().find(o=>o.id==='{b}');return [o.x,o.z,o.r]}})()");ev(f"{D}put({o[0]},{o[1]+22})")
    for i in range(50):
        G.step(.2,20);time.sleep(.4)
        if ev(f"{D}mobs.some(m=>m.cp.beast==='{b}')"): break
    kill(b,8);print(b,'wb',sv('wb'),'gf',sv('gf'),'gn',sv('gn'))
time.sleep(9);G.step(1,20);print('later gf',sv('gf'),'gn',sv('gn'),ev("[...document.querySelectorAll('.note,#note')].map(e=>e.textContent.slice(0,80)).join('#')"));G.shot('gf')
# falling off
ev(f"(()=>{{const o={D}galaxy().isles()[0];{D}hero().p.set(o.x+70,o.y+3,o.z+80)}})()");G.step(6,20);print('fell',ev(f"[{D}hero().p.y.toFixed(1),{D}hero().hp|0]"))
near=ev(f"(()=>{{const o={D}galaxy().isles()[0];{D}put(o.x+4,o.z+21);return 1}})()");G.step(1.5,20);print('near',ev(f"{D}nearL()"));ev(f"{D}use()")
for i in range(40):
    G.step(.2,6);time.sleep(.2)
    if not ev(f"!!{D}rmNow()"): break
G.step(2,20);print('home',ev(f"!!{D}rmNow()"),ev(f"[{D}hero().p.x|0,{D}hero().p.z|0]"),ev(f"G.CH.shihab.forms.map(f=>f.n).join(' | ')"),'form',ev(f"{D}hero().form"),sv('form'));G.shot('home')
print(G.err);G.sheet();G.end()
