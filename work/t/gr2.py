from h import *
G=Game(960,440,lvl=1,save=PRO.replace('"lv": 1','"lv": 40'));ev=G.ev;D='G.rpg.dbg.';G.world();G.g.wait_for_function("document.getElementById('load').hidden",timeout=60000);G.step(1,30);S=D+'save()';H=D+'hero()';print(ev(f"[{S}.lv,{S}.rk,{S}.form]"))
ev(f"{S}.rk=7;{S}.lv=60;{S}.form=4;{H}.maxForm=4");c=ev(f"(()=>{{const c={D}camps.filter(q=>!q.beast&&q.lv>20)[0];{D}put(c.x+3,c.z);return c.lv}})()");G.step(1.5,30);G.g.wait_for_timeout(1500);G.step(1.5,30)
near=f"(()=>{{const h={H},m={D}mobs.filter(m=>m.st!=='die').sort((a,b)=>a.p.distanceTo(h.p)-b.p.distanceTo(h.p))[0];if(m){{h.p.set(m.p.x+3.2,m.p.y+.05,m.p.z);h.v.set(0,0,0)}}h.hp=100;h.en=100;h.st='idle';h.clip=null;h.t=0;{D}mobs.forEach(m=>{{m.hp=m.mx=9999}})}})()"
print('camp lv',c,ev(D+"mobs.length"))
for id in ['pulse','snatch','shield','rain','flurry','zero']:
    ev(near);G.step(.05,60);ev(f"{D}cds['{id}']=0");b=ev(f"{D}mobs.reduce((a,m)=>a+m.hp,0)|0");ev(f"{D}cast('{id}')");G.step({'pulse':.2,'snatch':.2,'shield':.4,'rain':1.0,'flurry':.62,'zero':.4}[id],60);G.shot(id);G.step(1.8,60);print(id,'damage',b-ev(f"{D}mobs.reduce((a,m)=>a+Math.max(0,m.hp),0)|0"),ev(H+'.st'))
ev(near+f";{H}.ul=100;{H}.st='idle'");ev("G.act('ult')");G.step(.2);print('ult',ev("!!G.stage().on"))
for i in range(30):
    if not ev("!!G.stage().on"): break
    G.step(.5)
# a sleeping meteor
n=ev(f"(()=>{{const n={D}nests[2];{D}mobs.length=0;{D}put(n.p.x+3,n.p.z+3);return n.t}})()");G.step(1,30);print('nest label',ev("document.getElementById('use').textContent"),ev("document.getElementById('use').hidden"));G.shot('nest')
ev(f"{D}mobs.forEach(m=>m.st='idle')");ev(f"{D}wakeNest({D}nests[2])");G.g.wait_for_timeout(1500);G.step(2.6,30);print('rf',ev(f"{D}rf()&&[{D}rf().i,{D}rf().lv,{D}rf().ti]"));G.shot('nest_run')
t=0
while ev("!!"+D+"rf()") and t<50:
    ev(f"{D}mobs.forEach(m=>{{if(m.cp.tmp==='rf'&&m.st!=='die'){{m.hp=0;m.st='die';m.t=0}}}})");G.step(1.2,30);t+=1
print('nest done',t,ev(f"[{S}.gl,{S}.sk,{D}notes.length]"));G.g.wait_for_timeout(900);G.shot('reward')
# too weak for one
ev(f"{S}.rk=0;{S}.lv=3;{D}wakeNest({D}nests[5])");G.g.wait_for_timeout(300);print('refused, rf:',ev("!!"+D+"rf()"))
ev(f"G.go({{no:['beam','ult'],p:'shihab',e:'sakhr',a:'valley',lv:.2,mf:0,ef:0,pre:null,post:null}})");G.g.wait_for_function("G.mode()==='play'",timeout=60000);G.step(.5);print('early duel: special hidden',ev("[document.getElementById('beam').hidden,document.getElementById('ult').hidden,document.getElementById('s1').hidden]"))
print(G.err);G.sheet(cols=3,k=.62);G.end()
