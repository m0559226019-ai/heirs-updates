from h import *
import json,shutil,sys
D='G.rpg.dbg.'
S=json.loads(PRO);S.update(q=200,act={},lv=58,rk=7,form=4,wk=31,lk=['horn','wings','sword'],ka=1,eq=['horn','wings','sword'],ld={},wb=['ramk','hawkk','shardk'],up=dict(a=20,h=16,e=12,s=12))
w,h=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '780x360').split('x'))
G=Game(w,h,lvl=0 if w>700 else 2,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");ev=G.ev;m=G.g.mouse
def c(i): b=G.g.query_selector('#'+i).bounding_box();return b['x']+b['width']/2,b['y']+b['height']/2
def tap(i): x,y=c(i);m.move(x,y);m.down();G.step(.05,20);m.up();G.step(.1,20);G.g.wait_for_timeout(120)
over=lambda t:print(t,ev("""(()=>{const l=[...document.querySelectorAll('#btns button,#lft button,#wt button,#mini,#use,#fms button,#ps,#qt')].filter(e=>{const s=getComputedStyle(e);return e.getClientRects().length&&s.display!=='none'&&s.opacity>.1}).map(e=>{const r=e.getBoundingClientRect(),q=e.id==='ps'||e.id==='qt'||e.id==='use';return {i:e.id||'card',q,x:r.x+r.width/2,y:r.y+r.height/2,r:Math.min(r.width,r.height)/2,a:r.x,b:r.y,c:r.right,d:r.bottom}}),o=[];for(const e of l)if(e.a<-1||e.b<-1||e.c>innerWidth+1||e.d>innerHeight+1)o.push('OUT '+e.i);for(let i=0;i<l.length;i++)for(let j=i+1;j<l.length;j++){const A=l[i],B=l[j];let g;if(A.q||B.q){g=Math.max(Math.max(A.a,B.a)-Math.min(A.c,B.c),Math.max(A.b,B.b)-Math.min(A.d,B.d))}else g=Math.hypot(A.x-B.x,A.y-B.y)-A.r-B.r;if(g<-1)o.push(A.i+'~'+B.i+' '+(g|0))}return [l.length,l.map(e=>e.i).join(),'|',o.join(' , ')].join(' ')})()"""),flush=True)
G.world();G.step(1,20);ev(f"{D}put(-150,60);{D}clearMobs();{D}hero().hp=60;{D}hero().core=30");G.step(5,10);over('calm');G.shot('calm')
ev(f"{D}put(-60,150)");G.step(1,20);foe=f"(()=>{{const h={D}hero(),l={D}mobs.filter(q=>q.st!=='die').sort((a,b)=>a.p.distanceTo(h.p)-b.p.distanceTo(h.p));for(const q of l.slice(0,3)){{if(q.p.distanceTo(h.p)>9)q.p.set(h.p.x+4,h.p.y,h.p.z+4);q.al=99;q.hp=q.mx;if(q.st==='idle')q.st='chase'}};h.hp=60;h.en=100;h.ul=100;h.core=100}})()"
for i in range(5): ev(foe);G.step(.2,20)
over('fight');G.shot('fight')
for k in ('beam','s1','s2','s3'):
    ev(foe);tap(k);print(k,ev(f"[{D}hero().st,{D}hero().sk]"))
    for i in range(14): ev(foe);G.step(.2,20)
G.shot('cd');tap('wak');over('forms');G.shot('forms');print(G.err);G.sheet(cols=2,k=1.);shutil.copy('c1.png','c_86.png');G.end()
