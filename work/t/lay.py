from h import *
import json,shutil,sys
D='G.rpg.dbg.';BS=sys.argv[2] if len(sys.argv)>2 else '1';tag=sys.argv[3] if len(sys.argv)>3 else 'lay'
S=json.loads(PRO);S.update(q=200,act={},lv=58,rk=7,form=4,wk=31,eq=['pulse','zero'],rl='horn',wb=['ramk'],hero='shihab',up=dict(a=20,h=16,e=12,s=12))
w,h=(int(x) for x in sys.argv[1].split('x'))
G=Game(w,h,lvl=2,save=json.dumps(S),init="localStorage.setItem('hm_arc','1');localStorage.setItem('wsh_cfg',JSON.stringify({bs:%s}))"%BS);ev=G.ev;m=G.g.mouse
def c(i): b=G.g.query_selector('#'+i).bounding_box();return b['x']+b['width']/2,b['y']+b['height']/2
def tap(i): x,y=c(i);m.move(x,y);m.down();G.step(.05,20);m.up();G.step(.1,20);G.g.wait_for_timeout(220)
def over(t): # buttons that leave the glass or sit on one another
    print(t,ev("""(()=>{const l=[...document.querySelectorAll('#btns button,#wh button,#mini,#eat,#fms button')].filter(e=>{const s=getComputedStyle(e);return e.offsetParent!==null&&s.display!=='none'&&s.opacity>.1}).map(e=>{const r=e.getBoundingClientRect();return {i:e.id||'card',x:r.x+r.width/2,y:r.y+r.height/2,r:Math.min(r.width,r.height)/2,a:r.x,b:r.y,c:r.right,d:r.bottom}}),o=[];for(const e of l)if(e.a<-1||e.b<-1||e.c>innerWidth+1||e.d>innerHeight+1)o.push('OUT '+e.i);for(let i=0;i<l.length;i++)for(let j=i+1;j<l.length;j++){const g=Math.hypot(l[i].x-l[j].x,l[i].y-l[j].y)-l[i].r-l[j].r;if(g<-3)o.push(l[i].i+'~'+l[j].i+' '+(g|0))}return [l.length,l.map(e=>e.i).join(),'|',o.join(' , ')].join(' ')})()"""),flush=True)
if tag[-1]!='d':
    G.world();G.step(1,20);ev(f"{D}put(-150,60);{D}clearMobs();{D}hero().core=100;{D}hero().en=100");G.step(7,10);over('calm');G.shot('calm')
    ev(f"{D}hero().ul=100;{D}hero().hp=40;{D}spawnMob('imp')") if 0 else None
    ev(f"(()=>{{const h={D}hero();h.ul=100;h.hp=60;h.inv=99;{D}pro}})()")
    ev(f"{D}war&&{D}war()");
    ev(f"{D}put(-60,150)");G.step(1,20)
    print(ev(f"JSON.stringify({D}mobs.slice(0,4).map(q=>[q.k,q.st]))") if ev(f"Array.isArray({D}mobs)") else ev(f"typeof {D}mobs"))
    ev(f"(()=>{{const h={D}hero(),l={D}mobs;l.sort((a,b)=>a.p.distanceTo(h.p)-b.p.distanceTo(h.p));for(const q of l.slice(0,3)){{q.p.set(h.p.x+3+Math.random()*3,h.p.y,h.p.z+3);q.al=99;q.st='chase'}}}})()") if ev(f"Array.isArray({D}mobs)") else None
    for i in range(6): G.step(.2,20);ev(f"(()=>{{const h={D}hero();h.hp=60;h.ul=100;h.en=100;h.core=100}})()")
    G.step(.05,20);over('fight');G.shot('fight');tap('skl');over('fan');G.shot('fan');G.step(6,20);ev(f"{D}hero().hp=100;{D}hero().core=100");tap('cor');over('cards');G.shot('cards');G.step(6,20)
else:
    ev("G.go({p:'shihab',e:'saqr',a:'valley',lv:.5,mf:4,ef:1,mu:'duel',tough:1,eq:['pulse','zero','horn']})");G.g.wait_for_function("G.mode()==='play'||G.mode()==='talk'",timeout=90000)
    for i in range(40):
        if ev("G.mode()")=='play': break
        G.step(.3)
    ev("G.P().en=100;G.P().core=90;G.P().ul=100;G.P().inv=9");G.step(.3,20);over('duel');G.shot('duel');tap('skl');over('duelfan');G.shot('duelfan')
print(G.err);G.sheet(cols=3,k=.95 if w<700 else .75);shutil.copy('c1.png',f'c_{tag}.png');G.end()
