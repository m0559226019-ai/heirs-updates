from h import *
S=json.loads(PRO);S.update(q=999,act={},lv=60,form=4,rk=7,hr=18.6,fl=1,wk=30,ka=0,gl=0,seen=1)
G=Game(900,860,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);G.world();G.step(1,30);ev=G.ev
ev("(()=>{const D=G.rpg.dbg;for(const q of D.camps)q.t=1e15;D.clearMobs();D.put(-160,34)})()");G.step(1,30)
G.g.evaluate("async()=>{const c=await import('./cast.js');await c.need(['zohan','drake','n_sila','n_layan'])}")
ev("G.rpg.dbg.pickHero('zohan');for(const k of ['wh','btns','toast','gain','banner','qc','pad'])if(document.getElementById(k))document.getElementById(k).style.visibility='hidden'")
def cam(d,h,an,ly,f=32):
    ev(f"(()=>{{const h=G.rpg.dbg.hero(),a={an};window.FC=[h.p.x+Math.sin(a)*{d},h.p.y+{h},h.p.z+Math.cos(a)*{d},h.p.x,h.p.y+{ly},h.p.z,{f}]}})()")
ev("G.rpg.dbg.hero().dir.set(0,0,1)")
ev("G.rpg.save().hr=18.7;for(const e of document.body.children)if(e.tagName!=='CANVAS')e.style.opacity=0;document.body.classList.add('film')")
for i in range(6): G.step(.6,20)
cam(3.9,.75,.30,1.0,30);G.step(1.0,30,True);G.shot('front')
cam(1.35,1.62,.55,1.56,30);G.step(.6,30,True);G.shot('face')
cam(4.2,1.3,2.6,.95,30);G.step(.6,30,True);G.shot('back')
print(G.err[:6]);G.sheet('/home/claude/work/t/zlook.png',3,.8);G.end()
