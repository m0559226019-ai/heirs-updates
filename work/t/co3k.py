from h import *
D='G.rpg.dbg.';relay='relay' in sys.argv
A=Game(800,360,lvl=3,save=PRO.replace('"lv": 1','"lv": 12'))
def more(tag,nm,tn):
    g2=A.b.new_page(viewport={'width':800,'height':360});B=object.__new__(Game);B.g=g2;B.err=[];B.b=A.b;B.pw=A.pw;B.n=50;B.names=A.names
    g2.on('pageerror',lambda e:(B.err.append(str(e)),print('ERR'+tag,str(e)[:400])));g2.on('console',lambda m:print('CON'+tag,m.text[:300]) if m.type=='error' and 'ERR_FAILED' not in m.text and '404' not in m.text else None)
    g2.route('**/cdn.jsdelivr.net/**',cdn)
    g2.goto(f'http://127.0.0.1:{srv.server_port}/#test');g2.wait_for_function('window.G&&G.mode()==="menu"&&document.getElementById("load").hidden',timeout=180000);g2.evaluate('G.manual=1;G.lowres=1;G.setLvl(3)')
    B.ev("localStorage.setItem('wsh_world',%r)"%PRO);B.ev(f"G.cfg.nm='{nm}';G.cfg.tn={tn}");return B
B=more('B','سالم',0);C=more('C','ياسر',0);X=more('X','رابع',2);A.ev("G.cfg.nm='كريم';G.cfg.tn=0")
P3=[A,B,C]
for q in P3+[X]: q.ev("window.WSH_RELAY=['ws://127.0.0.1:9001'];"+("window.RTCPeerConnection=undefined;" if relay else ""))
def all3(sec,l=None,fps=15):
    for i in range(int(sec*fps)):
        for q in l or P3: q.ev(f'G.once({1/fps},false)')
st=lambda q:q.ev(f"(()=>{{const c={D}mates(),h={D}hero();return [G.mode(),[+h.p.x.toFixed(0),+h.p.z.toFixed(0),+h.hp.toFixed(0)],c?[...c.ms.values()].map(m=>[m.n,m.it.nm,m.far?'far':'',m.g?[m.g.id,+m.g.p.x.toFixed(0),+m.g.p.z.toFixed(0),+m.g.hp.toFixed(0)]:null,c.tn[m.n].n]):null,c&&c.tn[c.me].n,{D}mobs.filter(m=>m.st!=='die').length]}})()")
show=lambda t:[print(t,n,st(q)) for n,q in zip('ABC',P3)]
A.world();A.step(1);A.ev("window.sy='';G.invite(t=>window.sy=t)");A.g.wait_for_function('/[0-9]{6}/.test(sy)',timeout=60000);code=re.search(r'\d{6}',A.ev("sy")).group();print('code',code)
B.ev(f"G.joinWorld('{code}')");B.g.wait_for_function("G.mode()==='world'",timeout=240000);all3(1.5,[A,B]);A.g.wait_for_timeout(400);all3(1,[A,B]);print('two',st(A),st(B))
C.ev(f"G.joinWorld('{code}')")
for i in range(200):
    all3(.2,[A,B]);C.g.wait_for_timeout(100)
    if C.ev("G.mode()")=='world': break
for i in range(4): all3(.7);A.g.wait_for_timeout(250)
show('three')
p=A.ev(f"[{D}hero().p.x,{D}hero().p.z]");B.ev(f"{D}put({p[0]+3},{p[1]+1})");C.ev(f"{D}put({p[0]-3},{p[1]+1})")
for i in range(4): all3(.6);A.g.wait_for_timeout(200)
A.shot('A3');B.shot('B3');C.shot('C3')
X.ev("G.lobby0()");X.ev(f"G.joinWorld('{code}')");
for i in range(60):
    all3(.1);X.g.wait_for_timeout(200)
    if 'مكتمل' in X.ev("document.getElementById('ntT').textContent"): break
print('fourth:',X.ev("[G.mode(),document.getElementById('ntT').textContent]"),i)
# camp
A.ev(f"(()=>{{const c={D}camps.filter(q=>!q.beast).sort((a,b)=>a.lv-b.lv)[0];window.cc=c;{D}put(c.x+6,c.z)}})()");p=A.ev("[cc.x,cc.z]");B.ev(f"{D}put({p[0]-6},{p[1]})");C.ev(f"{D}put({p[0]},{p[1]+6})")
for i in range(5): all3(.8);A.g.wait_for_timeout(300)
show('camp');near=f"(()=>{{const h={D}hero(),m={D}mobs.filter(m=>m.st!=='die').sort((a,b)=>a.p.distanceTo(h.p)-b.p.distanceTo(h.p))[0];if(m){{h.p.set(m.p.x+1.7+m.r,m.p.y+.05,m.p.z);h.v.set(0,0,0);h.hp=100}}}})()"
xp=lambda:[q.ev(f"[{D}save().xp,{D}save().lv]") for q in P3];x0=xp();who=A.ev(D+"mobs.map(m=>m.v1&&m.v1!=="+D+"hero()?m.v1.n:0)");print('targets',who)
for i in range(30):
    for q in (B,C): q.ev(near);q.ev("G.act('hit');G.btn.hit=false")
    all3(.3)
    if not A.ev(D+"mobs.some(m=>m.st!=='die')"): break
print('fight over after',i,x0,xp());show('after');C.shot('Cfight')
C.ev(f"{D}save().lv=20;{D}save().rk=3;{D}hero().ul=100;G.act('ult')");all3(1.2);print('C ult; toast at A,B:',A.ev("document.getElementById('toast').textContent"),B.ev("document.getElementById('toast').textContent"));all3(8)
# a lord of the wild falls to all three, and an art is seen by the others
for q in (B,C): q.ev(f"{D}save().wb=['shardk'];{D}save().rl='sword';{D}save().lv=30;{D}save().rk=4;{D}hero().en=100;{D}hero().hp=100")
A.ev(f"(()=>{{const q={D}camps.find(q=>q.beast==='kirin');{D}put(q.x+16,q.z)}})()");p=A.ev(f"(()=>{{const q={D}camps.find(q=>q.beast==='kirin');return [q.x,q.z]}})()");B.ev(f"{D}put({p[0]-14},{p[1]})");C.ev(f"{D}put({p[0]},{p[1]+14})")
for i in range(8): all3(.6);A.g.wait_for_timeout(400)
print('lord seen',[q.ev(D+"mobs.filter(m=>m.big).map(m=>[m.cp.beast,m.lv,Math.round(m.hp/m.mx*100)])") for q in P3])
C.ev(f"{D}hero().en=100;G.act('s3')")
for i in range(5): all3(.3);A.g.wait_for_timeout(120)
B.shot('swordB');A.ev(f"for(const m of {D}mobs)if(m.big)m.hp=2")
for i in range(40):
    for q in (B,C): q.ev(near);q.ev("G.act('hit');G.btn.hit=false")
    all3(.3);A.g.wait_for_timeout(60)
    if not A.ev(D+"mobs.some(m=>m.big&&m.st!=='die')"): break
for i in range(6): all3(.5);A.g.wait_for_timeout(250)
print('lord down after',i,'heirs of ram:',[q.ev(D+"save().wb") for q in P3])
A.ev(D+"openBag()");A.g.wait_for_timeout(300);A.shot('bag');A.ev("document.getElementById('bagX').click()");all3(.4)
# guests fight each other, through the owner
pb=B.ev(f"[{D}hero().p.x,{D}hero().p.z]");C.ev(f"{D}clearMobs&&0;{D}put({pb[0]+2},{pb[1]})")
for i in range(3): all3(.5);A.g.wait_for_timeout(200)
C.ev("0");C.ev(D+"mates()&&0");C.ev("(()=>{const c=G.rpg.co();})()")
print('near at C',C.ev(D+"nearL()"),'ask');B.ev("document.getElementById('ask').hidden")
C.ev("G.challenge(1)");B.g.wait_for_timeout(500);all3(.3);print('ask B',B.ev("[document.getElementById('ask').hidden,document.getElementById('askT').textContent]"),'ask A hidden',A.ev("document.getElementById('ask').hidden"));B.ev("document.getElementById('askY').click()")
for i in range(300):
    all3(.1,[A]);A.g.wait_for_timeout(100)
    if B.ev("G.mode()")==C.ev("G.mode()")=='play': break
all3(1.5);print('duel',B.ev("[G.mode(),G.P().id,G.B().hp]"),C.ev("[G.mode(),G.P().id,G.B().hp]"),'A',st(A));C.shot('Cduel')
for i in range(8): C.ev("G.P().en=100;G.act('hit')");all3(.3)
print('hits',B.ev("[G.P().hp,G.B().hp]"),C.ev("[G.P().hp,G.B().hp]"))
B.ev("document.getElementById('quit').click()")
for i in range(200):
    all3(.1,[A]);A.g.wait_for_timeout(100)
    if B.ev("G.mode()")==C.ev("G.mode()")=='world': break
for i in range(4): all3(.6);A.g.wait_for_timeout(300)
show('back')
# one leaves in the middle of a duel with the owner
A.ev("G.challenge(2)");C.g.wait_for_timeout(500);all3(.3);C.ev("document.getElementById('askY').click()")
for i in range(300):
    all3(.1,[B]);A.g.wait_for_timeout(100)
    if A.ev("G.mode()")==C.ev("G.mode()")=='play': break
all3(.6);print('A-C duel',A.ev("G.mode()"),C.ev("G.mode()"),'B',st(B));C.g.close()
for i in range(120):
    all3(.1,[A,B]);A.g.wait_for_timeout(120)
    if A.ev("G.mode()")=='world': break
for i in range(3): all3(.6,[A,B]);A.g.wait_for_timeout(300)
print('C gone: A',st(A),A.ev("document.getElementById('toast').textContent"));print('B',st(B))
X.ev(f"G.joinWorld('{code}')")
for i in range(200):
    all3(.1,[A,B]);X.g.wait_for_timeout(100)
    if X.ev("G.mode()")=='world': break
for i in range(3): all3(.6,[A,B,X]);A.g.wait_for_timeout(300)
print('fourth now in: ',st(X),st(A)[2]);A.ev("G.rpg.coQuit()");B.g.wait_for_timeout(900);all3(.5,[B,X]);print('owner closed',B.ev("[G.mode(),!!G.rpg.co(),document.getElementById('toast').textContent]"),X.ev("[G.mode(),!!G.rpg.co()]"),A.ev("[!!G.rpg.co(),G.rpg.dbg.mates()]"))
print(A.err,B.err,C.err,X.err);A.sheet(cols=2,k=.8);A.end()
