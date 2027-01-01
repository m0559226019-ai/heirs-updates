from h import *
G=Game(960,440);D='G.rpg.dbg.';ev=G.ev
ev("void G.enter()");G.g.wait_for_function("G.mode()==='cut'",timeout=240000);ev("document.getElementById('skip').click()");G.step(.2);G.g.wait_for_function("G.mode()==='world'||G.mode()==='talk'",timeout=20000);G.g.wait_for_timeout(1200);G.step(1)
def talk():
    n=0
    G.g.wait_for_timeout(900);G.step(.4)
    while ev("G.mode()")=='talk' and n<30: 
        if n==0: G.shot('talk%d'%len(G.names))
        ev("document.getElementById('talk').click()");G.step(.1);n+=1
    print('talk lines',n)
P=lambda: ev(f"[{D}pro&&{D}pro().i,document.getElementById('tipH').textContent,{D}mobs.length,{D}hero().st,+{D}hero().hp.toFixed(0),G.mode()]")
ev("0");talk();G.step(1);print(P());G.shot('step0')
ev(f"(()=>{{const c={D}pro().c;{D}hero().p.set(c.x+9,c.y+1,c.z+6)}})()");G.step(1);print(P());G.step(.8);G.shot('step1')
near=f"(()=>{{const h={D}hero(),m={D}mobs.filter(m=>m.st!=='die').sort((a,b)=>a.p.distanceTo(h.p)-b.p.distanceTo(h.p))[0];if(m){{h.p.set(m.p.x+1.9+m.r,m.p.y+.05,m.p.z);h.v.set(0,0,0)}}}})()"
def fight(sec=6,extra=None):
    for i in range(int(sec/.25)):
        ev(near) if i%3==0 else 0
        ev("G.act('hit');G.btn.hit=false")
        if extra and i%6==5: extra()
        G.step(.25,60)
        if ev("G.mode()")=='talk': return
s0=ev(D+"pro().i");t=0
def until(k,extra=None,mx=10):
    global t
    for r in range(mx):
        fight(3,extra);p=P();
        if p[0]!=k or p[5]=='talk': break
    print('after',k,P(),'tries',r+1)
until(1);G.shot('step2')
until(2,lambda:(ev("G.act('dodge')"),G.step(.4,60)))
def lift(): G.step(.8,60);ev(near);ev("G.act('hit')");G.step(.5,60);ev("G.btn.hit=false")
talk();G.step(1.2);print(P());G.shot('boss')
for i in range(40):
    fight(1.5);ev(f"{D}hero().hp=Math.max({D}hero().hp,30)")
    if ev("G.mode()")=='talk' or ev(D+"pro().i")!=4: break
print('boss half',P());G.g.wait_for_timeout(300);talk();G.step(.5);print('pulse step',P(),ev("!document.getElementById('s1').hidden"));G.step(.4);G.shot('pulse0')
for i in range(12):
    ev(near);ev("G.act('s1')");G.step(.35,60)
    if i==0: G.shot('pulse')
    G.step(1.2)
    if not ev(D+"mobs.some(m=>m.big)"): break
print('son gone after',i+1,P())
G.step(3.2);talk();G.step(1.5);G.shot('fall');G.step(3);print(P() if ev(D+"pro()") else 'prologue done',ev(f"[{D}save().pro,{D}save().q,{D}hero().hp,{D}save().hr]"));G.step(1.5);G.shot('morning')
print('err',G.err);G.sheet(cols=3,k=.68);G.end()
