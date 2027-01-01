# every screen on the shortest phone view: what leaves the glass and cannot be scrolled to?
from h import *
from fgt import S0
import shutil
S=S0(34);S['at']=1000;w,h=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '667x290').split('x'))
AUD="""(()=>{const o=[];for(const e of document.querySelectorAll('button,b,small,p,span,input,h1,h2,h3')){if(!e.offsetParent||!(e.textContent.trim()||e.tagName==='INPUT'))continue;const s=getComputedStyle(e);if(s.visibility==='hidden'||+s.opacity<.05)continue;let p=e,sc=false,vis=true;while(p&&p!==document.body){const q=getComputedStyle(p);if(/auto|scroll/.test(q.overflowY+q.overflowX))sc=true;if(+q.opacity<.05||q.visibility==='hidden')vis=false;p=p.parentElement}if(sc||!vis)continue;const r=e.getBoundingClientRect();if(r.width&&(r.x<-2||r.y<-2||r.right>innerWidth+2||r.bottom>innerHeight+2))o.push((e.id||e.className||e.tagName)+':'+e.textContent.trim().slice(0,18)+' '+[r.x|0,r.y|0,r.right|0,r.bottom|0])}return o.slice(0,14).join(' ; ')})()"""
G=Game(w,h,lvl=3,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");ev=G.ev;c=lambda i:(ev(f"document.getElementById('{i}').click()"),G.g.wait_for_timeout(250))
def s(n): G.shot(n);print(n,'|',ev(AUD),flush=True)
G.g.wait_for_timeout(300);s('home');c('vs');G.g.wait_for_timeout(900);s('pick');c('pb');c('tw2');s('tower');c('tlX');c('tb');s('tales');c('tlX');c('onl');s('net');ev("G.sel.md='hero';G.lobby()");s('lobbyH');ev("G.sel.md='eq';G.lobby()");s('lobbyE');ev("G.lobby0()")
ev("document.querySelector('#ntB button:last-child').click()");c('opB');s('opts');c('opX')
G.world();G.step(1);D='G.rpg.dbg.';ev(D+"openPath()");s('path');ev("document.getElementById('ptX').click()");ev(D+"openUps()");s('ups');ev("document.getElementById('upX').click()");ev(D+"openBag()");s('bag');ev("document.getElementById('bagX').click()");ev(D+"openLog('side')");s('side');ev("document.getElementById('lgX').click()");ev(D+"openMap()");G.step(.5,10,True);s('map');ev("document.getElementById('mapX').click()");G.step(.4)
ev(D+"notes.length=0;"+D+"note({k:'تحوّل',n:'التحوّل الأوّل',s:'قوّتك ×1.6، وسرعتك +12%، وضرباتك تُحرق، وقد يخطئك العدوّ من تلقاء نفسك. اضغط «شحن» مطوّلًا حتّى يصير الزرّ «تحوَّل»، ثمّ المسه. تدوم في القتال، وتخمد سريعًا بعيدًا عنه.',ic:'form',c:'#fa8'})");G.step(1.2);G.g.wait_for_timeout(500);s('note')
ev(D+"chapter(5)");G.step(2.2);s('film');ev("G.rpg.skipCine()");G.step(1);s('world')
ev(D+"speak('omran')");G.step(.5);s('talk')
print(G.err);G.sheet(cols=3,k=.8);shutil.copy('c1.png','c_small.png');G.end()
