from h import *
import json,time,shutil,sys
D='G.rpg.dbg.'
S=json.loads(PRO);S.update(q=60,act={},lv=17,rk=3,form=0,wk=0,eq=['pulse','snatch'],rl='horn',wb=['horn'])
w,h=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '667x290').split('x'))
G=Game(w,h,lvl=2,save=json.dumps(S),init="localStorage.setItem('hm_arc','1')");ev=G.ev;m=G.g.mouse
def snap(t): print(t,ev(f"JSON.stringify([{D}hero().st,{D}hero().form,{D}hero().core|0,{D}hero().en|0,document.getElementById('corT').textContent,document.getElementById('toast').textContent,[...document.querySelectorAll('#btns button,#wh button')].filter(e=>e.offsetParent&&getComputedStyle(e).display!=='none'&&getComputedStyle(e).opacity>.1).map(e=>e.id).join()])"),flush=True)
def c(i): b=G.g.query_selector('#'+i).bounding_box();return b['x']+b['width']/2,b['y']+b['height']/2
def tap(i,hold=0): x,y=c(i);m.move(x,y);m.down();hold and G.g.wait_for_timeout(int(hold*1000));G.step(max(.05,hold),20);m.up();G.step(.1,20)
G.world();G.step(1,20);ev(f"{D}put(-150,60);{D}hero().core=5;{D}clearMobs()");G.step(6,10);snap('calm');G.shot('calm')
tap('cor');snap('tap core 5%');G.shot('hint')
x,y=c('cor');m.move(x,y);m.down();G.g.wait_for_timeout(260);G.step(2.4,20);snap('hold');G.shot('hold');m.up();G.step(.2,20);snap('released')
tap('cor');snap('tap');G.step(4,20);G.step(4,20);snap('after film');G.shot('form1')
c0=ev(f"{D}hero().core");G.step(4,20);print('calm drain/s',(c0-ev(f"{D}hero().core"))/4);G.step(12,20);snap('16 s later')
ev(f"{D}hero().core=100;{D}hero().en=100");tap('cor');snap('again');G.step(2,20);G.g.wait_for_timeout(1500);tap('cor');snap('chooser');G.shot('cards');G.step(6,20)
tap('skl');G.g.wait_for_timeout(260);snap('fan');G.shot('fan')
en=ev(f"{D}hero().en");tap('beam');snap('beam');G.step(3,20)
# slide
x,y=c('skl');m.move(x,y);print(ev('document.elementFromPoint(%f,%f).id'%(x,y)));m.down();G.step(.1,20);G.g.wait_for_timeout(220);snap('down');x,y=c('s1');m.move(x-4,y,steps=4);G.shot('slide');m.up();G.step(.1,20);snap('slid s1');G.step(2,20)
tap('mnB');snap('menu');G.shot('menu');G.step(7,20)
print(G.err);G.sheet(cols=3,k=1.0 if w<700 else .75);shutil.copy('c1.png','c_few.png');G.end()
