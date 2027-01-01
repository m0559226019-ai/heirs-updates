from h import *
G=Game(960,440,lvl=1,save=PRO);ev=G.ev;D='G.rpg.dbg.';G.world();G.step(1.2,30);S=D+'save()';H=D+'hero()'
print('start',ev(f"[{S}.lv,{S}.rk,{S}.eq]"));G.shot('weak')
W=lambda s=.4:(G.g.wait_for_timeout(int(s*1000)))
ev(f"{D}gain(5000)");G.step(.5);print('lv',ev(f"[{S}.lv,{S}.rk,{S}.xp,{D}notes.length]"));W(1);G.shot('cards')
def talk():
    n=0
    while ev("G.mode()")=='talk' and n<30: ev("document.getElementById('talk').click()");n+=1
for r in range(7):
    ev(D+"breakSeal()");talk();G.g.wait_for_function(D+"rf()",timeout=60000);t=0
    while ev("!!"+D+"rf()") and t<60:
        G.step(1.3,30);ev(f"{D}mobs.forEach(m=>{{if(m.cp.tmp==='rf')m.hp=0}});(()=>{{const l={D}mobs.filter(m=>m.cp.tmp==='rf'&&m.st!=='die');l.forEach(m=>{{m.st='die';m.t=0}})}})()" if t%2 else "0")
        if t==3 and r in(0,3): G.shot(f'trial{r}')
        t+=1
    W(.9);G.step(.3)
    k=0
    while ev("!!G.stage().on") and k<30:
        G.step(.4);k+=1
        if r==6 and k==9: G.shot('form4scene')
    G.step(.6);print('rank',ev(f"[{S}.rk,{S}.lv,{S}.form,{H}.maxForm,{H}.form,{S}.eq,{S}.xp|0]"),'t',t);ev(f"{D}gain(300000)");G.step(.4)
ev(f"{D}put(60,90);{H}.form=4;{H}.m.setForm(4)");G.step(1);G.shot('form4')
ev(D+"openPath()");W();G.shot('path');ev("document.getElementById('ptX').click()")
for id in ['pulse','snatch','shield','rain','flurry','zero']:
    ev(f"(()=>{{const h={H};{D}mobs.length&&0;h.en=100;{D}cds['{id}']=0;h.st='idle'}})()")
    if not ev(D+"mobs.some(m=>m.st!=='die')"): ev(f"{D}put({D}camps[3].x,{D}camps[3].z)");G.step(1.5,30);W(.5);G.step(1)
    b=ev(f"{D}mobs.reduce((a,m)=>a+m.hp,0)|0");ev(f"{D}cast('{id}')");G.step(.36 if id!='rain' else .95,60);G.shot(id);G.step(1.6,60);print(id,'hp',b,'->',ev(f"{D}mobs.reduce((a,m)=>a+Math.max(0,m.hp),0)|0"),ev(H+'.st'))
print(G.err);G.sheet(cols=3,k=.62);G.end()
