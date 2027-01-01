from h import *
import json,shutil
D='G.rpg.dbg.'
S=json.loads(PRO);S.update(q=200,act={},lv=58,rk=7,form=4,wk=31,eq=['pulse','zero'],rl='horn',wb=['ramk'],up=dict(a=20,h=16,e=12,s=12))
w,h=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '780x360').split('x'))
G=Game(w,h,lvl=2,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");ev=G.ev;m=G.g.mouse
def c(i): b=G.g.query_selector('#'+i).bounding_box();return b['x']+b['width']/2,b['y']+b['height']/2
def tap(i): x,y=c(i);m.move(x,y);m.down();G.step(.05,20);m.up();G.step(.1,20);G.g.wait_for_timeout(200)
vis=lambda:ev("[...document.querySelectorAll('#btns button,#run,#eat,#use')].filter(e=>e.offsetParent&&getComputedStyle(e).display!=='none').map(e=>e.id).join()")
over=lambda t:print(t,ev("""(()=>{const l=[...document.querySelectorAll('#btns button,#wh button,#mini,#eat,#run,#fms button')].filter(e=>{const s=getComputedStyle(e);return e.getClientRects().length&&s.display!=='none'&&s.opacity>.1}).map(e=>{const r=e.getBoundingClientRect();return {i:e.id||'card',x:r.x+r.width/2,y:r.y+r.height/2,r:Math.min(r.width,r.height)/2,a:r.x,b:r.y,c:r.right,d:r.bottom}}),o=[];for(const e of l)if(e.a<-1||e.b<-1||e.c>innerWidth+1||e.d>innerHeight+1)o.push('OUT '+e.i);for(let i=0;i<l.length;i++)for(let j=i+1;j<l.length;j++){const g=Math.hypot(l[i].x-l[j].x,l[i].y-l[j].y)-l[i].r-l[j].r;if(g<-3)o.push(l[i].i+'~'+l[j].i+' '+(g|0))}return [l.length,l.map(e=>e.i).join(),'|',o.join(' , ')].join(' ')})()"""),flush=True)
sp=lambda:ev(f"Math.hypot({D}hero().v.x,{D}hero().v.z).toFixed(1)")
G.world();G.step(1,20);ev(f"{D}put(-150,60);{D}clearMobs()");G.step(6,10);over('calm');G.shot('calm')
for r in (0,1):
    for k in (.2,.5,1): ev(f"G.mv.x={k};G.mv.y=0");G.step(1.5,30);print('run',r,'stick',k,'speed',sp())
    ev("G.mv.x=G.mv.y=0");G.step(.6,20)
    if not r: tap('run');print('pressed',ev("document.getElementById('run').className"),ev("document.getElementById('toast').textContent"))
G.shot('run')
ev(f"{D}put(-60,150)");G.step(1,20);foe=f"(()=>{{const h={D}hero(),l={D}mobs.filter(q=>q.st!=='die').sort((a,b)=>a.p.distanceTo(h.p)-b.p.distanceTo(h.p));for(const q of l.slice(0,3)){{if(q.p.distanceTo(h.p)>9)q.p.set(h.p.x+4,h.p.y,h.p.z+4);q.al=99;q.hp=q.mx;if(q.st==='idle')q.st='chase'}};h.hp=60;h.en=100;h.ul=100;h.core=100;for(const k in {D}cds)0}})()"
for i in range(5): ev(foe);G.step(.2,20)
over('fight');tap('skl');over('open');G.shot('open')
for k in ('beam','s1','s2','s3'):
    ev(foe);tap(k);print(k,ev(f"{D}hero().st"),'fan',ev("document.getElementById('btns').classList.contains('fan')"));
    for i in range(14): ev(foe);G.step(.2,20)
G.shot('after');ev(f"{D}clearMobs()");
for i in range(9): G.step(1,10)
print('after the fight: fan',ev("document.getElementById('btns').classList.contains('fan')"));
ev(f"{D}put(-60,150)");G.step(1,20)
for i in range(5): ev(foe);G.step(.2,20)
print('next fight: fan',ev("document.getElementById('btns').classList.contains('fan')"));tap('skl');print('closed by hand',ev("document.getElementById('btns').classList.contains('fan')"));over('closed')
print(G.err);G.sheet(cols=2,k=1.);shutil.copy('c1.png','c_84.png');G.end()
