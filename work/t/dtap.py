from h import *
import shutil
G=Game(780,360,lvl=2,save=PRO);ev=G.ev;m=G.g.mouse
def c(i): b=G.g.query_selector('#'+i).bounding_box();return b['x']+b['width']/2,b['y']+b['height']/2
def st(t): print(t,ev("JSON.stringify([G.mode(),G.P().st,G.P().form,G.P().core|0,G.P().en|0,document.getElementById('corT').textContent,document.getElementById('btns').className])"),flush=True)
def tap(i): x,y=c(i);m.move(x,y);m.down();G.step(.05,20);m.up();G.step(.1,20)
hold="G.B().st='idle';G.B().p.set(6,G.B().p.y,0);G.P().inv=2;G.P().hp=100;G.B().inv=2;G.B().hp=100"
def go(mf):
    ev("G.go({p:'shihab',e:'saqr',a:'valley',lv:.5,mf:%d,ef:1,mu:'duel',tough:1,eq:['pulse','horn']})"%mf);G.g.wait_for_function("G.mode()==='play'||G.mode()==='talk'",timeout=90000)
    for i in range(40):
        if ev("G.mode()")=='play': break
        G.step(.3)
    G.step(.4)
go(1);ev(hold+";G.P().core=3;G.P().en=30");st('start')
x,y=c('cor');m.move(x,y);m.down();G.g.wait_for_timeout(250)
for i in range(16): G.step(.2,20);ev(hold)
st('holding');G.shot('hold');m.up();G.step(.1,20);st('let go');ev(hold+";G.P().core=100");G.step(.1,20);tap('cor');st('tap');[G.step(.5,20) for _ in range(16) if ev('G.mode()')!='play'];st('later')
ev(hold+";G.P().en=100;G.P().st='idle'");tap('skl');G.g.wait_for_timeout(200);st('fan');G.shot('fan');tap('s1');st('s1');G.step(1.4,20);ev(hold+";G.P().en=100;G.P().st='idle'")
x,y=c('skl');m.move(x,y);m.down();G.step(.1,20);G.g.wait_for_timeout(250);x,y=c('beam');m.move(x,y,steps=5);m.up();G.step(.1,20);st('slide beam');G.step(2,20)
ev(hold+";G.P().st='idle';G.P().ul=100;G.P().en=100");G.step(.1,20);tap('ult');st('ult');G.step(1,20)
print(G.err)
# the old hand still works
ev("G.cfg&&(G.cfg.fw=0)");G.end()
G=Game(780,360,lvl=2,save=PRO,init="localStorage.setItem('wsh_cfg','{\"fw\":0}')");ev=G.ev;m=G.g.mouse;go(1);ev(hold);G.step(.2,20);G.shot('old');G.world() if 0 else None;print(G.err);G.end()
