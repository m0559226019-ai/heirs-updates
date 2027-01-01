from h import *
import json,shutil,sys
D='G.rpg.dbg.'
S=json.loads(PRO);S.update(q=200,act={},lv=58,rk=7,form=4,wk=31,eq=['pulse','zero'],rl='horn',wb=['ramk'],up=dict(a=20,h=16,e=12,s=12))
if len(sys.argv)>2: S.update(lv=17,rk=3,form=2,wk=6)
w,h=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '780x360').split('x'))
G=Game(w,h,lvl=2,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");ev=G.ev;m=G.g.mouse
def c(i): b=G.g.query_selector('#'+i).bounding_box();return b['x']+b['width']/2,b['y']+b['height']/2
def tap(i): x,y=c(i);m.move(x,y);m.down();G.step(.05,20);m.up();G.step(.1,20);G.g.wait_for_timeout(150)
over=lambda t:print(t,ev("""(()=>{const l=[...document.querySelectorAll('#btns button,#wh button,#mini,#eat,#run,#wak,#fms button')].filter(e=>{const s=getComputedStyle(e);return e.getClientRects().length&&s.display!=='none'&&s.opacity>.1}).map(e=>{const r=e.getBoundingClientRect();return {i:e.id||'card',x:r.x+r.width/2,y:r.y+r.height/2,r:Math.min(r.width,r.height)/2,a:r.x,b:r.y,c:r.right,d:r.bottom}}),o=[];for(const e of l)if(e.a<-1||e.b<-1||e.c>innerWidth+1||e.d>innerHeight+1)o.push('OUT '+e.i);for(let i=0;i<l.length;i++)for(let j=i+1;j<l.length;j++){const g=Math.hypot(l[i].x-l[j].x,l[i].y-l[j].y)-l[i].r-l[j].r;if(g<-3)o.push(l[i].i+'~'+l[j].i+' '+(g|0))}return [l.length,l.map(e=>e.i).join(),'|',o.join(' , ')].join(' ')})()"""),flush=True)
st=lambda t:print(t,ev(f"JSON.stringify([{D}hero().st,{D}hero().form,{D}hero().core|0,document.getElementById('wakT').textContent,document.getElementById('wak').className,'strip hidden '+document.getElementById('fms').hidden,document.getElementById('toast').textContent])"),flush=True)
G.world();G.step(1,20);ev(f"{D}put(-150,60);{D}clearMobs();{D}hero().core=20");G.step(6,10);over('calm');st('start');G.shot('calm')
tap('wak');st('tap wake at 20%');G.shot('wak20')
ev("document.getElementById('fms').hidden");G.step(4,20)
# short taps on charge, ten times: must never open the forms
for i in range(10): tap('cor')
st('ten short taps on charge')
x,y=c('cor');m.move(x,y);m.down();G.step(.6,20);st('holding');G.shot('hold');tap2=c('wak');G.step(1.6,20);m.up();G.step(.3,20);st('released')
G.shot('ready');tap('wak');st('tap wake');G.step(.5,20);G.shot('after wake');
if len(sys.argv)<=2: tap('wak') if ev(f"{D}hero().form")==0 else None
G.step(5,20);st('later');print(G.err);G.sheet(cols=3,k=1.);shutil.copy('c1.png','c_85.png');G.end()
