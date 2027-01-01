from h import *
import json,time
D='G.rpg.dbg.'
def snap(G,t): print(t,G.ev(f"JSON.stringify([{D}hero().st,{D}hero().form,{D}hero().maxForm,{D}hero().core|0,document.getElementById('form').hidden,document.getElementById('fmT').textContent,G.stage?G.stage.on:0])"),flush=True)
for (w,h,tag) in ((667,331,'iph'),(844,390,'std')):
    S=json.loads(PRO);S.update(q=60,act={},lv=17,rk=3,form=0,wk=0,eq=['pulse','snatch'],rl='horn')
    G=Game(w,h,lvl=2,save=json.dumps(S));ev=G.ev;G.world();G.step(1,20);ev(f"{D}put(-150,60)");G.step(1,20);snap(G,tag);G.shot(tag+'0')
    b=G.g.query_selector('#form');bb=b.bounding_box();print('form',bb)
    G.g.touchscreen.tap(bb['x']+bb['width']/2,bb['y']+bb['height']/2) if False else G.g.mouse.click(bb['x']+bb['width']/2,bb['y']+bb['height']/2)
    G.step(.3,20);print('fms',ev("JSON.stringify([...document.querySelectorAll('#fms button')].map(e=>{const r=e.getBoundingClientRect();return [e.textContent.slice(0,40),r.x|0,r.y|0,r.width|0,r.height|0]}))"));G.shot(tag+'1')
    cs=G.g.query_selector_all('#fms button')
    if len(cs)>1:
        r=cs[1].bounding_box();G.g.mouse.click(r['x']+r['width']/2,max(4,r['y']+r['height']/2));G.step(.3,20);snap(G,'low core')
        ev(f"{D}hero().core=100");G.step(.2,20)
        if not G.g.query_selector_all('#fms button') or ev("document.getElementById('fms').hidden"): G.g.mouse.click(bb['x']+bb['width']/2,bb['y']+bb['height']/2);G.step(.2,20)
        cs=G.g.query_selector_all('#fms button');r=cs[1].bounding_box();G.g.mouse.click(r['x']+r['width']/2,max(4,r['y']+r['height']/2))
        for i in range(12): G.step(1,20);i%3==0 and snap(G,'t%d'%i)
        G.shot(tag+'2');c0=ev(f"{D}hero().core");G.step(10,20);print('drain calm 10s',c0-ev(f"{D}hero().core"))
    print(G.err);G.sheet(cols=3) if tag=='std' else G.sheet(cols=3);import shutil;shutil.copy('c1.png',f'c_{tag}.png');G.end()
