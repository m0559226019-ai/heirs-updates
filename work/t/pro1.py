from h import *
import shutil
w,h=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '667x290').split('x'))
G=Game(w,h,lvl=2,save=None);ev=G.ev;D='G.rpg.dbg.'
ev("void G.enter()");G.g.wait_for_function("(G.mode()==='world'||G.mode()==='cut')&&document.getElementById('load').hidden",timeout=180000);ev("G.cut&&G.cut()&&G.cut().skip&&G.cut().skip()")
seen=set()
for i in range(1500):
    G.step(.25,10)
    if ev("G.mode()")=='cut': ev("document.getElementById('skip').click()");continue
    ev("(()=>{const t=document.getElementById('talk');if(!t.hidden){for(const e of [t,...t.children]){e.click();e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))}}})()")
    if ev(f"!!{D}pro()"): seen.add('go')
    elif 'go' in seen or i>200: break
    else: continue
    t=ev("document.getElementById('tipH').textContent");
    if t and t not in seen and ev("G.mode()")=='world':
        seen.add(t);G.step(.6,10);G.shot('p%d'%i);print(t,ev("[...document.querySelectorAll('#btns button')].filter(e=>getComputedStyle(e).display!=='none').map(e=>e.id+':'+(e.textContent||'')).join()"),flush=True)
        if 'إبهامك' in t: ev(f"{D}put({D}pro().c.x+3,{D}pro().c.z+3)")
    ev(f"(()=>{{const h={D}hero();h.hp=100;const p={D}pro();for(const q of {D}mobs)if(q.st!=='die'&&Math.random()<.25){{h.p.set(q.p.x+1.6,q.p.y,q.p.z);h.dir.set(-1,0,0)}}}})();G.act('hit')")
    if ev(f"!!({D}pro()&&{D}pro().pulse)"): ev("G.act('s1')")
    if 'المراوغة' in (t or ''): ev("G.act('dodge')")
print(i,G.err);G.sheet(cols=3,k=.8);shutil.copy('c1.png','c_pro.png');G.end()
