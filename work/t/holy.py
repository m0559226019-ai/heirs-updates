from h import *
import json,sys
S=json.loads(PRO);S.update(q=999,act={},lv=78,rk=7,form=4,fl=1,wb=['kirin','fenix','draco','malik','emperor'],lk=['karm','wamid','dbreath','azure','dawn','vthunder'],eq=['karm','dbreath','dawn'],ka=1,gv=1,gf=[1,2,3,4],gn=['a1','a2','a3','b4','b1','b2'],up=dict(a=24,h=22,e=16,s=16))
G=Game(1000,500,lvl=1,save=json.dumps(S));G.g.set_default_timeout(0);ev=G.ev;G.world();G.step(1,30)
ev("G.rpg.save().q=G.rpg.dbg.MAIN.length;void G.rpg.dbg.toGalaxy()")
def wait(c):
    for i in range(90):
        G.g.wait_for_timeout(400);G.step(.1,20)
        if ev(c) and not ev("document.getElementById('load').hidden===false"): return True
    print('TIMEOUT',c)
wait("!!(G.rpg.dbg.rmNow()&&G.rpg.dbg.rmNow().on)");G.step(2,30)
if __name__=='__main__':
    G.shot('gal');ev("void G.rpg.dbg.cross(true)");wait("G.rpg.dbg.rmNow()===G.rpg.dbg.holy()&&G.rpg.dbg.holy().on");G.step(2,30)
    ev("for(const k of ['banner','toast','gain'])document.getElementById(k).style.visibility='hidden'");G.shot('hub')
    ev("window.GOTO=(b,k=.6)=>{const o=G.rpg.dbg.holy().isles().find(o=>o.id===b),h=G.rpg.dbg.hero();h.p.set(o.x,o.y+1,o.z+o.r*k);G.rpg.dbg.look(0,.12)};0")
    for b in ['s_salaf','s_lahab','s_jalid','s_jabal','s_riyah','s_zalam','s_zaman']:
        ev(f"GOTO('{b}')");ev("G.rpg.dbg.hero().inv=9e9")
        for i in range(40):
            G.step(.2,20);G.g.wait_for_timeout(150)
            if ev("G.rpg.dbg.mobs.some(m=>m.big)"): break
        G.step(1.0,30);G.shot(b);print(b,ev("JSON.stringify(G.rpg.dbg.mobs.map(m=>[m.m.model,m.st,m.lv,Math.round(m.hp)]))"));ev("G.rpg.dbg.clearMobs()")
    print(G.err[:5]);G.sheet('/home/claude/work/t/holy.png',2,.7);G.end()
