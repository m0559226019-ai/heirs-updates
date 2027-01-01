from h import *
import sys,json
S=json.loads(PRO);S.update(q=300,act={},lv=62,rk=7,form=0)
G=Game(900,880,lvl=int(os.environ.get('LV',0)),save=json.dumps(S));ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,30)
near="(()=>{const c=G.cam,h=G.rpg.dbg.hero(),D=h.dir,p=h.p;c.position.set(p.x+D.x*%s-D.z*%s,p.y+%s,p.z+D.z*%s+D.x*%s);c.lookAt(p.x,p.y+%s,p.z);c.fov=%s;c.updateProjectionMatrix();c.updateMatrixWorld(true);G.comp.render()})()"
hide="document.getElementById('ctl').style.display=document.getElementById('hud').style.display=document.getElementById('wh').style.display=document.getElementById('banner').style.display='none'"
ev(f"{D}put(-150,60)");ev(f"{D}save().hr=9.5");G.step(1,24);ev(hide)
for n in (sys.argv[1:] or ['shihab','nowara']):
    G.g.evaluate("async n=>{const {need}=await import('./cast.js');await need([n]);G.rpg.dbg.pickHero(n)}",n);G.step(.6,24);ev(f"{D}hero().inv=9e9;{D}hero().dir.set(.35,0,1).normalize()");G.step(.4,24);ev(hide)
    G.shot(n+'a',js=near%(1.05,.35,1.62,1.05,.35,1.50,38));G.shot(n+'b',js=near%(2.9,.8,1.25,2.9,.8,.95,42))
G.sheet(cols=4,k=.7);print(G.err);G.end()
