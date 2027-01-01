from h import *
import json,time
S=json.loads(PRO);S.update(q=300,lv=60,rk=7,sh=[0,1,2,3],wb=['ramk'],rl='horn',eq=['pulse','snatch'],act={},done=[],form=1,hero='shihab')
G=Game(900,410,lvl=1,save=json.dumps(S));ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1,30);G.g.wait_for_timeout(500)
G.shot('hud');ev(D+'openMap()');A=D+'atlas()'
def beat(n=1,dt=33):
    ev(f"(()=>{{let t=performance.now();for(let i=0;i<{n};i++)G.rpg.dbg.atlas().beat(t+=33)}})()")
def pic(n):
    p=f'{G.d}/{G.n:02d}_{n}.png';G.g.screenshot(path=p,timeout=90000);G.n+=1;G.names.append(p)
beat(2);pic('m0');beat(40);pic('m1');print(ev(A+'.state()'))
# real fingers
G.g.mouse.move(450,200);G.g.mouse.down();
for i in range(8): G.g.mouse.move(450-i*25,200-i*6);
G.g.mouse.up();a=ev(A+'.state()');beat(25);b=ev(A+'.state()');print('drag',a,b);pic('m2')
G.g.mouse.wheel(0,-900);beat(3);print('wheel',ev(A+'.state()'));beat(3);pic('m3')
G.g.click('#mapZ0');beat(30);G.g.click('#mapZ0');beat(30);G.g.click('#mapZ0');beat(30);print('out',ev(A+'.state()'));pic('m4')
q=ev("(()=>{const D=G.rpg.dbg,A=D.atlas(),l=D.LORDS.shardk;return A.at(l.x,l.z)})()");print(q);G.g.mouse.click(q[0],q[1]);G.g.wait_for_timeout(400);beat(4);print(ev(A+'.state()'));pic('m5')
G.g.mouse.click(300,330);G.g.wait_for_timeout(400);beat(3);G.g.mouse.click(300,300);G.g.wait_for_timeout(400);beat(3);print('wp',ev(D+'save().wp'));pic('m6')
G.g.click('#mapMe');beat(30);G.g.click('#mapX');G.step(.5);print(ev('G.mode()'),ev("document.getElementById('mapS').hidden"));G.shot('back')
G.sheet(k=.9);print(G.err);G.end()
