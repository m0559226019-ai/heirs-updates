# the seal of level 10 / 16 broken the way a player breaks it: the keeper falls to the final move, to a beam, to a fist, or in flight
from h import *
import json
D='G.rpg.dbg.'
for lv,rk,how in ((10,1,'hit'),(16,2,'hit'),(22,3,'hit')):
    S=json.loads(PRO);S.update(q=60 if rk<3 else 100,act={},lv=lv,rk=rk,form=[0,0,1,2][rk],wk=[0,0,2,6][rk],eq=['pulse','snatch'],rl=None,hero='shihab',up=dict(a=8,h=8,e=6,s=6))
    G=Game(780,360,lvl=3,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");ev=G.ev;G.world();G.step(1,20)
    ev(f"{D}breakSeal()")
    def tk():
        ev("(()=>{const t=document.getElementById('talk');if(!t.hidden){for(const e of [t,...t.children]){e.click();e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))}}})()")
    log=[]
    for i in range(900):
        tk();r=ev(f"(()=>{{const r={D}rf(),h={D}hero(),m={D}mobs.filter(q=>q.st!=='die'&&r&&q.cp===r.cp);h.hp=100;h.en=100;return r?[r.i,r.n,m.length,m[0]&&m[0].hp/m[0].mx]:null}})()")
        if r is None and log: break
        if r is None: G.step(.2,10);G.g.wait_for_timeout(30);continue
        if not log: log.append(1)
        last=r[0]==r[1]-1
        if r[2]:
            if last:
                ev(f"(()=>{{const h={D}hero(),r={D}rf(),m={D}mobs.find(q=>q.st!=='die'&&q.cp===r.cp);m.hp=Math.min(m.hp,m.mx*.02);h.p.set(m.p.x+2.2+m.r,m.p.y+({int(how=='air')}?6:0),m.p.z);h.dir.set(-1,0,0);h.v.set(0,0,0);h.ul=100}})()");ev(f"G.act('{dict(ult='ult',hit='hit',beam='beam',air='hit')[how]}');G.btn.hit=false")
            else: ev(f"(()=>{{const r={D}rf();for(const m of {D}mobs)if(m.cp===r.cp)m.hp=.1;const h={D}hero(),m={D}mobs.find(q=>q.st!=='die'&&q.cp===r.cp);if(m){{h.p.set(m.p.x+1.8+m.r,m.p.y,m.p.z);h.dir.set(-1,0,0)}}}})()");ev("G.act('hit');G.btn.hit=false")
        G.step(.2,20)
        if i%20==0: G.g.wait_for_timeout(20)
    seen=[]
    for i in range(50):
        G.step(.4,10);G.g.wait_for_timeout(80);seen.append(ev(f"{D}hero().st+'/'+{D}hero().form+(document.body.classList.contains('film')?'F':'')+(document.getElementById('gain').classList.contains('on')?' N:'+document.getElementById('gnT').textContent:'')"))
    print(lv,rk,how,'|',' > '.join(dict.fromkeys(seen))[:400],'|',ev(f"JSON.stringify([{D}hero().form,{D}hero().maxForm,{D}save().rk,{D}hero().core|0,document.getElementById('form').hidden])"),G.err,flush=True);G.end()
