from h import *
O=json.loads(PRO);O.update(sv=2,q=98,lv=61,rk=7,form=4,at=1000,act={},up=dict(a=24,h=24,e=20,s=20),gl=9000)
for pick in (0,1):
    G=Game(915,412,lvl=3,save=None);ev=G.ev;ev("localStorage.setItem('wsh_world',%r)"%json.dumps(O));G.g.reload();G.g.wait_for_function('window.G&&G.mode()==="menu"&&document.getElementById("load").hidden',timeout=120000);ev('G.manual=1;G.lowres=1;G.setLvl(3)')
    G.g.wait_for_timeout(300);G.shot('menu');ev("document.getElementById('go').click()");G.g.wait_for_timeout(300);G.shot('choose');print(ev("[...document.querySelectorAll('#tlL button')].map(e=>e.textContent)"))
    ev(f"document.querySelectorAll('#tlL button')[{pick}].click()");G.g.wait_for_function("G.mode()==='world'||G.mode()==='cut'",timeout=180000);G.g.wait_for_timeout(300)
    print(pick,ev("G.mode()"),ev("(()=>{const s=G.rpg.save();return JSON.stringify([s.sv,s.q,s.lv,s.rk,s.form,s.up,s.gl,s.dx,s.tt,s.gs,s.ov,s.act,s.pro])})()"))
    if pick:
        G.g.wait_for_function("document.getElementById('load').hidden",timeout=60000)
        for i in range(8): G.step(.5);G.g.wait_for_timeout(300)
        G.shot('after');print(ev("G.mode()+[...document.querySelectorAll('#log')].map(e=>e.hidden)"));ev("document.querySelector('#lgX').click()");G.step(1);G.shot('play');x0=ev("G.rpg.save().xp");ev("G.rpg.dbg.gain(50)");print('xp +50 ->',ev("G.rpg.save().xp")-x0,'left',ev("G.rpg.save().dx"),ev("document.getElementById('dx').textContent"))
    print(G.err);n=G.names[:];
    if pick==0: keep=[]
    G.sheet(out=f'/home/claude/os{pick}.png',cols=2,k=.7);G.end()
