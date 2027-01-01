from h import *
import json,sys
S=json.loads(PRO);S.update(q=100,act={},lv=30,rk=3,form=0,fl=1,wk=255,hr=10)
W,H=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (1280,720)
G=Game(W,H,lvl=0,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");G.g.set_default_timeout(0);ev=G.ev;ev("G.lowres=0");G.world();G.step(8,30)
ev("(()=>{const s=document.createElement('style');s.textContent='body>*:not(canvas):not(:has(canvas)),#ctl,#hud,#wh,#qs,#gain,#mini,#banner,#toast,#say,#ctl *,#hud *{opacity:0!important}';document.head.append(s);const D=G.rpg.dbg,h=D.hero();for(const c of D.camps)c.t=1e15;D.clearMobs();h.form=0;h.m.setForm(0)})()");G.step(2,30)
for k in sys.argv[1]:
    print(k,G.g.evaluate("""async k=>{const {build}=await import('./concept.js'),c=await import('./concepts.js');const h=G.rpg.dbg.hero();h.form=0;h.m.setForm(0);G.once(.016,true);window.CC=build(G.rn,G.rpg.dbg.hero(),c['P'+k],innerWidth,innerHeight);return G.rn.domElement.width}""",k))
    G.shot('c'+k,js="CC.shoot()")
    import shutil;shutil.copy(G.names[-1],f'/home/claude/work/t/con{k}.png')
print(G.err[:4]);G.end()
